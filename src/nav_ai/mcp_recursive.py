"""Bounded MCP adapters for persistent recursive tracing and source search."""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import signal
import sys
import time
import threading
from contextlib import contextmanager
from pathlib import Path

from .recursive_dispatch import (
    load_recursive_checkpoint, recursive_checkpoint_identity,
    recursive_checkpoint_path, trace_recursive_persistent,
)
from .source_audit import _find_source_root, _resolve_object

_TARGET = re.compile(r"^(?:Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport) [0-9]+(?:\.[A-Za-z_][A-Za-z0-9_]*)?$", re.I)


def _sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _provenance(company: str, data_dir: Path):
    root = _find_source_root(data_dir, company)
    graph_path = data_dir / "depgraph" / company / "depgraph.db"
    if not graph_path.is_file():
        raise FileNotFoundError(f"Dependency graph missing: {graph_path}")
    sources = sorted(path for path in root.rglob("*") if path.is_file()
                     and path.suffix.lower() in (".txt", ".zip"))
    if not sources:
        raise FileNotFoundError(f"No NAV source exports under {root}")
    digest = hashlib.sha256()
    for path in sources:
        digest.update(path.relative_to(root).as_posix().encode())
        digest.update(_sha(path).encode())
    source_fingerprint = digest.hexdigest()
    graph_digest = _sha(graph_path)
    return root, graph_path, source_fingerprint, graph_digest


def _identity(company, target, data_dir, *, analyze_conditions, resolve_object_dispatch):
    root, graph_path, source_fingerprint, graph_digest = _provenance(company, data_dir)
    candidate_fingerprint = hashlib.sha256(target.casefold().encode()).hexdigest()
    options = {"company": company, "analyze_conditions": analyze_conditions}
    identity = recursive_checkpoint_identity(source_fingerprint, candidate_fingerprint,
                                              graph_digest, options)
    return root, graph_path, source_fingerprint, graph_digest, candidate_fingerprint, identity


def _bounded_trace(trace, *, include_source, max_chars):
    checkpoint = trace.get("traversal_checkpoint", {})
    result = {
        "target": trace.get("start"), "runtime_executed": False,
        "budget_provenance": trace.get("recursive_budget_provenance"),
        "partial_reason": checkpoint.get("partial_reason"),
        "recursive_checkpoint_identity": trace.get("recursive_checkpoint_identity"),
        "recursive_checkpoint_reused": trace.get("recursive_checkpoint_reused", False),
        "recursive_traversal_zero_work": trace.get("recursive_traversal_zero_work", False),
        "recursive_newly_expanded_nodes": trace.get("recursive_newly_expanded_nodes", 0),
        "truncated": bool(trace.get("truncated", False)),
        "visited_count": checkpoint.get("visited_count", 0),
        "completed_depth": checkpoint.get("completed_depth", -1),
        "frontier_count": len(checkpoint.get("frontier", [])),
        "dispatch_unresolved_count": len(trace.get("dispatch_unresolved", [])),
        "dispatch_evidence_count": len(trace.get("dispatch_evidence", [])),
        "call_edges_count": len(trace.get("call_edges", [])),
        "call_edges": trace.get("call_edges", [])[:24],
        "entrypoint_source_unavailable": trace.get("entrypoint_source_unavailable", False),
        "timeout_enforced": trace.get("timeout_enforced", False),
        "timeout_mechanism": trace.get("timeout_mechanism"),
        "phase_seconds": trace.get("phase_seconds", {}),
        "elapsed_seconds": trace.get("elapsed_seconds"),
    }
    if include_source:
        result["source_evidence"] = trace.get("dispatch_evidence", [])[:12]
        if trace.get("entrypoint_source"):
            result["entrypoint_source"] = trace["entrypoint_source"]
    serialized = json.dumps(result, ensure_ascii=False, default=str)
    if len(serialized) > max_chars:
        result.pop("source_evidence", None)
        result.pop("entrypoint_source", None)
        result["source_evidence_omitted"] = True
    if len(json.dumps(result, ensure_ascii=False, default=str)) > max_chars:
        result.pop("call_edges", None)
        result["call_edges_omitted"] = True
    if len(json.dumps(result, ensure_ascii=False, default=str)) > max_chars:
        # Optional profiling metadata must not displace checkpoint identity or evidence counts.
        result.pop("phase_seconds", None)
        result["profiling_omitted"] = True
    if len(json.dumps(result, ensure_ascii=False, default=str)) > max_chars:
        result.pop("budget_provenance", None)
        result["budget_provenance_omitted"] = True
    if len(json.dumps(result, ensure_ascii=False, default=str)) > max_chars:
        raise ValueError("Trace summary exceeds response budget")
    return result


@contextmanager
def _trace_timeout(seconds: int):
    """Enforce a bounded wall-clock deadline on supported POSIX main threads."""
    if threading.current_thread() is not threading.main_thread() or not hasattr(signal, "setitimer"):
        # Python's tracing hook is thread-local and works in MCP worker threads.
        # It bounds Python execution; a blocking native call may return late.
        previous_trace = sys.gettrace()
        deadline = time.monotonic() + seconds
        ticks = 0
        def check_deadline(_frame, _event, _arg):
            nonlocal ticks
            ticks += 1
            if ticks % 128 == 0 and time.monotonic() > deadline:
                raise TimeoutError("Recursive trace exceeded wall-clock time budget")
            return check_deadline
        sys.settrace(check_deadline)
        try:
            yield
        finally:
            sys.settrace(previous_trace)
        return
    def expired(_signum, _frame):
        raise TimeoutError("Recursive trace exceeded wall-clock time budget")
    previous = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, expired)
    previous_timer = signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
        if previous_timer[0] > 0:
            signal.setitimer(signal.ITIMER_REAL, *previous_timer)


def trace_nav_recursive_call_graph(company: str, target: str, data_dir: Path, *,
                            max_depth=5, max_nodes=5000, analyze_conditions=False,
                            include_source=False, resolve_object_dispatch=True,
                            reuse_checkpoint=True, max_chars=16000, timeout_seconds=60):
    checkpoint_ref = None
    started = time.monotonic()
    phases = {}
    phase_started = started
    current_phase = "source_and_graph_identity"
    try:
        with _trace_timeout(timeout_seconds):
            root, graph_path, source_fp, graph_fp, candidate_fp, checkpoint_identity = _identity(
                company, target, data_dir, analyze_conditions=analyze_conditions,
                resolve_object_dispatch=resolve_object_dispatch)
            phases[current_phase] = round(time.monotonic() - phase_started, 6)
            phase_started = time.monotonic()
            current_phase = "graph_expansion"
            if resolve_object_dispatch:
                checkpoint_ref = (data_dir / "recursive_checkpoints" / company,
                                  checkpoint_identity, target)
            with sqlite3.connect(f"file:{graph_path.resolve()}?mode=ro", uri=True) as graph:
                graph.row_factory = sqlite3.Row
                if resolve_object_dispatch:
                    result = trace_recursive_persistent(
                        graph, target, [str(root)], company, data_dir,
                        checkpoint_dir=data_dir / "recursive_checkpoints" / company,
                        source_fingerprint=source_fp, candidate_fingerprint=candidate_fp,
                        graph_digest=graph_fp, max_depth=max_depth, max_nodes=max_nodes,
                        reuse_checkpoint=reuse_checkpoint, analyze_conditions=analyze_conditions)
                else:
                    from .analysis.source_discovery import trace_call_graph
                    result = trace_call_graph(graph, target, [str(root)],
                        max_depth=max_depth, max_nodes=max_nodes,
                        analyze_conditions=analyze_conditions)
                    result["recursive_checkpoint_reused"] = False
                    result["recursive_traversal_zero_work"] = False
            phases[current_phase] = round(time.monotonic() - phase_started, 6)
            phase_started = time.monotonic()
            current_phase = "source_preview_and_response"
            result["start"] = target
            result["timeout_enforced"] = True
            result["timeout_mechanism"] = ("posix_signal" if threading.current_thread() is threading.main_thread() and hasattr(signal, "setitimer") else "python_trace")
            if include_source:
                # Resolve the exact original object, not a graph-only inferred node.
                # The excerpt is explicitly static source evidence, never execution.
                object_target = target.split(".", 1)[0]
                try:
                    source = _resolve_object(data_dir, company, object_target)
                    source_lines = source["object_text"].splitlines()
                    result["entrypoint_source"] = {
                        "object_identity": object_target,
                        "source_file": source["source_file"],
                        "source_sha256": source["source_sha256"],
                        "line_start": source["object_line_start"],
                        "line_end": source["object_line_end"],
                        "snippet_line_start": source["object_line_start"],
                        "snippet": "\n".join(source_lines[:16])[:1200],
                        "runtime_executed": False,
                    }
                except TimeoutError:
                    raise
                except (FileNotFoundError, ValueError, OSError, KeyError):
                    result["entrypoint_source_unavailable"] = True
            phases["source_preview_and_response"] = round(time.monotonic() - phase_started, 6)
            result["phase_seconds"] = phases
            result["elapsed_seconds"] = round(time.monotonic() - started, 6)
            return _bounded_trace(result, include_source=include_source, max_chars=max_chars)

    except TimeoutError:
        phases[current_phase] = round(time.monotonic() - phase_started, 6)
        saved = None
        if checkpoint_ref is not None and reuse_checkpoint:
            directory, identity, checkpoint_target = checkpoint_ref
            saved = load_recursive_checkpoint(directory, identity, checkpoint_target)
            if saved and (saved["visited_count"] > max_nodes or
                          max(saved["depth_by_node"].values(), default=0) > max_depth):
                saved = None
        return {
            "target": target, "status": "partial_timeout",
            "runtime_executed": False, "timeout_enforced": True,
            "timeout_mechanism": ("posix_signal" if threading.current_thread()
                                  is threading.main_thread() and hasattr(signal, "setitimer")
                                  else "python_trace"),
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "timed_out_phase": current_phase,
            "phase_seconds": phases,
            "checkpoint_available": saved is not None,
            "recursive_checkpoint_identity": checkpoint_ref[1] if checkpoint_ref else None,
            "visited_count": saved["visited_count"] if saved else 0,
            "completed_depth": saved["completed_depth"] if saved else -1,
            "frontier_count": len(saved["frontier"]) if saved else 0,
            "continuation": {
                "tool": "trace_nav_recursive_call_graph", "target": target,
                "reuse_checkpoint": True, "max_depth": max_depth,
                "max_nodes": max_nodes,
            } if saved is not None else None,
            "partial_reason": "time_budget",
            "graph_reachability_verified": False,
            "runtime_verified": False,
        }


def inspect_nav_call_graph_checkpoint(company: str, target: str, data_dir: Path, *,
                     analyze_conditions=False, resolve_object_dispatch=True):
    if not resolve_object_dispatch:
        return {"target": target, "available": False, "runtime_executed": False}
    _, _, source_fp, graph_fp, candidate_fp, identity = _identity(
        company, target, data_dir, analyze_conditions=analyze_conditions,
        resolve_object_dispatch=resolve_object_dispatch)
    path = recursive_checkpoint_path(data_dir / "recursive_checkpoints" / company, identity, target)
    checkpoint = load_recursive_checkpoint(path.parent, identity, target)
    if checkpoint is None:
        return {"target": target, "available": False, "runtime_executed": False}
    return {
        "target": target, "available": True, "runtime_executed": False,
        "checkpoint_identity": identity, "completed_depth": checkpoint["completed_depth"],
        "visited_count": checkpoint["visited_count"], "frontier_count": len(checkpoint["frontier"]),
        "requested_max_depth": checkpoint["requested_max_depth"], "node_budget": checkpoint["node_budget"],
    }


def search_nav_object_source_previews(company: str, query: str, data_dir: Path, *,
                         limit=10, offset=0, max_chars=16000):
    """Bounded source lookup by canonical NAV identity; no broad unbounded ZIP scans."""
    if not _TARGET.fullmatch(query) or "." in query:
        raise ValueError("Source lookup requires canonical object identity, e.g. Codeunit 90")
    source = _resolve_object(data_dir, company, query)
    text = source["object_text"]
    preview = text[:min(2000, max_chars // 2)]
    matches = [{
        "object": query, "source_file": source["source_file"],
        "source_sha256": source["source_sha256"],
        "object_line_start": source["object_line_start"],
        "object_line_end": source["object_line_end"],
        "preview": preview,
    }]
    return {"query": query, "total": 1, "offset": offset, "limit": limit,
            "matches": matches[offset:offset + limit], "runtime_executed": False}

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
    if resolve_object_dispatch and not analyze_conditions:
        options["analysis_mode"] = "structural_source_backed_v2"
    identity = recursive_checkpoint_identity(source_fingerprint, candidate_fingerprint,
                                              graph_digest, options)
    return root, graph_path, source_fingerprint, graph_digest, candidate_fingerprint, identity


def _bounded_trace(trace, *, include_source, max_chars):
    checkpoint = trace.get("traversal_checkpoint", {})
    incomplete = []
    if checkpoint.get("partial_reason"):
        incomplete.append(str(checkpoint["partial_reason"]))
    if trace.get("truncated") and "truncated" not in incomplete:
        incomplete.append("truncated")
    if trace.get("dispatch_unresolved"):
        incomplete.append("unresolved_dispatch")
    if trace.get("entrypoint_source_unavailable"):
        incomplete.append("entrypoint_source_unavailable")
    result = {
        "target": trace.get("start"), "runtime_executed": False,
        "semantic_answer_verified": False,
        "coverage_complete": not incomplete,
        "recovery_required": bool(incomplete),
        "incomplete_reasons": incomplete,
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
        **({"source_bound_var_lineage": trace["source_bound_var_lineage"]}
           if "source_bound_var_lineage" in trace else {}),
        **({"source_bound_dynamic_dispatch": trace["source_bound_dynamic_dispatch"]}
           if "source_bound_dynamic_dispatch" in trace else {}),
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
        dynamic = result.get("source_bound_dynamic_dispatch")
        if isinstance(dynamic, dict) and dynamic.get("candidates"):
            # Prefer retaining a compact SOURCE-PROVEN candidate receipt
            # instead of discarding all identities, SHA and field lineage.
            # Detailed branches/callee effects are optional and may be
            # re-read using original-source tools. No runtime claim.
            candidates = dynamic["candidates"]
            keep = []
            for row in candidates[:8]:
                proof = {key: row[key] for key in (
                    "source_file", "source_sha256", "callsite_line",
                    "candidate_executed", "target_invocation_verified",
                    "resolution", "candidate_object", "caller",
                    "runtime_record_field_origin")
                    if key in row}
                if isinstance(proof.get("runtime_record_field_origin"), dict):
                    origin = proof["runtime_record_field_origin"]
                    proof["runtime_record_field_origin"] = {
                        key: origin[key] for key in (
                            "source_file", "source_sha256", "field_id",
                            "table_id", "runtime_value_known",
                            "runtime_dispatch_verified", "source_line",
                            "record_type_source")
                        if key in origin}
                keep.append(proof)
            result["source_bound_dynamic_dispatch"] = {
                **{key: value for key, value in dynamic.items()
                   if key not in {"candidates", "unresolved"}},
                "candidates": keep,
                "candidates_compacted_response_budget": True,
                "candidate_details_omitted_response_budget": True,
                "candidates_truncated_response_budget": len(candidates) > len(keep),
            }
            result["coverage_complete"] = False
            result["recovery_required"] = True
            if "response_evidence_compacted" not in result["incomplete_reasons"]:
                result["incomplete_reasons"].append("response_evidence_compacted")
        lineage = result.get("source_bound_var_lineage")
        if isinstance(lineage, dict):
            result["source_bound_var_lineage"] = {
                **{key: value for key, value in lineage.items()
                   if key not in {"edges", "unresolved_edges"}},
                "edges_omitted_response_budget": True,
            }
    if len(json.dumps(result, ensure_ascii=False, default=str)) > max_chars:
        dynamic = result.get("source_bound_dynamic_dispatch")
        if isinstance(dynamic, dict) and dynamic.get("candidates"):
            result["source_bound_dynamic_dispatch"] = {
                **{key: value for key, value in dynamic.items()
                   if key not in {"candidates", "unresolved"}},
                "candidates_omitted_response_budget": True,
            }
            result["coverage_complete"] = False
            result["recovery_required"] = True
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


def _bounded_original_dynamic_dispatch(
    company: str, data_dir: Path, start: str, call_edges: list[dict],
    *, max_objects: int = 12, max_sites: int = 40,
) -> dict:
    """Find indirect RUN candidates in original C/AL of bounded graph callers.

    Only source-attested candidate objects and source entrypoints may be
    offered for follow-up. Never imply an indirect CALL actually ran.
    """
    from .analysis.dynamic_dispatch import (
        discover_dynamic_dispatch, resolve_runtime_record_field_origin)
    from .analysis.entrypoint_bodies import discover_entrypoint_bodies
    from .analysis.record_trigger_lineage import _possible_trigger_body_effects

    node_re = re.compile(
        r"^(Table|Codeunit|Page|Report|XMLport|Query) (\d+)(?:\.(.+))?$", re.I)
    requested = [start]
    requested.extend(str(edge.get("src", "")) for edge in call_edges)
    targets = list(dict.fromkeys(node for node in requested if node_re.fullmatch(node)))
    selected = targets[:max_objects]
    coverage = set()
    if len(targets) > len(selected):
        coverage.add("caller_object_budget")
    candidates, unresolved = [], []
    table_source_cache = {}
    def read_original_table(identity: str):
        if identity not in table_source_cache:
            table_source_cache[identity] = _resolve_object(
                data_dir, company, identity)
        return table_source_cache[identity]

    scanned = 0
    for node in selected:
        m = node_re.fullmatch(node)
        object_name = f"{m.group(1).title()} {int(m.group(2))}"
        try:
            original = _resolve_object(data_dir, company, object_name)
        except (ValueError, KeyError, OSError, FileNotFoundError):
            unresolved.append({"caller": node, "reason": "original_caller_source_unavailable"})
            continue
        scanned += 1
        finding = discover_dynamic_dispatch(
            original["object_text"],
            source_file=original["source_file"],
            source_sha256=original["source_sha256"],
            target_procedure=m.group(3),
            max_sites=max_sites,
        )
        if finding["status"] == "unresolved_procedure_identity":
            unresolved.append({"caller": node, "reason": "procedure_scope_unresolved"})
            continue
        if finding["truncated"]:
            coverage.add("dispatch_site_budget")
        for item in finding["call_sites"]:
            if len(candidates) >= max_sites:
                coverage.add("dispatch_site_budget")
                break
            candidate = item.get("candidate_object")
            if (not candidate and item.get("resolution") == "source_named_object_reference"):
                from .source_audit import _resolve_named_object
                kind = str(item.get("receiver", "")).strip().casefold()
                if kind in {"codeunit", "report", "page", "xmlport"}:
                    try:
                        named = _resolve_named_object(
                            data_dir, company, kind,
                            str(item.get("named_object_reference") or ""),
                        )
                    except (ValueError, KeyError, OSError, FileNotFoundError):
                        named = {"status": "original_named_source_unavailable",
                                 "candidate": None}
                    item["named_reference_resolution"] = named["status"]
                    if named.get("candidate"):
                        candidate = named["candidate"]
                        item["candidate_object"] = candidate
                        item["resolved_named_reference_source"] = {
                            "source_file": named["source_file"],
                            "source_sha256": named["source_sha256"],
                            "identity_verified": True,
                        }
                else:
                    item["named_reference_resolution"] = "invalid_dispatch_receiver"
            item["candidate_original_object_verified"] = False
            item["candidate_source_sha256"] = None
            item["candidate_entrypoint"] = None
            item["candidate_entrypoint_verified"] = False
            if candidate:
                try:
                    target = _resolve_object(data_dir, company, candidate)
                    item["candidate_original_object_verified"] = True
                    item["candidate_source_sha256"] = target["source_sha256"]
                    item["candidate_source_file"] = target["source_file"]
                    entrypoints = discover_entrypoint_bodies(source_items=[(
                        target["source_file"], target["source_file"],
                        target["object_text"],
                    )])["entries"]
                    onrun = [entry for entry in entrypoints
                             if str(entry.get("trigger", "")).casefold() == "onrun"
                             and entry.get("entry_kind") == "object_trigger_body"]
                    if len(onrun) == 1:
                        item["candidate_entrypoint"] = onrun[0]["entry_id"]
                        item["candidate_entrypoint_verified"] = True
                        item["candidate_onrun_possible_effects"] = (
                            _possible_trigger_body_effects(target, onrun[0])
                        )
                        # The caller guard and OnRun source effects are two
                        # independently attested observations, NOT a proven
                        # executable path across a dynamic dispatch.
                        item["conditional_dispatch_effect_lineage"] = {
                            "caller_source_file": item["source_file"],
                            "caller_source_sha256": item["source_sha256"],
                            "caller_callsite_line": item["callsite_line"],
                            "caller_guard_paths": item["caller_cfg_guards"],
                            "caller_guard_status": item["caller_cfg_guard_status"],
                            "target_source_file": target["source_file"],
                            "target_source_sha256": target["source_sha256"],
                            "target_entrypoint": onrun[0]["entry_id"],
                            "runtime_target_verified": False,
                            "joint_path_feasibility_verified": False,
                            "effect_execution_verified": False,
                            "status": "Possible",
                        }
                        item["next_source_investigation"] = {
                            "read_nav_procedure_cal_source": {
                                "company": company,
                                "target": f"{candidate}.@OnRun",
                            },
                        }
                    else:
                        item["entrypoint_resolution"] = (
                            "no_unique_original_onrun_source")
                except (ValueError, KeyError, OSError, FileNotFoundError):
                    item["entrypoint_resolution"] = "candidate_original_object_unavailable"
                    unresolved.append({
                        "caller": node, "candidate": candidate,
                        "reason": "candidate_original_object_unavailable",
                    })
            else:
                item["entrypoint_resolution"] = "indirect_target_not_statically_resolved"
                origins = item.get("id_assignment_origin") or {}
                possible = origins.get("possible_objects", [])
                attested = []
                for possibility in possible[:8]:
                    try:
                        source_candidate = _resolve_object(data_dir, company, possibility)
                        attested.append({
                            "object": possibility,
                            "source_sha256": source_candidate["source_sha256"],
                            "source_file": source_candidate["source_file"],
                            "source_attested": True,
                            "reaching_definition_verified": False,
                            "runtime_invoked": False,
                        })
                    except (ValueError, KeyError, OSError, FileNotFoundError):
                        attested.append({
                            "object": possibility, "source_attested": False,
                            "reaching_definition_verified": False,
                            "runtime_invoked": False,
                        })
                item["possible_source_attested_assignment_targets"] = attested
                expression = str(item.get("unresolved_target_expression") or "").strip()
                resolved = resolve_runtime_record_field_origin(
                    original, expression, int(item["callsite_line"]),
                    read_original_table)
                if resolved.get("status") == "Possible":
                    item["runtime_record_field_origin"] = resolved
                else:
                    item["runtime_record_field_origin_gap"] = resolved.get(
                        "reason", "field_origin_unresolved")
                unresolved.append({
                    "caller": node,
                    "reason": "indirect_target_expression_or_name_unresolved",
                })
            item["runtime_evaluated"] = False
            item["candidate_executed"] = False
            candidates.append(item)

    return {
        "analysis": "bounded_original_source_dynamic_dispatch_candidates",
        "source_objects_scanned": scanned,
        "candidate_count": len(candidates),
        "candidates": candidates,
        "unresolved": unresolved[:max_sites],
        "coverage_gaps": sorted(coverage),
        "runtime_evaluated": False,
        "indirect_calls_executed_verified": False,
        "semantic_answer_verified": False,
    }


def _bounded_original_var_lineage(
    company: str, data_dir: Path, target: str, call_edges: list[dict],
    *, max_depth: int = 3, max_edges: int = 12,
) -> dict:
    """Join bounded indexed CALL paths with exact original NAV source effects.

    This exposes possible VAR mutations, not runtime or causal conclusions.
    """
    from .analysis.interprocedural import discover_direct_call_bindings_from_graph
    accepted = re.compile(
        r"^(Table|Codeunit|Page|Report|XMLport|Query) (\d+)\.[^.\s]+$", re.I)
    selected = list(dict.fromkeys(
        (str(e.get("src", "")), str(e.get("dst", "")))
        for e in call_edges
        if accepted.fullmatch(str(e.get("src", "")))
        and accepted.fullmatch(str(e.get("dst", "")))
    ))
    omitted = max(0, len(selected) - max_edges)
    selected = selected[:max_edges]
    catalog = {}
    unavailable = []
    objects = dict.fromkeys(
        node.split(".", 1)[0] for src, dst in selected for node in (src, dst))
    for name in objects:
        match = re.fullmatch(r"^(Table|Codeunit|Page|Report|XMLport|Query) (\d+)", name, re.I)
        if not match:
            continue
        key = (match.group(1).casefold(), int(match.group(2)))
        try:
            source = _resolve_object(data_dir, company, name)
            catalog[key] = [{
                "raw_block": source["object_text"],
                "source_path": source["source_file"],
                "source_sha256": source["source_sha256"],
            }]
        except (FileNotFoundError, OSError, KeyError, ValueError):
            unavailable.append(name)
    with sqlite3.connect(":memory:") as graph:
        graph.executescript(
            "CREATE TABLE procedures(node TEXT, object_node TEXT);"
            "CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);"
        )
        for node in set(n for edge in selected for n in edge):
            graph.execute("INSERT INTO procedures VALUES (?, ?)",
                          (node, node.split(".", 1)[0]))
        graph.executemany("INSERT INTO edges VALUES (?, ?, 'CALL')", selected)
        evidence = discover_direct_call_bindings_from_graph(
            graph, catalog, target, max_depth=min(max_depth, 3),
            max_nodes=max(2, max_edges * 2),
        )
    compact = []
    for edge in evidence["call_edges"]:
        direct = edge.get("source_bound_var_effects") or {}
        direct_items = [
            {key: item.get(key) for key in (
                "target", "expression", "callee_line", "callee_source_file",
                "runtime_evaluated")}
            for values in direct.get("mapped_effects", {}).values()
            for item in values
        ]
        transitive = edge.get("possible_transitive_var_effects", [])
        compact.append({
            "caller": edge["graph_caller"], "callee": edge["graph_callee"],
            "direct_possible_effects": direct_items[:8],
            "transitive_possible_effects": transitive[:8],
            "direct_effect_count": len(direct_items),
            "transitive_effect_count": len(transitive),
            "caller_guard_paths": [
                {"line": site.get("line"),
                 "status": site.get("caller_cfg_guard_status"),
                 "paths": site.get("caller_cfg_guards", [])[:4],
                 "execution_verified": False}
                for site in edge.get("call_sites", [])[:4]
            ],
            "source_bound": True, "runtime_evaluated": False,
            "causal_claim_verified": False,
        })
    gaps = set(evidence["transitive_var_analysis"].get("coverage_gaps", []))
    if omitted:
        gaps.add("bounded_graph_edge_selection")
    if unavailable:
        gaps.add("unavailable_original_object_source")
    if evidence["unresolved_edges"]:
        gaps.add("unresolved_source_call_edges")
    return {
        "status": "partial" if gaps else "source_bound_static_candidates",
        "analysis": "original_nav_source_transitive_VAR_candidate_lineage",
        "selected_edges": len(selected),
        "omitted_indexed_edges": omitted,
        "source_unavailable_objects": unavailable,
        "resolved_edge_count": len(compact),
        "edges": compact,
        "unresolved_edges": evidence["unresolved_edges"][:6],
        "coverage_gaps": sorted(gaps),
        "runtime_evaluated": False,
        "causal_claim_verified": False,
        "semantic_answer_verified": False,
    }


def trace_nav_recursive_call_graph(company: str, target: str, data_dir: Path, *,
                            max_depth=5, max_nodes=5000, analyze_conditions=False,
                            include_source=False, resolve_object_dispatch=True,
                            reuse_checkpoint=True, max_chars=16000, timeout_seconds=60,
                            include_var_effects=False, include_dynamic_calls=False):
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
            if include_dynamic_calls:
                current_phase = "source_bound_dynamic_dispatch"
                dynamic_started = time.monotonic()
                result["source_bound_dynamic_dispatch"] = _bounded_original_dynamic_dispatch(
                    company, data_dir, target, result.get("call_edges", []))
                phases[current_phase] = round(time.monotonic() - dynamic_started, 6)
            if include_var_effects:
                phase_started = time.monotonic()
                current_phase = "source_bound_var_lineage"
                result["source_bound_var_lineage"] = _bounded_original_var_lineage(
                    company, data_dir, target, result.get("call_edges", []),
                    max_depth=max_depth,
                )
                phases[current_phase] = round(time.monotonic() - phase_started, 6)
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
    """Search a bounded source index, then inspect original NAV source.

    A query is not an identity. Multiple candidates are normal evidence for
    discovery; only exact source reads require a single canonical target.
    """
    if _TARGET.fullmatch(query):
        if "." in query:
            raise ValueError("Source search requires an object identity")
        source = _resolve_object(data_dir, company, query)
        preview = source["object_text"][:min(2000, max_chars // 2)]
        matches = [{
            "object": query, "source_file": source["source_file"],
            "source_sha256": source["source_sha256"],
            "object_line_start": source["object_line_start"],
            "object_line_end": source["object_line_end"],
            "preview": preview, "match_reason": "canonical_identity",
        }]
        return {"query": query, "total": 1, "offset": offset, "limit": limit,
                "matches": matches[offset:offset + limit], "runtime_executed": False}

    # Only the existing immutable symbol index determines possible objects.
    # Never scan the entire source archive or infer object numbers from text.
    raw_terms = [
        word for word in re.findall(r"[a-z0-9]+", query.casefold())
        if len(word) >= 3 and word not in {
            "the", "and", "for", "from", "with", "dari", "yang",
            "untuk", "dalam", "proses", "apa", "bagaimana", "kapan",
        }
    ]
    terms = list(dict.fromkeys(raw_terms))[:10]
    if not terms:
        return {"query": query, "total": 0, "offset": offset, "limit": limit,
                "matches": [], "status": "insufficient_query", "runtime_executed": False}
    index = data_dir / "search" / company / "search.db"
    if not index.is_file():
        return {"query": query, "total": 0, "offset": offset, "limit": limit,
                "matches": [], "status": "index_unavailable", "runtime_executed": False}
    sql_text = "lower(coalesce(name,'') || ' ' || coalesce(object_name,'') || ' ' || coalesce(detail,''))"
    predicates = " OR ".join(sql_text + " LIKE ?" for _ in terms)
    with sqlite3.connect(f"file:{index.resolve().as_posix()}?mode=ro", uri=True) as db:
        rows = db.execute(
            "SELECT kind,name,object_type,object_id,object_name,detail,source_file,line "
            "FROM symbols WHERE source_file IS NOT NULL AND (" + predicates + ") "
            "ORDER BY object_type,object_id,line LIMIT 4000",
            tuple("%" + token + "%" for token in terms),
        ).fetchall()
    ranked = {}
    for kind, name, typ, oid, object_name, detail, filename, line in rows:
        if not typ or oid is None:
            continue
        content = " ".join(str(part or "") for part in (name, object_name, detail)).casefold()
        hits = sum(1 for term in terms if term in content)
        if not hits:
            continue
        identity = f"{typ} {oid}"
        score = hits * 10 + (3 if kind == "procedure" else 0)
        current = ranked.get(identity)
        if current is None or score > current["score"]:
            ranked[identity] = {
                "object": identity, "score": score, "source_symbol": name,
                "source_file_index": filename, "source_symbol_line": line,
                "source_symbol_kind": kind,
            }
    ordered = sorted(ranked.values(), key=lambda row: (-row["score"], row["object"]))
    matches = []
    failed = 0
    for row in ordered[offset:offset + limit]:
        try:
            source = _resolve_object(data_dir, company, row["object"])
        except (FileNotFoundError, ValueError, OSError):
            failed += 1
            continue
        text_lines = source["object_text"].splitlines()
        absolute_line = row.get("source_symbol_line") or source["object_line_start"]
        relative_line = max(0, int(absolute_line) - int(source["object_line_start"]))
        lo = max(0, relative_line - 3)
        hi = min(len(text_lines), relative_line + 12)
        preview = "\n".join(
            f"{source['object_line_start'] + pos}: {text_lines[pos]}"
            for pos in range(lo, hi)
        )[:min(2000, max_chars // 2)]
        matches.append({
            **row, "source_file": source["source_file"],
            "source_sha256": source["source_sha256"],
            "object_line_start": source["object_line_start"],
            "object_line_end": source["object_line_end"],
            "preview": preview, "match_reason": "indexed_source_content",
        })
    return {
        "query": query, "total": len(ordered), "offset": offset,
        "limit": limit, "matches": matches,
        "status": "found" if matches else "not_found",
        "source_resolution_failures": failed,
        "index_scan_truncated": len(rows) == 4000,
        "runtime_executed": False,
    }

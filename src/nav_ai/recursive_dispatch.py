"""Conservative dispatch adjacency overlay for the existing incremental tracer."""
from __future__ import annotations

import sqlite3
import hashlib
import json
import re
from pathlib import Path
from typing import Any

from .source_audit import _resolve_object
from .analysis.entrypoint_bodies import discover_entrypoint_bodies
from .analysis.entrypoint_call_mapping import map_entrypoint_calls


def build_dispatch_overlay(graph: sqlite3.Connection, company: str, data_dir: Path):
    """Resolve indexed Codeunit dispatches via unique source OnRun bodies.

    Keep original object edges for diagnostics. Added edges represent entrypoint
    reachability, not direct procedure calls or proven parameter bindings.
    """
    adjacency: dict[str, list[str]] = {}
    for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
        adjacency.setdefault(src, []).append(dst)
    procedures = {row[0] for row in graph.execute("SELECT node FROM procedures")}
    objects = {row[0] for row in graph.execute("SELECT node FROM objects")}
    evidence: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    cache = {}
    for caller, targets in list(adjacency.items()):
        for target in list(targets):
            if target not in objects:
                continue
            if not target.casefold().startswith("codeunit "):
                unresolved.append({"src": caller, "dst": target, "reason": "unsupported dispatch lifecycle"})
                continue
            if target not in cache:
                try:
                    source = _resolve_object(data_dir, company, target)
                    entries = discover_entrypoint_bodies(source_items=[
                        (source["source_file"], source["source_file"], source["object_text"])
                    ])["entries"]
                    runs = [e for e in entries if e["trigger"].casefold() == "onrun"]
                    if len(runs) != 1:
                        raise ValueError("OnRun is missing or ambiguous")
                    entry = runs[0]
                    mapped = map_entrypoint_calls(graph, {"entries": [entry]}, max_depth=0, max_nodes=1)["entries"][0]
                    offset = source["object_line_start"] - 1
                    cache[target] = (entry, mapped, source["source_sha256"], offset)
                except (ValueError, OSError) as exc:
                    cache[target] = str(exc)
            item = cache[target]
            if isinstance(item, str):
                unresolved.append({"src": caller, "dst": target, "reason": item})
                continue
            entry, mapped, digest, offset = item
            for call in mapped["direct_targets"]:
                dst = call["target"]
                if dst not in procedures:
                    unresolved.append({"src": caller, "dst": dst, "via": target,
                                       "reason": "nested entrypoint dispatch not yet expanded"})
                    continue
                if dst not in adjacency[caller]:
                    adjacency[caller].append(dst)
                evidence.append({"src": caller, "dst": dst, "via": target,
                                 "kind": "static_dispatch_entrypoint_reachability",
                                 "source_file": entry["source"], "source_sha256": digest,
                                 "line_start": entry["line_start"] + offset,
                                 "line_end": entry["line_end"] + offset,
                                 "runtime_executed": False})
            for call in mapped["unresolved_calls"]:
                unresolved.append({"src": caller, "dst": target, **call})
    return (adjacency, procedures), evidence, unresolved


def recursive_checkpoint_identity(source_fingerprint: str, candidate_fingerprint: str,
                                  graph_digest: str, policy: dict[str, Any]) -> str:
    """Bind recursive checkpoints to semantic inputs, never traversal budgets."""
    if not all((source_fingerprint, candidate_fingerprint, graph_digest)):
        raise ValueError("Missing recursive checkpoint provenance")
    semantic_policy = {k: v for k, v in policy.items()
                       if k not in {"max_depth", "max_nodes", "reuse_checkpoint"}}
    engine_digest = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    payload = ["recursive-dispatch-v1", engine_digest, source_fingerprint, candidate_fingerprint,
               graph_digest, semantic_policy]
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()



def explicit_run_targets(body: str, graph: sqlite3.Connection) -> list[dict[str, Any]]:
    """Recognize literal Codeunit.RUN IDs, without guessing variable targets."""
    # Preserve newlines and offsets while masking strings and comments.
    masked = re.sub(r"'(?:[^']|'')*'|//[^\n]*|\{[^{}]*\}",
                    lambda m: re.sub(r"[^\n]", " ", m.group()), body)
    results = []
    for match in re.finditer(r"\bCODEUNIT\s*\.\s*RUN\s*\(\s*(\d+)\s*(?=[,)])", masked, re.I):
        target = f"Codeunit {int(match.group(1))}"
        if graph.execute("SELECT 1 FROM objects WHERE node=? COLLATE NOCASE", (target,)).fetchone():
            results.append({"target": target, "line": masked.count("\n", 0, match.start()) + 1,
                            "expression": body[match.start():match.end()],
                            "kind": "literal_codeunit_run"})
    return results

"""Conservative per-version CFG, assignment and textual CALL evidence.

The existing NAV analysis engines perform source-structure work. This module
only compares their outputs, never claiming runtime execution or that a
syntactic CALL resolves to a specific object.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter

from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from nav_ai.analysis.interprocedural import _calls
from .procedure_diff import HEADER, TRIGGER
from .logic_deltas import compare_object_symbol_logic

def source_sections(source: str) -> dict[str, str]:
    headers = sorted(
        [(m.start(), "procedure", m.group(1)) for m in HEADER.finditer(source)] +
        [(m.start(), "trigger", m.group(1)) for m in TRIGGER.finditer(source)]
    )
    blocks = {}
    for index, (start, kind, name) in enumerate(headers):
        end = headers[index + 1][0] if index + 1 < len(headers) else len(source)
        key = f"{kind}:{name.casefold()}"
        if key in blocks:
            raise ValueError("Ambiguous historical symbol: " + key)
        blocks[key] = source[start:end]
    return blocks

def _walk_types(nodes):
    if isinstance(nodes, list):
        for item in nodes:
            yield from _walk_types(item)
    elif isinstance(nodes, dict):
        if isinstance(nodes.get("type"), str):
            yield nodes["type"]
        for value in nodes.values():
            if isinstance(value, (dict, list)):
                yield from _walk_types(value)

def _sha(data) -> str:
    payload = json.dumps(data, sort_keys=True, ensure_ascii=True,
                         separators=(",", ":"), default=str).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()

def analyze_version(block: str, symbol: str) -> dict:
    cfg = analyze_control_flow(block, procedure=symbol)
    flow = analyze_assignment_flow(cfg["nodes"], max_path_states=32)
    callsites = sorted(set(
        f"{m.group('receiver')}.{m.group('procedure')}"
        for m, _ in _calls(block)
    ))
    effects = Counter(_walk_types(cfg["nodes"]))
    return {
        "cfg_sha256": _sha(cfg["nodes"]),
        "cfg_node_kinds": dict(sorted(effects.items())),
        "cfg_diagnostics": cfg["diagnostics"][:12],
        "flow_evidence_sha256": _sha(flow),
        "flow_event_count": len(flow.get("events", [])),
        "unresolved_call_targets": callsites,
        "runtime_executed": False,
        "assignment_values_evaluated": False,
        "call_target_runtime_resolved": False,
    }

def compare_versions(old_source: str, new_source: str,
                     changed_symbols: list[str], max_symbols: int = 32) -> dict:
    old_blocks = source_sections(old_source)
    new_blocks = source_sections(new_source)
    result = {}
    for key in changed_symbols[:max_symbols]:
        previous = analyze_version(old_blocks[key], key) if key in old_blocks else None
        current = analyze_version(new_blocks[key], key) if key in new_blocks else None
        result[key] = {
            "before": previous, "after": current,
            "cfg_changed": (
                previous["cfg_sha256"] != current["cfg_sha256"]
                if previous and current else None
            ),
            "flow_changed": (
                previous["flow_evidence_sha256"] != current["flow_evidence_sha256"]
                if previous and current else None
            ),
            "statement_deltas": compare_object_symbol_logic(
                old_source, new_source, key, old_blocks, new_blocks,
            ),
            "evidence_class": "static_source_structure",
            "impact": "possible_not_runtime_verified",
        }
    return {
        "symbols": result,
        "analyzed": len(result),
        "omitted": max(0, len(changed_symbols) - max_symbols),
        "partial": len(changed_symbols) > max_symbols,
        "interprocedural_runtime_verified": False,
    }

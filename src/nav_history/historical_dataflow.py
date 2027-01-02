"""Historical NAV assignment lineage deltas, backed by the existing CFG flow engine.

A source assignment is an event, not a runtime value. Compare ordered
symbolic expressions, references, path guards and invalidations. Never
collapse distinct branches into a single value, or infer an observed write.
"""
from __future__ import annotations

import hashlib
import json
from difflib import SequenceMatcher

from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from .temporal_analysis import source_sections

_MAX_EVENTS = 120
_MAX_SYMBOLS = 32
_MAX_SOURCE_CHARS = 128_000
_EFFECT_KINDS = frozenset({
    "explicit_assignment", "interprocedural_var_mutation",
    "record_mutation_candidate", "unknown_call_invalidation",
    "interprocedural_call_invalidation", "record_trigger_invalidation",
    "loop_iteration_invalidation", "terminal_statement",
})


def _hash(value: object) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, ensure_ascii=False,
        separators=(",", ":"), default=str,
    ).encode("utf-8", "surrogateescape")).hexdigest()


def _events(block: str, source_sha: str | None, *, line_offset: int = 0) -> dict:
    if len(block) > _MAX_SOURCE_CHARS:
        return {"events": [], "partial": True, "diagnostics": ["source_block_budget_exceeded"]}
    cfg = analyze_control_flow(block, line_offset=line_offset)
    flow = analyze_assignment_flow(cfg["nodes"], max_path_states=32)
    partial = bool(cfg["diagnostics"] or flow["path_compaction_count"]
                   or flow["loop_unknown_iteration_count"])
    events = []
    for e in flow["events"]:
        kind = e.get("kind")
        if kind not in _EFFECT_KINDS:
            partial = True
            continue
        source_path = e.get("path", [])
        key = {
            "kind": kind,
            "target": e.get("target_key", e.get("target")),
            "expression": e.get("expression"),
            "operator": e.get("assignment_operator"),
            "references": e.get("expression_references", []),
            "path": source_path,
            "operation": e.get("operation"),
            "receiver": e.get("receiver"),
            "invalidated": e.get("invalidated", []),
        }
        if any(isinstance(p, dict) and "merged_paths" in p for p in source_path):
            partial = True
        events.append({
            "kind": kind,
            "target": e.get("target"),
            "expression": (e.get("expression") or "")[:320],
            "expression_sha256": _hash(e.get("expression")),
            "operator": e.get("assignment_operator"),
            "references": e.get("expression_references", [])[:24],
            "references_truncated": len(e.get("expression_references", [])) > 24,
            "guard_context": source_path[:8],
            "guard_context_truncated": len(source_path) > 8,
            "source_sha256": source_sha,
            "line": e.get("line"),
            "operation": e.get("operation"),
            "receiver": e.get("receiver"),
            "invalidated": e.get("invalidated", [])[:24],
            "fingerprint": _hash(key),
            "evidence_class": "original_source_static_symbolic_lineage",
            "runtime_value_verified": False,
            "database_mutation_verified": False,
        })
    if len(events) > _MAX_EVENTS:
        partial = True
    return {
        "events": events[:_MAX_EVENTS],
        "count": len(events),
        "partial": partial,
        "diagnostics": cfg["diagnostics"][:8],
        "flow_compactions": flow["path_compaction_count"],
        "unknown_loop_count": flow["loop_unknown_iteration_count"],
    }


def compare_historical_dataflow(
    before_source: str, after_source: str, *,
    before_source_sha256: str | None = None,
    after_source_sha256: str | None = None,
    symbols: list[str] | None = None,
    max_symbols: int = _MAX_SYMBOLS,
) -> dict:
    if type(max_symbols) is not int or not 1 <= max_symbols <= _MAX_SYMBOLS:
        raise ValueError("max_symbols must be 1..32")
    before = source_sections(before_source) if before_source else {}
    after = source_sections(after_source) if after_source else {}
    requested = sorted(set(symbols if symbols is not None
                           else set(before) | set(after)))
    if any(not isinstance(symbol, str) for symbol in requested):
        raise ValueError("symbol names must be strings")
    truncated = len(requested) > max_symbols
    result = {}
    for symbol in requested[:max_symbols]:
        old = before.get(symbol, "")
        new = after.get(symbol, "")
        a = _events(old, before_source_sha256) if old else {
            "events": [], "partial": False, "count": 0}
        b = _events(new, after_source_sha256) if new else {
            "events": [], "partial": False, "count": 0}
        matcher = SequenceMatcher(None, [e["fingerprint"] for e in a["events"]],
                                  [e["fingerprint"] for e in b["events"]],
                                  autojunk=False)
        removed = []
        added = []
        for op, ai, aj, bi, bj in matcher.get_opcodes():
            if op in {"replace", "delete"}:
                removed.extend(a["events"][ai:aj])
            if op in {"replace", "insert"}:
                added.extend(b["events"][bi:bj])
        result[symbol] = {
            "before": a, "after": b,
            "removed": removed[:_MAX_EVENTS],
            "added": added[:_MAX_EVENTS],
            "removed_total": len(removed),
            "added_total": len(added),
            "partial": a["partial"] or b["partial"],
            "interpretation": "possible_path_sensitive_symbolic_origin_change",
            "runtime_value_verified": False,
            "database_mutation_verified": False,
        }
    return {
        "symbols": result,
        "partial": truncated or any(x["partial"] for x in result.values()),
        "omitted_symbols": len(requested) - len(result),
        "source_only": True,
        "runtime_value_verified": False,
        "interprocedural_value_verified": False,
        "database_mutation_verified": False,
    }

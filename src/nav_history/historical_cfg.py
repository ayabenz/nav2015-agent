"""Static, original-C/AL control path change evidence across NAV snapshots.

Control-flow evidence is structural; it never evaluates a business predicate
or infers that any runtime path, error, commit or mutation occurred.
"""
from __future__ import annotations

from difflib import SequenceMatcher
import hashlib
import json

from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.assignment_flow import _is_terminal_statement
from .temporal_analysis import source_sections

_MAX_NODES = 200
_MAX_SYMBOLS = 32
_MAX_BLOCK = 128_000


def _digest(value) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, ensure_ascii=False,
        separators=(",", ":"), default=str,
    ).encode("utf-8", "surrogateescape")).hexdigest()


def extract_static_paths(block: str, *, source_sha256: str | None = None) -> dict:
    if len(block) > _MAX_BLOCK:
        return {"events": [], "definitely_unreachable": [],
                "partial": True, "diagnostics": ["cfg_source_budget_exceeded"]}
    cfg = analyze_control_flow(block)
    nodes = []
    unreachable = []
    incomplete = bool(cfg["diagnostics"])

    def emit(kind, text, node, path=()):
        record = {
            "kind": kind,
            "source_excerpt": str(text)[:320],
            "source_line": node.get("line_start"),
            "source_sha256": source_sha256,
            "path_conditions": list(path[:10]),
            "path_truncated": len(path) > 10,
            "static_only": True,
            "runtime_reachable_verified": False,
        }
        record["event_sha256"] = _digest({
            "kind": kind, "source": str(text).strip(), "path": path,
        })
        nodes.append(record)

    def walk(node, path=()):
        nonlocal incomplete
        if node is None:
            return True
        if isinstance(node, list):
            can_continue = True
            for item in node:
                if not can_continue:
                    unreachable.append({
                        "source_line": item.get("line_start") if isinstance(item, dict) else None,
                        "path_conditions": list(path),
                        "reason": "preceded_by_unconditional_terminal_on_same_static_path",
                        "source_sha256": source_sha256,
                    })
                    continue
                can_continue = walk(item, path)
            return can_continue
        if not isinstance(node, dict):
            incomplete = True
            return True
        kind = node.get("type")
        if kind == "block":
            return walk(node.get("children", []), path)
        if kind == "if":
            condition = node.get("condition", "")
            emit("if_guard", condition, node, path)
            if not condition or not node.get("true_branch"):
                incomplete = True
                return True
            true_can_continue = walk(node["true_branch"], path + (("IF", condition, "THEN"),))
            false_can_continue = (
                walk(node["false_branch"], path + (("IF", condition, "ELSE"),))
                if node.get("false_branch") is not None else True
            )
            return true_can_continue or false_can_continue
        if kind == "case":
            expression = node.get("expression", "")
            emit("case_dispatch", expression, node, path)
            continuations = []
            for arm in node.get("arms", []):
                labels = arm.get("labels", "")
                emit("case_arm", labels, node, path + (("CASE", expression, "ARM"),))
                continuations.append(walk(
                    arm.get("body"), path + (("CASE", expression, str(labels)),)
                ))
            if node.get("default") is not None:
                continuations.append(walk(
                    node["default"], path + (("CASE", expression, "ELSE"),)
                ))
            else:
                continuations.append(True)  # Unmatched CASE may fall through.
            return any(continuations)
        if kind == "loop":
            emit("loop_condition", node.get("condition", ""), node, path)
            walk(node.get("body"), path + (("LOOP", node.get("loop_kind", ""), "? iterations"),))
            incomplete = True  # No post-loop reachability proof.
            return True
        if kind in {"unresolved"}:
            incomplete = True
            emit("unresolved_syntax", node.get("expression", ""), node, path)
            return True
        if kind == "statement":
            statement = node.get("source", "")
            is_terminal = _is_terminal_statement(statement)
            emit("terminal_exit_or_error" if is_terminal else "statement",
                 statement, node, path)
            return not is_terminal
        incomplete = True
        return True

    walk(cfg["nodes"])
    if len(nodes) > _MAX_NODES:
        incomplete = True
    return {
        "events": nodes[:_MAX_NODES],
        "event_count": len(nodes),
        "definitely_unreachable": unreachable[:_MAX_NODES],
        "partial": incomplete,
        "diagnostics": cfg["diagnostics"][:8],
        "runtime_reachability_verified": False,
    }


def compare_historical_cfg(
    before_source: str, after_source: str, *,
    before_source_sha256: str | None = None,
    after_source_sha256: str | None = None,
    symbols: list[str] | None = None,
    max_symbols: int = _MAX_SYMBOLS,
) -> dict:
    if type(max_symbols) is not int or not 1 <= max_symbols <= _MAX_SYMBOLS:
        raise ValueError("max_symbols must be 1..32")
    old = source_sections(before_source) if before_source else {}
    new = source_sections(after_source) if after_source else {}
    selected = sorted(set(symbols if symbols is not None else set(old) | set(new)))
    results = {}
    for name in selected[:max_symbols]:
        a = extract_static_paths(old[name], source_sha256=before_source_sha256) if name in old else {
            "events": [], "partial": False, "definitely_unreachable": []}
        b = extract_static_paths(new[name], source_sha256=after_source_sha256) if name in new else {
            "events": [], "partial": False, "definitely_unreachable": []}
        matcher = SequenceMatcher(
            None, [e["event_sha256"] for e in a["events"]],
            [e["event_sha256"] for e in b["events"]], autojunk=False,
        )
        removed, added = [], []
        for operation, ai, aj, bi, bj in matcher.get_opcodes():
            if operation in {"replace", "delete"}:
                removed.extend(a["events"][ai:aj])
            if operation in {"replace", "insert"}:
                added.extend(b["events"][bi:bj])
        results[name] = {
            "added_events": added[:_MAX_NODES],
            "removed_events": removed[:_MAX_NODES],
            "added_total": len(added), "removed_total": len(removed),
            "before_unreachable": a["definitely_unreachable"],
            "after_unreachable": b["definitely_unreachable"],
            "partial": a["partial"] or b["partial"],
            "runtime_reachability_verified": False,
        }
    return {
        "symbols": results,
        "partial": len(selected) > max_symbols or any(
            x["partial"] for x in results.values()),
        "omitted_symbols": max(0, len(selected) - max_symbols),
        "verified_scope": "static_C_AL_control_structure_only",
        "runtime_reachability_verified": False,
        "business_behavior_verified": False,
    }

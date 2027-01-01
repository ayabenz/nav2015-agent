"""C/AL source-backed historical logic deltas, without runtime assertions.

Generic IF/CASE, assignment, validation and qualified-CALL evidence are
extracted using the existing C/AL CFG lexer and CALL scanner. Changed
statements are paired by canonical tokens, never by guessed business intent.
"""
from __future__ import annotations

from collections import defaultdict
import hashlib
from nav_ai.analysis.control_flow import analyze_control_flow, tokenize
from nav_ai.analysis.interprocedural import _calls
from .procedure_diff import HEADER, TRIGGER

_MAX_EVENTS = 160
_MAX_BLOCK_CHARS = 128000
_MAX_DELTAS = 80
_ACTION_WORDS = frozenset({
    "ERROR", "TESTFIELD", "FIELDERROR", "VALIDATE", "INSERT", "MODIFY",
    "DELETE", "DELETEALL", "MODIFYALL", "COMMIT", "EXIT", "RENAME",
})


def _normalized(expression: str) -> str:
    # C/AL lexer removes comments but keeps quoted literal operands.
    return " ".join(token["upper"] if token["kind"] == "WORD"
                    else token["value"] for token in tokenize(expression))


def _line_offsets(source: str) -> dict:
    items = sorted(
        [(m.start(), "procedure", m.group(1)) for m in HEADER.finditer(source)] +
        [(m.start(), "trigger", m.group(1)) for m in TRIGGER.finditer(source)]
    )
    return {f"{kind}:{name.casefold()}": source.count("\n", 0, start)
            for start, kind, name in items}


def _category(node: dict, source: str) -> str:
    tokens = tokenize(source)
    words = {item["upper"] for item in tokens if item["kind"] == "WORD"}
    if any(item["value"] in {":=", "+=", "-=", "*=", "/="} for item in tokens):
        return "assignment"
    if words & _ACTION_WORDS:
        return "validation_or_effect"
    return "statement"


def source_logic_events(block: str, *, line_offset: int = 0) -> dict:
    if len(block) > _MAX_BLOCK_CHARS:
        return {"events": [], "event_count": 0, "partial": True,
                "diagnostics": ["historical_logic_block_budget_exceeded"],
                "runtime_verified": False}
    cfg = analyze_control_flow(block, line_offset=line_offset)
    collected = []

    def emit(kind: str, statement: str, line: int):
        normalized = _normalized(statement)
        if not normalized:
            return
        collected.append({
            "kind": kind, "statement": statement.strip()[:400],
            "statement_truncated": len(statement.strip()) > 400,
            "normalized": normalized[:800],
            "normalized_truncated": len(normalized) > 800,
            "normalized_sha256": hashlib.sha256(normalized.encode(
                "utf-8", "surrogateescape")).hexdigest(),
            "line": line, "source_scope": "original_object_C_AL",
            "runtime_executed": False,
        })

    def walk(node):
        if isinstance(node, list):
            for item in node:
                walk(item)
        elif isinstance(node, dict):
            kind = node.get("type")
            if kind in {"if", "loop"} and node.get("condition"):
                emit("condition", node["condition"],
                     node.get("condition_span", {}).get("line_start", node.get("line_start", 1)))
            elif kind == "case":
                if node.get("expression"):
                    emit("case_expression", node["expression"],
                         node.get("expression_span", {}).get("line_start", node.get("line_start", 1)))
                for arm in node.get("arms", []):
                    if arm.get("labels"):
                        emit("case_arm", arm["labels"],
                             arm.get("label_span", {}).get("line_start", node.get("line_start", 1)))
            elif kind == "statement":
                statement = node.get("source", "")
                emit(_category(node, statement), statement, node.get("line_start", 1))
            for item_key in ("children", "body", "true_branch", "false_branch",
                             "arms", "default"):
                child = node.get(item_key)
                if child is not None:
                    walk(child)

    walk(cfg["nodes"])
    for matched, arguments in _calls(block):
        receiver = matched.group("receiver")
        procedure = matched.group("procedure")
        label = f"{receiver}.{procedure}({', '.join(arguments)})"
        emit("qualified_call", label,
             line_offset + block.count("\n", 0, matched.start()) + 1)
    # Bound response without falsely stating that omitted events are absent.
    events = collected[:_MAX_EVENTS]
    return {
        "events": events, "event_count": len(collected),
        "partial": len(collected) > _MAX_EVENTS or bool(cfg["diagnostics"]),
        "diagnostics": cfg["diagnostics"][:12],
        "runtime_verified": False,
    }


def compare_logic_events(old: str | None, new: str | None, *,
                         old_offset: int = 0, new_offset: int = 0) -> dict:
    before = source_logic_events(old, line_offset=old_offset) if old else {
        "events": [], "event_count": 0, "partial": False, "diagnostics": []}
    after = source_logic_events(new, line_offset=new_offset) if new else {
        "events": [], "event_count": 0, "partial": False, "diagnostics": []}
    groups = (defaultdict(list), defaultdict(list))
    for index, result in enumerate((before, after)):
        for event in result["events"]:
            groups[index][(event["kind"], event["normalized_sha256"])].append(event)
    removed, added = [], []
    for key in sorted(set(groups[0]) | set(groups[1])):
        previous = groups[0][key]
        current = groups[1][key]
        if len(previous) > len(current):
            removed.extend(previous[len(current):])
        elif len(current) > len(previous):
            added.extend(current[len(previous):])
    removed.sort(key=lambda item: (item["line"], item["kind"]))
    added.sort(key=lambda item: (item["line"], item["kind"]))
    return {
        "removed": removed[:_MAX_DELTAS],
        "added": added[:_MAX_DELTAS],
        "removed_total": len(removed),
        "added_total": len(added),
        "before_event_count": before["event_count"],
        "after_event_count": after["event_count"],
        "partial": (before["partial"] or after["partial"]
                    or len(removed) > _MAX_DELTAS or len(added) > _MAX_DELTAS),
        "diagnostics_before": before["diagnostics"],
        "diagnostics_after": after["diagnostics"],
        "evidence_class": "verified_source_text_static_logic_diff",
        "runtime_verified": False,
        "dynamic_dispatch_resolved": False,
        "data_value_executed": False,
    }


def compare_object_symbol_logic(
    old_source: str, new_source: str, symbol: str,
    old_blocks: dict, new_blocks: dict,
) -> dict:
    offsets_before = _line_offsets(old_source)
    offsets_after = _line_offsets(new_source)
    return compare_logic_events(
        old_blocks.get(symbol), new_blocks.get(symbol),
        old_offset=offsets_before.get(symbol, 0),
        new_offset=offsets_after.get(symbol, 0),
    )

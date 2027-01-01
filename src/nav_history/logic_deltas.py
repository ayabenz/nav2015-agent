"""C/AL source-backed historical logic deltas, without runtime assertions.

Generic IF/CASE, assignment, validation and qualified-CALL evidence are
extracted using the existing C/AL CFG lexer and CALL scanner. Changed
statements are paired by canonical tokens, never by guessed business intent.
"""
from __future__ import annotations

from difflib import SequenceMatcher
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
    statement_spans = []

    def _sha(value: str) -> str:
        return hashlib.sha256(value.encode("utf-8", "surrogateescape")).hexdigest()

    def emit(kind: str, statement: str, line: int, context=()):
        normalized = _normalized(statement)
        if not normalized:
            return
        path = tuple(context)
        collected.append({
            "kind": kind, "statement": statement.strip()[:400],
            "statement_truncated": len(statement.strip()) > 400,
            "normalized": normalized[:800],
            "normalized_truncated": len(normalized) > 800,
            "normalized_sha256": _sha(normalized),
            "guard_context": list(path[:8]),
            "guard_context_truncated": len(path) > 8,
            "guard_context_sha256": _sha("\x00".join(path)),
            "line": line, "source_scope": "original_object_C_AL",
            "runtime_executed": False,
        })

    def walk(node, context=()):
        if isinstance(node, list):
            for item in node:
                walk(item, context)
            return
        if not isinstance(node, dict):
            return
        kind = node.get("type")
        if kind == "if":
            condition = node.get("condition", "")
            if condition:
                emit("condition", condition,
                     node.get("condition_span", {}).get("line_start", node.get("line_start", 1)),
                     context)
            guard = _normalized(condition)
            walk(node.get("true_branch"), context + ("IF " + guard + " THEN",))
            walk(node.get("false_branch"), context + ("IF " + guard + " ELSE",))
            return
        if kind == "case":
            expression = node.get("expression", "")
            if expression:
                emit("case_expression", expression,
                     node.get("expression_span", {}).get("line_start", node.get("line_start", 1)),
                     context)
            case_expr = _normalized(expression)
            for arm in node.get("arms", []):
                labels = arm.get("labels", "")
                if labels:
                    emit("case_arm", labels,
                         arm.get("label_span", {}).get("line_start", node.get("line_start", 1)),
                         context)
                walk(arm.get("body"), context + ("CASE " + case_expr + " => " + _normalized(labels),))
            walk(node.get("default"), context + ("CASE " + case_expr + " => ELSE",))
            return
        if kind == "loop":
            condition = node.get("condition", "")
            if condition:
                emit("condition", condition,
                     node.get("condition_span", {}).get("line_start", node.get("line_start", 1)),
                     context)
            walk(node.get("body"), context + (
                "LOOP " + str(node.get("loop_kind", "")) + " " + _normalized(condition),))
            return
        if kind == "statement":
            statement = node.get("source", "")
            emit(_category(node, statement), statement, node.get("line_start", 1), context)
            statement_spans.append((node.get("start", -1),
                                    node.get("end", -1), context))
        for item_key in ("children", "body", "true_branch", "false_branch",
                         "arms", "default"):
            child = node.get(item_key)
            if child is not None:
                walk(child, context)

    walk(cfg["nodes"])
    for matched, arguments in _calls(block):
        label = f"{matched.group('receiver')}.{matched.group('procedure')}({', '.join(arguments)})"
        call_line = line_offset + block.count("\n", 0, matched.start()) + 1
        # Exact source character spans distinguish IF THEN/ELSE callsites
        # even when both branches and CALLs occupy the same physical line.
        relevant = [(end - start, context) for start, end, context in statement_spans
                    if start <= matched.start() < end]
        context = min(relevant, key=lambda item: item[0])[1] if relevant else ()
        emit("qualified_call", label, call_line, context)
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
    previous = before["events"]
    current = after["events"]
    def key(event):
        return (event["kind"], event["normalized_sha256"],
                event["guard_context_sha256"])
    matcher = SequenceMatcher(None, [key(e) for e in previous],
                              [key(e) for e in current], autojunk=False)
    removed, added = [], []
    for operation, ai, aj, bi, bj in matcher.get_opcodes():
        if operation in {"replace", "delete"}:
            removed.extend(previous[ai:aj])
        if operation in {"replace", "insert"}:
            added.extend(current[bi:bj])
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

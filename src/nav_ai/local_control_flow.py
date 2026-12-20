"""Conservative, bounded local C/AL IF→effect source relationships.

Only support the unambiguous IF THEN single-statement or balanced BEGIN/END
source structure. CASE/ELSE/loops/malformed nesting do not become proof.
Returns lexical CFG witnesses, not feasible/executed branches or complete CFG.
"""
from __future__ import annotations

import re
from .scoped_symbols import scoped_declarations
from .source_fact_extractor import _unquoted_code
from .semantic_concepts import matched_concepts

_IF = re.compile(r"(?i)^\s*IF\s+(.+?)\s+THEN\b(.*)$")
_EFFECT = (
    ("error", re.compile(r"(?i)\b(?:ERROR|FIELDERROR)\s*\(")),
    ("validation", re.compile(r"(?i)\b(?:TESTFIELD|VALIDATE)\s*\(")),
    ("record_write", re.compile(
        r"(?i)\b(?:INSERT|MODIFY|DELETE|RENAME|MODIFYALL|DELETEALL)\s*(?:\(|;)")),
    ("assignment", re.compile(r"(?i)^\s*(?:[A-Za-z_]\w*|\"[^\"]+\")(?:\.[A-Za-z_]\w*)?\s*:=")),
)
_OPEN = re.compile(r"(?i)^\s*BEGIN\b")
_CLOSE = re.compile(r"(?i)^\s*END\s*(?:;|\.)?\s*$")
_UNSUPPORTED = re.compile(r"(?i)^\s*(?:CASE|ELSE|WHILE|FOR|REPEAT|UNTIL|WITH)\b")
_COMMENT = re.compile(r"^\s*(?://|/\*|\*)")


def _effect(executable: str) -> str | None:
    for kind, pattern in _EFFECT:
        if pattern.search(executable):
            return kind
    return None


def local_guarded_effects(
    path: str, lines: list[str], *, source_sha256: str,
    max_rules: int = 64,
    ranking_query: str | None = None,
) -> dict:
    """Extract only syntactically adjacent/enclosing IF→effect witnesses."""
    if not 1 <= max_rules <= 500:
        return {"status": "invalid_limit", "rules": []}
    scopes = scoped_declarations(lines)["procedure_at_line"]
    last_proc = None
    stack: list[dict] = []
    pending: dict | None = None
    rules = []
    ignored_unsupported = 0
    discarded_bounded_rules = 0

    def cite(number: int) -> str:
        return f"datascrip.zip!/{path}:{number}"

    def emit(number: int, kind: str, active: list[dict], statement: str,
             structure: str):
        nonlocal discarded_bounded_rules
        if not active:
            return
        record = {
            "kind": kind, "source_path": path, "source_line": number,
            "caller_procedure": scopes.get(number),
            "source_citation": cite(number), "source_sha256": source_sha256,
            "statement": statement.strip()[:300],
            "condition_chain": [
                {"condition": guard["text"], "line": guard["line"],
                 "citation": cite(guard["line"])}
                for guard in active
            ],
            "structure": structure,
            "proof_scope": "syntactic_IF_guard_only",
            "branch_feasibility_verified": False,
            "runtime_verified": False,
        }
        if ranking_query:
            semantics = matched_concepts(
                ranking_query,
                (record["caller_procedure"] or "") + " " + statement + " " +
                " ".join(g["text"] for g in active),
            )
            record["question_relevance"] = semantics
            record["_rank_score"] = (
                len(semantics["matched"]) * 100 +
                (100 if semantics["grounded"] else 0) +
                int(semantics["coverage"] * 100)
            )
        if len(rules) < max_rules:
            rules.append(record)
        elif ranking_query:
            lowest = min(range(len(rules)),
                         key=lambda index: (rules[index]["_rank_score"],
                                            -rules[index]["source_line"]))
            if record["_rank_score"] > rules[lowest]["_rank_score"]:
                rules[lowest] = record
            discarded_bounded_rules += 1
        else:
            discarded_bounded_rules += 1

    for number, raw in enumerate(lines, 1):
        proc = scopes[number]
        if number == 1 or proc != last_proc:
            stack, pending = [], None
            last_proc = proc
        if _COMMENT.match(raw):
            continue
        executable = _unquoted_code(raw).strip()
        if not executable:
            continue
        # CASE/ELSE and loops have unknown outer control-flow. Drop only the
        # inherited enclosing context. A later self-contained IF→effect is
        # still a sound *syntactic* conditional observation, even inside CASE.
        if _UNSUPPORTED.match(executable) or re.search(r"(?i)\bELSE\b", executable):
            stack, pending = [], None
            ignored_unsupported += 1
            continue
        if _CLOSE.fullmatch(executable):
            if stack:
                stack.pop()
            pending = None
            continue
        if pending is not None:
            if _OPEN.match(executable):
                stack.append({"guard": pending})
                pending = None
                continue
            kind = _effect(executable)
            if kind:
                active = [frame["guard"] for frame in stack
                          if frame.get("guard") is not None] + [pending]
                emit(number, kind, active, raw, "IF_THEN_NEXT_STATEMENT")
            pending = None
            continue
        found = _IF.match(executable)
        if found:
            # Preserve original condition's literal text, but only where the
            # executable lexer confirms an IF ... THEN statement.
            original = _IF.match(raw.strip())
            text = original.group(1) if original else found.group(1)
            guard = {"line": number, "text": text.strip()}
            trailing = found.group(2).strip()
            if _OPEN.match(trailing):
                stack.append({"guard": guard})
            elif trailing:
                kind = _effect(trailing)
                if kind:
                    active = [frame["guard"] for frame in stack
                              if frame.get("guard") is not None] + [guard]
                    emit(number, kind, active, raw, "IF_THEN_INLINE")
            else:
                pending = guard
            continue
        if _OPEN.match(executable):
            stack.append({"guard": None})
            continue
        kind = _effect(executable)
        if kind:
            active = [frame["guard"] for frame in stack
                      if frame.get("guard") is not None]
            emit(number, kind, active, raw, "BALANCED_BEGIN_END")
    if ranking_query:
        rules.sort(key=lambda record: (-record["_rank_score"], record["source_line"]))
        for record in rules:
            record.pop("_rank_score", None)
    return {
        "status": "partial_local_guarded_effects",
        "rules": rules,
        "ignored_unsupported_control_statements": ignored_unsupported,
        "scope": "local_syntactic_guard_not_full_cfg",
        "complete_cfg_verified": False,
        "branch_feasibility_verified": False,
        "runtime_verified": False,
        "truncated": discarded_bounded_rules > 0,
        "discarded_bounded_rules": discarded_bounded_rules,
        "selection": "question_relevance_ranking" if ranking_query else "source_order",
    }

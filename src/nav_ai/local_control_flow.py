"""Conservative, bounded local C/AL IF→effect source relationships.

Only support the unambiguous IF THEN single-statement or balanced BEGIN/END
source structure. CASE/ELSE/loops/malformed nesting do not become proof.
Returns lexical CFG witnesses, not feasible/executed branches or complete CFG.
"""
from __future__ import annotations

import re
from .scoped_symbols import scoped_declarations
from .source_fact_extractor import _unquoted_code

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
) -> dict:
    """Extract only syntactically adjacent/enclosing IF→effect witnesses."""
    if not 1 <= max_rules <= 500:
        return {"status": "invalid_limit", "rules": []}
    scopes = scoped_declarations(lines)["procedure_at_line"]
    last_proc = None
    stack: list[dict] = []
    pending: dict | None = None
    ambiguous = False
    rules = []
    ignored_unsupported = 0

    def cite(number: int) -> str:
        return f"datascrip.zip!/{path}:{number}"

    def emit(number: int, kind: str, active: list[dict], statement: str,
             structure: str):
        if not active or len(rules) >= max_rules:
            return
        rules.append({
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
        })

    for number, raw in enumerate(lines, 1):
        proc = scopes[number]
        if number == 1 or proc != last_proc:
            stack, pending, ambiguous = [], None, False
            last_proc = proc
        if _COMMENT.match(raw):
            continue
        executable = _unquoted_code(raw).strip()
        if not executable:
            continue
        # CASE/ELSE and loops require a proper CFG; invalidate local inference
        # until the next independent procedure.
        if _UNSUPPORTED.match(executable) or re.search(r"(?i)\bELSE\b", executable):
            ambiguous, pending = True, None
            ignored_unsupported += 1
            continue
        if _CLOSE.fullmatch(executable):
            if stack:
                stack.pop()
            pending = None
            continue
        if ambiguous:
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
    return {
        "status": "partial_local_guarded_effects",
        "rules": rules,
        "ignored_unsupported_control_statements": ignored_unsupported,
        "scope": "local_syntactic_guard_not_full_cfg",
        "complete_cfg_verified": False,
        "branch_feasibility_verified": False,
        "runtime_verified": False,
        "truncated": len(rules) >= max_rules,
    }

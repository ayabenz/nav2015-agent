"""Conservative interprocedural NAV VAR parameter candidate mapping.

Uses exact procedure declarations plus an independently resolved CALL edge.
Source-level argument position is analyzed, but runtime invocation, record
types, aliasing, conditional paths and business semantics are not inferred.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_PARAMETER = re.compile(
    r'(?i)^(?P<var>VAR\s+)?(?P<name>(?:"[^"]+"|[A-Za-z_][\w]*))'
    r'(?:@\d+)?\s*:\s*(?P<type>.+)$'
)
_SYMBOL = re.compile(r'^(?:(?:[A-Za-z_]\w*\.)?(?:"[^"]+"|[A-Za-z_]\w*))$')


def _split_top_level(text: str, sep: str) -> list[str]:
    """Split NAV declarations/arguments without splitting inside parentheses."""
    result, start, depth, string, double = [], 0, 0, False, False
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "'" and not double:
            if string and i + 1 < len(text) and text[i + 1] == "'":
                i += 2
                continue
            string = not string
        elif ch == '"' and not string:
            double = not double
        elif not string and not double:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth = max(0, depth - 1)
            elif ch == sep and depth == 0:
                result.append(text[start:i].strip())
                start = i + 1
        i += 1
    result.append(text[start:].strip())
    return result


def _argument_region(statement: str, procedure_name: str) -> str | None:
    # Match a method invocation by actual syntactic name. A resolved CALL edge
    # must also be supplied; a name match alone does not resolve a target.
    match = re.search(r'(?i)(?<![\w])' + re.escape(procedure_name) + r'\s*\(', statement)
    if match is None:
        return None
    start = match.end()
    depth, quoted, double = 1, False, False
    i = start
    while i < len(statement):
        ch = statement[i]
        if ch == "'" and not double:
            if quoted and i + 1 < len(statement) and statement[i + 1] == "'":
                i += 2
                continue
            quoted = not quoted
        elif ch == '"' and not quoted:
            double = not double
        elif not quoted and not double:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    return statement[start:i]
        i += 1
    return None


def bind_var_actuals(*, callee_target: str, declaration: str,
                     call_statement: str, call_edge_resolved: bool,
                     source_identity: Mapping | None = None) -> dict:
    """Map VAR formal positions to possible caller lvalues, fail closed."""
    if not call_edge_resolved:
        return {"status": "unresolved", "reason": "call_target_not_resolved",
                "bindings": [], "runtime_verified": False}
    if not isinstance(callee_target, str) or "." not in callee_target:
        return {"status": "unresolved", "reason": "callee_identity_missing",
                "bindings": [], "runtime_verified": False}
    proc_name = callee_target.rsplit(".", 1)[-1].strip()
    signature = re.search(r'(?is)\bPROCEDURE\s+[^;]*?\((.*?)\)\s*(?::|;)',
                          declaration)
    if signature is None:
        return {"status": "unresolved", "reason": "missing_procedure_signature",
                "bindings": [], "runtime_verified": False}
    formals = _split_top_level(signature.group(1), ";")
    arguments = _argument_region(call_statement, proc_name)
    if arguments is None:
        return {"status": "unresolved", "reason": "callsite_not_located",
                "bindings": [], "runtime_verified": False}
    actuals = _split_top_level(arguments, ",") if arguments.strip() else []
    if len(actuals) != len(formals):
        return {"status": "unresolved", "reason": "formal_actual_arity_mismatch",
                "bindings": [], "runtime_verified": False}
    bindings = []
    for index, (decl, arg) in enumerate(zip(formals, actuals)):
        formal = _PARAMETER.fullmatch(decl)
        if formal is None:
            return {"status": "unresolved", "reason": "formal_declaration_unparsed",
                    "bindings": [], "runtime_verified": False}
        if not formal.group("var"):
            continue
        can_assign = bool(_SYMBOL.fullmatch(arg))
        bindings.append({
            "formal": formal.group("name"), "formal_type": formal.group("type"),
            "actual": arg, "position": index, "assignable_syntax": can_assign,
            "status": "possible_VAR_binding" if can_assign
                      else "unresolved_expression_actual",
            "source_identity": dict(source_identity or {}),
            "record_type_verified": False, "aliasing_verified": False,
            "call_reachability_verified": False, "runtime_verified": False,
        })
    return {"status": "possible_VAR_bindings" if bindings else "no_VAR_formals",
            "bindings": bindings, "static_only": True,
            "transitive_VAR_verified": False, "runtime_verified": False}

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
_SYMBOL = re.compile(r'^(?:(?:[A-Za-z_]\w*\.)?(?:"[^"]+"|[A-Za-z_]\w*))

def _mask_non_code(source: str) -> str | None:
    """Hide NAV strings, quoted identifiers and comments without moving offsets.

    C/AL uses doubled quote escapes, // line comments and potentially nested
    { ... } block comments. On unfinished syntax, do not guess a callsite.
    """
    output = list(source)
    state = "code"
    nesting = 0
    i = 0
    while i < len(source):
        char = source[i]
        after = source[i + 1] if i + 1 < len(source) else ""
        if state == "line_comment":
            if char == "\n":
                state = "code"
            else:
                output[i] = " "
            i += 1
            continue
        if state == "block_comment":
            output[i] = " "
            if char == "{":
                nesting += 1
            elif char == "}":
                nesting -= 1
                if nesting == 0:
                    state = "code"
            i += 1
            continue
        if state in {"string", "identifier"}:
            output[i] = " "
            quote = "'" if state == "string" else '"'
            if char == quote:
                if after == quote:
                    output[i + 1] = " "
                    i += 2
                    continue
                state = "code"
            i += 1
            continue
        if char == "/" and after == "/":
            output[i] = output[i + 1] = " "
            i += 2
            state = "line_comment"
        elif char == "{":
            output[i] = " "
            nesting = 1
            state = "block_comment"
            i += 1
        elif char in {"'", '"'}:
            output[i] = " "
            state = "string" if char == "'" else "identifier"
            i += 1
        else:
            i += 1
    if state not in {"code", "line_comment"}:
        return None
    return "".join(output)


def _split_top_level(text: str, sep: str) -> list[str] | None:
    """Split NAV parameters only at actual top-level separators."""
    masked = _mask_non_code(text)
    if masked is None:
        return None
    result, start, stack = [], 0, []
    closing = {")": "(", "]": "["}
    for index, char in enumerate(masked):
        if char in {"(", "["}:
            stack.append(char)
        elif char in closing:
            if not stack or stack.pop() != closing[char]:
                return None
        elif char == sep and not stack:
            result.append(text[start:index].strip())
            start = index + 1
    if stack:
        return None
    result.append(text[start:].strip())
    return result


def _argument_region(statement: str, procedure_name: str) -> str | None:
    """Locate a unique executable call, excluding comments and text literals."""
    masked = _mask_non_code(statement)
    if masked is None:
        return None
    pattern = re.compile(
        r"(?i)(?<![\w@])" + re.escape(procedure_name) + r"(?![\w@])\s*\("
    )
    matches = list(pattern.finditer(masked))
    # A graph edge alone cannot disambiguate multiple syntactic callsites
    # represented by one observation. Refuse to pair the wrong arguments.
    if len(matches) != 1:
        return None
    start = matches[0].end()
    depth = 1
    for index in range(start, len(masked)):
        if masked[index] == "(":
            depth += 1
        elif masked[index] == ")":
            depth -= 1
            if depth == 0:
                return statement[start:index]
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
    signatures = list(_PROCEDURE_SIGNATURE.finditer(declaration))
    if not signatures:
        return {"status": "unresolved", "reason": "missing_procedure_signature",
                "bindings": [], "runtime_verified": False}
    # The caller supplies an exact declaration, not a whole unrelated object.
    # A signature for another procedure must never be used to infer VAR aliases.
    if len(signatures) != 1 or _procedure_name_key(
            signatures[0].group("name")) != _procedure_name_key(proc_name):
        return {"status": "unresolved", "reason": "declaration_target_mismatch",
                "bindings": [], "runtime_verified": False}
    formals = _split_top_level(signatures[0].group("parameters"), ";")
    if formals is None:
        return {"status": "unresolved", "reason": "formal_declaration_unbalanced",
                "bindings": [], "runtime_verified": False}
    arguments = _argument_region(call_statement, proc_name)
    if arguments is None:
        return {"status": "unresolved", "reason": "callsite_not_located",
                "bindings": [], "runtime_verified": False}
    actuals = _split_top_level(arguments, ",") if arguments.strip() else []
    if actuals is None:
        return {"status": "unresolved", "reason": "call_arguments_unbalanced",
                "bindings": [], "runtime_verified": False}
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
)

_PROCEDURE_SIGNATURE = re.compile(
    r'(?im)^\s*PROCEDURE\s+'
    r'(?P<name>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z_0-9]*)'
    r'(?:@\d+)?\s*\((?P<parameters>.*?)\)\s*(?::|;)',
    re.S,
)


def _procedure_name_key(name: str) -> str:
    stripped = name.strip()
    if stripped.startswith('"') and stripped.endswith('"'):
        stripped = stripped[1:-1].replace('""', '"')
    return stripped.casefold()




def _mask_non_code(source: str) -> str | None:
    """Hide NAV strings, quoted identifiers and comments without moving offsets.

    C/AL uses doubled quote escapes, // line comments and potentially nested
    { ... } block comments. On unfinished syntax, do not guess a callsite.
    """
    output = list(source)
    state = "code"
    nesting = 0
    i = 0
    while i < len(source):
        char = source[i]
        after = source[i + 1] if i + 1 < len(source) else ""
        if state == "line_comment":
            if char == "\n":
                state = "code"
            else:
                output[i] = " "
            i += 1
            continue
        if state == "block_comment":
            output[i] = " "
            if char == "{":
                nesting += 1
            elif char == "}":
                nesting -= 1
                if nesting == 0:
                    state = "code"
            i += 1
            continue
        if state in {"string", "identifier"}:
            output[i] = " "
            quote = "'" if state == "string" else '"'
            if char == quote:
                if after == quote:
                    output[i + 1] = " "
                    i += 2
                    continue
                state = "code"
            i += 1
            continue
        if char == "/" and after == "/":
            output[i] = output[i + 1] = " "
            i += 2
            state = "line_comment"
        elif char == "{":
            output[i] = " "
            nesting = 1
            state = "block_comment"
            i += 1
        elif char in {"'", '"'}:
            output[i] = " "
            state = "string" if char == "'" else "identifier"
            i += 1
        else:
            i += 1
    if state not in {"code", "line_comment"}:
        return None
    return "".join(output)


def _split_top_level(text: str, sep: str) -> list[str] | None:
    """Split NAV parameters only at actual top-level separators."""
    masked = _mask_non_code(text)
    if masked is None:
        return None
    result, start, stack = [], 0, []
    closing = {")": "(", "]": "["}
    for index, char in enumerate(masked):
        if char in {"(", "["}:
            stack.append(char)
        elif char in closing:
            if not stack or stack.pop() != closing[char]:
                return None
        elif char == sep and not stack:
            result.append(text[start:index].strip())
            start = index + 1
    if stack:
        return None
    result.append(text[start:].strip())
    return result


def _argument_region(statement: str, procedure_name: str) -> str | None:
    """Locate a unique executable call, excluding comments and text literals."""
    masked = _mask_non_code(statement)
    if masked is None:
        return None
    pattern = re.compile(
        r"(?i)(?<![\w@])" + re.escape(procedure_name) + r"(?![\w@])\s*\("
    )
    matches = list(pattern.finditer(masked))
    # A graph edge alone cannot disambiguate multiple syntactic callsites
    # represented by one observation. Refuse to pair the wrong arguments.
    if len(matches) != 1:
        return None
    start = matches[0].end()
    depth = 1
    for index in range(start, len(masked)):
        if masked[index] == "(":
            depth += 1
        elif masked[index] == ")":
            depth -= 1
            if depth == 0:
                return statement[start:index]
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
    if formals is None:
        return {"status": "unresolved", "reason": "formal_declaration_unbalanced",
                "bindings": [], "runtime_verified": False}
    arguments = _argument_region(call_statement, proc_name)
    if arguments is None:
        return {"status": "unresolved", "reason": "callsite_not_located",
                "bindings": [], "runtime_verified": False}
    actuals = _split_top_level(arguments, ",") if arguments.strip() else []
    if actuals is None:
        return {"status": "unresolved", "reason": "call_arguments_unbalanced",
                "bindings": [], "runtime_verified": False}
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

"""Conservative cross-procedure argument/VAR binding from original C/AL.

Resolve an exact caller expression to a declared callee signature and position.
This is static parameter identity and syntactic write lineage only, not branch
feasibility, actual invocation, or a proven runtime mutation.
"""
from __future__ import annotations

import re

from .source_fact_extractor import _unquoted_code

_PROC = re.compile(
    r"(?i)^\s*(?:LOCAL\s+)?PROCEDURE\s+(?P<name>[A-Za-z_]\w*)"
    r"(?:@\d+)?\s*\("
)
_PARAM = re.compile(
    r"(?i)^\s*(?P<var>VAR\s+)?(?P<name>[A-Za-z_]\w*)(?:@\d+)?"
    r"\s*:\s*(?P<type>[A-Za-z_]\w*)(?:\s+(?P<record>\d+))?\s*$"
)
_LVALUE = re.compile(
    r'(?i)^(?:[A-Za-z_]\w*|"[^"]+")(?:\.(?:[A-Za-z_]\w*|"[^"]+"))*$'
)
_WRITE_OP = re.compile(
    r"\b(?:VALIDATE|INSERT|MODIFY|MODIFYALL|DELETE|DELETEALL|RENAME|TRANSFERFIELDS)\s*(?:\(|;)",
    re.I,
)


def _split_expr(text: str, separator: str) -> list[str]:
    """Split parameter expressions at top level, ignoring strings and nesting."""
    chunks, current, depth, quote, pos = [], [], 0, None, 0
    while pos < len(text):
        ch = text[pos]
        if quote:
            current.append(ch)
            if ch == quote:
                if pos + 1 < len(text) and text[pos + 1] == quote:
                    current.append(text[pos + 1])
                    pos += 1
                else:
                    quote = None
        elif ch in "'\"":
            quote = ch
            current.append(ch)
        elif ch == "(":
            depth += 1
            current.append(ch)
        elif ch == ")":
            depth -= 1
            current.append(ch)
        elif ch == separator and depth == 0:
            chunks.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
        pos += 1
    chunks.append("".join(current).strip())
    return chunks


def _balanced_parentheses(text: str, opening: int) -> tuple[str, int] | None:
    depth, quote = 0, None
    pos = opening
    while pos < len(text):
        ch = text[pos]
        if quote:
            if ch == quote:
                if pos + 1 < len(text) and text[pos + 1] == quote:
                    pos += 1
                else:
                    quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return text[opening + 1:pos], pos
        pos += 1
    return None


def procedure_signature(lines: list[str], method: str) -> dict | None:
    """Find an exact method, preserving its parameters and declaration line."""
    for index, line in enumerate(lines):
        found = _PROC.search(line)
        if not found or found["name"].casefold() != method.casefold():
            continue
        # A signature may span multiple original lines.
        header = "\n".join(lines[index:min(len(lines), index + 12)])
        open_pos = header.find("(", found.start())
        signature = _balanced_parentheses(header, open_pos)
        if signature is None:
            return {"status": "incomplete_signature", "line": index + 1}
        params = []
        for raw in _split_expr(signature[0], ";"):
            if not raw:
                continue
            # C/AL semicolon-separated arguments; keep unknown syntax explicit.
            match = _PARAM.fullmatch(raw.strip())
            if not match:
                return {"status": "unknown_parameter_syntax", "line": index + 1}
            params.append({
                "name": match["name"], "var": bool(match["var"]),
                "type": match["type"], "object_id": match["record"],
            })
        return {
            "status": "resolved", "line": index + 1, "method": method,
            "parameters": params,
        }
    return None


def invocation_arguments(statement: str, method: str) -> list[str] | None:
    """Parse exactly matching call arguments on a single source statement."""
    pattern = re.compile(r"(?i)\.\s*" + re.escape(method) + r"\s*\(")
    found = pattern.search(statement)
    if not found:
        return None
    opening = statement.index("(", found.start())
    expression = _balanced_parentheses(statement, opening)
    if expression is None:
        return None
    return ([] if not expression[0].strip()
            else _split_expr(expression[0], ","))


def analyze_var_bindings(
    caller_line: str,
    target_lines: list[str],
    method: str,
    *,
    caller_citation: str,
    callee_source_path: str,
    max_witnesses: int = 8,
) -> dict:
    """Bind VAR actual/formal positions and find source-local write witnesses."""
    signature = procedure_signature(target_lines, method)
    actuals = invocation_arguments(caller_line, method)
    if not signature or signature["status"] != "resolved" or actuals is None:
        return {
            "status": "unresolved_signature_or_invocation",
            "bindings": [], "execution_verified": False,
        }
    if len(actuals) != len(signature["parameters"]):
        return {
            "status": "argument_arity_mismatch",
            "bindings": [], "execution_verified": False,
        }
    later = target_lines[signature["line"]:]
    next_proc = next(
        (i for i, line in enumerate(later) if _PROC.search(line)), len(later))
    procedure_body = later[:next_proc]
    bindings = []
    for index, (formal, actual) in enumerate(zip(signature["parameters"], actuals)):
        if not formal["var"]:
            continue
        valid_lvalue = bool(_LVALUE.fullmatch(actual))
        write_cites = []
        write_details = []
        if valid_lvalue:
            for offset, line in enumerate(procedure_body):
                text = _unquoted_code(line).strip()
                raw = line.strip()
                symbol = re.escape(formal["name"])
                assignment = re.match(r"(?i)^" + symbol + r"\s*:=", text)
                # Accept a source-cited field assignment only at the beginning
                # of an executable statement, not inside comments or strings.
                field_assign = re.match(
                    r'(?i)^' + symbol +
                    r'\s*\.\s*(?P<field>"[^"]+"|[A-Za-z_]\w*)\s*:=\s*(?P<rhs>.*?);?
        bindings.append({
            "position": index,
            "actual_argument": actual,
            "formal_parameter": formal["name"],
            "formal_type": formal["type"],
            "formal_object_id": formal["object_id"],
            "is_VAR": True,
            "actual_is_lvalue": valid_lvalue,
            "caller_citation": caller_citation,
            "callee_declaration_citation": (
                f"datascrip.zip!/{callee_source_path}:{signature['line']}"),
            "callee_write_witnesses": write_cites,
            "callee_write_details": write_details,
            "possible_write": bool(write_cites),
            "write_proven_executed": False,
            "interprocedural_binding_verified": valid_lvalue,
            "branch_feasibility_verified": False,
            "runtime_verified": False,
        })
    return {
        "status": "static_binding" if bindings else "no_VAR_formals",
        "bindings": bindings, "callee_procedure": method,
        "execution_verified": False,
    }
, raw,
                )
                record_mutation = re.search(
                    r"(?i)\b" + symbol + r"\.(?:" +
                    r"VALIDATE|INSERT|MODIFY|MODIFYALL|DELETE|DELETEALL|RENAME|TRANSFERFIELDS)\s*(?:\(|;)",
                    text,
                )
                if (assignment or field_assign or record_mutation) and not raw.startswith("//"):
                    citation = (
                        f"datascrip.zip!/{callee_source_path}:{signature['line'] + offset + 1}")
                    write_cites.append(citation)
                    write_details.append({
                        "source_citation": citation,
                        "operation": (
                            "field_assignment" if field_assign else
                            "parameter_assignment" if assignment else
                            "record_mutation_call"
                        ),
                        "target_field": (
                            field_assign["field"].strip('"') if field_assign else None
                        ),
                        "value_expression": (
                            field_assign["rhs"].rstrip(";").strip()
                            if field_assign else None
                        ),
                        "value_origin_verified": False,
                        "runtime_verified": False,
                    })
                    if len(write_cites) >= max_witnesses:
                        break
        bindings.append({
            "position": index,
            "actual_argument": actual,
            "formal_parameter": formal["name"],
            "formal_type": formal["type"],
            "formal_object_id": formal["object_id"],
            "is_VAR": True,
            "actual_is_lvalue": valid_lvalue,
            "caller_citation": caller_citation,
            "callee_declaration_citation": (
                f"datascrip.zip!/{callee_source_path}:{signature['line']}"),
            "callee_write_witnesses": write_cites,
            "possible_write": bool(write_cites),
            "write_proven_executed": False,
            "interprocedural_binding_verified": valid_lvalue,
            "branch_feasibility_verified": False,
            "runtime_verified": False,
        })
    return {
        "status": "static_binding" if bindings else "no_VAR_formals",
        "bindings": bindings, "callee_procedure": method,
        "execution_verified": False,
    }

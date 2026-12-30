"""Source-backed discovery of indirect C/AL object RUN dispatch candidates.

No runtime target is inferred from a nonconstant expression or an indexed
CALL edge. Direct numeric literals are syntactic targets, but only attested
original object exports confirm that such objects/entrypoints exist.
"""
from __future__ import annotations

import re
from typing import Any

from .interprocedural import _calls, _object, _record_types

_DISPATCH_TYPES = frozenset({"codeunit", "report", "page", "xmlport"})
_TYPE = re.compile(r"^(Codeunit|Report|Page|XMLport) (\d+)$", re.I)
_NAME = re.compile(r'^(Codeunit|Report|Page|XMLport)\s*::\s*(?:"([^"]+)"|([A-Za-z_][\w]*))$', re.I)


def _object_reference(
    expression: str, kind: str,
) -> dict[str, Any]:
    token = expression.strip()
    if re.fullmatch(r"\d+", token):
        return {"resolution": "literal_object_id",
                "candidate": f"{kind.title()} {int(token)}",
                "runtime_target_verified": False}
    match = _NAME.fullmatch(token)
    if match and match.group(1).casefold() == kind:
        return {"resolution": "source_named_object_reference",
                "name": match.group(2) or match.group(3),
                "candidate": None, "runtime_target_verified": False}
    return {"resolution": "dynamic_expression_unresolved",
            "expression": token, "candidate": None,
            "runtime_target_verified": False}


def _source_assigned_object_ids(
    source: str, procedure_start_line: int, call_line: int,
    variable: str, kind: str, *, max_alternatives: int = 8,
) -> dict[str, Any]:
    """Collect bounded potential integer assignments, never a runtime value."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_@]*", variable):
        return {"possible_objects": [], "assignment_lines": [],
                "status": "non_identifier_expression"}
    from .interprocedural import _mask_non_code
    lines = source.splitlines()
    before = "\n".join(lines[max(0, procedure_start_line - 1):max(0, call_line - 1)])
    masked = _mask_non_code(before)
    pattern = re.compile(
        rf"(?m)^\s*{re.escape(variable)}\s*:=\s*(.*?)\s*;",
        re.I,
    )
    identities, lines_found = [], []
    incomplete = False
    for match in pattern.finditer(masked):
        value = match.group(1).strip()
        line = procedure_start_line + masked.count("\n", 0, match.start())
        lines_found.append(line)
        if re.fullmatch(r"\d+", value):
            candidate = f"{kind.title()} {int(value)}"
            if candidate not in identities:
                identities.append(candidate)
        else:
            incomplete = True
    return {
        "possible_objects": identities[:max_alternatives],
        "assignment_lines": lines_found[:max_alternatives],
        "status": (
            "source_assignment_alternatives_unverified"
            if identities else "no_literal_assignment_candidate"
        ),
        "truncated": len(identities) > max_alternatives,
        "nonliteral_assignments_present": incomplete,
        "reaching_definition_verified": False,
        "branch_feasibility_verified": False,
    }


def discover_dynamic_dispatch(
    object_source: str, *,
    source_file: str, source_sha256: str,
    target_procedure: str | None = None,
    max_sites: int = 32,
) -> dict[str, Any]:
    """Discover native RUN methods without turning possible dispatch into CALL.

    The input is one original NAV object. Results are bound to individual
    procedure scopes and exact call sites. No business-specific object IDs.
    """
    if not 1 <= max_sites <= 128:
        raise ValueError("Invalid dynamic dispatch scan budget")
    parsed, block = _object(object_source, source_file)
    procedures = parsed.get("procedures", [])
    active_entrypoints = []
    if target_procedure and target_procedure.startswith("@"):
        from .entrypoint_bodies import discover_entrypoint_bodies
        discovered = discover_entrypoint_bodies(source_items=[(
            source_file, source_file, object_source,
        )])["entries"]
        selected = target_procedure[1:]
        active_entrypoints = [
            e for e in discovered
            if str(e.get("trigger", "")).casefold() == selected.casefold()
        ]
    if target_procedure is not None:
        matching = [p for p in procedures
                    if p["name"].casefold() == target_procedure.casefold()]
        if target_procedure.startswith("@"):
            matching = active_entrypoints
        if len(matching) != 1:
            return {
                "analysis": "original_source_indirect_run_dispatch",
                "status": "unresolved_procedure_identity",
                "call_sites": [], "total_call_sites": 0, "truncated": False,
                "runtime_evaluated": False,
            }
    sites = []
    for match, args in _calls(block):
        method = match.group("procedure").strip('"').casefold()
        if method not in {"run", "runmodal", "execute", "print", "saveas"}:
            continue
        receiver = match.group("receiver").strip('"')
        site_line = block.count("\n", 0, match.start()) + 1
        active = [p for p in procedures if
                  int(p["line_start"]) <= site_line <= int(p["line_end"])]
        if target_procedure is not None:
            if target_procedure.startswith("@"):
                if not active_entrypoints or not (
                    int(active_entrypoints[0]["line_start"]) <= site_line <=
                    int(active_entrypoints[0]["line_end"])
                ):
                    continue
            elif len(active) != 1 or (
                    active[0]["name"].casefold() != target_procedure.casefold()):
                continue
        types = _record_types(parsed, block, site_line)
        token_type = types.get(receiver.casefold())
        if receiver.casefold() in _DISPATCH_TYPES:
            kind = receiver.casefold()
            if method in {"execute", "print", "saveas"} and kind != "report":
                continue
            reference = (_object_reference(args[0], kind) if args else {
                "resolution": "missing_object_argument",
                "candidate": None, "runtime_target_verified": False,
            })
        else:
            typed = _TYPE.fullmatch(token_type or "")
            if not typed or typed.group(1).casefold() not in _DISPATCH_TYPES:
                continue
            kind = typed.group(1).casefold()
            # EXECUTE/PRINT/SAVEAS are Report-specific dispatch operations.
            # A Codeunit/Page/XMLport variable may expose a user procedure
            # with the same name, which is not a native indirect RUN edge.
            if method in {"execute", "print", "saveas"} and kind != "report":
                continue
            reference = {
                "resolution": "lexical_typed_object_variable",
                "candidate": f"{kind.title()} {int(typed.group(2))}",
                "runtime_target_verified": False,
            }
        assignment_origin = None
        if reference["resolution"] == "dynamic_expression_unresolved" and args:
            if len(active) == 1 and receiver.casefold() in _DISPATCH_TYPES:
                assignment_origin = _source_assigned_object_ids(
                    block, int(active[0]["line_start"]), site_line,
                    args[0].strip(), kind,
                )
        sites.append({
            "id_assignment_origin": assignment_origin,
            "caller": (
                f"{parsed['object']['type']} {parsed['object']['id']}."
                f"{active[0]['name']}" if len(active) == 1 else
                f"{parsed['object']['type']} {parsed['object']['id']}."
                f"{target_procedure}" if target_procedure and target_procedure.startswith("@") else
                f"{parsed['object']['type']} {parsed['object']['id']}"
            ),
            "callsite_line": site_line,
            "dispatch_operation": method.upper(),
            "receiver": receiver,
            "argument_count": len(args),
            "argument_expressions": args[:5],
            "source_file": source_file,
            "source_sha256": source_sha256,
            "resolution": reference["resolution"],
            "candidate_object": reference.get("candidate"),
            "named_object_reference": reference.get("name"),
            "unresolved_target_expression": reference.get("expression"),
            "runtime_evaluated": False,
            "target_invocation_verified": False,
            "status": "Possible",
        })
    return {
        "analysis": "original_source_indirect_run_dispatch",
        "status": "static_candidates" if sites else "no_dispatch_candidates",
        "call_sites": sites[:max_sites], "total_call_sites": len(sites),
        "truncated": len(sites) > max_sites,
        "runtime_evaluated": False,
        "semantic_answer_verified": False,
        "limitations": [
            "Dynamic expressions and named object references require independent symbol/value resolution.",
            "An object identity or RUN statement does not prove OnRun exists, runtime execution, or an effect.",
        ],
    }

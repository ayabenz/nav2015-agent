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
    """Find CFG-scoped literal assignment alternatives before a dispatch site.

    An assignment on a branch is *possible*, never a proven reaching
    definition: predicates, later writes and runtime values remain unknown.
    """
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_@]*", variable):
        return {"possible_objects": [], "assignment_lines": [],
                "status": "non_identifier_expression"}
    from .control_flow import analyze_control_flow

    lines = source.splitlines()
    beginning = max(0, procedure_start_line - 1)
    before = "\n".join(lines[beginning:max(0, call_line - 1)])
    body = re.search(r"\bBEGIN\b", before, re.I)
    if body is None:
        return {"possible_objects": [], "assignment_lines": [],
                "status": "procedure_body_unresolved",
                "reaching_definition_verified": False,
                "branch_feasibility_verified": False}
    offset = procedure_start_line - 1 + before.count("\n", 0, body.start())
    cfg = analyze_control_flow(before[body.start():], line_offset=offset)
    pattern = re.compile(
        rf"^\s*{re.escape(variable)}\s*:=\s*(.+?)\s*;?\s*$", re.I | re.S)
    found = []
    nonliteral = False
    unresolved = bool(cfg["diagnostics"])

    def walk(node, guards):
        nonlocal nonliteral, unresolved
        if isinstance(node, list):
            for item in node:
                walk(item, guards)
            return
        if not isinstance(node, dict):
            return
        category = node.get("type")
        if category == "statement":
            line = int(node.get("line_start", 0))
            if line >= call_line:
                return
            match = pattern.fullmatch(str(node.get("source", "")).strip())
            if match:
                expression = match.group(1).strip().rstrip(";").strip()
                if re.fullmatch(r"\d+", expression):
                    found.append({
                        "candidate": f"{kind.title()} {int(expression)}",
                        "line": line, "guards": list(guards),
                        "runtime_value_known": False,
                    })
                else:
                    nonliteral = True
            return
        if category == "if":
            condition = str(node.get("condition", ""))
            walk(node.get("true_branch"), [*guards, {"if": condition, "outcome": True}])
            walk(node.get("false_branch"), [*guards, {"if": condition, "outcome": False}])
        elif category == "case":
            expression = str(node.get("expression", ""))
            for arm in node.get("arms", []):
                walk(arm.get("body"), [*guards, {
                    "case": expression, "labels": arm.get("labels")}])
            walk(node.get("default"), [*guards, {"case": expression, "labels": "ELSE"}])
        elif category == "loop":
            walk(node.get("body"), [*guards, {
                "loop": node.get("loop_kind"), "iteration_count_verified": False}])
        elif category == "block":
            walk(node.get("children", []), guards)
        elif category == "unresolved":
            unresolved = True
        else:
            unresolved = True

    walk(cfg["nodes"], [])
    identities = list(dict.fromkeys(item["candidate"] for item in found))
    return {
        "possible_objects": identities[:max_alternatives],
        "assignment_lines": [item["line"] for item in found[:max_alternatives]],
        "assignment_paths": found[:max_alternatives],
        "status": (
            "source_cfg_assignment_alternatives_unverified"
            if found else "no_literal_assignment_candidate"
        ),
        "truncated": len(found) > max_alternatives or len(identities) > max_alternatives,
        "nonliteral_assignments_present": nonliteral,
        "cfg_diagnostics": cfg["diagnostics"][:8],
        "cfg_incomplete": unresolved,
        "reaching_definition_verified": False,
        "branch_feasibility_verified": False,
    }


def resolve_runtime_record_field_origin(
    original: dict[str, Any], expression: str, callsite_line: int,
    read_table,
) -> dict[str, Any]:
    """Resolve only syntactically direct Record fields against original Tables.

    Handles unqualified quoted fields under TableNo, explicit Rec/XRec, and
    typed Record receivers in the exact procedure scope. No dynamic values,
    implicit WITH receivers, or unknown Record identities are guessed.
    The caller must supply a source-bound original Table resolver.
    """
    from .semantic_conditions import parse_table_metadata

    unknown = {"status": "Unknown", "runtime_value_known": False,
               "runtime_dispatch_verified": False}
    pattern = re.fullmatch(
        r'\s*(?:(?P<receiver>[A-Za-z_][\w@]*)\s*\.\s*)?'
        r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][\w@]*)\s*',
        expression,
    )
    if not pattern:
        return {**unknown, "reason": "not_a_direct_record_field_expression"}
    receiver = pattern.group("receiver")
    literal = pattern.group("field")
    # A bare identifier can be a local/global variable. Do not relabel it
    # as a Record field merely because a Table field has the same name.
    if receiver is None and not literal.startswith('"'):
        return {**unknown, "reason": "unqualified_identifier_ambiguous"}
    field_name = literal[1:-1].replace('""', '"') if literal.startswith('"') else literal

    parsed = original.get("parsed")
    block = original.get("object_text", "")
    if parsed is None:
        parsed, block = _object(block, original.get("source_file", "<memory>"))
    table_number = None
    confidence = "original_record_declaration"
    if not receiver or receiver.casefold() in {"rec", "xrec"}:
        found = re.search(r"\bTableNo\s*=\s*(\d+)", block, re.I)
        if found:
            table_number = int(found.group(1))
            confidence = "original_object_TableNo"
        else:
            return {**unknown, "reason": "implicit_record_type_unresolved"}
    else:
        types = _record_types(parsed, block, callsite_line)
        typed = types.get(receiver.casefold())
        match = re.fullmatch(r"(?:Record|Table)\s+(\d+)", typed or "", re.I)
        if not match:
            return {**unknown, "reason": "receiver_record_type_unresolved"}
        table_number = int(match.group(1))
    try:
        table = read_table(f"Table {table_number}")
        metadata = parse_table_metadata(
            table["object_text"], table["source_file"])
        fields = [
            entry for name, entry in metadata["fields"].items()
            if name.strip().strip('"').casefold() == field_name.casefold()
        ]
        if len(fields) != 1:
            return {**unknown, "reason": (
                "field_not_found_in_original_table" if not fields
                else "ambiguous_original_table_field")}
        field = fields[0]
        return {
            "status": "Possible",
            "source": ("TableNo_Rec_field_candidate"
                       if receiver is None else
                       "original_table_record_field_candidate"),
            "record_receiver": receiver or "implicit_Rec",
            "record_type_source": confidence,
            "table_id": metadata["table_id"],
            "field_id": field["id"],
            "field_name": field["name"],
            "field_data_type": field["data_type"],
            "source_file": table["source_file"],
            "source_sha256": table["source_sha256"],
            "source_line": int(table.get("object_line_start", 1))
                           + int(field["line"]) - 1,
            "runtime_value_known": False,
            "runtime_dispatch_verified": False,
            "lexical_WITH_scope_verified": bool(receiver),
            "no_runtime_execution_inferred": True,
        }
    except (ValueError, KeyError, TypeError, OSError, FileNotFoundError):
        return {**unknown, "reason": "original_table_source_unavailable"}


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
        guard_site = {"line": site_line}
        if len(active) == 1:
            from .interprocedural import _annotate_callsite_cfg_guards
            _annotate_callsite_cfg_guards(active[0], [guard_site])
        else:
            guard_site.update({
                "caller_cfg_guards": [],
                "caller_cfg_guard_status": "unresolved_trigger_cfg_scope",
                "caller_execution_verified": False,
            })
        sites.append({
            "caller_cfg_guards": guard_site["caller_cfg_guards"],
            "caller_cfg_guard_status": guard_site["caller_cfg_guard_status"],
            "caller_execution_verified": False,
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

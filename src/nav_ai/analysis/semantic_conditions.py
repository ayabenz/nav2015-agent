"""Resolve C/AL record-field references in control-flow predicates.

Resolution is static and evidence-based: a variable must have a declared Record
type and the referenced field must exist in the supplied Table export.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .condition_expression import normalize_condition_expression

_VAR_RE = re.compile(
    r'^\s*(?:"(?P<quoted>[^"]+)"|(?P<plain>[A-Za-z_][A-Za-z0-9_]*))'
    r'(?:@\d+)?\s*:\s*Record\s+(?P<table_id>\d+)\s*;\s*$',
    re.I,
)
_FIELD_RE = re.compile(
    r'^\s*\{\s*(?P<id>\d+)\s*;\s*;\s*(?P<name>[^;]+?)\s*;\s*(?P<type>[^;}]+?)\s*(?:;|\}|$)',
    re.I,
)
_ACCESS_RE = re.compile(
    r'(?<!["A-Za-z0-9_@.])(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
    r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)',
    re.I,
)
_RECORD_METHOD_NAMES = {
    "GET", "ISEMPTY", "COUNT", "FIND", "FINDFIRST", "FINDLAST", "FINDSET",
    "FIND('-')", "CALCFIELDS", "CALCSUMS", "TESTFIELD", "FIELDERROR",
    "SETRANGE", "SETFILTER", "RESET", "SETCURRENTKEY",
}


_UNQUALIFIED_FIELD_RE = re.compile(r'(?<![\w.])"(?P<field>(?:[^"]|"")+)"', re.I)
_UNQUALIFIED_OPTION_RE = re.compile(
    r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*'
    r'(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)',
    re.I,
)


_OPTION_RE = re.compile(
    r'(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
    r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*'
    r'(?:"(?P<qualified>[^"]+)"\s*::\s*)?'
    r'(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)',
    re.I,
)


def _unquote(value: str) -> str:
    value = value.strip()
    return value[1:-1].replace('""', '"') if value.startswith('"') and value.endswith('"') else value


def parse_table_metadata(source: str, source_file: str = "<memory>") -> dict[str, Any]:
    lines = source.splitlines()
    header = next((line.strip() for line in lines if line.strip()), "")
    match = re.match(r"OBJECT\s+Table\s+(\d+)\s+(.+)$", header, re.I)
    if not match:
        raise ValueError(f"{source_file}: expected OBJECT Table header")
    fields: dict[str, dict[str, Any]] = {}
    i = 0
    while i < len(lines):
        field_match = _FIELD_RE.match(lines[i])
        if not field_match:
            i += 1
            continue
        start = i
        depth = 0
        body_lines = []
        while i < len(lines):
            line = lines[i]
            body_lines.append(line)
            depth += line.count("{") - line.count("}")
            i += 1
            if depth <= 0:
                break
        # NAV exports may close the field declaration on its first line and
        # place field properties (including OptionString) in a following block.
        if depth <= 0 and i < len(lines) and lines[i].strip() == "{":
            depth = 0
            while i < len(lines):
                line = lines[i]
                body_lines.append(line)
                depth += line.count("{") - line.count("}")
                i += 1
                if depth <= 0:
                    break
        body = "\n".join(body_lines)
        options = re.search(r"\bOptionString\s*=\s*([^;\r\n]+)", body, re.I)
        validation_line = next((
            start + offset + 1 for offset, source_line in enumerate(body_lines)
            if re.search(r"\bOnValidate\s*=", source_line, re.I)
        ), None)
        field = {
            "id": int(field_match.group("id")),
            "name": field_match.group("name").strip(),
            "data_type": field_match.group("type").strip(),
            "option_values": [x.strip() for x in options.group(1).rstrip(" }\\t").split(",")] if options else [],
            "source_file": source_file,
            "line": start + 1,
            "on_validate_declared": validation_line is not None,
            "on_validate_line": validation_line,
        }
        fields[field["name"].casefold()] = field
    keys: list[dict[str, Any]] = []
    keys_match = re.search(r"\bKEYS\s*\{(.*?)\n\s*\}", source, re.I | re.S)
    if keys_match:
        for key_match in re.finditer(
            r"\{\s*([^;{}]*)\s*;\s*([^;{}]+?)\s*;\s*([^;{}]+?)\s*;",
            keys_match.group(1),
        ):
            key_name = key_match.group(2).strip()
            key_fields = [name.strip().strip('"') for name in key_match.group(3).split(",") if name.strip()]
            keys.append({"name": key_name, "fields": key_fields})
    return {"table_id": int(match.group(1)), "table_name": match.group(2).strip(),
            "source_file": source_file, "fields": fields, "keys": keys}


def parse_source_table_id(source: str) -> int | None:
    """Read a Page/Report/XMLport SourceTable property when statically declared."""
    match = re.search(r"\bSourceTable\s*=\s*Table\s*(\d+)", source, re.I)
    return int(match.group(1)) if match else None


def parse_record_variables(source: str) -> dict[str, int]:
    """Resolve local and procedure-parameter Record declarations to Table IDs."""
    declaration = re.compile(
        r'(?:"(?P<quoted>[^"]+)"|(?P<plain>[A-Za-z_][A-Za-z0-9_]*))'
        r'(?:@\d+)?\s*:\s*(?:TEMPORARY\s+)?Record\s+(?P<table_id>\d+)',
        re.I,
    )
    result: dict[str, int] = {}
    for match in declaration.finditer(source):
        name = match.group("quoted") or match.group("plain")
        result[name.casefold()] = int(match.group("table_id"))
    return result


def resolve_record_variable_scope(
    parsed_object: dict[str, Any],
    procedure: dict[str, Any],
    declaration_source: str,
) -> dict[str, Any]:
    """Resolve Record globals plus procedure locals without scope leakage.

    Object-global symbols precede the first procedure declaration in NAV C/AL.
    Local variables and parameters shadow globals even when their types are
    not Record; unresolved symbols must never inherit a different scope.
    """
    from .parser import VAR_RE, _parse_parameters

    procedures = parsed_object.get("procedures", [])
    first_proc_line = min(
        (int(p["line_start"]) for p in procedures), default=2**31 - 1)
    globals_found: dict[str, int] = {}
    for item in parsed_object.get("variables", []):
        if int(item.get("line", 2**31 - 1)) >= first_proc_line:
            continue
        match = re.fullmatch(
            r"Record\s+(\d+)", str(item.get("data_type", "")).strip(), re.I)
        if match:
            globals_found[str(item["name"]).casefold()] = int(match.group(1))

    local_types: dict[str, str] = {}
    source_signature = next((
        line.strip() for line in declaration_source.splitlines()
        if re.match(r"^\s*(?:LOCAL\s+)?PROCEDURE\b", line, re.I)
    ), "")
    signature_parameters = _parse_parameters(source_signature)
    # Preserve source-syntax parameter scopes even when an older parser or a
    # partially resolved index did not populate parsed procedure parameters.
    parameters = procedure.get("parameters") or signature_parameters
    for parameter in parameters:
        name = str(parameter.get("name", "")).strip().casefold()
        if name:
            local_types[name] = str(parameter.get("data_type", ""))
    for line in declaration_source.splitlines():
        match = VAR_RE.match(line)
        if match:
            name = (match.group(1) or match.group(2) or "").strip().casefold()
            if name:
                local_types[name] = match.group(4).strip()

    shadowed = sorted(set(globals_found) & set(local_types))
    resolved = {
        name: table_id for name, table_id in globals_found.items()
        if name not in local_types
    }
    for name, value_type in local_types.items():
        match = re.fullmatch(r"Record\s+(\d+)", value_type.strip(), re.I)
        if match:
            resolved[name] = int(match.group(1))
    return {
        "records": resolved,
        "global_records_resolved": len(globals_found),
        "local_symbols_declared": len(local_types),
        "shadowed_record_globals": shadowed,
        "runtime_values_verified": False,
        "source_scope": "NAV_global_prefix_and_exact_procedure_signature",
    }


def resolve_condition(
    expression: str,
    variables: dict[str, int],
    tables: dict[int, dict[str, Any]],
    default_table_id: int | None = None,
    default_record_name: str = "Rec",
) -> dict[str, Any]:
    """Resolve qualified Record.Field references and Option members."""
    refs: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    # Hide unqualified quoted identifiers from the Record.Field scanner so
    # dotted Table field names (for example "Gen. Bus. Posting Group") are
    # not misread as variable.member expressions.
    qualified_expression = _UNQUALIFIED_FIELD_RE.sub(" ", expression)
    for match in _ACCESS_RE.finditer(qualified_expression):
        var_name = match.group("var")
        field_name = _unquote(match.group("field")).strip()
        # C/AL Record methods can look syntactically like Record.Field access.
        # Do not try to resolve method names as Table fields.
        if (qualified_expression[match.end():].lstrip().startswith("(")
                or field_name.upper() in _RECORD_METHOD_NAMES):
            continue
        key = (var_name.casefold(), field_name.casefold())
        if key in seen:
            continue
        seen.add(key)
        table_id = variables.get(var_name.casefold())
        record: dict[str, Any] = {"variable": var_name, "field": field_name,
                                  "resolution": "unresolved", "reason": None}
        if table_id is None:
            record["reason"] = "record_variable_not_found"
        elif table_id not in tables:
            record.update({"table_id": table_id, "reason": "table_metadata_not_found"})
        else:
            table = tables[table_id]
            field = table["fields"].get(field_name.casefold())
            record.update({"table_id": table_id, "table_name": table["table_name"],
                           "table_source": table["source_file"]})
            if field is None:
                record["reason"] = "field_not_found"
            else:
                record.update({"resolution": "resolved", "field_id": field["id"],
                               "field_type": field["data_type"],
                               "field_source": field["source_file"], "field_line": field["line"],
                               "option_values": field["option_values"]})
        refs.append(record)

    # Page/Report current-record fields are commonly unqualified in C/AL.
    # Resolve only quoted identifiers against an explicitly declared SourceTable.
    if default_table_id is not None and default_table_id in tables:
        default_table = tables[default_table_id]
        for match in _UNQUALIFIED_FIELD_RE.finditer(expression):
            prefix = expression[:match.start()].rstrip()
            if prefix.endswith("::"):
                continue
            field_name = _unquote(match.group("field")).strip()
            key = (default_record_name.casefold(), field_name.casefold())
            if key in seen:
                continue
            field = default_table["fields"].get(field_name.casefold())
            if field is None:
                continue
            seen.add(key)
            refs.append({
                "variable": default_record_name,
                "field": field_name,
                "resolution": "resolved",
                "reason": None,
                "table_id": default_table_id,
                "table_name": default_table["table_name"],
                "table_source": default_table["source_file"],
                "field_id": field["id"],
                "field_type": field["data_type"],
                "field_source": field["source_file"],
                "field_line": field["line"],
                "option_values": field["option_values"],
                "implicit_source_table": default_record_name == "Rec",
                "implicit_with_receiver": default_record_name != "Rec",
            })

    options = []
    for match in _OPTION_RE.finditer(expression):
        variable = match.group("var")
        field_name = _unquote(match.group("field")).strip()
        option = _unquote(match.group("option")).strip()
        resolved = next((r for r in refs if r["variable"].casefold() == variable.casefold()
                         and r["field"].casefold() == field_name.casefold()), None)
        if resolved and resolved["resolution"] == "resolved":
            allowed = resolved.get("option_values", [])
            options.append({"variable": variable, "field": field_name, "option": option,
                            "resolution": "resolved" if option.casefold() in {v.casefold() for v in allowed} else "unverified",
                            "allowed_values": allowed})
        else:
            options.append({"variable": variable, "field": field_name, "option": option,
                            "resolution": "unresolved", "reason": "field_reference_unresolved"})
    if default_table_id is not None and default_table_id in tables:
        for match in _UNQUALIFIED_OPTION_RE.finditer(expression):
            prefix = expression[:match.start()].rstrip()
            if prefix.endswith("."):
                continue
            field_name = _unquote(match.group("field")).strip()
            option = _unquote(match.group("option")).strip()
            field = tables[default_table_id]["fields"].get(field_name.casefold())
            if field is None:
                continue
            allowed = field.get("option_values", [])
            options.append({
                "variable": default_record_name,
                "field": field_name,
                "option": option,
                "resolution": "resolved" if option.casefold() in {v.casefold() for v in allowed} else "unverified",
                "allowed_values": allowed,
                "implicit_source_table": default_record_name == "Rec",
                "implicit_with_receiver": default_record_name != "Rec",
            })
    return {"expression": expression, "field_references": refs, "option_members": options}


def _describe_operand(expression: str, variables: dict[str, int],
                       tables: dict[int, dict[str, Any]],
                       default_table_id: int | None = None,
                       default_record_name: str = "Rec") -> dict[str, Any]:
    resolved = resolve_condition(expression, variables, tables, default_table_id,
                                 default_record_name=default_record_name)
    if resolved["option_members"]:
        option = resolved["option_members"][0]
        return {
            "kind": "option_member",
            "source": expression,
            "field": option["field"],
            "option": option["option"],
            "resolution": option["resolution"],
            "allowed_values": option.get("allowed_values", []),
        }
    if resolved["field_references"]:
        field = resolved["field_references"][0]
        return {
            "kind": "field_reference",
            "source": expression,
            "variable": field["variable"],
            "table_id": field.get("table_id"),
            "table_name": field.get("table_name"),
            "field_id": field.get("field_id"),
            "field": field["field"],
            "data_type": field.get("field_type"),
            "resolution": field["resolution"],
            "reason": field.get("reason"),
        }
    stripped = expression.strip()
    if len(stripped) >= 2 and stripped[0] == "'" and stripped[-1] == "'":
        kind = "string_literal"
    elif re.fullmatch(r"-?\d+(?:\.\d+)?", stripped):
        kind = "numeric_literal"
    elif stripped.upper() in {"TRUE", "FALSE"}:
        kind = "boolean_literal"
    else:
        kind = "raw_expression"
    return {"kind": kind, "source": expression}


def describe_normalized_condition(tree: dict[str, Any], variables: dict[str, int],
                                  tables: dict[int, dict[str, Any]],
                                  default_table_id: int | None = None,
                                  default_record_name: str = "Rec") -> dict[str, Any]:
    """Annotate normalized expression nodes with evidence-backed operand descriptions."""
    kind = tree.get("type")
    if kind == "operand":
        return _describe_operand(str(tree.get("value", "")), variables, tables, default_table_id, default_record_name)
    if kind == "comparison":
        left = _describe_operand(str(tree.get("left", "")), variables, tables, default_table_id, default_record_name)
        if "values" in tree:
            right = [_describe_operand(str(value), variables, tables, default_table_id, default_record_name) for value in tree["values"]]
        else:
            right = _describe_operand(str(tree.get("right", "")), variables, tables, default_table_id, default_record_name)
        return {
            "type": "comparison",
            "operator": tree.get("operator"),
            "left": left,
            "right": right,
            "evaluated": False,
        }
    if kind == "boolean":
        return {
            "type": "boolean",
            "operator": tree.get("operator"),
            "operands": [describe_normalized_condition(child, variables, tables, default_table_id, default_record_name)
                         for child in tree.get("operands", [])],
            "evaluated": False,
        }
    if kind == "not":
        return {
            "type": "not",
            "operand": describe_normalized_condition(tree.get("operand", {}), variables, tables, default_table_id, default_record_name),
            "evaluated": False,
        }
    return {"type": "unresolved", "source": tree, "evaluated": False}


def enrich_control_flow(node: Any, variables: dict[str, int],
                        tables: dict[int, dict[str, Any]],
                        default_table_id: int | None = None,
                        default_record_name: str = "Rec") -> None:
    """Resolve source fields in the correct lexical Record/WITH scope."""
    if isinstance(node, list):
        for child in node:
            enrich_control_flow(child, variables, tables,
                                default_table_id, default_record_name)
    elif isinstance(node, dict):
        receiver = node.get("with_record")
        if receiver is not None:
            name = str(receiver).strip()
            # Do not infer a receiver for an expression or an undeclared
            # variable; a WITH scope may shadow an enclosing SourceTable.
            if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_@]*', name) and (
                    name.casefold() in variables or (
                        name.casefold() == "rec" and default_table_id is not None)):
                default_table_id = variables.get(name.casefold(), default_table_id)
                default_record_name = name
                node["with_record_resolution"] = {
                    "status": "source_declared_record",
                    "receiver": name, "table_id": default_table_id,
                    "runtime_value_known": False,
                }
                node["with_record_resolved"] = True
            else:
                node["with_record_resolution"] = {
                    "status": "unresolved", "receiver": name,
                    "reason": "receiver_type_not_uniquely_declared",
                }
                node["with_record_resolved"] = False
                default_table_id = None
                default_record_name = "Rec"
        if node.get("type") == "if" and isinstance(node.get("condition"), str):
            node["normalized_condition"] = normalize_condition_expression(node["condition"])
            node["condition_resolution"] = resolve_condition(
                node["condition"], variables, tables, default_table_id,
                default_record_name=default_record_name)
            node["condition_explanation"] = describe_normalized_condition(
                node["normalized_condition"], variables, tables, default_table_id,
                default_record_name)
        if node.get("type") == "case" and isinstance(node.get("expression"), str):
            node["normalized_expression"] = normalize_condition_expression(node["expression"])
            node["expression_resolution"] = resolve_condition(
                node["expression"], variables, tables, default_table_id,
                default_record_name=default_record_name)
            node["expression_explanation"] = describe_normalized_condition(
                node["normalized_expression"], variables, tables, default_table_id,
                default_record_name)
        for value in node.values():
            if isinstance(value, (dict, list)):
                enrich_control_flow(value, variables, tables,
                                    default_table_id, default_record_name)


_ASSIGNMENT_OPTION_RE = re.compile(
    r'(?:(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*)?'
    r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*'
    r'(?:(?P<qualifier>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*)?'
    r'(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)',
    re.I,
)


def resolve_assignment(target: str, expression: str,
                       variables: dict[str, int],
                       tables: dict[int, dict[str, Any]]) -> dict[str, Any]:
    """Resolve a Record.Field assignment target and Option RHS against Table metadata."""
    target_refs = resolve_condition(target, variables, tables)["field_references"]
    field_ref = target_refs[0] if target_refs else None
    target_resolution = {
        "resolution": "unresolved",
        "reason": "assignment_target_not_a_resolved_record_field",
    }
    if field_ref:
        target_resolution = dict(field_ref)

    value_resolution: dict[str, Any] = {
        "kind": "symbolic_expression",
        "source": expression,
        "resolution": "unresolved",
        "reason": "assignment_value_not_a_resolved_option_member",
    }
    option_match = _ASSIGNMENT_OPTION_RE.search(expression)
    if option_match:
        option_field = _unquote(option_match.group("field")).strip()
        qualifier = _unquote(option_match.group("qualifier") or "").strip()
        option = _unquote(option_match.group("option")).strip()
        same_field = bool(field_ref and (
            option_field.casefold() == field_ref["field"].casefold()
            or qualifier.casefold() == field_ref["field"].casefold()
        ))
        if field_ref and field_ref.get("resolution") == "resolved" and same_field:
            allowed = field_ref.get("option_values", [])
            resolution = (
                "resolved" if option.casefold() in {value.casefold() for value in allowed}
                else "unverified"
            )
            value_resolution = {
                "kind": "option_member",
                "field": field_ref["field"],
                "option": option,
                "resolution": resolution,
                "allowed_values": allowed,
                "source": expression,
                "evaluated": False,
            }
        else:
            value_resolution = {
                "kind": "option_member",
                "field": option_field,
                "option": option,
                "resolution": "unresolved",
                "reason": "option_member_does_not_match_resolved_assignment_target",
                "source": expression,
                "evaluated": False,
            }
    elif field_ref and field_ref.get("resolution") == "resolved":
        value_resolution = {
            "kind": "expression",
            "source": expression,
            "resolution": "not_option_or_unresolved_expression",
            "field_type": field_ref.get("field_type"),
            "evaluated": False,
        }

    return {
        "target": target,
        "expression": expression,
        "target_resolution": target_resolution,
        "value_resolution": value_resolution,
        "evaluated": False,
    }


def enrich_assignment_flow(flow: dict[str, Any], nodes: Any,
                           variables: dict[str, int],
                           tables: dict[int, dict[str, Any]]) -> None:
    """Attach Table/Field/Option metadata to assignment events and IF contexts."""
    for event in flow.get("events", []):
        if event.get("kind") in {
            "explicit_assignment", "interprocedural_var_mutation"
        }:
            event["semantic_assignment"] = resolve_assignment(
                str(event.get("target", "")),
                str(event.get("expression", "")),
                variables, tables,
            )

    def walk(value: Any) -> None:
        if isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, dict):
            context = value.get("assignment_context")
            if isinstance(context, dict):
                for alternative in context.get("alternatives", []):
                    for assignment in alternative.get("known_assignments", []):
                        assignment["semantic_assignment"] = resolve_assignment(
                            str(assignment.get("target", "")),
                            str(assignment.get("expression", "")),
                            variables, tables,
                        )
            for child in value.values():
                if isinstance(child, (dict, list)):
                    walk(child)

    walk(nodes)


def load_table_sources(paths: list[str | Path]) -> dict[int, dict[str, Any]]:
    tables = {}
    for path_value in paths:
        path = Path(path_value)
        table = parse_table_metadata(path.read_text(encoding="utf-8-sig", errors="replace"), str(path))
        tables[table["table_id"]] = table
    return tables

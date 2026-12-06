"""Static lineage from Record filters to fields on another Record variable.

Only direct, explicit field-to-field assignments in SETRANGE (or the exact
single-placeholder SETFILTER form) are linked. This module does not infer
TableRelation metadata or execute filters.
"""
from __future__ import annotations

import re
from copy import deepcopy
from typing import Any

_SOURCE_FIELD = re.compile(
    r'^(?P<variable>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
    r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)$'
)


def _field_reference(expression: str) -> tuple[str, str] | None:
    match = _SOURCE_FIELD.fullmatch(expression.strip())
    if not match:
        return None
    field = match.group("field").strip()
    if field.startswith('"') and field.endswith('"'):
        field = field[1:-1].replace('""', '"')
    return match.group("variable"), field.strip()


def _resolved_source_expression(value: Any) -> str | None:
    """Find a direct Record.Field expression through supported alias provenance."""
    if not isinstance(value, dict):
        return None
    expression = str(value.get("expression", "")).strip()
    if _field_reference(expression):
        return expression
    assignment = value.get("assignment")
    if isinstance(assignment, dict):
        candidate = str(assignment.get("expression", "")).strip()
        if _field_reference(candidate):
            return candidate
    return _resolved_source_expression(value.get("upstream"))


def annotate_record_lookup_lineage(
    filter_analysis: dict[str, Any],
    variables: dict[str, int],
) -> None:
    """Attach proven source-field references to target lookup filter requirements."""
    normalized_variables = {str(name).casefold(): int(table_id)
                            for name, table_id in variables.items()}
    for lookup in filter_analysis.get("lookups", []):
        target_variable = str(lookup.get("record_variable", ""))
        target_key = target_variable.casefold()
        requirements = []
        for active_filter in lookup.get("active_filters", []):
            operation = str(active_filter.get("operation", "")).upper()
            arguments = [str(value).strip() for value in active_filter.get("arguments", [])]
            source_expression = None
            if operation == "SETRANGE" and len(arguments) == 1:
                source_expression = arguments[0]
            elif (operation == "SETFILTER" and len(arguments) == 2
                  and arguments[0].strip("'") == "%1"):
                source_expression = arguments[1]
            if source_expression is None:
                continue
            reference = _field_reference(source_expression)
            if reference is None:
                resolutions = active_filter.get("argument_value_resolution", [])
                argument_index = 0 if operation == "SETRANGE" else 1
                resolution = resolutions[argument_index] if argument_index < len(resolutions) else None
                resolved_expression = _resolved_source_expression(resolution)
                reference = _field_reference(resolved_expression) if resolved_expression else None
            if reference is None:
                continue
            source_variable, source_field = reference
            source_key = source_variable.casefold()
            if source_key not in normalized_variables or source_key == target_key:
                continue
            requirements.append({
                "target_variable": target_variable,
                "target_table_id": normalized_variables.get(target_key),
                "target_field": active_filter.get("field"),
                "source_variable": source_variable,
                "source_table_id": normalized_variables[source_key],
                "source_field": source_field,
                "filter_operation": operation,
                "filter_line": active_filter.get("line"),
                "lookup_line": lookup.get("line"),
                "path_conditions": lookup.get("path_conditions", []),
                "status": "explicit_field_reference",
                "value_available_only_after_source_record_snapshot": True,
                "runtime_evaluated": False,
            })
        lookup["field_to_field_lineage"] = requirements
        lookup["lookup_lineage_status"] = (
            "explicit_source_fields_found" if requirements else "no_proven_field_reference"
        )
    filter_analysis["lookup_lineage"] = {
        "analysis": "explicit_record_filter_field_lineage",
        "runtime_evaluated": False,
        "limitations": [
            "Only direct qualified Record.Field expressions in SETRANGE and exact SETFILTER('%1', Record.Field) are linked.",
            "The source Record must have a declared Record table mapping.",
            "This identifies a source field for a later snapshot; it does not fetch rows or prove lookup success.",
            "No relationship is inferred from matching field names, TableRelation metadata, SQL schema, or runtime state.",
            "Branch paths remain static alternatives and are not evaluated.",
        ],
    }


def build_lookup_where_from_snapshot(
    lookup: dict[str, Any],
    snapshot: dict[str, Any],
) -> dict[str, Any]:
    """Build target WHERE values only from present, non-null source snapshot fields."""
    lineage = lookup.get("field_to_field_lineage", [])
    if not lineage:
        return {"status": "no_proven_field_reference", "where": {}, "runtime_evaluated": False}
    where: dict[str, Any] = {}
    normalized_fields: dict[str, str] = {}
    for item in lineage:
        source_variable = str(item.get("source_variable", ""))
        source_field = str(item.get("source_field", ""))
        source_record = snapshot.get(source_variable)
        if not isinstance(source_record, dict):
            return {
                "status": "missing_source_record",
                "missing": f"{source_variable}.{source_field}",
                "where": {},
                "runtime_evaluated": False,
            }
        actual_field = next(
            (name for name in source_record if str(name).casefold() == source_field.casefold()),
            None,
        )
        if actual_field is None or source_record[actual_field] is None:
            return {
                "status": "missing_source_field_value",
                "missing": f"{source_variable}.{source_field}",
                "where": {},
                "runtime_evaluated": False,
            }
        target_field = str(item.get("target_field", "")).strip()
        if not target_field:
            return {"status": "invalid_target_field", "where": {}, "runtime_evaluated": False}
        target_key = target_field.casefold()
        if target_key in normalized_fields:
            prior_field = normalized_fields[target_key]
            if where[prior_field] != source_record[actual_field]:
                return {
                    "status": "ambiguous_conflicting_values",
                    "target_field": target_field,
                    "where": {},
                    "runtime_evaluated": False,
                }
            continue
        normalized_fields[target_key] = target_field
        where[target_field] = source_record[actual_field]
    first = lineage[0]
    return {
        "status": "ready_for_select",
        "target_variable": first.get("target_variable"),
        "target_table_id": first.get("target_table_id"),
        "where": where,
        "source": "supplied_record_snapshot",
        "runtime_evaluated": False,
        "meaning": "parameter values derived from explicit source-field lineage; target row existence and uniqueness remain unverified",
    }



def build_graph_lookup_select_plans(
    filter_analysis: dict[str, Any],
    source_snapshot: dict[str, Any],
) -> dict[str, Any]:
    """Prepare caller-side target SELECT predicates from graph-propagated lookup lineage.

    This consumes a caller snapshot keyed by caller Record variable. It does not
    execute SQL or claim that the target row exists. Every graph call site is
    kept as a separate alternative.
    """
    plans: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    for edge in filter_analysis.get("edges", []):
        for call_line, lookups in edge.get("caller_lookup_effect_map", {}).items():
            for lookup in lookups:
                where_result = build_lookup_where_from_snapshot(lookup, source_snapshot)
                item = {
                    "caller": edge.get("graph_caller"),
                    "callee": edge.get("graph_callee"),
                    "call_site_line": lookup.get("call_site_line", call_line),
                    "lookup_line": lookup.get("callee_line"),
                    "operation": lookup.get("operation"),
                    "target_variable": lookup.get("record_variable"),
                    "target_table_id": (
                        lookup.get("field_to_field_lineage", [{}])[0].get("target_table_id")
                        if lookup.get("field_to_field_lineage") else None
                    ),
                    "where": where_result.get("where", {}),
                    "status": where_result.get("status", "unknown"),
                    "result": "unknown_static",
                    "runtime_evaluated": False,
                }
                if where_result.get("status") == "ready_for_select":
                    plans.append(item)
                else:
                    item["missing"] = where_result.get("missing")
                    unresolved.append(item)
    return {
        "analysis": "graph_lookup_select_predicate_preparation",
        "plans": plans,
        "unresolved": unresolved,
        "plan_count": len(plans),
        "unresolved_count": len(unresolved),
        "runtime_evaluated": False,
        "limitations": [
            "Only explicit field-to-field lineage and caller snapshot values are used.",
            "A plan is a WHERE predicate proposal, not an executed SQL query.",
            "Physical SQL table mapping, SQL schema, target field metadata and selected columns remain caller-supplied.",
            "No target row existence, uniqueness, NAV call execution or transaction state is inferred.",
        ],
    }


def remap_record_lookup_lineage_through_call(
    lookups: list[dict[str, Any]],
    binding: dict[str, Any],
) -> list[dict[str, Any]]:
    """Remap callee Record parameter names to proven caller Record arguments.

    Only direct variable arguments with an exact Record table-type match are
    accepted. Expressions, missing arguments and mismatched Record types are
    left unresolved. This maps symbolic field provenance; it does not transfer
    runtime record contents or prove that the call executed.
    """
    simple_name = re.compile(r'^(?:"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)$')
    remapped: list[dict[str, Any]] = []
    for site in binding.get("call_sites", []):
        aliases: dict[str, str] = {}
        for argument in site.get("arguments", []):
            if argument.get("binding_kind") != "record_variable":
                continue
            if argument.get("type_match") is not True:
                continue
            formal = str(argument.get("parameter", "")).strip()
            actual = str(argument.get("argument", "")).strip()
            if not formal or not simple_name.fullmatch(actual):
                continue
            aliases[formal.casefold()] = actual.strip('"')

        for lookup in lookups:
            mapped = deepcopy(lookup)
            target = str(mapped.get("record_variable", "")).casefold()
            if target in aliases:
                mapped["record_variable"] = aliases[target]
            lineage_items = mapped.get("field_to_field_lineage", [])
            for item in lineage_items:
                target_name = str(item.get("target_variable", "")).casefold()
                source_name = str(item.get("source_variable", "")).casefold()
                if target_name in aliases:
                    item["target_variable"] = aliases[target_name]
                elif target_name:
                    # A local callee Record is valid, but formal-looking
                    # unresolved names cannot safely be mapped to caller state.
                    pass
                if source_name in aliases:
                    item["source_variable"] = aliases[source_name]
                elif source_name and source_name not in {
                    str(x.get("record_variable", "")).casefold() for x in lookups
                }:
                    # Keep local Record variables as local symbolic sources.
                    pass
            mapped["call_site"] = {
                "caller_object": site.get("caller_object"),
                "source_file": site.get("source_file"),
                "line": site.get("line"),
                "evidence": site.get("evidence", "direct_static_call_syntax"),
            }
            mapped["lineage_propagation"] = "direct_record_argument_binding"
            mapped["runtime_evaluated"] = False
            remapped.append(mapped)
    return remapped


def analyze_interprocedural_record_lookup_lineage(
    caller_source: str,
    callee_source: str,
    callee_procedure: str,
    callee_filter_analysis: dict[str, Any],
    caller_file: str = "<caller>",
    callee_file: str = "<callee>",
) -> dict[str, Any]:
    """Bind callee lookup lineage to caller variables at direct static call sites.

    This composes the direct-call binder with the conservative lineage remapper.
    It intentionally consumes already-analyzed callee lookup records; source
    parsing, lookup extraction and caller/callee procedure discovery remain
    explicit inputs rather than guessed from graph reachability.
    """
    from .interprocedural import analyze_direct_call_bindings

    binding = analyze_direct_call_bindings(
        caller_source, callee_source, callee_procedure, caller_file, callee_file
    )
    lookups = callee_filter_analysis.get("lookups", [])
    propagated = remap_record_lookup_lineage_through_call(lookups, binding)
    return {
        "analysis": "interprocedural_record_lookup_lineage",
        "callee": binding.get("callee"),
        "call_sites": binding.get("call_sites", []),
        "propagated_lookups": propagated,
        "call_site_count": len(binding.get("call_sites", [])),
        "propagated_lookup_count": len(propagated),
        "runtime_evaluated": False,
        "limitations": [
            "Only direct receiver.Procedure(...) call syntax is bound.",
            "Caller and callee source exports and the exact callee procedure are explicit inputs.",
            "Callee lookup analysis must already be produced by the intraprocedural analyzer.",
            "This maps symbolic Record variable names; it does not transfer SQL row values or prove call execution.",
            "Multiple call sites produce separate alternatives; no call-path execution order is inferred.",
        ],
    }

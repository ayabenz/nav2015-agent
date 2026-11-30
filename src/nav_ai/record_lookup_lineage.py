"""Static lineage from Record filters to fields on another Record variable.

Only direct, explicit field-to-field assignments in SETRANGE (or the exact
single-placeholder SETFILTER form) are linked. This module does not infer
TableRelation metadata or execute filters.
"""
from __future__ import annotations

import re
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

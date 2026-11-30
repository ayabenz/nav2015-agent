"""Evidence-oriented Markdown reports for traced NAV business processes."""
from __future__ import annotations

from pathlib import Path
from typing import Any
import json
import re


def _cell(value: Any) -> str:
    return str(value if value is not None else "").replace("|", "\\|").replace("\\n", " ")


def _source_reference(flow: dict[str, Any], effect: dict[str, Any]) -> str:
    source = effect.get("source", "").strip()
    line_start = effect.get("line_start")
    line_end = effect.get("line_end")
    source_info = flow.get("source", {})
    label = source_info.get("source_label") or source_info.get("source_path") or "source unavailable"
    if line_start is not None:
        line = str(line_start) if line_end in (None, line_start) else f"{line_start}-{line_end}"
        return f"`{label}:{line}` — `{source}`" if source else f"`{label}:{line}`"
    return f"`{label}` — `{source}`" if source else f"`{label}`"


def _walk_condition_nodes(value: Any):
    if isinstance(value, list):
        for child in value:
            yield from _walk_condition_nodes(child)
    elif isinstance(value, dict):
        if value.get("type") in {"if", "case"}:
            yield value
        for child in value.values():
            if isinstance(child, (dict, list)):
                yield from _walk_condition_nodes(child)


def _render_condition_lineage(procedure: dict[str, Any]) -> list[str]:
    """Render source-backed condition operands and symbolic assignment provenance."""
    analysis = procedure.get("condition_analysis", {})
    if analysis.get("status") != "analyzed":
        return []
    nodes = list(_walk_condition_nodes(analysis.get("nodes", [])))
    if not nodes:
        return []
    source = procedure.get("source", {})
    source_label = source.get("source_label") or source.get("source_path") or "source unavailable"
    lines = [f"### {procedure.get('node', 'Unknown procedure')}", ""]
    for node in nodes:
        kind = node.get("type")
        expression = node.get("condition") if kind == "if" else node.get("expression")
        span = node.get("condition_span" if kind == "if" else "expression_span", {})
        line_no = span.get("line_start", node.get("line_start"))
        label = "IF" if kind == "if" else "CASE"
        lines.append(f"**{label} condition:** `{_cell(expression)}`")
        if line_no is not None:
            lines.append(f"- Source: `{source_label}:{line_no}`")

        resolution_key = "condition_resolution" if kind == "if" else "expression_resolution"
        resolution = node.get(resolution_key, {})
        refs = resolution.get("field_references", [])
        if refs:
            lines.append("- Table field references:")
            for ref in refs:
                if ref.get("resolution") == "resolved":
                    lines.append(
                        f"  - `{_cell(ref.get('variable'))}` → "
                        f"Table {ref.get('table_id')} ({_cell(ref.get('table_name'))})."
                        f"`{_cell(ref.get('field'))}` "
                        f"[Field {ref.get('field_id')}, {_cell(ref.get('field_type'))}]"
                    )
                else:
                    lines.append(
                        f"  - `{_cell(ref.get('variable'))}."
                        f"{_cell(ref.get('field'))}`: unresolved "
                        f"({_cell(ref.get('reason'))})"
                    )
        options = resolution.get("option_members", [])
        for option in options:
            allowed = ", ".join(option.get("allowed_values", []))
            lines.append(
                f"- Option member: `{_cell(option.get('field'))}::"
                f"{_cell(option.get('option'))}` — "
                f"{_cell(option.get('resolution'))}"
                + (f"; allowed values: {allowed}" if allowed else "")
            )

        context = node.get("assignment_context", {})
        alternatives = context.get("alternatives", [])
        if alternatives:
            lines.append(
                f"- Assignment provenance: {context.get('state', 'unknown')}; "
                "symbolic only, not evaluated"
            )
            for index, alternative in enumerate(alternatives, 1):
                path = alternative.get("path", [])
                if path:
                    path_text = " → ".join(
                        f"IF ({p.get('if')}) = {p.get('outcome')}"
                        if "if" in p else f"CASE {p.get('case')}"
                        for p in path
                    )
                    lines.append(f"  - Incoming path {index}: {path_text}")
                assignments = alternative.get("known_assignments", [])
                if assignments:
                    for assignment in assignments:
                        lines.append(
                            f"    - `{_cell(assignment.get('target'))}` := "
                            f"`{_cell(assignment.get('expression'))}` "
                            f"(source line {assignment.get('line')})"
                        )
                        for dependency in assignment.get("dependency_chain", []):
                            if dependency.get("state") == "resolved":
                                upstream = dependency.get("assignment", {})
                                lines.append(
                                    f"      - Depends on `{_cell(dependency.get('reference'))}` "
                                    f"assigned `{_cell(upstream.get('expression'))}` "
                                    f"at line {upstream.get('line')}"
                                )
                            elif dependency.get("state") == "unresolved":
                                lines.append(
                                    f"      - Upstream `{_cell(dependency.get('reference'))}` "
                                    "has no tracked assignment on this path"
                                )
                            elif dependency.get("state") == "cycle":
                                lines.append("      - Assignment dependency cycle detected")
                unresolved = alternative.get("unresolved_references", [])
                if unresolved:
                    lines.append(
                        "    - Unresolved incoming values: "
                        + ", ".join(f"`{_cell(x)}`" for x in unresolved)
                    )
        else:
            lines.append("- Assignment provenance: no tracked prior explicit assignment found.")
        lines.append("- Runtime value/result: UNKNOWN (no runtime snapshot supplied).")
        lines.append("")
    return lines


def render_business_process_markdown(trace: dict[str, Any]) -> str:
    """Render a trace result as a navigable, evidence-qualified process report."""
    summary = trace.get("process_summary", {})
    lines = [
        f"# NAV Business Process: {trace.get('start', 'Unknown start')}",
        "",
        "> Static source and dependency-graph analysis. This report does not prove runtime execution,",
        "> transaction commit, or actual business outcome.",
        "",
        "## 1. Analysis scope",
        "",
        f"- Start: `{trace.get('start', 'unknown')}`",
        f"- Maximum call depth: `{trace.get('max_depth', 'unknown')}`",
        f"- Procedures discovered: `{trace.get('procedure_count', 0)}`",
        f"- CALL edges: `{trace.get('edge_count', 0)}`",
        f"- Procedures with condition analysis: `{trace.get('condition_analysis_count', 0)}`",
        f"- Table metadata loaded: `{trace.get('table_metadata_count', 0)}`",
        f"- Traversal truncated: `{bool(trace.get('truncated', False))}`",
        "",
        "## 2. Process summary",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Procedures | {summary.get('procedure_count', 0)} |",
        f"| Call edges | {summary.get('call_edge_count', 0)} |",
        f"| Tables referenced | {summary.get('table_count', 0)} |",
        f"| Unresolved call targets | {summary.get('unresolved_call_target_count', 0)} |",
    ]
    for usage, count in sorted(summary.get("table_usage_counts", {}).items()):
        lines.append(f"| Table usage {usage} | {count} |")
    for action, count in sorted(summary.get("branch_effect_counts", {}).items()):
        lines.append(f"| Source effect {action} | {count} |")
    lines += ["", "## 3. Procedure call paths", ""]
    for flow in trace.get("business_flow", []):
        lines += [
            f"### {flow.get('procedure', 'Unknown procedure')}",
            "",
            f"- Depth: {flow.get('depth', 0)}",
            f"- Call path: {' → '.join(flow.get('call_path', [])) or 'not available'}",
            f"- Object origin: {flow.get('origin', 'unknown')}",
            f"- Source resolution: {flow.get('source_status', 'unknown')}",
            f"- Condition analysis: {flow.get('condition_analysis_status', 'not requested')}",
            f"- Effects inventoried: {flow.get('effect_count', 0)}",
            "",
        ]
        usages = flow.get("table_usage", [])
        if usages:
            lines += ["**Direct table usage**", "", "| Table | Usage | Count |", "|---|---|---:|"]
            for item in usages:
                lines.append(
                    f"| {_cell(item.get('table_node') or item.get('table_name'))} "
                    f"| {_cell(item.get('usage'))} | {item.get('count', 0)} |"
                )
            lines.append("")
        effects = flow.get("effects", [])
        if effects:
            lines += ["**Source-level effects by branch**", ""]
            for effect in effects:
                branch = " → ".join(effect.get("branch_path", [])) or "Unconditional within procedure"
                lines.append(
                    f"- **{_cell(effect.get('action'))}** — {_cell(branch)} "
                    f"(certainty: `{_cell(effect.get('certainty'))}`; "
                    f"runtime executed: `{bool(effect.get('runtime_executed', False))}`)"
                )
                lines.append(f"  - Evidence: {_source_reference(flow, effect)}")
            lines.append("")
        elif flow.get("condition_analysis_status") != "analyzed":
            lines += ["No branch effects were inventoried because source/condition analysis was unavailable or not requested.", ""]
        lines.append("---")
        lines.append("")
    lines += ["## 4. Condition-to-data lineage", ""]
    lineage_count = 0
    for procedure in trace.get("procedures", []):
        rendered = _render_condition_lineage(procedure)
        if rendered:
            lines.extend(rendered)
            lineage_count += sum(1 for _ in _walk_condition_nodes(
                procedure.get("condition_analysis", {}).get("nodes", [])
            ))
    if not lineage_count:
        lines.append("No parsed IF/CASE conditions with provenance metadata were available in this trace.")
    lines += [
        "",
        "This section connects source predicates to declared Table fields and visible prior assignments. "
        "Assignments are symbolic; they are not evaluated as NAV runtime values.",
        "",
        "## 5. Aggregate table usage", "",
    ]
    aggregate = trace.get("table_usage_summary", [])
    if aggregate:
        lines += ["| Table | Usage | Count | New vs original |", "|---|---|---:|---:|"]
        for item in aggregate:
            lines.append(
                f"| {_cell(item.get('table_node'))} — {_cell(item.get('table_name'))} "
                f"| {_cell(item.get('usage'))} | {item.get('count', 0)} "
                f"| {item.get('new_vs_original', 0)} |"
            )
    else:
        lines.append("No table-usage rows were returned by the dependency graph.")
    lines += ["", "## 6. Unresolved call targets", ""]
    unresolved = trace.get("unresolved_call_targets", [])
    if unresolved:
        for item in unresolved:
            lines.append(f"- `{item.get('src')}` → `{item.get('dst')}`: {item.get('reason')}")
    else:
        lines.append("No unresolved object-level CALL targets were reported.")
    lines += ["", "## 7. Custom/standard NAV boundaries", ""]
    transitions = trace.get("origin_transitions", [])
    if transitions:
        lines += ["| Caller | Origin | Callee | Origin |",
                  "|---|---|---|---|"]
        for edge in transitions:
            lines.append(
                f"| {_cell(edge.get('src'))} | {_cell(edge.get('src_origin'))} "
                f"| {_cell(edge.get('dst'))} | {_cell(edge.get('dst_origin'))} |"
            )
        lines.append("")
        lines.append("These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.")
    else:
        lines.append("No cross-origin procedure CALL transitions were found in the traced subgraph.")
    lines += ["", "## 8. Evidence limitations", ""]
    for limitation in trace.get("semantics", {}).get("limitations", []):
        lines.append(f"- {limitation}")
    lines += [
        "- Branch-effect counts are syntactic source occurrences, not execution counts.",
        "- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.",
        "- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.",
        "- Assignment provenance reports visible symbolic assignments only; unknown calls, VAR side effects, and implicit NAV behavior may make values unresolved.",
        "",
        "## 9. Reproducibility",
        "",
        "The companion JSON file contains the full trace payload, including source-resolution status,",
        "condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.",
        "",
    ]
    return "\n".join(lines)


def write_business_process_report(trace: dict[str, Any], output: str | Path) -> tuple[Path, Path]:
    """Write Markdown report and machine-readable JSON beside one another."""
    markdown_path = Path(output)
    if markdown_path.suffix.lower() != ".md":
        markdown_path = markdown_path.with_suffix(".md")
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    json_path = markdown_path.with_suffix(".json")
    markdown_path.write_text(render_business_process_markdown(trace), encoding="utf-8")
    json_path.write_text(
        json.dumps(trace, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    return markdown_path, json_path


def default_report_name(start: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", start).strip("._-")
    return slug or "nav_business_process"

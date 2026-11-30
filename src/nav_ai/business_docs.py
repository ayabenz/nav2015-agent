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


def _short(value: Any, limit: int = 240) -> str:
    text = str(value if value is not None else "").replace("\n", " ")
    return text if len(text) <= limit else text[:limit - 1] + "…"


def _render_condition_lineage(procedure: dict[str, Any]) -> list[str]:
    """Render bounded source-backed condition operands and symbolic provenance."""
    analysis = procedure.get("condition_analysis", {})
    if analysis.get("status") != "analyzed":
        return []
    nodes = list(_walk_condition_nodes(analysis.get("nodes", [])))
    if not nodes:
        return []
    visible_nodes = nodes[:40]
    source = procedure.get("source", {})
    source_label = source.get("source_label") or source.get("source_path") or "source unavailable"
    lines = [f"### {procedure.get('node', 'Unknown procedure')}", ""]
    for node in visible_nodes:
        kind = node.get("type")
        expression = node.get("condition") if kind == "if" else node.get("expression")
        span = node.get("condition_span" if kind == "if" else "expression_span", {})
        line_no = span.get("line_start", node.get("line_start"))
        label = "IF" if kind == "if" else "CASE"
        lines.append(f"{label} condition: {_cell(_short(expression))}")
        if line_no is not None:
            lines.append(f"- Source: {source_label}:{line_no}")

        resolution_key = "condition_resolution" if kind == "if" else "expression_resolution"
        resolution = node.get(resolution_key, {})
        refs = resolution.get("field_references", [])
        if refs:
            lines.append("- Table field references:")
            for ref in refs[:8]:
                if ref.get("resolution") == "resolved":
                    lines.append(
                        f"  - {ref.get('variable')} -> Table {ref.get('table_id')} "
                        f"({ref.get('table_name')}).{ref.get('field')} "
                        f"[Field {ref.get('field_id')}, {ref.get('field_type')}]"
                    )
                else:
                    lines.append(
                        f"  - {ref.get('variable')}.{ref.get('field')}: "
                        f"unresolved ({ref.get('reason')})"
                    )
            if len(refs) > 8:
                lines.append(f"  - {len(refs) - 8} additional field references omitted.")
        options = resolution.get("option_members", [])
        for option in options[:8]:
            allowed = ", ".join(option.get("allowed_values", [])[:20])
            lines.append(
                f"- Option member: {option.get('field')}::{option.get('option')} "
                f"- {option.get('resolution')}"
                + (f"; allowed values: {allowed}" if allowed else "")
            )

        context = node.get("assignment_context", {})
        alternatives = context.get("alternatives", [])
        visible_alternatives = alternatives[:3]
        if alternatives:
            lines.append(
                f"- Assignment provenance: {context.get('state', 'unknown')}; "
                "symbolic only, not evaluated"
            )
            for index, alternative in enumerate(visible_alternatives, 1):
                path = alternative.get("path", [])
                if path:
                    path_text = " -> ".join(
                        f"IF ({_short(p.get('if'), 100)}) = {p.get('outcome')}"
                        if "if" in p else f"CASE {_short(p.get('case'), 100)}"
                        for p in path[-6:]
                    )
                    lines.append(f"  - Incoming path {index}: {path_text}")
                assignments = alternative.get("known_assignments", [])
                for assignment in assignments[:4]:
                    lines.append(
                        f"    - {_short(assignment.get('target'), 100)} := "
                        f"{_short(assignment.get('expression'))} "
                        f"(source line {assignment.get('line')})"
                    )
                    for dependency in assignment.get("dependency_chain", [])[:2]:
                        if dependency.get("state") == "resolved":
                            upstream = dependency.get("assignment", {})
                            lines.append(
                                f"      - Depends on {_short(dependency.get('reference'), 100)} "
                                f"assigned {_short(upstream.get('expression'), 160)} "
                                f"at line {upstream.get('line')}"
                            )
                        elif dependency.get("state") == "unresolved":
                            lines.append(
                                f"      - Upstream {_short(dependency.get('reference'), 100)} "
                                "has no tracked assignment on this path"
                            )
                        elif dependency.get("state") == "cycle":
                            lines.append("      - Assignment dependency cycle detected")
                if len(assignments) > 4:
                    lines.append(f"    - {len(assignments) - 4} additional assignments omitted.")
                unresolved = alternative.get("unresolved_references", [])
                if unresolved:
                    shown = unresolved[:8]
                    lines.append(
                        "    - Unresolved incoming values: "
                        + ", ".join(_short(x, 100) for x in shown)
                        + (f" (+{len(unresolved) - len(shown)} more)" if len(unresolved) > len(shown) else "")
                    )
            if len(alternatives) > len(visible_alternatives):
                lines.append(f"  - {len(alternatives) - len(visible_alternatives)} additional incoming paths omitted.")
        else:
            lines.append("- Assignment provenance: no tracked prior explicit assignment found.")
        lines.append("- Runtime value/result: UNKNOWN (no runtime snapshot supplied).")
        lines.append("")
    if len(nodes) > len(visible_nodes):
        lines.append(f"- {len(nodes) - len(visible_nodes)} additional IF/CASE nodes omitted for report size.")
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



def render_process_evidence_markdown(evidence: dict[str, Any]) -> str:
    """Render an evidence ledger without upgrading static evidence to runtime facts."""
    scope = evidence.get("scope", {})
    summary = evidence.get("summary", {})
    lines = [
        f"# NAV Process Evidence Reconstruction: {evidence.get('start', 'Unknown')}",
        "",
        "> Evidence-qualified reconstruction. Static reachability and supplied snapshots do not prove runtime execution.",
        "",
        "## Scope",
        "",
        f"- Procedures: {scope.get('procedure_count', 0)}",
        f"- Dependency graph CALL edges: {scope.get('call_edge_count', 0)}",
        f"- Procedures with supplied snapshots: {scope.get('snapshot_procedure_count', 0)}",
        f"- Traversal truncated: {scope.get('truncated', False)}",
        f"- Runtime evaluated: {evidence.get('runtime_evaluated', False)}",
        "",
        "## Condition outcomes",
        "",
        "| Outcome | Count |",
        "|---|---:|",
    ]
    for key, value in summary.get("conditions", {}).items():
        lines.append(f"| {key.upper()} | {value} |")
    lines += ["", "## Procedure evidence", ""]
    for procedure in evidence.get("procedure_ledger", []):
        lines += [
            f"### {procedure.get('procedure', 'Unknown procedure')}",
            "",
            f"- Status: {procedure.get('status', 'unknown')}",
            f"- Source: `{procedure.get('source_path') or 'unavailable'}`",
            f"- Snapshot supplied: {procedure.get('snapshot_supplied', False)}",
            "",
        ]
        for condition in procedure.get("conditions", []):
            lines.append(
                f"- IF `{_cell(_short(condition.get('expression'), 180))}` "
                f"(line {condition.get('line')}) → **{condition.get('selected_branch', 'UNKNOWN')}**"
            )
        if procedure.get("effects"):
            lines += ["", "| Source effect | Certainty | Source |", "|---|---|---|"]
            for effect in procedure["effects"][:100]:
                lines.append(
                    f"| {effect.get('action')} | {effect.get('certainty')} | "
                    f"`{_cell(_short(effect.get('source'), 120))}` |"
                )
            if len(procedure["effects"]) > 100:
                lines.append(f"| … | {len(procedure['effects']) - 100} more effects omitted | … |")
        lines.append("")
    lines += [
        "## Evidence limitations",
        "",
        "- CALL graph edges prove static reachability only; they do not prove invocation or execution order.",
        "- Snapshot-selected branches describe the supplied values, not historical runtime behavior.",
        "- Source-level writes do not prove database commit or transaction outcome.",
        "- Missing or unsupported values remain UNKNOWN; both branch possibilities are retained.",
        "- Source line ordering is not a runtime event timeline.",
        "",
    ]
    return "\n".join(lines)


def write_process_evidence_report(evidence: dict[str, Any], output: str | Path) -> tuple[Path, Path]:
    """Write Markdown and JSON process-evidence artifacts."""
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path = output_path.with_suffix(".md")
    json_path = output_path.with_suffix(".json")
    markdown_path.write_text(render_process_evidence_markdown(evidence), encoding="utf-8")
    json_path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2), encoding="utf-8")
    return markdown_path, json_path

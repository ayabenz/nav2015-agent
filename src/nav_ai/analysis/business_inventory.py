"""Automatic inventory and documentation for ranked NAV process candidates."""
from __future__ import annotations

import hashlib
import orjson


def _json_dumps(value, *, ensure_ascii=False, indent=None, sort_keys=False, default=None):
    """Serialize with orjson while preserving existing UTF-8 artifact layout."""
    options = 0
    if indent == 2:
        options |= orjson.OPT_INDENT_2
    elif indent is not None:
        raise ValueError("Only two-space JSON indentation is supported")
    if sort_keys:
        options |= orjson.OPT_SORT_KEYS
    return or_json_dumps(value, option=options, default=default).decode("utf-8")

import re
import time
from pathlib import Path
from typing import Any

from .business_docs import write_business_process_report
from .process_mapping import map_candidate_processes
from .process_classification import classify_process_candidates
from .source_discovery import build_source_catalog, trace_call_graph
from .entrypoint_intelligence import discover_source_entrypoints
from .entrypoint_tracing import trace_entrypoint_graph
from .entrypoint_bodies import discover_entrypoint_bodies
from .entrypoint_call_mapping import map_entrypoint_calls
from .entrypoint_extended import discover_extended_entrypoints, map_job_queue_snapshot
from .object_coverage import build_object_entrypoint_coverage
from .invocation_graph import build_invocation_graph, summarize_invocation_coverage
from .parser import parse_nav_text
from .global_analysis_parallel import build_parallel_entrypoint_evidence


def _matches_global_analysis_fingerprint(manifest: dict[str, Any], expected: str) -> bool:
    """Compare the artifact key, not the source-only fingerprint."""
    actual = manifest.get("global_analysis_fingerprint", manifest.get("source_fingerprint"))
    return actual == expected


def _slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._-") or "nav_process"



def _write_object_structure_report(
    candidate: dict[str, Any],
    source_catalog: dict[tuple[str, int], list[dict[str, Any]]],
    output_dir: Path,
) -> dict[str, Any] | None:
    """Write an exact-source structural inventory when no executable trace is available."""
    node = str(candidate["object"])
    try:
        object_type, object_id = node.rsplit(" ", 1)
        matches = source_catalog.get((object_type.casefold(), int(object_id)), [])
    except (ValueError, TypeError):
        return None
    if len(matches) != 1:
        return None
    source = matches[0]
    try:
        parsed = parse_nav_text(source["raw_block"], source["source_path"])
    except (ValueError, KeyError):
        return None

    counts = {
        "property_count": len(parsed.get("properties", {})),
        "field_count": len(parsed.get("fields", [])),
        "key_count": len(parsed.get("keys", [])),
        "control_count": len(parsed.get("controls", [])),
        "action_count": len(parsed.get("actions", [])),
        "trigger_declaration_count": len(parsed.get("triggers", [])),
        "variable_count": len(parsed.get("variables", [])),
        "procedure_count": len(parsed.get("procedures", [])),
        "dependency_count": len(parsed.get("dependencies", [])),
        "section_count": len(parsed.get("sections", {})),
    }
    executable_declarations = (
        counts["action_count"] + counts["trigger_declaration_count"]
        + counts["procedure_count"]
    )
    evidence_class = "structural_source_evidence" if executable_declarations else "metadata_only"
    report = {
        "schema_version": 1,
        "analysis_kind": "object_structure",
        "evidence_class": evidence_class,
        "candidate": {
            "object": node, "name": parsed["object"].get("name"),
            "origin": candidate.get("origin"),
        },
        "source": {
            "path": source.get("source_path"), "label": source.get("source_label"),
            "object_line_offset": source.get("object_line_offset", 0),
            "sha256": parsed.get("source", {}).get("sha256"),
        },
        "summary": counts,
        "object": parsed["object"],
        "sections": parsed.get("sections", {}),
        "properties": parsed.get("properties", {}),
        "fields": parsed.get("fields", []),
        "keys": parsed.get("keys", []),
        "controls": parsed.get("controls", []),
        "actions": parsed.get("actions", []),
        "trigger_declarations": parsed.get("triggers", []),
        "variables": parsed.get("variables", []),
        "procedures": parsed.get("procedures", []),
        "dependencies": parsed.get("dependencies", []),
        "semantics": {
            "runtime_invoked": False, "runtime_executed": False,
            "business_process_confirmed": False,
            "meaning": "Exact-source NAV object structure was parsed. This is metadata/structural evidence, not proof of an executed business process.",
            "limitations": [
                "Trigger declarations are not proof that NAV invoked those triggers.",
                "A declaration without an extracted body is not interpreted as executable behavior.",
                "Object properties, fields, controls and dependencies do not establish runtime workflow order.",
                "No branch outcome or runtime field value is inferred.",
            ],
        },
    }
    lines = [
        f"# NAV Object Structure Inventory: {node}", "",
        "> Exact-source structural inventory. This is not a confirmed business-process trace.", "",
        "## Source provenance", "",
        f"- Source: {source.get('source_label') or source.get('source_path')}",
        f"- Evidence class: {evidence_class}",
        f"- Object name: {parsed['object'].get('name') or 'unknown'}",
        "", "## Structural summary", "",
        "| Element | Count |", "|---|---:|",
    ]
    lines.extend(f"| {name.replace('_', ' ').title()} | {count} |" for name, count in counts.items())
    for title, key in (
        ("Properties", "properties"), ("Fields", "fields"), ("Keys", "keys"),
        ("Controls", "controls"), ("Actions", "actions"),
        ("Trigger declarations", "triggers"), ("Variables", "variables"),
        ("Procedures", "procedures"), ("Object dependencies", "dependencies"),
    ):
        values = parsed.get(key, {})
        if isinstance(values, dict):
            entries = [f"- {name}: {value}" for name, value in values.items()]
        else:
            entries = [f"- {_json_dumps(value, ensure_ascii=False, sort_keys=True)}" for value in values]
        lines += ["", f"## {title}", ""]
        lines.extend(entries or ["- None extracted"])
    lines += [
        "", "## Interpretation limits", "",
        "- Static declarations do not prove invocation or runtime execution.",
        "- No business-process sequence is asserted from object structure alone.",
        "- Branch outcomes and field values are not evaluated.", "",
    ]
    slug = _slug(node)
    (output_dir / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (output_dir / f"{slug}.json").write_text(
        _json_dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report

def _write_ui_navigation_report(candidate: dict[str, Any], entries: list[dict[str, Any]], output_dir: Path) -> dict[str, Any]:
    """Write a source-backed report for candidates whose evidence is UI navigation, not CALL procedures."""
    node = str(candidate["object"])
    declarations = [
        item for item in entries
        if str(item.get("object", "")).casefold() == node.casefold()
        and item.get("entry_kind") == "object_launch_property"
    ]
    declarations.sort(key=lambda item: (
        int(item.get("line", 0)), str(item.get("target", "")).casefold()
    ))
    targets = sorted({str(item.get("target")) for item in declarations if item.get("target")})
    report = {
        "schema_version": 1,
        "analysis_kind": "ui_navigation",
        "candidate": {
            "object": node,
            "name": candidate.get("name"),
            "origin": candidate.get("origin"),
        },
        "summary": {
            "launch_declaration_count": len(declarations),
            "unique_target_count": len(targets),
            "target_objects": targets,
        },
        "declarations": declarations,
        "semantics": {
            "runtime_invoked": False,
            "runtime_executed": False,
            "meaning": "Static RunObject declarations describe configured UI launch targets; they do not prove user visibility, permission, invocation, or execution.",
            "limitations": [
                "Only source-declared RunObject properties are listed; action code and runtime personalization may add other navigation paths.",
                "Target declarations do not prove the target object exists in the deployed database or is accessible to a user.",
                "No CALL/procedure trace is available for this candidate.",
            ],
        },
    }
    lines = [
        f"# NAV UI Navigation Inventory: {node}",
        "",
        "> Static source-declared navigation evidence. This report does not prove user invocation or runtime execution.",
        "",
        "## Candidate",
        "",
        f"- Object: `{node}`",
        f"- Name: {candidate.get('name') or 'unknown'}",
        f"- Origin: {candidate.get('origin') or 'unknown'}",
        "- Analysis type: UI/navigation-only; no reachable indexed procedures",
        "",
        "## Navigation declarations",
        "",
        f"- RunObject declarations: {len(declarations)}",
        f"- Unique target objects: {len(targets)}",
        "",
    ]
    if declarations:
        lines += [
            "| Target | Source | Line | Section |",
            "|---|---|---:|---|",
        ]
        for item in declarations:
            source = item.get("source_label") or item.get("source") or "source unavailable"
            lines.append(
                f"| {item.get('target', 'unknown')} | {source} | "
                f"{item.get('line', 'n/a')} | {item.get('section', 'n/a')} |"
            )
    else:
        lines.append("No RunObject declarations were found.")
    lines += [
        "",
        "## Unique targets",
        "",
    ]
    lines.extend(f"- {target}" for target in targets)
    lines += [
        "",
        "## Evidence limitations",
        "",
        "- RunObject properties are declarations, not proof that a user launched the target.",
        "- User permissions, profile configuration, visibility and runtime personalization are not evaluated.",
        "- This report is separate from CALL-graph procedure tracing because this object has no reachable indexed procedures.",
        "",
    ]
    slug = _slug(node)
    (output_dir / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (output_dir / f"{slug}.json").write_text(
        _json_dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report


def _write_entrypoint_evidence_report(
    candidate: dict[str, Any],
    entrypoint_bodies: dict[str, Any],
    entrypoint_call_mapping: dict[str, Any],
    extended_entrypoints: dict[str, Any],
    output_dir: Path,
) -> dict[str, Any] | None:
    """Write a candidate report from individual source bodies when CALL indexing is absent."""
    node = str(candidate["object"])
    same_object = lambda item: str(item.get("object", "")).casefold() == node.casefold()
    bodies = [item for item in entrypoint_bodies.get("entries", []) if same_object(item)]
    mapped = [item for item in entrypoint_call_mapping.get("entries", []) if same_object(item)]
    fields = [item for item in extended_entrypoints.get("table_field_triggers", []) if same_object(item)]
    typed = [item for item in extended_entrypoints.get("typed_variable_calls", []) if same_object(item)]
    runs = [item for item in extended_entrypoints.get("dynamic_run_targets", []) if same_object(item)]
    subscribers = [item for item in extended_entrypoints.get("event_subscribers", []) if same_object(item)]
    publishers = [item for item in extended_entrypoints.get("event_publishers", []) if same_object(item)]
    launches = [item for item in extended_entrypoints.get("job_queue_evidence", []) if same_object(item)]
    if not any((bodies, fields, typed, runs, subscribers, publishers, launches)):
        return None

    report = {
        "schema_version": 1,
        "analysis_kind": "source_entrypoint_evidence",
        "candidate": {
            "object": node, "name": candidate.get("name"),
            "origin": candidate.get("origin"),
        },
        "summary": {
            "entrypoint_body_count": len(bodies),
            "mapped_entrypoint_count": len(mapped),
            "table_field_trigger_count": len(fields),
            "typed_variable_call_count": len(typed),
            "dynamic_run_count": len(runs),
            "event_subscriber_count": len(subscribers),
            "event_publisher_count": len(publishers),
            "job_queue_evidence_count": len(launches),
        },
        "entrypoint_bodies": bodies,
        "entrypoint_call_mapping": mapped,
        "table_field_triggers": fields,
        "typed_variable_calls": typed,
        "dynamic_run_targets": runs,
        "event_subscribers": subscribers,
        "event_publishers": publishers,
        "job_queue_evidence": launches,
        "semantics": {
            "runtime_invoked": False, "runtime_executed": False,
            "meaning": "Source bodies, trigger declarations and static call mappings are evidence of possible entry points, not proof of invocation.",
            "limitations": [
                "CALL mapping is conservative and may miss typed, indirect, dynamic or event-driven calls.",
                "Table field trigger execution depends on the NAV validation/lookup path and is not proven.",
                "Branch effects are source-level possibilities; no branch is selected without supported runtime values.",
                "Job Queue source evidence does not prove a configured or executed schedule.",
            ],
        },
    }
    lines = [
        f"# NAV Source Entry-point Evidence: {node}", "",
        "> Static source evidence only. This report does not prove runtime invocation or execution.", "",
        "## Candidate", "", f"- Object: `{node}`",
        f"- Name: {candidate.get('name') or 'unknown'}",
        f"- Origin: {candidate.get('origin') or 'unknown'}",
        f"- Indexed procedures: {candidate.get('procedure_count', 0)}",
        "", "## Evidence summary", "",
        "| Evidence type | Count |", "|---|---:|",
        f"| Individual action/trigger bodies | {len(bodies)} |",
        f"| Body-to-CALL mappings | {len(mapped)} |",
        f"| Table field triggers | {len(fields)} |",
        f"| Typed object-variable calls | {len(typed)} |",
        f"| Dynamic RUN targets | {len(runs)} |",
        f"| Event subscribers / publishers | {len(subscribers)} / {len(publishers)} |",
        f"| Job Queue source evidence | {len(launches)} |",
    ]
    mapped_by_id = {str(item.get("entry_id")): item for item in mapped}
    if bodies:
        lines += ["", "## Individual entry-point bodies", ""]
        for item in bodies:
            entry_id = str(item.get("entry_id", "unknown"))
            mapping = mapped_by_id.get(entry_id, {})
            lines += [
                f"### {entry_id}", "",
                f"- Kind: {item.get('entry_kind', 'unknown')}",
                f"- Source: `{item.get('source_label') or item.get('source') or 'unknown'}:{item.get('line_start', 'n/a')}-{item.get('line_end', 'n/a')}`",
                f"- Direct static targets: {len(mapping.get('direct_targets', []))}",
            ]
            for target in mapping.get("direct_targets", []):
                lines.append(f"  - {target.get('target')} ({target.get('kind')}, {target.get('confidence')})")
            for usage in mapping.get("downstream_table_usage", []):
                lines.append(f"- Possible downstream Table usage: {usage.get('table_node')} {usage.get('usages', {})}")
    if fields:
        lines += ["", "## Table field triggers and branch effects", ""]
        for item in fields:
            meta = item.get("table_field_metadata") or {}
            lines += [
                f"### {item.get('entry_id')}", "",
                f"- Field: {item.get('field_name')} (ID {item.get('field_id')})",
                f"- Type: {meta.get('type', 'unknown')}",
                f"- Trigger: {item.get('trigger')}",
                f"- Source: `{item.get('source')}:{item.get('line_start')}-{item.get('line_end')}`",
            ]
            for effect in item.get("branch_effects", [])[:100]:
                branch = " -> ".join(effect.get("branch_path", [])) or "unconditional"
                lines.append(f"- {effect.get('action')} — {branch}; runtime executed: False")
            for branch in item.get("branch_call_mapping", [])[:100]:
                lines.append(f"- Branch calls: {branch.get('entry_id')} -> " +
                             ", ".join(x.get("target", "") for x in branch.get("direct_targets", [])))
    for section, items, label in (
        ("Typed object-variable calls", typed, "method"),
        ("Dynamic RUN targets", runs, "run_kind"),
        ("Event subscribers", subscribers, "event_name"),
        ("Event publishers", publishers, "event_name"),
        ("Job Queue source evidence", launches, "kind"),
    ):
        if items:
            lines += ["", f"## {section}", ""]
            for item in items[:200]:
                lines.append(f"- {item.get(label, 'evidence')} — source {item.get('source', 'unknown')}:{item.get('line', 'n/a')}")
    lines += [
        "", "## Interpretation", "",
        "- This report fills a source-entry-point evidence gap; it is not a validated end-to-end business process.",
        "- Conditions remain symbolic unless explicit supported values or a runtime snapshot are supplied.",
        "- Static CALL edges do not establish invocation order, UI visibility, permission, or transaction commit.",
        "",
    ]
    slug = _slug(node)
    (output_dir / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (output_dir / f"{slug}.json").write_text(_json_dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def _write_unavailable_candidate_report(
    candidate: dict[str, Any], error: str, output_dir: Path
) -> None:
    """Persist an explicit report when neither CALL nor UI navigation evidence can be traced."""
    node = str(candidate["object"])
    report = {
        "schema_version": 1,
        "analysis_kind": "unavailable",
        "candidate": {
            "object": node,
            "name": candidate.get("name"),
            "origin": candidate.get("origin"),
            "procedure_count": candidate.get("procedure_count", 0),
            "reachable_procedure_count": candidate.get("reachable_procedure_count", 0),
        },
        "status": "unavailable",
        "reason": error,
        "semantics": {
            "runtime_invoked": False,
            "runtime_executed": False,
            "meaning": "Candidate was retained for review, but no supported static trace could be generated.",
        },
    }
    lines = [
        f"# NAV Candidate Evidence Unavailable: {node}",
        "",
        "> This candidate is retained for auditability. No business process or runtime behavior is inferred.",
        "",
        "## Candidate",
        "",
        f"- Object: {node}",
        f"- Name: {candidate.get('name') or 'unknown'}",
        f"- Origin: {candidate.get('origin') or 'unknown'}",
        f"- Indexed procedures on object: {candidate.get('procedure_count', 0)}",
        f"- Reachable procedures: {candidate.get('reachable_procedure_count', 0)}",
        "",
        "## Reason",
        "",
        error,
        "",
        "## Interpretation",
        "",
        "- No CALL-graph procedure report was generated.",
        "- No source-declared RunObject navigation report was available.",
        "- This is not proof that the object is unused; runtime configuration, UI metadata, or unindexed entry points may still exist.",
        "",
    ]
    slug = _slug(node)
    (output_dir / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (output_dir / f"{slug}.json").write_text(
        _json_dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def render_inventory_markdown(inventory: dict[str, Any]) -> str:
    mapping = inventory["mapping"]
    lines = [
        "# NAV Business Process Inventory",
        "",
        "> Automatically generated from ranked object candidates, static CALL dependencies,",
        "> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed",
        "> business processes or proof of runtime execution.",
        "",
        "## Scope",
        "",
        f"- Candidates selected in this batch: {mapping['candidate_count']}",
        f"- Candidate offset: {mapping.get('offset', 0)}",
        f"- Total ranked candidates: {mapping.get('total_candidate_count', mapping['candidate_count'])}",
        f"- Candidate clusters: {mapping['cluster_count']}",
        f"- Source traces completed: {inventory['trace_success_count']}",
        f"- Source traces unavailable: {inventory['trace_failure_count']}",
        f"- CALL depth limit: {inventory['limits']['max_depth']}",
        f"- Per-candidate node limit: {inventory['limits']['max_nodes']}",
        f"- Condition analysis: {inventory['limits']['analyze_conditions']}",
        f"- Indexed objects with static entry-point evidence: {inventory.get('object_coverage', {}).get('objects_with_entrypoint_evidence', 'not available')}/{inventory.get('object_coverage', {}).get('object_count', 'not available')}",
        f"- Indexed objects without mapped entry-point evidence: {inventory.get('object_coverage', {}).get('objects_without_indexed_entrypoint_evidence', 'not available')}",
        f"- Static invocation graph: {inventory.get('invocation_graph', {}).get('edge_count', 'not available')} edges; {inventory.get('invocation_graph', {}).get('root_count', 'not available')} possible roots; {inventory.get('invocation_graph', {}).get('unresolved_count', 'not available')} unresolved references",
        "",
        "## Candidate clusters",
        "",
    ]
    if mapping["clusters"]:
        for index, cluster in enumerate(mapping["clusters"], 1):
            lines += [
                f"### Cluster {index}: {', '.join(cluster['members'])}",
                "",
                f"- Basis: `{cluster['basis']}`",
                f"- Confidence: `{cluster['confidence']}`",
                f"- Shared Table universe: {', '.join(cluster['shared_table_universe']) or 'none'}",
                "",
            ]
    else:
        lines += ["No multi-candidate clusters met the configured similarity threshold.", ""]
    lines += [
        "## Candidate inventory",
        "",
        "| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Analysis | Trace status |",
        "|---|---|---|---|---:|---:|---:|---|---|",
    ]
    traces = inventory["traces"]
    for candidate in mapping["candidates"]:
        trace = traces.get(candidate["object"], {})
        lines.append(
            f"| {candidate['object']} — {candidate.get('name') or ''} "
            f"| {candidate.get('domain_classification', {}).get('primary_domain', 'unclassified')} "
            f"({candidate.get('domain_classification', {}).get('confidence', 'unknown')}) "
            f"| {candidate.get('domain_classification', {}).get('operational_profile', {}).get('role_hint', 'undetermined')} "
            f"| {candidate['origin']} | {candidate['score']} "
            f"| {candidate.get('reachable_procedure_count', 0)} "
            f"| {len(candidate.get('table_ids', []))} "
            f"| {trace.get('analysis_kind', 'call_graph' if trace.get('status') == 'generated' else 'unavailable')} "
            f"| {trace.get('status', 'not_traced')} |"
        )
    lines += [
        "",
        "## Evidence and limitations",
        "",
        "- CALL paths are static dependency-graph edges; they are not runtime call logs.",
        "- Table footprints aggregate indexed usage from procedures reached within configured limits.",
        "- A Table shared by multiple candidates does not prove they are one business process.",
        "- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.",
        "- Each candidate has a Markdown and JSON evidence report: CALL traces, declared UI navigation, or an explicit unavailable reason.",
        "- Missing or ambiguous source exports are reported; no source object is guessed.",
        "",
        "## Reproduction",
        "",
        "See the command and limits recorded in the companion JSON inventory.",
        "",
    ]
    return "\n".join(lines)


def generate_business_process_inventory(
    graph,
    symbols,
    source_roots: list[str],
    output_dir: str | Path,
    *,
    limit: int = 100,
    offset: int = 0,
    include_standard: bool = False,
    min_similarity: float = 0.25,
    max_depth: int = 5,
    max_nodes: int = 5000,
    analyze_conditions: bool = True,
    max_interprocedural_depth: int = 2,
    job_queue_snapshot: dict[str, Any] | None = None,
    include_global_analysis: bool = True,
    global_analysis_dir: str | Path | None = None,
    global_analysis_only: bool = False,
    expected_global_fingerprint: str | None = None,
    parallel_global_analysis: bool = False,
    checkpoint_dir: str | Path | None = None,
    checkpoint_identity: str | None = None,
) -> dict[str, Any]:
    """Map candidates, trace each one, and write a complete evidence inventory."""
    if not source_roots:
        raise ValueError("At least one source root is required")
    if limit < 1 or max_nodes < 1 or max_depth < 0:
        raise ValueError("limit/max_nodes must be positive and max_depth non-negative")
    if offset < 0:
        raise ValueError("offset must be zero or greater")
    if checkpoint_dir and not checkpoint_identity:
        raise ValueError("checkpoint_identity is required when checkpoint_dir is enabled")
    output = Path(output_dir)
    objects_dir = output / "objects"
    clusters_dir = output / "clusters"
    objects_dir.mkdir(parents=True, exist_ok=True)
    clusters_dir.mkdir(parents=True, exist_ok=True)

    stage_started = time.monotonic()
    def progress(message: str) -> None:
        print(f"[inventory +{time.monotonic() - stage_started:.1f}s] {message}", flush=True)

    if include_global_analysis:
        progress("building ranked candidate catalog")
        mapping = map_candidate_processes(
            graph, limit=(100000 if global_analysis_only else limit),
            offset=(0 if global_analysis_only else offset),
            include_standard=include_standard, min_similarity=min_similarity,
            max_depth=max_depth, max_nodes_per_candidate=max_nodes,
        )
        mapping["candidates"] = classify_process_candidates(mapping["candidates"])
        if global_analysis_only:
            (output / "candidate_catalog.json").write_text(
                _json_dumps(mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
        progress(f"candidate mapping complete: {len(mapping['candidates'])} candidates")
    else:
        if global_analysis_dir is None:
            raise ValueError("Candidate-only inventory requires --global-analysis-dir")
        artifact_dir = Path(global_analysis_dir)
        manifest_path = artifact_dir / "manifest.json"
        if not manifest_path.is_file():
            raise ValueError("Global analysis artifact has no manifest.json")
        early_manifest = orjson.loads(manifest_path.read_text(encoding="utf-8"))
        if early_manifest.get("complete") is not True:
            raise ValueError("Global analysis artifact is incomplete")
        if expected_global_fingerprint and not _matches_global_analysis_fingerprint(early_manifest, expected_global_fingerprint):
            raise ValueError("Global analysis fingerprint mismatch")
        catalog_path = artifact_dir / "candidate_catalog.json"
        expected_catalog_sha = early_manifest.get("files", {}).get("candidate_catalog.json")
        if not catalog_path.is_file() or not expected_catalog_sha:
            raise ValueError("Global analysis artifact is missing candidate_catalog.json or its checksum")
        actual_catalog_sha = hashlib.sha256(catalog_path.read_bytes()).hexdigest()
        if actual_catalog_sha != expected_catalog_sha:
            raise ValueError("Global analysis candidate catalog checksum mismatch")
        catalog = orjson.loads(catalog_path.read_text(encoding="utf-8"))
        all_candidates = catalog.get("candidates", [])
        selected_candidates = all_candidates[offset:offset + limit]
        selected_nodes = {item["object"] for item in selected_candidates}
        mapping = dict(catalog)
        mapping["candidates"] = selected_candidates
        mapping["offset"] = offset
        mapping["limit"] = limit
        mapping["candidate_count"] = len(selected_candidates)
        mapping["returned_count"] = len(selected_candidates)
        mapping["total_candidate_count"] = int(catalog.get("total_candidate_count", len(all_candidates)))
        candidate_tables = {item["object"]: set(item.get("table_ids", [])) for item in selected_candidates}
        candidate_order = [item["object"] for item in selected_candidates]
        filtered_similarities = [
            pair for pair in catalog.get("similarities", [])
            if pair.get("left") in selected_nodes and pair.get("right") in selected_nodes
        ]
        parent = {node: node for node in candidate_order}

        def find_candidate(node: str) -> str:
            if parent[node] != node:
                parent[node] = find_candidate(parent[node])
            return parent[node]

        for pair in filtered_similarities:
            left = find_candidate(pair["left"])
            right = find_candidate(pair["right"])
            if left != right:
                parent[right] = left

        groups: dict[str, list[str]] = {}
        for node in candidate_order:
            groups.setdefault(find_candidate(node), []).append(node)
        filtered_clusters = []
        for members in groups.values():
            if len(members) >= 2:
                filtered_clusters.append({
                    "members": members,
                    "shared_table_universe": sorted(set().union(*(candidate_tables.get(member, set()) for member in members))),
                    "basis": "transitive_pairwise_shared_table_usage_in_call_graph",
                    "confidence": "heuristic_related_candidates",
                    "runtime_executed": False,
                })
        filtered_clusters.sort(key=lambda item: (-len(item["members"]), item["members"][0].casefold()))
        mapping["clusters"] = filtered_clusters
        mapping["cluster_count"] = len(filtered_clusters)
        mapping["similarities"] = filtered_similarities
        progress(f"loaded candidate catalog and selected {len(selected_candidates)} candidates without remapping")
    source_analysis_execution = None
    if include_global_analysis:
        if parallel_global_analysis:
            progress("starting single-read six-worker source entrypoint analysis")
            entrypoints, entrypoint_bodies, extended_entrypoints, source_analysis_execution = (
                build_parallel_entrypoint_evidence(graph, source_roots, progress=progress)
            )
        else:
            progress("scanning source-declared entrypoints")
            entrypoints = discover_source_entrypoints(source_roots)
            progress(f"source-declared entrypoints complete: {len(entrypoints.get('entries', []))}")
            progress("extracting individual entrypoint bodies")
            entrypoint_bodies = discover_entrypoint_bodies(source_roots)
            progress(f"entrypoint body extraction complete: {len(entrypoint_bodies.get('entries', []))}")
            progress("scanning extended entrypoints, typed RUN, subscribers, queues and field triggers")
            extended_entrypoints = discover_extended_entrypoints(source_roots, graph)
            progress(f"extended entrypoint scan complete: {len(extended_entrypoints.get('table_field_triggers', []))} field triggers")
        progress("mapping entrypoint CALL graphs")
        entrypoint_call_mapping = map_entrypoint_calls(graph, entrypoint_bodies, max_depth=max_depth, max_nodes=max_nodes)
        if job_queue_snapshot is not None:
            extended_entrypoints["job_queue_configuration_snapshot"] = map_job_queue_snapshot(job_queue_snapshot, graph)
        field_trigger_bodies = {"entries": extended_entrypoints["table_field_triggers"]}
        extended_entrypoints["table_field_trigger_call_mapping"] = map_entrypoint_calls(graph, field_trigger_bodies, max_depth=max_depth, max_nodes=max_nodes)
        (output / "extended_entrypoints.json").write_text(_json_dumps(extended_entrypoints, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (output / "entrypoint_call_mapping.json").write_text(_json_dumps(entrypoint_call_mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        progress("building unified static invocation graph")
        invocation_graph = build_invocation_graph(graph, source_entrypoints=entrypoints, extended_entrypoints=extended_entrypoints, entrypoint_call_mapping=entrypoint_call_mapping, max_depth=max_depth, max_nodes=max_nodes)
        invocation_coverage = summarize_invocation_coverage(invocation_graph)
        (output / "invocation_graph.json").write_text(_json_dumps(invocation_graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (output / "invocation_coverage.json").write_text(_json_dumps(invocation_coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        progress(f"invocation graph complete: {invocation_graph['edge_count']} edges, {invocation_graph['root_count']} possible roots, {invocation_graph['unresolved_count']} unresolved references")
        progress("building company-wide object entrypoint coverage")
        object_coverage = build_object_entrypoint_coverage(graph, source_entrypoints=entrypoints, extended_entrypoints=extended_entrypoints, entrypoint_call_mapping=entrypoint_call_mapping, invocation_graph=invocation_graph)
        (output / "object_entrypoint_coverage.json").write_text(_json_dumps(object_coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        progress(f"object coverage complete: {object_coverage['objects_with_entrypoint_evidence']}/{object_coverage['object_count']} indexed objects have static entrypoint evidence")
        (output / "entrypoint_bodies.json").write_text(_json_dumps(entrypoint_bodies, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (output / "entrypoints.json").write_text(_json_dumps(entrypoints, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        progress("tracing source-declared entrypoints")
        entrypoint_traces = trace_entrypoint_graph(graph, entrypoints["entries"], max_depth=max_depth, max_nodes=max_nodes)
        (output / "entrypoint_traces.json").write_text(_json_dumps(entrypoint_traces, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        progress("building reusable shared CALL index")
        call_adjacency: dict[str, list[str]] = {}
        for src_node, dst_node in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
            call_adjacency.setdefault(str(src_node), []).append(str(dst_node))
        known_procedure_nodes = {str(row[0]) for row in graph.execute("SELECT node FROM procedures").fetchall()}
        (output / "call_graph_index.json").write_text(_json_dumps({
            "call_adjacency": call_adjacency,
            "known_procedure_nodes": sorted(known_procedure_nodes),
        }, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")

    else:
        if global_analysis_dir is None:
            raise ValueError("Candidate-only inventory requires --global-analysis-dir; refusing to rebuild or silently omit global analysis.")
        artifact_dir = Path(global_analysis_dir)
        required_artifacts = (
            "entrypoints.json", "entrypoint_bodies.json", "entrypoint_call_mapping.json",
            "extended_entrypoints.json", "invocation_graph.json", "invocation_coverage.json",
            "object_entrypoint_coverage.json", "entrypoint_traces.json", "call_graph_index.json", "candidate_catalog.json",
        )
        manifest_path = artifact_dir / "manifest.json"
        if not manifest_path.is_file():
            raise ValueError("Global analysis artifact has no manifest.json; refusing unverified input")
        artifact_manifest = orjson.loads(manifest_path.read_text(encoding="utf-8"))
        if artifact_manifest.get("complete") is not True:
            raise ValueError("Global analysis artifact is not marked complete")
        if expected_global_fingerprint and not _matches_global_analysis_fingerprint(artifact_manifest, expected_global_fingerprint):
            raise ValueError("Global analysis fingerprint mismatch")
        checksums = artifact_manifest.get("files")
        if not isinstance(checksums, dict):
            raise ValueError("Global analysis manifest has no file checksum map")
        missing = [name for name in required_artifacts if not (artifact_dir / name).is_file()]
        if missing:
            raise ValueError("Global analysis artifact is incomplete; missing: " + ", ".join(missing))
        for name in required_artifacts:
            expected_digest = checksums.get(name)
            if not expected_digest:
                raise ValueError(f"Global analysis manifest has no checksum for {name}")
            actual_digest = hashlib.sha256((artifact_dir / name).read_bytes()).hexdigest()
            if actual_digest != expected_digest:
                raise ValueError(f"Global analysis checksum mismatch: {name}")
        def load_global(name: str) -> dict[str, Any]:
            value = orjson.loads((artifact_dir / name).read_text(encoding="utf-8"))
            if not isinstance(value, dict):
                raise ValueError(f"Invalid global analysis artifact: {name} must contain a JSON object")
            return value
        entrypoints = load_global("entrypoints.json")
        entrypoint_bodies = load_global("entrypoint_bodies.json")
        entrypoint_call_mapping = load_global("entrypoint_call_mapping.json")
        extended_entrypoints = load_global("extended_entrypoints.json")
        invocation_graph = load_global("invocation_graph.json")
        invocation_coverage = load_global("invocation_coverage.json")
        object_coverage = load_global("object_entrypoint_coverage.json")
        entrypoint_traces = load_global("entrypoint_traces.json")
        call_index = load_global("call_graph_index.json")
        if not isinstance(call_index.get("call_adjacency"), dict) or not isinstance(call_index.get("known_procedure_nodes"), list):
            raise ValueError("Global analysis call_graph_index.json has an incompatible schema")
        call_adjacency = {str(k): [str(v) for v in values] for k, values in call_index["call_adjacency"].items()}
        known_procedure_nodes = {str(x) for x in call_index["known_procedure_nodes"]}
        global_analysis_fingerprint = str(artifact_manifest.get("global_analysis_fingerprint") or artifact_manifest.get("source_fingerprint") or "")
        source_fingerprint = str(artifact_manifest.get("source_fingerprint") or "")
        progress(f"loaded verified global analysis artifacts: {len(required_artifacts)} files; fingerprint={global_analysis_fingerprint}")

    if global_analysis_only:
        summary = {
            "company": output.parent.name or "datascrip",
            "candidate_count": mapping.get("total_candidate_count", 0),
            "source_entrypoint_count": len(entrypoints.get("entries", [])),
            "field_trigger_count": len(extended_entrypoints.get("table_field_triggers", [])),
            "invocation_edge_count": invocation_graph.get("edge_count", 0),
            "invocation_root_count": invocation_graph.get("root_count", 0),
            "unresolved_reference_count": invocation_graph.get("unresolved_count", 0),
            "call_graph_caller_count": len(call_adjacency),
            "known_procedure_count": len(known_procedure_nodes),
            "runtime_evaluated": False,
            "source_analysis_execution": source_analysis_execution,
        }
        (output / "global_analysis_summary.json").write_text(_json_dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        progress("global analysis artifacts completed; candidate tracing intentionally not started")
        return summary

    progress("entrypoint analysis complete; building bounded source catalog")
    # Build a bounded source catalog only for the selected candidates and
    # their reachable procedures. Indexing every object retained thousands of
    # large raw NAV blocks in memory and could exhaust hosted runner RAM.
    required_object_nodes: set[str] = set()
    required_procedure_nodes: set[str] = set()
    for candidate in mapping["candidates"]:
        required_object_nodes.add(str(candidate["object"]))
        required_procedure_nodes.update(
            str(item["node"]) for item in candidate.get("reachable_procedures", [])
        )
    if required_procedure_nodes:
        placeholders = ",".join("?" for _ in required_procedure_nodes)
        rows = graph.execute(
            "SELECT DISTINCT object_node FROM procedures "
            f"WHERE node IN ({placeholders})",
            tuple(sorted(required_procedure_nodes)),
        ).fetchall()
        required_object_nodes.update(str(row[0]) for row in rows)
    wanted_object_keys: set[tuple[str, int]] = set()
    for node in required_object_nodes:
        try:
            object_type, object_id = node.rsplit(" ", 1)
            wanted_object_keys.add((object_type, int(object_id)))
        except (ValueError, TypeError):
            continue
    source_catalog = build_source_catalog(source_roots, wanted_object_keys, symbols)
    progress(f"source catalog complete: {len(source_catalog)} object keys")

    # Reuse the CALL index created by Global Analysis; workers must not rescan it.
    call_graph_index = (call_adjacency, known_procedure_nodes)
    progress(
        f"shared CALL index ready: {len(call_adjacency)} callers, "
        f"{len(known_procedure_nodes)} procedures"
    )

    traces: dict[str, dict[str, Any]] = {}
    failures: dict[str, dict[str, str]] = {}
    candidate_timings: dict[str, dict[str, Any]] = {}
    progress_path = output / "candidate_progress.json"

    def write_progress(completed: int, current: str | None = None) -> None:
        # Persist a small, durable checkpoint after every candidate. The
        # per-object Markdown/JSON report is written before this manifest.
        checkpoint = {
            "company": output.parent.name,
            "global_analysis_fingerprint": (global_analysis_fingerprint if not include_global_analysis else None),
            "source_fingerprint": (source_fingerprint if not include_global_analysis else None),
            "candidate_count": len(mapping["candidates"]),
            "total_candidate_count": mapping.get("total_candidate_count", len(mapping["candidates"])),
            "offset": offset,
            "completed_count": completed,
            "current_candidate": current,
            "traces": traces,
            "trace_failures": failures,
            "candidate_timings": candidate_timings,
            "batch_complete": completed == len(mapping["candidates"]),
            "complete": offset + completed >= mapping.get("total_candidate_count", len(mapping["candidates"])),
            "runtime_evaluated": False,
        }
        progress_path.write_text(
            _json_dumps(checkpoint, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    write_progress(0)
    for candidate_index, candidate in enumerate(mapping["candidates"], 1):
        node = candidate["object"]
        progress(f"tracing candidate {candidate_index}/{len(mapping['candidates'])}: {node}")
        candidate_started = time.monotonic()
        write_progress(candidate_index - 1, node)
        try:
            candidate_navigation_entries = [
                item for item in entrypoints.get("entries", [])
                if str(item.get("object", "")).casefold() == node.casefold()
                and item.get("entry_kind") == "object_launch_property"
            ] if not candidate.get("reachable_procedure_count") else []
            navigation_report = _write_ui_navigation_report(
                candidate, candidate_navigation_entries, objects_dir
            ) if candidate_navigation_entries else None
            if navigation_report and navigation_report["summary"]["launch_declaration_count"]:
                traces[node] = {
                    "status": "generated",
                    "analysis_kind": "ui_navigation",
                    "evidence_class": "ui_navigation_source_evidence",
                    "report": f"objects/{_slug(node)}.md",
                    "procedure_count": 0,
                    "navigation_entry_count": navigation_report["summary"]["launch_declaration_count"],
                    "target_object_count": navigation_report["summary"]["unique_target_count"],
                }
            else:
                checkpoint_path = (
                    Path(checkpoint_dir) / (_slug(node) + ".json")
                    if checkpoint_dir else None
                )
                candidate_checkpoint = None
                if checkpoint_path and checkpoint_path.is_file():
                    candidate_checkpoint = orjson.loads(
                        checkpoint_path.read_text(encoding="utf-8")
                    )
                trace = trace_call_graph(
                    graph, node, source_roots, symbols,
                    max_depth=max_depth, max_nodes=max_nodes,
                    analyze_conditions=analyze_conditions,
                    max_interprocedural_depth=max_interprocedural_depth,
                    source_catalog=source_catalog,
                    call_graph_index=call_graph_index,
                    checkpoint=candidate_checkpoint,
                    checkpoint_identity=checkpoint_identity,
                )
                if checkpoint_path:
                    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
                    temporary_checkpoint = checkpoint_path.with_suffix(".json.tmp")
                    temporary_checkpoint.write_text(
                        _json_dumps(trace["traversal_checkpoint"], ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8",
                    )
                    temporary_checkpoint.replace(checkpoint_path)
                write_business_process_report(
                    trace, objects_dir / f"{_slug(node)}.md"
                )
                resolved_sources = trace.get("process_summary", {}).get("source_status_counts", {}).get("resolved", 0)
                if resolved_sources:
                    traces[node] = {
                        "status": "generated",
                        "analysis_kind": "call_graph",
                        "evidence_class": "source_dependency_evidence",
                        "report": f"objects/{_slug(node)}.md",
                        "procedure_count": trace.get("procedure_count", 0),
                        "procedures": [
                            {"object_node": p.get("object_node"),
                             "source": {k: p.get("source", {}).get(k)
                                        for k in ("status", "source_label")}}
                            for p in trace.get("procedures", [])
                        ],
                        "table_dependencies": trace.get("table_dependencies", []),
                        "table_dependency_coverage_complete": trace.get("table_dependency_coverage_complete", False),
                        "call_edges": trace.get("call_edges", []),
                        "unresolved_call_targets": trace.get("unresolved_call_targets", []),
                        "object_dispatch_targets": trace.get("object_dispatch_targets", []),
                        "traversal_checkpoint": {
                            "frontier": trace["traversal_checkpoint"]["frontier"],
                        },
                        "truncated": trace.get("truncated", False),
                        "completed_depth": trace.get("completed_depth", 0),
                        "visited_node_count": trace.get("visited_node_count", 0),
                        "resumed_from_depth": trace.get("resumed_from_depth", 0),
                        "checkpoint_file": (str(checkpoint_path.relative_to(output)) if checkpoint_path else None),
                    }
                else:
                    entrypoint_report = _write_entrypoint_evidence_report(
                        candidate, entrypoint_bodies, entrypoint_call_mapping,
                        extended_entrypoints, objects_dir,
                    )
                    if entrypoint_report:
                        traces[node] = {
                            "status": "generated",
                            "analysis_kind": "source_entrypoint_evidence",
                            "evidence_class": "source_entrypoint_evidence",
                            "report": f"objects/{_slug(node)}.md",
                            "procedure_count": trace.get("procedure_count", 0),
                            "entrypoint_evidence_count": sum(entrypoint_report["summary"].values()),
                        }
                    else:
                        structure_report = _write_object_structure_report(
                            candidate, source_catalog, objects_dir
                        )
                        if structure_report:
                            traces[node] = {
                                "status": "generated",
                                "analysis_kind": "object_structure",
                                "evidence_class": structure_report["evidence_class"],
                                "report": f"objects/{_slug(node)}.md",
                                "procedure_count": 0,
                            }
                        else:
                            error = "No reachable procedure source exports or supported source entry-point bodies resolved"
                            failures[node] = {"error": error}
                            traces[node] = {"status": "unavailable", "error": error, "report": f"objects/{_slug(node)}.md"}
        except (ValueError, FileNotFoundError) as exc:
            entrypoint_report = _write_entrypoint_evidence_report(
                candidate, entrypoint_bodies, entrypoint_call_mapping,
                extended_entrypoints, objects_dir,
            )
            structure_report = (
                None if entrypoint_report else
                _write_object_structure_report(candidate, source_catalog, objects_dir)
            )
            if entrypoint_report:
                traces[node] = {
                    "status": "generated",
                    "analysis_kind": "source_entrypoint_evidence",
                    "evidence_class": "source_entrypoint_evidence",
                    "report": f"objects/{_slug(node)}.md",
                    "procedure_count": 0,
                    "entrypoint_evidence_count": sum(entrypoint_report["summary"].values()),
                }
            elif structure_report:
                traces[node] = {
                    "status": "generated",
                    "analysis_kind": "object_structure",
                    "evidence_class": structure_report["evidence_class"],
                    "report": f"objects/{_slug(node)}.md",
                    "procedure_count": 0,
                }
            else:
                failures[node] = {"error": str(exc)}
                _write_unavailable_candidate_report(candidate, str(exc), objects_dir)
                traces[node] = {
                    "status": "unavailable",
                    "analysis_kind": "unavailable",
                    "evidence_class": "unavailable",
                    "error": str(exc),
                    "report": f"objects/{_slug(node)}.md",
                }
        duration = round(time.monotonic() - candidate_started, 2)
        candidate_timings[node] = {"duration_seconds": duration, "status": traces.get(node, {}).get("status", "unknown")}
        progress(f"candidate finished {candidate_index}/{len(mapping['candidates'])}: {node}; duration={duration:.2f}s; status={candidate_timings[node]['status']}")
        write_progress(candidate_index)


    for index, cluster in enumerate(mapping["clusters"], 1):
        cluster_name = f"cluster_{index:03d}_{_slug(cluster['members'][0])}"
        lines = [
            f"# Related NAV Process Candidates: {cluster_name}",
            "",
            "> Heuristic cluster based on shared Tables in bounded CALL-reachable procedures.",
            "> This is not a validated business-process boundary.",
            "",
            "## Members",
            "",
        ]
        for member in cluster["members"]:
            lines.append(f"- [{member}](../objects/{_slug(member)}.md) — {traces.get(member, {}).get('status', 'not_traced')}")
        lines += ["", "## Shared Table universe", ""]
        lines.extend(f"- {table}" for table in cluster["shared_table_universe"])
        lines += ["", "## Pairwise evidence", ""]
        member_set = set(cluster["members"])
        for pair in mapping["similarities"]:
            if pair["left"] in member_set and pair["right"] in member_set:
                lines.append(
                    f"- {pair['left']} ↔ {pair['right']}: "
                    f"Jaccard={pair['jaccard_similarity']}; shared={', '.join(pair['shared_tables'])}"
                )
        (clusters_dir / f"{cluster_name}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    progress("writing final inventory JSON and Markdown")
    inventory = {
        "company": output.parent.name,
        "mapping": mapping,
        "entrypoints": entrypoints,
        "entrypoint_bodies": entrypoint_bodies,
        "entrypoint_call_mapping": entrypoint_call_mapping,
        "extended_entrypoints": extended_entrypoints,
        "entrypoint_traces": entrypoint_traces,
        "object_coverage": object_coverage,
        "invocation_graph": invocation_graph,
        "invocation_coverage": invocation_coverage,
        "traces": traces,
        "trace_failures": failures,
        "candidate_timings": candidate_timings,
        "trace_success_count": sum(item["status"] == "generated" for item in traces.values()),
        "trace_failure_count": len(failures),
        "limits": {
            "limit": limit, "offset": offset, "include_standard": include_standard,
            "min_similarity": min_similarity, "max_depth": max_depth,
            "max_nodes": max_nodes, "analyze_conditions": analyze_conditions,
            "max_interprocedural_depth": max_interprocedural_depth,
            "source_roots": source_roots,
            "checkpoint_identity": checkpoint_identity,
            "checkpoint_schema_version": 1 if checkpoint_dir else None,
        },
        "global_analysis_fingerprint": (global_analysis_fingerprint if not include_global_analysis else None),
        "source_fingerprint": (source_fingerprint if not include_global_analysis else None),
        "semantics": {
            "runtime_evaluated": False,
            "process_boundaries_validated": False,
            "trace_method": "bounded static CALL graph, source-declared UI navigation, and explicit unavailable-candidate reporting",
            "invocation_graph_runtime_invoked": False,
            "invocation_graph_execution_order_proven": False,
            "company_wide_entrypoint_analysis_included": include_global_analysis,
        },
    }
    (output / "process_inventory.md").write_text(
        render_inventory_markdown(inventory), encoding="utf-8"
    )
    (output / "process_inventory.json").write_text(
        _json_dumps(inventory, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    return inventory

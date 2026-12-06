"""Shared reporting helpers and standalone baseline validator for extended NAV entry-point extraction.

This validates extraction against the complete source archive and dependency graph.
It does not execute NAV objects or prove runtime invocation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

from nav_ai.analysis.entrypoint_extended import discover_extended_entrypoints
from nav_ai.analysis.entrypoint_intelligence import _source_files
from nav_ai.analysis.parser import OBJECT_RE, split_objects


def _source_inventory(source: str) -> tuple[list[dict[str, Any]], list[str], dict[str, int]]:
    objects: list[dict[str, Any]] = []
    files: list[str] = []
    markers = {"event_subscriber_attributes": 0, "event_publisher_attributes": 0}
    for display, _label, text in _source_files(source):
        files.append(display)
        markers["event_subscriber_attributes"] += len(re.findall(r"\bEventSubscriber\s*\(", text, re.I))
        markers["event_publisher_attributes"] += len(re.findall(r"\[(?:IntegrationEvent|BusinessEvent|InternalEvent)\s*\(", text, re.I))
        for match, block in split_objects(text):
            header = OBJECT_RE.match(match.group(0).strip())
            if not header:
                continue
            objects.append({
                "node": f"{header.group(1).title()} {int(header.group(2))}",
                "name": header.group(3).strip(),
                "source": display,
                "body_chars": len(block),
            })
    return objects, files, markers


def build_validation_summary(
    source_objects: list[dict[str, Any]],
    graph_objects: set[str],
    extracted: dict[str, Any],
    source_markers: dict[str, int] | None = None,
) -> dict[str, Any]:
    source_nodes = {item["node"].casefold() for item in source_objects}
    graph_nodes = {item.casefold() for item in graph_objects}
    typed = extracted.get("typed_variable_calls", [])
    runs = extracted.get("dynamic_run_targets", [])
    subscribers = extracted.get("event_subscribers", [])
    publishers = extracted.get("event_publishers", [])
    jobs = extracted.get("job_queue_evidence", [])
    triggers = extracted.get("table_field_triggers", [])
    source_markers = source_markers or {}
    trigger_checks = {
        "with_control_flow": sum(isinstance(x.get("control_flow"), dict) for x in triggers),
        "with_branch_mapping": sum(bool(x.get("branch_call_mapping")) for x in triggers),
        "with_field_identity": sum(x.get("field_id") is not None and bool(x.get("field_name")) for x in triggers),
        "with_source_span": sum(x.get("line_start") is not None and x.get("line_end") is not None for x in triggers),
    }
    return {
        "source_object_count": len(source_objects),
        "source_unique_object_count": len(source_nodes),
        "source_duplicate_object_count": len(source_objects) - len(source_nodes),
        "graph_object_count": len(graph_nodes),
        "source_construct_markers": source_markers,
        "source_objects_missing_from_graph": sorted(source_nodes - graph_nodes),
        "graph_objects_missing_from_source": sorted(graph_nodes - source_nodes),
        "features": {
            "typed_codeunit_and_object_variable_calls": {
                "count": len(typed),
                "resolved_procedure_count": sum(bool(x.get("target_procedure")) for x in typed),
                "builtin_method_count": sum(x.get("resolution") == "typed_object_builtin_method" for x in typed),
                "platform_api_method_count": sum(x.get("method_semantics") == "platform_api" for x in typed),
                "object_dispatch_method_count": sum(x.get("method_semantics") == "object_dispatch" for x in typed),
                "unresolved_procedure_count": sum(x.get("method_semantics") == "unresolved_procedure" for x in typed),
                "query_column_reference_count": sum(x.get("method_semantics") == "query_column_reference" for x in typed),
                "query_member_unverified_count": sum(x.get("method_semantics") == "query_member_reference_unverified" for x in typed),
                "object_resolved_procedure_unresolved_count": sum(x.get("method_semantics") == "unresolved_procedure" for x in typed),
                "object_target_indexed_count": sum(str(x.get("target_object", "")).casefold() in graph_nodes for x in typed),
                "object_target_missing_from_graph_count": sum(str(x.get("target_object", "")).casefold() not in graph_nodes for x in typed),
                "status": "observed" if typed else "no_matching_source_constructs",
            },
            "dynamic_run": {
                "count": len(runs),
                "resolved_count": sum(bool(x.get("resolved_target")) for x in runs),
                "unresolved_count": sum(not bool(x.get("resolved_target")) for x in runs),
                "indexed_target_count": sum(x.get("target_indexed") is True for x in runs),
                "page_zero_special_dispatch_count": sum(
                    x.get("run_kind") == "Page" and x.get("resolved_target") == "Page 0" for x in runs
                ),
                "page_zero_with_record_argument_count": sum(
                    x.get("run_kind") == "Page" and x.get("resolved_target") == "Page 0"
                    and int(x.get("argument_count", 0)) >= 2 for x in runs
                ),
                "page_zero_without_record_argument_count": sum(
                    x.get("run_kind") == "Page" and x.get("resolved_target") == "Page 0"
                    and int(x.get("argument_count", 0)) < 2 for x in runs
                ),
                "zero_id_target_count": sum(
                    str(x.get("resolved_target", "")).rsplit(" ", 1)[-1] == "0"
                    for x in runs if x.get("resolved_target")
                ),
                "resolved_but_not_indexed_count": sum(
                    bool(x.get("resolved_target")) and x.get("target_indexed") is not True
                    and not (x.get("run_kind") == "Page" and x.get("resolved_target") == "Page 0")
                    for x in runs
                ),
                "resolved_nonzero_not_indexed_count": sum(
                    bool(x.get("resolved_target")) and x.get("target_indexed") is not True
                    and str(x.get("resolved_target", "")).rsplit(" ", 1)[-1] != "0"
                    for x in runs
                ),
                "status": "observed" if runs else "no_matching_source_constructs",
            },
            "event_subscriber": {
                "subscriber_count": len(subscribers),
                "publisher_declaration_count": len(publishers),
                "matched_subscriber_count": sum(bool(x.get("publisher_declaration_found")) for x in subscribers),
                "unmatched_subscriber_count": sum(not bool(x.get("publisher_declaration_found")) for x in subscribers),
                "raw_subscriber_attribute_count": source_markers.get("event_subscriber_attributes", 0),
                "raw_publisher_attribute_count": source_markers.get("event_publisher_attributes", 0),
                "status": ("observed" if subscribers or publishers else ("extraction_mismatch" if source_markers.get("event_subscriber_attributes", 0) or source_markers.get("event_publisher_attributes", 0) else "no_matching_source_constructs")),
            },
            "job_queue": {
                "source_evidence_count": len(jobs),
                "standard_job_queue_table_present": any(x.get("kind") == "standard_job_queue_entry_table" for x in jobs),
                "source_consumer_candidate_count": sum(x.get("kind") == "job_queue_source_consumer_candidate" for x in jobs),
                "status": "observed" if jobs else "no_matching_source_constructs",
                "runtime_configuration_verified": False,
            },
            "individual_table_field_triggers": {
                "count": len(triggers),
                "trigger_kinds": dict(sorted(Counter(x.get("trigger", "unknown") for x in triggers).items())),
                **trigger_checks,
                "status": "observed" if triggers else "no_matching_source_constructs",
            },
        },
        "semantics": {
            "source_static_validation": True,
            "nav_runtime_executed": False,
            "runtime_invocation_proven": False,
            "event_dispatch_proven": False,
            "job_queue_execution_proven": False,
            "table_field_trigger_fired": False,
            "limitations": extracted.get("semantics", {}).get("limitations", []),
        },
    }


def decide_inventory_dispatch(blocked: bool, complete: bool, active_runs: int) -> str:
    """Decide whether the validation workflow should dispatch the next inventory batch.

    Returns one of: "dispatch", "skip_blocked", "skip_complete", "skip_active".
    A disabled inventory workflow or any other dispatch transport failure must not
    fail the validation job; the caller is responsible for emitting a warning and
    continuing with exit 0.
    """
    if blocked:
        return "skip_blocked"
    if complete:
        return "skip_complete"
    if active_runs > 0:
        return "skip_active"
    return "dispatch"


def write_report(output: Path, summary: dict[str, Any], extracted: dict[str, Any]) -> None:
    output.mkdir(parents=True, exist_ok=True)
    extended_path = output / "extended_entrypoints.json"
    summary_path = output / "runtime_validation_summary.json"
    extended_path.write_text(json.dumps(extracted, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    features = summary["features"]
    lines = [
        "# Extended Entry-point Static Validation",
        "",
        f"- Source objects: {summary['source_object_count']} ({summary['source_unique_object_count']} unique)",
        f"- Dependency graph objects: {summary['graph_object_count']}",
        f"- Source objects absent from graph: {len(summary['source_objects_missing_from_graph'])}",
        f"- Graph objects absent from source: {len(summary['graph_objects_missing_from_source'])}",
        "",
        "| Feature | Extracted | Status |",
        "|---|---:|---|",
        f"| Typed object-variable calls | {features['typed_codeunit_and_object_variable_calls']['count']} | {features['typed_codeunit_and_object_variable_calls']['status']} |",
        f"| Dynamic RUN | {features['dynamic_run']['count']} | {features['dynamic_run']['status']} |",
        f"| Event Subscribers | {features['event_subscriber']['subscriber_count']} | {features['event_subscriber']['status']} |",
        f"| Job Queue source evidence | {features['job_queue']['source_evidence_count']} | {features['job_queue']['status']} |",
        f"| Individual Table field triggers | {features['individual_table_field_triggers']['count']} | {features['individual_table_field_triggers']['status']} |",
        "",
        "## Validation details",
        "",
        f"- Typed calls with resolved procedure: {features['typed_codeunit_and_object_variable_calls']['resolved_procedure_count']}",
        f"- Typed built-in methods: {features['typed_codeunit_and_object_variable_calls']['builtin_method_count']} (platform API: {features['typed_codeunit_and_object_variable_calls']['platform_api_method_count']}; object dispatch: {features['typed_codeunit_and_object_variable_calls']['object_dispatch_method_count']})",
        f"- Typed Query column references verified against ELEMENTS metadata (not procedure calls): {features['typed_codeunit_and_object_variable_calls']['query_column_reference_count']}",
        f"- Typed Query member references not verified against ELEMENTS metadata (not treated as procedure calls): {features['typed_codeunit_and_object_variable_calls']['query_member_unverified_count']}",
        f"- Typed calls with unresolved custom procedure: {features['typed_codeunit_and_object_variable_calls']['unresolved_procedure_count']}",
        f"- Typed call target objects indexed/missing: {features['typed_codeunit_and_object_variable_calls']['object_target_indexed_count']}/{features['typed_codeunit_and_object_variable_calls']['object_target_missing_from_graph_count']}",
        f"- Dynamic RUN resolved/unresolved: {features['dynamic_run']['resolved_count']}/{features['dynamic_run']['unresolved_count']}",
        f"- Dynamic RUN PAGE.RUN(0) special Page-ID-0 markers: {features['dynamic_run']['page_zero_special_dispatch_count']} (with second/record argument: {features['dynamic_run']['page_zero_with_record_argument_count']}; without: {features['dynamic_run']['page_zero_without_record_argument_count']}; not missing indexed Pages)",
        f"- Dynamic RUN resolved but target not indexed: {features['dynamic_run']['resolved_but_not_indexed_count']} (non-zero IDs: {features['dynamic_run']['resolved_nonzero_not_indexed_count']})",
        f"- Raw EventSubscriber / publisher attributes: {features['event_subscriber']['raw_subscriber_attribute_count']}/{features['event_subscriber']['raw_publisher_attribute_count']}",
        f"- Event Subscriber with matching publisher declaration: {features['event_subscriber']['matched_subscriber_count']}",
        f"- Event Subscriber without matching publisher declaration: {features['event_subscriber']['unmatched_subscriber_count']}",
        f"- Job Queue Table 472 source present: {features['job_queue']['standard_job_queue_table_present']}",
        f"- Table field trigger branch/control-flow mapping: {features['individual_table_field_triggers']['with_branch_mapping']}/{features['individual_table_field_triggers']['with_control_flow']}",
        "",
        "## Execution semantics",
        "",
        "This is static source validation only. It does not execute NAV or prove runtime invocation, event dispatch, Job Queue scheduling, or field-trigger firing.",
        "",
        "Machine-readable details: extended_entrypoints.json and runtime_validation_summary.json.",
        "",
    ]
    (output / "runtime_validation_summary.md").write_text("\n".join(lines), encoding="utf-8")
    checksum_lines = []
    for path in (extended_path, summary_path, output / "runtime_validation_summary.md"):
        checksum_lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    (output / "SHA256SUMS.txt").write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, help="NAV TXT or ZIP source archive")
    parser.add_argument("--graph-db", required=True, help="Existing NAV dependency graph SQLite database")
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    source = Path(args.source)
    graph_path = Path(args.graph_db)
    if not source.is_file():
        parser.error(f"Source archive does not exist: {source}")
    if not graph_path.is_file():
        parser.error(f"Dependency graph database does not exist: {graph_path}")
    if source.suffix.casefold() == ".zip":
        with zipfile.ZipFile(source) as archive:
            corrupt = archive.testzip()
            if corrupt:
                parser.error(f"Corrupt ZIP member: {corrupt}")
    source_objects, source_files, source_markers = _source_inventory(str(source))
    if not source_objects:
        parser.error("No NAV objects were parsed from the source archive")
    connection = sqlite3.connect(f"file:{graph_path.resolve()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        graph_objects = {str(row[0]) for row in connection.execute("SELECT node FROM objects")}
        extracted = discover_extended_entrypoints([str(source)], connection)
    finally:
        connection.close()
    summary = build_validation_summary(source_objects, graph_objects, extracted, source_markers)
    summary["source_file_count"] = len(source_files)
    summary["source_archive"] = source.name
    summary["dependency_graph"] = graph_path.name
    summary["feature_counts_reported_by_extractor"] = extracted.get("counts", {})
    write_report(Path(args.output_dir), summary, extracted)
    print(json.dumps({
        "source_objects": summary["source_object_count"],
        "graph_objects": summary["graph_object_count"],
        "features": {name: item.get("count", item.get("subscriber_count", item.get("source_evidence_count")))
                     for name, item in summary["features"].items()},
        "output_dir": str(Path(args.output_dir)),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

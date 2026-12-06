import sqlite3

from nav_ai.analysis.object_coverage import build_object_entrypoint_coverage


def _graph():
    graph = sqlite3.connect(":memory:")
    graph.row_factory = sqlite3.Row
    graph.execute(
        "CREATE TABLE objects (node TEXT, type TEXT, id INTEGER, name TEXT, "
        "origin TEXT, procedures INTEGER)"
    )
    graph.executemany(
        "INSERT INTO objects VALUES (?, ?, ?, ?, ?, ?)",
        [
            ("Page 42", "Page", 42, "Sales Order", "CUSTOM", 3),
            ("Codeunit 80", "Codeunit", 80, "Sales-Post", "STANDARD_UNCHANGED", 12),
            ("Table 36", "Table", 36, "Sales Header", "STANDARD_UNCHANGED", 0),
            ("Report 50000", "Report", 50000, "Custom Report", "CUSTOM", 1),
        ],
    )
    return graph


def test_coverage_maps_source_declarations_and_entrypoint_call_targets():
    result = build_object_entrypoint_coverage(
        _graph(),
        source_entrypoints={
            "entries": [
                {"object": "Page 42", "entry_kind": "page_action_trigger",
                 "target": "Codeunit 80"}
            ]
        },
        entrypoint_call_mapping={
            "entries": [{
                "object": "Page 42",
                "direct_targets": [{"target": "Codeunit 80"}],
                "reachable_procedures": [
                    {"node": "Codeunit 80.PostSales", "depth": 1}
                ],
            }]
        },
        source_object_keys={"Page 42", "Codeunit 80", "Table 36"},
    )
    by_name = {item["object"]: item for item in result["objects"]}
    assert by_name["Page 42"]["coverage_status"] == "has_static_entrypoint_evidence"
    assert by_name["Codeunit 80"]["targeted_by_static_entrypoint"] is True
    assert by_name["Codeunit 80"]["called_from_entrypoint_body"] is True
    assert by_name["Report 50000"]["source_export_present"] is False
    assert result["objects_missing_source_export"] == 1
    assert result["objects_missing_source_export_list"] == ["Report 50000"]
    assert result["objects_without_entrypoint_evidence"] == ["Report 50000", "Table 36"]


def test_coverage_does_not_mark_unresolved_dynamic_run_as_target():
    result = build_object_entrypoint_coverage(
        _graph(),
        extended_entrypoints={
            "dynamic_run_targets": [{
                "caller_object": "Page 42",
                "resolved_target": None,
                "expression": "Codeunit.RUN(SelectedCodeunit)",
            }]
        },
    )
    by_name = {item["object"]: item for item in result["objects"]}
    assert by_name["Page 42"]["coverage_status"] == "has_static_entrypoint_evidence"
    assert by_name["Codeunit 80"]["coverage_status"] == "no_indexed_entrypoint_evidence"
    assert result["semantics"]["runtime_invoked"] is False

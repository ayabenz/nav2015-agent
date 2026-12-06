import sqlite3

from nav_ai.analysis.invocation_graph import build_invocation_graph, summarize_invocation_coverage


def _graph():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE objects(node TEXT, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(node TEXT, object_node TEXT, name TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
    """)
    db.executemany("INSERT INTO objects VALUES(?,?,?,?)", [
        ("Page 42", "Page", 42, "Sales Order"),
        ("Codeunit 80", "Codeunit", 80, "Sales Post"),
        ("Codeunit 50100", "Codeunit", 50100, "Subscriber"),
        ("Table 36", "Table", 36, "Sales Header"),
        ("Page 50005", "Page", 50005, "Lookup Page"),
    ])
    db.executemany("INSERT INTO procedures VALUES(?,?,?)", [
        ("Page 42.OnAction", "Page 42", "OnAction"),
        ("Codeunit 80.Post", "Codeunit 80", "Post"),
        ("Codeunit 50100.OnSalesPost", "Codeunit 50100", "OnSalesPost"),
    ])
    db.execute("INSERT INTO edges VALUES(?,?,?)",
               ("Page 42.OnAction", "Codeunit 80.Post", "CALL"))
    return db


def test_invocation_graph_combines_call_typed_event_dynamic_and_roots():
    result = build_invocation_graph(
        _graph(),
        source_entrypoints={"entries": [{"object": "Page 42", "entry_kind": "page_action",
                                          "source": "page.txt", "line": 10}]},
        extended_entrypoints={
            "typed_variable_calls": [
                {"caller_object": "Page 42", "caller_scope": "OnAction",
                 "target_object": "Codeunit 80", "target_procedure": "Codeunit 80.Post",
                 "resolution": "unique_typed_procedure", "method_semantics": "procedure_call"},
                {"caller_object": "Page 42", "caller_scope": "OnAction",
                 "target_object": "Page 50005", "method": "SETTABLEVIEW",
                 "resolution": "typed_object_builtin_method", "method_semantics": "platform_api"},
                {"caller_object": "Page 42", "caller_scope": "OnAction",
                 "target_object": "Page 50005", "method": "RUNMODAL",
                 "resolution": "typed_object_builtin_method", "method_semantics": "object_dispatch"},
            ],
            "dynamic_run_targets": [{"caller_object": "Page 42", "caller_scope": "OnAction",
                                     "resolved_target": "Codeunit 80", "expression": "Codeunit.RUN(80)"}],
            "event_publishers": [{"publisher_object": "Codeunit 80", "event_name": "OnBeforePost"}],
            "event_subscribers": [{"subscriber_object": "Codeunit 50100",
                                   "subscriber_procedure": "OnSalesPost",
                                   "event_object_type": "Codeunit", "event_object_id": 80,
                                   "event_name": "OnBeforePost"}],
            "job_queue": [{"kind": "job_queue_source_consumer_candidate", "object": "Codeunit 80"}],
            "table_field_triggers": [{"entry_id": "Table 36.Field[1].OnValidate",
                                      "object": "Table 36", "field_id": 1, "trigger": "OnValidate",
                                      "branch_call_mapping": [{"direct_targets": [{"target": "Codeunit 80.Post"}],
                                                               "branch_path": ["IF THEN"]}]}],
        },
    )
    kinds = {edge["edge_type"] for edge in result["edges"]}
    assert {"static_call", "typed_procedure_call", "typed_object_dispatch", "dynamic_run_resolved",
            "event_subscription", "table_trigger_branch_call"} <= kinds
    assert result["non_invocation_reference_count"] == 1
    assert any(item["method"] == "SETTABLEVIEW" for item in result["non_invocation_references"])
    assert any(root["root_kind"] == "possible_job_queue_start" for root in result["roots"])
    assert any(root["root_kind"] == "possible_table_field_trigger" for root in result["roots"])
    assert result["semantics"]["runtime_invoked"] is False
    assert summarize_invocation_coverage(result)["runtime_invoked"] is False
    assert all("reached_edges" not in item for item in result["traversals"])
    assert result["untraversed_root_count"] == 0


def test_unresolved_dynamic_run_is_not_traversed_as_target():
    result = build_invocation_graph(
        _graph(),
        extended_entrypoints={"dynamic_run_targets": [{
            "caller_object": "Page 42", "caller_scope": "OnAction",
            "resolved_target": None, "expression": "Codeunit.RUN(Selected)",
            "unresolved_reason": "variable target",
        }]},
    )
    assert result["unresolved_count"] == 1
    assert not any(edge["edge_type"] == "dynamic_run_resolved" for edge in result["edges"])


def test_resolved_dynamic_run_target_missing_from_graph_is_not_traversed():
    result = build_invocation_graph(
        _graph(),
        extended_entrypoints={"dynamic_run_targets": [{
            "caller_object": "Page 42", "caller_scope": "OnAction",
            "resolved_target": "Page 0", "expression": "PAGE.RUN(0)",
            "target_indexed": False,
        }]},
    )
    assert result["unresolved_count"] == 1
    assert result["unresolved"][0]["edge_type"] == "dynamic_run_target_not_indexed"
    assert not any(edge["target"] == "Page 0" for edge in result["edges"])

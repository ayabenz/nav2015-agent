import sqlite3

from nav_ai.analysis.entrypoint_call_mapping import build_entrypoint_call_index, map_entrypoint_calls


def _graph():
    graph = sqlite3.connect(":memory:")
    graph.execute("CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT)")
    graph.execute("CREATE TABLE procedures(node TEXT PRIMARY KEY, object_node TEXT, name TEXT)")
    graph.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
    graph.execute("CREATE TABLE table_usage(src TEXT, src_origin TEXT, table_node TEXT, table_name TEXT, usage TEXT, count INT, new_vs_original INT, src_object TEXT)")
    graph.executemany(
        "INSERT INTO objects VALUES(?,?,?,?)",
        [
            ("Page 50000", "Page", 50000, "Entry"),
            ("Codeunit 50001", "Codeunit", 50001, "Worker"),
        ],
    )
    graph.executemany(
        "INSERT INTO procedures VALUES(?,?,?)",
        [
            ("Page 50000.DoPost", "Page 50000", "DoPost"),
            ("Page 50000.DoPreview", "Page 50000", "DoPreview"),
            ("Codeunit 50001.RunWork", "Codeunit 50001", "RunWork"),
        ],
    )
    graph.execute("INSERT INTO table_usage VALUES(?,?,?,?,?,?,?,?)", (
        "Page 50000.DoPost", "CUSTOM", "Table 36", "Sales Header", "READ", 2, 2, "Page 50000"
    ))
    graph.executemany(
        "INSERT INTO edges VALUES(?,?,?)",
        [
            ("Codeunit 50001.RunWork", "Missing Target", "CALL"),
        ],
    )
    return graph


def test_maps_local_action_call_and_traverses_only_its_procedure_root():
    result = map_entrypoint_calls(
        _graph(),
        {
            "entries": [
                {
                    "entry_id": "Page 50000.Action[10].OnAction",
                    "object": "Page 50000",
                    "entry_kind": "page_action_body",
                    "line_start": 10,
                    "line_end": 12,
                    "body": "BEGIN DoPost; END;",
                },
                {
                    "entry_id": "Page 50000.Action[20].OnAction",
                    "object": "Page 50000",
                    "entry_kind": "page_action_body",
                    "line_start": 20,
                    "line_end": 22,
                    "body": "BEGIN DoPreview; END;",
                },
            ]
        },
    )

    post, preview = result["entries"]
    assert post["direct_targets"][0]["target"] == "Page 50000.DoPost"
    assert [item["node"] for item in post["reachable_procedures"]] == ["Page 50000.DoPost"]
    assert post["downstream_table_usage"][0]["table_node"] == "Table 36"
    assert post["downstream_table_usage"][0]["usages"] == {"READ": 2}
    assert preview["direct_targets"][0]["target"] == "Page 50000.DoPreview"
    assert [item["node"] for item in preview["reachable_procedures"]] == ["Page 50000.DoPreview"]
    assert result["semantics"]["runtime_executed"] is False


def test_resolves_explicit_codeunit_run_by_numeric_object_id():
    result = map_entrypoint_calls(
        _graph(),
        {
            "entries": [{
                "entry_id": "Page 50000.Action[10].OnAction",
                "object": "Page 50000",
                "entry_kind": "page_action_body",
                "body": "CODEUNIT.RUN(50001);",
                "line_start": 1,
                "line_end": 1,
            }]
        },
    )
    entry = result["entries"][0]
    assert entry["direct_targets"] == [{
        "target": "Codeunit 50001",
        "kind": "explicit_run_object",
        "confidence": "explicit_object_reference",
    }]
    assert entry["reachable_procedures"] == []

def test_ignores_procedure_names_inside_comments_and_string_literals():
    result = map_entrypoint_calls(
        _graph(),
        {
            "entries": [{
                "entry_id": "Page 50000.Action[30].OnAction",
                "object": "Page 50000",
                "entry_kind": "page_action_body",
                "body": "// DoPost;\nMESSAGE('DoPreview;');",
                "line_start": 1,
                "line_end": 2,
            }]
        },
    )
    assert result["entries"][0]["direct_targets"] == []



def test_shared_branch_call_index_is_identical_to_uncached_mapping():
    graph = _graph()
    entries = {"entries": [
        {"entry_id": "Page 50000.Field[1].IF.THEN", "object": "Page 50000",
         "entry_kind": "table_field_trigger_branch", "body": "DoPost;",
         "line_start": 1, "line_end": 1},
        {"entry_id": "Page 50000.Field[1].IF.ELSE", "object": "Page 50000",
         "entry_kind": "table_field_trigger_branch", "body": "DoPreview;",
         "line_start": 2, "line_end": 2},
    ]}
    baseline = map_entrypoint_calls(graph, entries)
    shared = build_entrypoint_call_index(graph)
    result = map_entrypoint_calls(graph, entries, precomputed_index=shared)
    assert result == baseline
    assert result["entries"][0]["downstream_table_usage"] == baseline["entries"][0]["downstream_table_usage"]
    # The same graph index can be reused by independent branch-specific maps.
    separately = [
        map_entrypoint_calls(graph, {"entries": [entry]}, precomputed_index=shared)["entries"][0]
        for entry in entries["entries"]
    ]
    assert separately == baseline["entries"]

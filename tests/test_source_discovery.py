import sqlite3

from nav_ai.analysis import source_discovery


def test_table_metadata_is_loaded_outside_prebuilt_candidate_catalog(monkeypatch):
    codeunit_source = """OBJECT Codeunit 50000 Test
{
  CODE
  {
  VAR
    Header : Record 36;
  PROCEDURE Check()
  BEGIN
    IF Header.Status = 'Open' THEN
      MESSAGE('ok');
  END;
  }
}
"""
    table_source = """OBJECT Table 36 Sales Header
{
  FIELDS
  {
    { 1 ; ; Status ; Option }
    {
      OptionString=Open,Released;
    }
  }
}
"""
    candidate = {
        "source_path": "Codeunit50000.txt",
        "source_label": "Codeunit50000.txt",
        "object_name": "Test",
        "object_line_offset": 0,
        "raw_block": codeunit_source,
        "procedures": {
            "check": {"name": "Check", "line_start": 7, "line_end": 12}
        },
    }
    table_candidate = {
        "source_path": "Table36.txt",
        "source_label": "Table36.txt",
        "object_name": "Sales Header",
        "object_line_offset": 0,
        "raw_block": table_source,
        "procedures": {},
    }
    source_catalog = {("codeunit", 50000): [candidate]}
    calls = []

    def fake_build_source_catalog(source_roots, wanted_keys=None, symbols=None):
        calls.append(wanted_keys)
        if wanted_keys == {("Table", 36)}:
            return {("table", 36): [table_candidate]}
        return {}

    monkeypatch.setattr(
        source_discovery, "build_source_catalog", fake_build_source_catalog
    )

    graph = sqlite3.connect(":memory:")
    graph.row_factory = sqlite3.Row
    graph.executescript(
        """
        CREATE TABLE objects(node TEXT, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(
            node TEXT, object_node TEXT, name TEXT, line INTEGER,
            is_local INTEGER, origin TEXT
        );
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        CREATE TABLE table_usage(
            src TEXT, table_node TEXT, table_name TEXT, usage TEXT,
            count INTEGER, new_vs_original INTEGER, src_object TEXT
        );
        INSERT INTO objects VALUES ('Codeunit 50000', 'Codeunit', 50000, 'Test');
        INSERT INTO procedures VALUES (
            'Codeunit 50000.Check', 'Codeunit 50000', 'Check', 7, 0, 'custom'
        );
        """
    )
    try:
        result = source_discovery.trace_call_graph(
            graph,
            "Codeunit 50000",
            ["unused-source-root"],
            max_depth=0,
            analyze_conditions=True,
            source_catalog=source_catalog,
        )
    finally:
        graph.close()

    assert calls == [{("Table", 36)}]
    assert result["table_metadata_count"] == 1
    assert result["table_source_status"] == []
    # No outgoing CALL edges: the root is a completed terminal leaf even
    # when the requested traversal depth is zero.
    assert result["traversal_checkpoint"]["frontier"] == []
    assert result["traversal_checkpoint"]["partial_reason"] is None
    check = next(item for item in result["procedures"] if item["node"].endswith(".Check"))

    def find_if(nodes):
        for node in nodes:
            if not isinstance(node, dict):
                continue
            if node.get("type") == "if":
                return node
            found = find_if(node.get("children", []))
            if found is not None:
                return found
            for branch in ("true_branch", "false_branch"):
                child = node.get(branch)
                if isinstance(child, dict):
                    found = find_if([child])
                    if found is not None:
                        return found
        return None

    if_node = find_if(check["condition_analysis"]["nodes"])
    assert if_node is not None
    condition = if_node["condition_resolution"]
    assert condition["field_references"][0]["resolution"] == "resolved"
    assert condition["field_references"][0]["table_id"] == 36
    assert condition["field_references"][0]["field_id"] == 1
    assert check["condition_analysis"]["semantic_resolution"]["table_ids_loaded"] == [36]


def test_source_catalog_fallback_finds_zero_procedure_object_without_symbol_label(tmp_path):
    (tmp_path / "indexed_codeunit.txt").write_text(
        "OBJECT Codeunit 60020 Indexed\n{\n  CODE\n  {\n    PROCEDURE Run()\n    BEGIN\n      MESSAGE('ok');\n    END;\n  }\n}\n",
        encoding="utf-8",
    )
    (tmp_path / "unindexed_page.txt").write_text(
        "OBJECT Page 60021 Warehouse Card\n{\n  PROPERTIES\n  {\n    SourceTable=27;\n  }\n  CONTROLS\n  {\n    { 1; 0; Group }\n    {\n      CaptionML=ENU=General;\n    }\n  }\n}\n",
        encoding="utf-8",
    )
    symbols = sqlite3.connect(":memory:")
    symbols.execute(
        "CREATE TABLE symbols(kind TEXT,name TEXT,num INT,object_type TEXT,object_id INT,"
        "object_name TEXT,detail TEXT,source_file TEXT,line INT,line_end INT)"
    )
    symbols.execute(
        "INSERT INTO symbols VALUES(?,?,?,?,?,?,?,?,?,?)",
        ("procedure", "Run", None, "Codeunit", 60020, "Indexed", "Run()", "indexed_codeunit.txt", 5, 8),
    )

    catalog = source_discovery.build_source_catalog(
        [str(tmp_path)],
        {("Codeunit", 60020), ("Page", 60021)},
        symbols,
    )

    assert ("page", 60021) in catalog
    assert catalog[("page", 60021)][0]["object_name"] == "Warehouse Card"
    assert catalog[("page", 60021)][0]["procedures"] == {}



def test_trace_call_graph_separates_indexed_object_dispatch_from_unresolved_calls(tmp_path):
    source = """OBJECT Codeunit 60000 Caller
{
  CODE
  {
    PROCEDURE Run()
    BEGIN
      MESSAGE('before');
    END;
  }
}
"""
    (tmp_path / "codeunit60000.txt").write_text(source, encoding="utf-8")
    catalog = source_discovery.build_source_catalog(
        [str(tmp_path)], {("Codeunit", 60000)}
    )

    graph = sqlite3.connect(":memory:")
    graph.row_factory = sqlite3.Row
    graph.executescript(
        """
        CREATE TABLE objects(node TEXT, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(
            node TEXT, object_node TEXT, name TEXT, line INTEGER,
            is_local INTEGER, origin TEXT
        );
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        CREATE TABLE table_usage(
            src TEXT, table_node TEXT, table_name TEXT, usage TEXT,
            count INTEGER, new_vs_original INTEGER, src_object TEXT
        );
        INSERT INTO objects VALUES
            ('Codeunit 60000', 'Codeunit', 60000, 'Caller'),
            ('Page 60001', 'Page', 60001, 'Target');
        INSERT INTO procedures VALUES (
            'Codeunit 60000.Run', 'Codeunit 60000', 'Run', 5, 0, 'CUSTOM'
        );
        INSERT INTO edges VALUES (
            'Codeunit 60000.Run', 'Page 60001', 'CALL'
        );
        """
    )
    try:
        result = source_discovery.trace_call_graph(
            graph,
            "Codeunit 60000",
            [str(tmp_path)],
            max_depth=2,
            analyze_conditions=False,
            source_catalog=catalog,
        )
    finally:
        graph.close()

    assert result["object_dispatch_targets"] == [{
        "src": "Codeunit 60000.Run",
        "dst": "Page 60001",
        "reason": "CALL target is an indexed NAV object, not a procedure",
        "expanded": False,
    }]
    assert result["unresolved_call_targets"] == []
    assert result["process_summary"]["object_dispatch_target_count"] == 1
    assert result["process_summary"]["unresolved_call_target_count"] == 0

def test_depth_boundary_keeps_only_unfinished_roots(tmp_path):
    source = """OBJECT Codeunit 60000 Caller
{
  CODE
  {
    PROCEDURE A()
    BEGIN
    END;
    PROCEDURE B()
    BEGIN
    END;
  }
}
"""
    (tmp_path / "codeunit60000.txt").write_text(source, encoding="utf-8")
    catalog = source_discovery.build_source_catalog(
        [str(tmp_path)], {("Codeunit", 60000)}
    )
    graph = sqlite3.connect(":memory:")
    graph.row_factory = sqlite3.Row
    graph.executescript("""
        CREATE TABLE objects(node TEXT, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(node TEXT, object_node TEXT, name TEXT,
                                line INTEGER, is_local INTEGER, origin TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        CREATE TABLE table_usage(src TEXT, table_node TEXT, table_name TEXT,
                                 usage TEXT, count INTEGER, new_vs_original INTEGER,
                                 src_object TEXT);
        INSERT INTO objects VALUES
          ('Codeunit 60000', 'Codeunit', 60000, 'Caller'),
          ('Codeunit 60001', 'Codeunit', 60001, 'Callee');
        INSERT INTO procedures VALUES
          ('Codeunit 60000.A', 'Codeunit 60000', 'A', 5, 0, 'CUSTOM'),
          ('Codeunit 60000.B', 'Codeunit 60000', 'B', 8, 0, 'CUSTOM'),
          ('Codeunit 60001.C', 'Codeunit 60001', 'C', 8, 0, 'CUSTOM');
        INSERT INTO edges VALUES ('Codeunit 60000.A','Codeunit 60001.C','CALL');
    """)
    try:
        trace = source_discovery.trace_call_graph(
            graph, "Codeunit 60000", [str(tmp_path)],
            max_depth=0, analyze_conditions=False, source_catalog=catalog,
        )
    finally:
        graph.close()
    assert trace["traversal_checkpoint"]["frontier"] == ["Codeunit 60000.A"]
    assert trace["traversal_checkpoint"]["partial_reason"] == "depth_budget"



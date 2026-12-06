import sqlite3

from nav_ai.analysis.business_inventory import (
    _matches_global_analysis_fingerprint,
    generate_business_process_inventory,
)


def test_global_analysis_validation_uses_artifact_fingerprint_not_source_only():
    expected = "global-artifact-fingerprint"
    manifest = {
        "source_fingerprint": "source-only-fingerprint",
        "global_analysis_fingerprint": expected,
    }
    assert _matches_global_analysis_fingerprint(manifest, expected)
    assert not _matches_global_analysis_fingerprint(manifest, "source-only-fingerprint")


def test_global_analysis_validation_supports_legacy_manifest_fallback():
    manifest = {"source_fingerprint": "legacy-global-fingerprint"}
    assert _matches_global_analysis_fingerprint(manifest, "legacy-global-fingerprint")



def make_graph():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE objects(node TEXT PRIMARY KEY,type TEXT,id INT,name TEXT,origin TEXT,
            in_original INT,semantic_change INT,procedures INT,out_edges INT,in_edges INT);
        CREATE TABLE procedures(node TEXT PRIMARY KEY,object_node TEXT,name TEXT,line INT,is_local INT,origin TEXT);
        CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT,new_vs_original INT,src_object TEXT,dst_object TEXT);
        CREATE TABLE table_usage(src TEXT,src_origin TEXT,table_node TEXT,table_name TEXT,
            usage TEXT,count INT,new_vs_original INT,src_object TEXT);
        INSERT INTO objects VALUES
            ('Codeunit 60001','Codeunit',60001,'Parent','CUSTOM',0,1,1,1,0),
            ('Codeunit 60002','Codeunit',60002,'Child','CUSTOM',0,1,1,0,1);
        INSERT INTO procedures VALUES
            ('Codeunit 60001.Run','Codeunit 60001','Run',5,0,'CUSTOM'),
            ('Codeunit 60002.Update','Codeunit 60002','Update',5,0,'CUSTOM');
        INSERT INTO edges VALUES
            ('Codeunit 60001.Run','Codeunit 60002.Update','CALL',1,1,'Codeunit 60001','Codeunit 60002');
        INSERT INTO table_usage VALUES
            ('Codeunit 60001.Run','CUSTOM','Table 36','Sales Header','READ',1,0,'Codeunit 60001'),
            ('Codeunit 60002.Update','CUSTOM','Table 36','Sales Header','WRITE',1,1,'Codeunit 60002');
    """)
    return db


def make_symbols():
    db = sqlite3.connect(":memory:")
    db.execute("""CREATE TABLE symbols(kind TEXT,name TEXT,num INT,object_type TEXT,object_id INT,
        object_name TEXT,detail TEXT,source_file TEXT,line INT,line_end INT)""")
    db.executemany("INSERT INTO symbols VALUES(?,?,?,?,?,?,?,?,?,?)", [
        ("procedure", "Run", None, "Codeunit", 60001, "Parent", "Run()", "parent.txt", 1, 12),
        ("procedure", "Update", None, "Codeunit", 60002, "Child", "Update()", "child.txt", 1, 12),
    ])
    return db


def test_inventory_writes_root_candidate_cluster_and_trace_reports(tmp_path):
    parent = """OBJECT Codeunit 60001 Parent
{
  CODE
  {
    PROCEDURE Run@1();
    BEGIN
      Child.Update;
    END;
  }
}"""
    child = """OBJECT Codeunit 60002 Child
{
  CODE
  {
    PROCEDURE Update@1();
    BEGIN
      IF Ready THEN
        MESSAGE('ready');
    END;
  }
}"""
    (tmp_path / "parent.txt").write_text(parent, encoding="utf-8")
    (tmp_path / "child.txt").write_text(child, encoding="utf-8")
    output = tmp_path / "reports" / "datascrip" / "business_process"
    result = generate_business_process_inventory(
        make_graph(), make_symbols(), [str(tmp_path)], output,
        limit=10, max_depth=3, analyze_conditions=True,
    )
    assert result["trace_success_count"] == 2
    assert result["trace_failure_count"] == 0
    assert (output / "process_inventory.md").is_file()
    assert (output / "process_inventory.json").is_file()
    progress = __import__("json").loads((output / "candidate_progress.json").read_text(encoding="utf-8"))
    assert progress["complete"] is True
    assert progress["completed_count"] == 2
    assert progress["traces"]["Codeunit 60001"]["status"] == "generated"
    assert (output / "objects" / "Codeunit_60001.md").is_file()
    assert (output / "objects" / "Codeunit_60001.json").is_file()
    assert result["semantics"]["runtime_evaluated"] is False
    assert "Codeunit 60002.Update" in (output / "objects" / "Codeunit_60001.md").read_text()


def test_inventory_records_unavailable_source_trace_without_aborting(tmp_path):
    output = tmp_path / "reports" / "datascrip" / "business_process"
    result = generate_business_process_inventory(
        make_graph(), make_symbols(), [str(tmp_path)], output,
        limit=10, max_depth=2, analyze_conditions=False,
    )
    assert result["trace_failure_count"] == 2
    assert all(item["status"] == "unavailable" for item in result["traces"].values())
    assert (output / "process_inventory.json").is_file()


def test_inventory_offset_writes_a_disjoint_batch_checkpoint(tmp_path):
    parent = """OBJECT Codeunit 60001 Parent
{
  CODE
  {
    PROCEDURE Run@1();
    BEGIN
      Child.Update;
    END;
  }
}"""
    child = """OBJECT Codeunit 60002 Child
{
  CODE
  {
    PROCEDURE Update@1();
    BEGIN
      IF Ready THEN
        MESSAGE('ready');
    END;
  }
}"""
    (tmp_path / "parent.txt").write_text(parent, encoding="utf-8")
    (tmp_path / "child.txt").write_text(child, encoding="utf-8")
    output = tmp_path / "reports" / "datascrip" / "batch_001"
    graph = make_graph()
    graph.execute(
        "INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
        ("Codeunit 60003", "Codeunit", 60003, "Later", "CUSTOM", 0, 1, 0, 0, 20),
    )
    result = generate_business_process_inventory(
        graph, make_symbols(), [str(tmp_path)], output,
        limit=1, offset=1, max_depth=3, analyze_conditions=True,
    )
    progress = __import__("json").loads(
        (output / "candidate_progress.json").read_text(encoding="utf-8")
    )
    assert result["mapping"]["candidate_count"] == 1
    assert result["mapping"]["total_candidate_count"] == 3
    assert result["mapping"]["candidates"][0]["object"] == "Codeunit 60002"
    assert progress["offset"] == 1
    assert progress["candidate_count"] == 1
    assert progress["total_candidate_count"] == 3
    assert progress["batch_complete"] is True
    assert progress["complete"] is False
    assert progress["runtime_evaluated"] is False


def test_resume_from_next_offset_is_disjoint_and_contiguous(tmp_path):
    """Resume from a verified next_offset must not re-trace an earlier offset and
    must leave no gap. Guards against the parallel-run offset-40 duplication where
    a serial batch and a parallel worker both traced the same offset."""
    parent = """OBJECT Codeunit 60001 Parent
{
  CODE
  {
    PROCEDURE Run@1();
    BEGIN
      Child.Update;
    END;
  }
}"""
    child = """OBJECT Codeunit 60002 Child
{
  CODE
  {
    PROCEDURE Update@1();
    BEGIN
      IF Ready THEN
        MESSAGE('ready');
      END;
    END;
  }
}"""
    later = """OBJECT Codeunit 60003 Later
{
  CODE
  {
    PROCEDURE Run@1();
    BEGIN
      MESSAGE('later');
    END;
  }
}"""
    (tmp_path / "parent.txt").write_text(parent, encoding="utf-8")
    (tmp_path / "child.txt").write_text(child, encoding="utf-8")
    (tmp_path / "later.txt").write_text(later, encoding="utf-8")
    graph = make_graph()

    first = tmp_path / "reports" / "datascrip" / "business_process" / "batch_000"
    resume = tmp_path / "reports" / "datascrip" / "business_process" / "batch_001"
    first_result = generate_business_process_inventory(
        graph, make_symbols(), [str(tmp_path)], first,
        limit=1, offset=0, max_depth=3, analyze_conditions=True,
    )
    resume_result = generate_business_process_inventory(
        graph, make_symbols(), [str(tmp_path)], resume,
        limit=1, offset=1, max_depth=3, analyze_conditions=True,
    )
    first_obj = first_result["mapping"]["candidates"][0]["object"]
    resume_obj = resume_result["mapping"]["candidates"][0]["object"]
    assert first_obj != resume_obj, "resumed batch must not repeat the prior offset"
    covered = sorted({first_obj, resume_obj})
    assert covered == ["Codeunit 60001", "Codeunit 60002"], "coverage must start at 0 with no gap"
    first_progress = __import__("json").loads(
        (first / "candidate_progress.json").read_text(encoding="utf-8")
    )
    resume_progress = __import__("json").loads(
        (resume / "candidate_progress.json").read_text(encoding="utf-8")
    )
    assert first_progress["offset"] + first_progress["completed_count"] == resume_progress["offset"]


def test_inventory_generates_ui_navigation_report_for_zero_procedure_role_center(tmp_path):
    graph = make_graph()
    graph.execute(
        "INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
        ("Page 60010", "Page", 60010, "Warehouse Role Center", "CUSTOM", 0, 1, 0, 1, 0),
    )
    graph.execute(
        "INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
        ("Page 60011", "Page", 60011, "Warehouse Shipment List", "STANDARD_UNCHANGED", 1, 0, 0, 0, 1),
    )
    (tmp_path / "role_center.txt").write_text(
        """OBJECT Page 60010 Warehouse Role Center
{
  PROPERTIES
  {
    RunObject=Page 60011;
  }
}""",
        encoding="utf-8",
    )
    output = tmp_path / "reports" / "datascrip" / "business_process"
    result = generate_business_process_inventory(
        graph, make_symbols(), [str(tmp_path)], output,
        limit=1, max_depth=2, analyze_conditions=False,
    )

    candidate = result["mapping"]["candidates"][0]
    assert candidate["object"] == "Page 60010"
    assert candidate["reachable_procedure_count"] == 0
    assert result["trace_success_count"] == 1
    assert result["trace_failure_count"] == 0
    trace = result["traces"]["Page 60010"]
    assert trace["status"] == "generated"
    assert trace["analysis_kind"] == "ui_navigation"
    assert trace["navigation_entry_count"] == 1
    report_path = output / "objects" / "Page_60010.md"
    report_json_path = output / "objects" / "Page_60010.json"
    assert report_path.is_file()
    assert report_json_path.is_file()
    assert "Page 60011" in report_path.read_text(encoding="utf-8")
    report = __import__("json").loads(report_json_path.read_text(encoding="utf-8"))
    assert report["analysis_kind"] == "ui_navigation"
    assert report["semantics"]["runtime_executed"] is False


def test_inventory_writes_audit_report_when_candidate_has_no_supported_entrypoint(tmp_path):
    graph = make_graph()
    graph.execute(
        "INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
        ("Page 60012", "Page", 60012, "Unmapped Role Center", "CUSTOM", 0, 1, 0, 0, 0),
    )
    output = tmp_path / "reports" / "datascrip" / "business_process"
    result = generate_business_process_inventory(
        graph, make_symbols(), [str(tmp_path)], output,
        limit=1, max_depth=2, analyze_conditions=False,
    )

    candidate = result["mapping"]["candidates"][0]
    assert candidate["object"] == "Page 60012"
    assert result["trace_failure_count"] == 1
    trace = result["traces"]["Page 60012"]
    assert trace["status"] == "unavailable"
    assert trace["analysis_kind"] == "unavailable"
    assert trace["report"] == "objects/Page_60012.md"
    assert (output / "objects" / "Page_60012.md").is_file()
    assert (output / "objects" / "Page_60012.json").is_file()


def test_entrypoint_evidence_report_fills_gap_without_procedure_trace(tmp_path):
    from nav_ai.analysis.business_inventory import _write_entrypoint_evidence_report

    candidate = {
        "object": "Page 60003",
        "name": "Sales Review",
        "origin": "CHANGED",
        "procedure_count": 0,
    }
    bodies = {"entries": [{
        "object": "Page 60003",
        "entry_id": "Page 60003.Action[10].OnAction",
        "entry_kind": "page_action_body",
        "source": "page.txt",
        "source_label": "page.txt",
        "line_start": 20,
        "line_end": 24,
        "body": "BEGIN MESSAGE('Review'); END;",
        "runtime_invoked": False,
    }]}
    mapping = {"entries": [{
        "object": "Page 60003",
        "entry_id": "Page 60003.Action[10].OnAction",
        "direct_targets": [{
            "target": "Codeunit 60004.Run",
            "kind": "local_procedure_name_match",
            "confidence": "source_identifier_match",
        }],
        "downstream_table_usage": [],
    }]}
    extended = {"table_field_triggers": [], "typed_variable_calls": [],
                "dynamic_run_targets": [], "event_subscribers": [],
                "event_publishers": [], "job_queue_evidence": []}

    report = _write_entrypoint_evidence_report(
        candidate, bodies, mapping, extended, tmp_path
    )

    assert report is not None
    assert report["analysis_kind"] == "source_entrypoint_evidence"
    assert report["summary"]["entrypoint_body_count"] == 1
    assert report["entrypoint_call_mapping"][0]["direct_targets"][0]["target"] == "Codeunit 60004.Run"
    markdown = (tmp_path / "Page_60003.md").read_text(encoding="utf-8")
    assert "Page 60003.Action[10].OnAction" in markdown
    assert "Codeunit 60004.Run" in markdown
    assert "does not prove runtime invocation" in markdown


def test_entrypoint_evidence_report_returns_none_without_supported_evidence(tmp_path):
    from nav_ai.analysis.business_inventory import _write_entrypoint_evidence_report

    result = _write_entrypoint_evidence_report(
        {"object": "Report 60005"}, {"entries": []}, {"entries": []},
        {}, tmp_path,
    )
    assert result is None


def test_object_structure_report_preserves_zero_procedure_page_metadata(tmp_path):
    from nav_ai.analysis.business_inventory import _write_object_structure_report

    source = """OBJECT Page 60030 Warehouse Card
{
  PROPERTIES
  {
    SourceTable=27;
  }
  CONTROLS
  {
    { 1; 0; Group }
    {
      CaptionML=ENU=General;
    }
  }
}
"""
    candidate = {
        "object": "Page 60030",
        "name": "Warehouse Card",
        "origin": "CUSTOM",
        "procedure_count": 0,
    }
    catalog = {
        ("page", 60030): [{
            "source_path": "page60030.txt",
            "source_label": "page60030.txt",
            "object_name": "Warehouse Card",
            "object_line_offset": 0,
            "raw_block": source,
            "procedures": {},
        }]
    }

    report = _write_object_structure_report(candidate, catalog, tmp_path)

    assert report is not None
    assert report["analysis_kind"] == "object_structure"
    assert report["evidence_class"] in {"structural_source_evidence", "metadata_only"}
    assert report["semantics"]["business_process_confirmed"] is False
    assert (tmp_path / "Page_60030.md").is_file()
    assert (tmp_path / "Page_60030.json").is_file()
    assert "Warehouse Card" in (tmp_path / "Page_60030.md").read_text(encoding="utf-8")


def test_inventory_uses_structural_source_fallback_for_zero_procedure_page(tmp_path):
    graph = make_graph()
    graph.executescript("DELETE FROM edges; DELETE FROM table_usage; DELETE FROM procedures; DELETE FROM objects;")
    graph.execute(
        "INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
        ("Page 60031", "Page", 60031, "Warehouse Card", "CUSTOM", 0, 1, 0, 0, 0),
    )
    (tmp_path / "page60031.txt").write_text(
        """OBJECT Page 60031 Warehouse Card
{
  PROPERTIES
  {
    SourceTable=27;
  }
  CONTROLS
  {
    { 1; 0; Group }
    {
      CaptionML=ENU=General;
    }
  }
}
""",
        encoding="utf-8",
    )
    output = tmp_path / "reports" / "datascrip" / "business_process"

    result = generate_business_process_inventory(
        graph, make_symbols(), [str(tmp_path)], output,
        limit=1, max_depth=2, analyze_conditions=False,
    )

    trace = result["traces"]["Page 60031"]
    assert trace["status"] == "generated"
    assert trace["analysis_kind"] == "object_structure"
    assert trace["evidence_class"] in {"structural_source_evidence", "metadata_only"}
    report = __import__("json").loads(
        (output / "objects" / "Page_60031.json").read_text(encoding="utf-8")
    )
    assert report["semantics"]["business_process_confirmed"] is False
    assert report["object"]["id"] == 60031

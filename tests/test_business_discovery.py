"""Focused source/graph business discovery tests."""
import sqlite3

from nav_ai.business_discovery import discover_nav_entrypoint_candidates


def test_source_graph_evidence(tmp_path):
    folder = tmp_path / "search" / "datascrip"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("object", "DSShipment", "Codeunit", 60010, "DSShipment", "codeunit/Codeunit60010.txt", 1),
            ("procedure", "PostShipment", "Codeunit", 60010, "DSShipment", "codeunit/Codeunit60010.txt", 31),
        ])
    folder = tmp_path / "depgraph" / "datascrip"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO edges VALUES ('Codeunit 60010.PostShipment','Codeunit 80.Post','CALL',1)")
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 60010.PostShipment','Codeunit 60010','Table 36','WRITE',2)")
    result = discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path))
    assert result["status"] == "found"
    entry = result["candidates"][0]
    assert entry["identity"] == "Codeunit 60010.PostShipment"
    assert entry["source_evidence"]["line"] == 31
    assert entry["callees"][0]["node"] == "Codeunit 80.Post"
    assert entry["table_usage"][0]["operation"] == "WRITE"
    assert entry["entrypoint"]


def test_graph_missing_is_explicit(tmp_path):
    folder = tmp_path / "search" / "datascrip"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('object','DSCustom','Codeunit',60011,'DSCustom','codeunit/Codeunit60011.txt',1)")
    result = discover_nav_entrypoint_candidates("datascrip", "DSCustom", str(tmp_path))
    assert result["status"] == "found"
    assert result["graph_status"] == "missing"
    assert result["candidates"][0]["source_evidence"]["file"].endswith("Codeunit60011.txt")


def test_unknown_process_fails_closed(tmp_path):
    assert discover_nav_entrypoint_candidates("datascrip", "unknown", str(tmp_path))["status"] == "index_missing"


def test_opaque_custom_procedure_found_by_write_behavior(tmp_path):
    """WHAT: Opaque procedure with static WRITE; WHY: behavior-first retrieval."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('procedure','XQ7','Codeunit',60123,'Custom Handler','codeunit/Codeunit60123.txt',42)")
    depgraph = tmp_path / "depgraph" / "datascrip"
    depgraph.mkdir(parents=True)
    with sqlite3.connect(depgraph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 60123.XQ7','Codeunit 60123','Table 36','WRITE',1)")
    result = discover_nav_entrypoint_candidates("datascrip", "write", str(tmp_path))
    assert result["status"] == "found"
    entry = result["candidates"][0]
    assert entry["identity"] == "Codeunit 60123.XQ7"
    assert entry["behavior_evidence"]["operation"] == "WRITE"
    assert entry["behavior_evidence"]["runtime_executed"] is False
    assert entry["source_evidence"]["line"] == 42


def test_opaque_behavior_requires_indexed_source(tmp_path):
    """WHAT: Graph-only unknown node; WHY: never invent source provenance."""
    depgraph = tmp_path / "depgraph" / "datascrip"
    depgraph.mkdir(parents=True)
    with sqlite3.connect(depgraph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 99999.X','Codeunit 99999','Table 36','WRITE',1)")
    result = discover_nav_entrypoint_candidates("datascrip", "insert", str(tmp_path))
    assert result["status"] == "index_missing"
    assert not result["candidates"]


def test_discovery_fingerprint_isolated_and_selective(tmp_path):
    """WHAT: Hash source/graph indexes only; WHY: no candidate retrace."""
    from nav_ai.business_discovery import discovery_index_fingerprint
    baseline = discovery_index_fingerprint("datascrip", str(tmp_path))
    assert baseline["candidate_fingerprint_modified"] is False
    assert baseline["artifacts"]["symbols"] is None
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    db_file = search / "search.db"
    with sqlite3.connect(db_file) as db:
        db.execute("CREATE TABLE symbols(name TEXT)")
        db.execute("INSERT INTO symbols VALUES ('XQ7')")
    indexed = discovery_index_fingerprint("datascrip", str(tmp_path))
    assert indexed["fingerprint"] != baseline["fingerprint"]
    unrelated = tmp_path / "candidate_manifest.json"
    unrelated.write_text("changed")
    assert discovery_index_fingerprint("datascrip", str(tmp_path)) == indexed
    with sqlite3.connect(db_file) as db:
        db.execute("INSERT INTO symbols VALUES ('XQ8')")
    changed = discovery_index_fingerprint("datascrip", str(tmp_path))
    assert changed["fingerprint"] != indexed["fingerprint"]
    assert changed["artifacts"]["dependency_graph"] is None


def test_generic_write_does_not_claim_specific_mutation(tmp_path):
    """Generic graph WRITE is not evidence of INSERT, MODIFY or VALIDATE."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('procedure','XQ7','Codeunit',60123,'Opaque','codeunit/Codeunit60123.txt',42)")
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 60123.XQ7','Codeunit 60123','Table 36','WRITE',1)")
    assert discover_nav_entrypoint_candidates("datascrip", "write", str(tmp_path))["status"] == "found"
    for term in ("insert", "modify", "validation"):
        result = discover_nav_entrypoint_candidates("datascrip", term, str(tmp_path))
        assert not any(c["identity"] == "Codeunit 60123.XQ7" for c in result["candidates"])


def test_explicit_indexed_insert_and_modify_are_distinct(tmp_path):
    """Only operation-specific graph evidence can answer operation-specific queries."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("procedure", "X1", "Codeunit", 60123, "Opaque", "codeunit/Codeunit60123.txt", 10),
            ("procedure", "X2", "Codeunit", 60123, "Opaque", "codeunit/Codeunit60123.txt", 20),
        ])
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.executemany("INSERT INTO table_usage VALUES (?,?,?,?,?)", [
            ("Codeunit 60123.X1", "Codeunit 60123", "Table 36", "INSERT", 1),
            ("Codeunit 60123.X2", "Codeunit 60123", "Table 36", "MODIFY", 1),
        ])
    inserted = discover_nav_entrypoint_candidates("datascrip", "insert", str(tmp_path))
    modified = discover_nav_entrypoint_candidates("datascrip", "modify", str(tmp_path))
    assert [c["identity"] for c in inserted["candidates"]] == ["Codeunit 60123.X1"]
    assert [c["identity"] for c in modified["candidates"]] == ["Codeunit 60123.X2"]
    for result in (inserted, modified):
        assert result["candidates"][0]["behavior_evidence"]["operation_specificity"] == "explicit"
        assert result["candidates"][0]["behavior_evidence"]["runtime_executed"] is False


def test_discovery_fingerprint_tracks_graph_changes_without_candidate_mutation(tmp_path):
    """M4.13: graph changes invalidate discovery, candidate artifacts do not."""
    from nav_ai.business_discovery import discovery_index_fingerprint
    graph_dir = tmp_path / "depgraph" / "datascrip"
    graph_dir.mkdir(parents=True)
    graph_path = graph_dir / "depgraph.db"
    with sqlite3.connect(graph_path) as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("INSERT INTO edges VALUES ('Codeunit 1.X','Codeunit 2.Y','CALL',1)")
    before = discovery_index_fingerprint("datascrip", str(tmp_path))
    assert before["artifacts"]["dependency_graph"] is not None
    with sqlite3.connect(graph_path) as db:
        db.execute("INSERT INTO edges VALUES ('Codeunit 1.X','Codeunit 3.Z','CALL',1)")
    after = discovery_index_fingerprint("datascrip", str(tmp_path))
    assert before["fingerprint"] != after["fingerprint"]
    assert before["artifacts"]["symbols"] == after["artifacts"]["symbols"]
    assert after["candidate_fingerprint_modified"] is False
    (tmp_path / "candidate_manifest.json").write_text("changed candidate metadata")
    assert discovery_index_fingerprint("datascrip", str(tmp_path)) == after


def test_depgraph_scanner_emits_precise_cal_mutation_and_legacy_write():
    """M4.8 integration: scan source C/AL and preserve legacy WRITE consumers."""
    from nav_ai.analysis.depgraph import Index, scan
    block = """OBJECT Codeunit 60123 Opaque
  CODE
  {
    VAR
      Rec@1 : Record 36;
    PROCEDURE X1@1();
    BEGIN
      Rec.INSERT;
      Rec.MODIFY;
    END;
  }
"""
    objects = {("Codeunit", 60123): block, ("Table", 36): "OBJECT Table 36 Sales Header\n"}
    _, usage = scan(("Codeunit", 60123), block, Index(objects))
    operations = {op for (src, table, op), count in usage.items()
                  if table == "Table 36" and count > 0}
    assert {"WRITE", "INSERT", "MODIFY"} <= operations


def test_behavior_first_explicit_validate_delete_rename(tmp_path):
    """Behavior lookup must accept explicit verbs even with opaque names."""
    from nav_ai.business_discovery import discover_nav_entrypoint_candidates
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('procedure','XQ7','Codeunit',60123,'Opaque','codeunit/Codeunit60123.txt',42)")
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.executemany("INSERT INTO table_usage VALUES ('Codeunit 60123.XQ7','Codeunit 60123','Table 36',?,1)",
                       [("VALIDATE",), ("DELETE",), ("RENAME",)])
    for query, expected in [("validate", "VALIDATE"), ("validation", "VALIDATE"),
                            ("delete", "DELETE"), ("rename", "RENAME")]:
        result = discover_nav_entrypoint_candidates("datascrip", query, str(tmp_path))
        assert result["status"] == "found"
        assert result["candidates"][0]["behavior_evidence"]["operation"] == expected
        assert result["candidates"][0]["behavior_evidence"]["operation_specificity"] == "explicit"


def test_explicit_operation_evidence_ranks_above_generic_name_match(tmp_path):
    """Action-specific indexed evidence outranks a misleading object name."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("procedure", "Insert", "Codeunit", 60001, "Generic", "codeunit/Codeunit60001.txt", 10),
            ("procedure", "XQ7", "Codeunit", 60002, "Opaque", "codeunit/Codeunit60002.txt", 20),
        ])
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 60002.XQ7','Codeunit 60002','Table 36','INSERT',1)")
    result = discover_nav_entrypoint_candidates("datascrip", "insert", str(tmp_path))
    assert result["candidates"][0]["identity"] == "Codeunit 60002.XQ7"
    assert result["candidates"][0]["behavior_evidence"]["operation_specificity"] == "explicit"


def test_name_and_graph_evidence_are_fused(tmp_path):
    """A symbol found by name must not lose its explicit graph provenance."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('procedure','Insert','Codeunit',60001,'Generic','codeunit/Codeunit60001.txt',10)")
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 60001.Insert','Codeunit 60001','Table 36','INSERT',1)")
    result = discover_nav_entrypoint_candidates("datascrip", "insert", str(tmp_path))
    assert result["candidates"][0]["behavior_evidence"]["operation"] == "INSERT"
    assert result["candidates"][0]["confidence_basis"]["graph_evidence"] is True


def test_cross_object_call_expansion_requires_source_provenance(tmp_path):
    """One-hop CALL relations expose only source-indexed objects, not ghost nodes."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("object", "Opaque", "Codeunit", 60123, "Opaque", "codeunit/Codeunit60123.txt", 1),
            ("procedure", "XQ7", "Codeunit", 60123, "Opaque", "codeunit/Codeunit60123.txt", 20),
            ("object", "Posting Handler", "Codeunit", 60124, "Posting Handler", "codeunit/Codeunit60124.txt", 1),
        ])
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.executemany("INSERT INTO edges VALUES (?,?,?,?)", [
            ("Codeunit 60123.XQ7", "Codeunit 60124.Post", "CALL", 1),
            ("Codeunit 60123.XQ7", "Codeunit 99999.Missing", "CALL", 1),
            ("Codeunit 60123.XQ7", "Codeunit 60124.Post", "READ", 1),
        ])
    result = discover_nav_entrypoint_candidates("datascrip", "XQ7", str(tmp_path))
    assert result["status"] == "found"
    candidate = next(c for c in result["candidates"] if c["identity"] == "Codeunit 60123.XQ7")
    assert len(candidate["related_objects"]) == 1
    related = candidate["related_objects"][0]
    assert related["object_identity"] == "Codeunit 60124"
    assert related["relation"] == "calls"
    assert related["source_file"] == "codeunit/Codeunit60124.txt"
    assert related["runtime_executed"] is False
    assert any(e["node"] == "Codeunit 99999.Missing" for e in candidate["callees"])


def test_master_stage4_business_synonyms_resolve_only_source_indexed_names(tmp_path):
    """M4.10: query-side synonyms do not invent a custom NAV object."""
    from nav_ai.object_resolver import discover
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("object", "Whse.-Post", "Codeunit", 5763, "Whse.-Post", "codeunit/Codeunit5763.txt", 1),
            ("object", "Item Jnl.-Post", "Codeunit", 22, "Item Jnl.-Post", "codeunit/Codeunit22.txt", 1),
        ])
    for query, expected in [("warehouse posting", "Codeunit 5763"),
                            ("item journal posting", "Codeunit 22")]:
        result = discover("datascrip", query, str(tmp_path))
        assert result["status"] == "found"
        assert result["candidates"][0]["identity"] == expected
        assert result["candidates"][0]["provenance"]["alias_origin"] == "curated"
    assert discover("datascrip", "nonexistent shipping automation", str(tmp_path))["status"] == "not_found"


def test_master_stage4_confidence_is_evidence_quality_not_execution(tmp_path):
    """M4.11: missing graph cannot yield high confidence or executed claims."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('procedure','Post','Codeunit',60010,'Opaque','codeunit/Codeunit60010.txt',21)")
    result = discover_nav_entrypoint_candidates("datascrip", "Post", str(tmp_path))
    assert result["status"] == "found"
    item = result["candidates"][0]
    assert item["confidence"] != "high"
    assert item["confidence_basis"]["source_indexed"] is True
    assert item["confidence_basis"]["graph_evidence"] is False
    assert item["confidence_basis"]["runtime_executed"] is False
    assert item["entrypoint"] is True
    assert item["graph_status"] == "missing"
    assert "Static" in result["limitations"]


def test_master_stage4_document_and_event_call_behavior(tmp_path):
    """M4.8: opaque custom procedures are discoverable from indexed CALL targets."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("procedure", "XQ7", "Codeunit", 60123, "Opaque", "codeunit/Codeunit60123.txt", 21),
            ("procedure", "YQ8", "Codeunit", 60124, "Opaque", "codeunit/Codeunit60124.txt", 32),
        ])
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.executemany("INSERT INTO edges VALUES (?,?,?,?)", [
            ("Codeunit 60123.XQ7", "Codeunit 80.PostShipment", "CALL", 1),
            ("Codeunit 60124.YQ8", "Codeunit 50000.OnAfterPosting", "CALL", 1),
        ])
    for query, expected in [("document", "Codeunit 60123.XQ7"),
                            ("event", "Codeunit 60124.YQ8")]:
        result = discover_nav_entrypoint_candidates("datascrip", query, str(tmp_path))
        assert result["status"] == "found"
        candidate = next(c for c in result["candidates"] if c["identity"] == expected)
        assert candidate["behavior_evidence"]["relation"] == "CALL"
        assert candidate["behavior_evidence"]["runtime_executed"] is False
        assert candidate["source_evidence"]["line"] > 0


def test_stage9_wms_query_does_not_misidentify_generic_posting_call(tmp_path):
    """A generic posting CALL is not sufficient evidence of warehouse WMS."""
    search = tmp_path / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('procedure','RunCheck','Codeunit',11,'Gen. Jnl.-Check Line','codeunit/Codeunit11.txt',49)")
    graph = tmp_path / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.execute("INSERT INTO edges VALUES ('Codeunit 11.RunCheck','Codeunit 80.Post','CALL',1)")
    result = discover_nav_entrypoint_candidates("datascrip", "posting order gudang WMS", str(tmp_path))
    assert result["status"] == "insufficient_evidence"
    assert result["candidates"] == []
    assert "Generic posting" in result["limitations"]

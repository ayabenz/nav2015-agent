"""Stage 6: evidence-grounded business query acceptance, no analyzer retracing."""
import sqlite3
import time

from nav_ai.business_discovery import discover_nav_entrypoint_candidates


def _indexed_case(root):
    search = root / "search" / "datascrip"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("object", "Sales-Post", "Codeunit", 80, "Sales-Post", "codeunit/Codeunit80.txt", 1),
            ("procedure", "Post", "Codeunit", 80, "Sales-Post", "codeunit/Codeunit80.txt", 45),
            ("object", "DS Shipment Posting", "Codeunit", 60010, "DS Shipment Posting", "codeunit/Codeunit60010.txt", 1),
            ("procedure", "PostShipment", "Codeunit", 60010, "DS Shipment Posting", "codeunit/Codeunit60010.txt", 31),
            ("object", "Unrelated Approval", "Page", 60011, "Unrelated Approval", "page/Page60011.txt", 1),
        ])
    graph = root / "depgraph" / "datascrip"
    graph.mkdir(parents=True)
    with sqlite3.connect(graph / "depgraph.db") as db:
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INT)")
        db.executemany("INSERT INTO edges VALUES (?,?,?,?)", [
            ("Codeunit 60010.PostShipment", "Codeunit 80.Post", "CALL", 1),
            ("Page 60011.OnAction", "Codeunit 60010.PostShipment", "CALL", 1),
        ])
        db.execute("INSERT INTO table_usage VALUES ('Codeunit 60010.PostShipment','Codeunit 60010','Table 36','WRITE',2)")


def test_business_alias_and_provenance(tmp_path):
    _indexed_case(tmp_path)
    result = discover_nav_entrypoint_candidates("datascrip", "sales posting", str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Codeunit 80"
    assert result["candidates"][0]["match_reason"].startswith("business_alias:")
    assert result["candidates"][0]["source_evidence"] == {"file": "codeunit/Codeunit80.txt", "line": 1}
    assert result["limitations"].startswith("Static references only")


def test_custom_entrypoint_graph_and_table_usage(tmp_path):
    _indexed_case(tmp_path)
    result = discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path))
    candidate = result["candidates"][0]
    assert candidate["identity"] == "Codeunit 60010.PostShipment"
    assert candidate["entrypoint"] is False  # a caller exists; do not invent root entrypoint
    assert candidate["callers"][0]["node"] == "Page 60011.OnAction"
    assert candidate["callees"][0]["node"] == "Codeunit 80.Post"
    assert candidate["table_usage"][0] == {"table": "Table 36", "operation": "WRITE", "count": 2}
    assert candidate["source_evidence"]["line"] == 31


def test_unrelated_query_has_no_false_positive(tmp_path):
    _indexed_case(tmp_path)
    result = discover_nav_entrypoint_candidates("datascrip", "credit limit", str(tmp_path))
    assert result["status"] == "not_found"
    assert result["candidates"] == []


def test_repeat_queries_are_read_only_and_deterministic(tmp_path):
    _indexed_case(tmp_path)
    db = tmp_path / "search" / "datascrip" / "search.db"
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    before = (db.stat().st_mtime_ns, graph.stat().st_mtime_ns)
    start = time.monotonic()
    first = discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path))
    for _ in range(30):
        assert discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path)) == first
    assert (db.stat().st_mtime_ns, graph.stat().st_mtime_ns) == before
    assert time.monotonic() - start < 10  # generous CI regression guard, not a benchmark


def test_master_stage4_confidence_is_explicit_and_evidence_bounded(tmp_path):
    _indexed_case(tmp_path)
    result = discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path))
    item = result["candidates"][0]
    assert item["confidence"] == "high"
    assert item["confidence_basis"] == {
        "name_score": item["score"], "source_indexed": True,
        "graph_evidence": True, "runtime_executed": False,
    }
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    graph.unlink()
    without_graph = discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path))
    item = without_graph["candidates"][0]
    assert item["confidence"] == "medium"
    assert item["confidence_basis"]["graph_evidence"] is False
    assert item["graph_status"] == "missing"


def test_master_stage4_opaque_custom_name_discovered_by_indexed_call(tmp_path):
    _indexed_case(tmp_path)
    search = tmp_path / "search" / "datascrip" / "search.db"
    with sqlite3.connect(search) as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", (
            "procedure", "Execute", "Codeunit", 60055, "XYZ_7",
            "codeunit/Codeunit60055.txt", 17))
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    with sqlite3.connect(graph) as db:
        db.execute("INSERT INTO edges VALUES (?,?,?,?)", (
            "Codeunit 60055.Execute", "Codeunit 80.PostShipment", "CALL", 1))
    result = discover_nav_entrypoint_candidates("datascrip", "shipment", str(tmp_path))
    assert result["status"] == "found"
    candidate = next(c for c in result["candidates"] if c["identity"] == "Codeunit 60055.Execute")
    assert candidate["match_reason"] == "indexed_call_behavior"
    assert candidate["behavior_evidence"]["destination"] == "Codeunit 80.PostShipment"
    assert candidate["source_evidence"]["line"] == 17
    assert candidate["confidence"] == "medium"
    assert candidate["confidence_basis"]["runtime_executed"] is False


def test_master_stage4_behavior_does_not_fabricate_unindexed_callers(tmp_path):
    _indexed_case(tmp_path)
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    with sqlite3.connect(graph) as db:
        db.execute("INSERT INTO edges VALUES (?,?,?,?)", (
            "Codeunit 99999.Execute", "Codeunit 80.PostShipment", "CALL", 1))
    result = discover_nav_entrypoint_candidates("datascrip", "shipment", str(tmp_path))
    assert result["status"] == "found"  # Existing source-name matches are allowed.
    assert all(c["identity"] != "Codeunit 99999.Execute" for c in result["candidates"])


def test_master_stage4_behavior_fallback_is_read_only(tmp_path):
    _indexed_case(tmp_path)
    search = tmp_path / "search" / "datascrip" / "search.db"
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    with sqlite3.connect(search) as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", (
            "procedure", "Execute", "Codeunit", 60055, "XYZ_7",
            "codeunit/Codeunit60055.txt", 17))
    with sqlite3.connect(graph) as db:
        db.execute("INSERT INTO edges VALUES (?,?,?,?)", (
            "Codeunit 60055.Execute", "Codeunit 80.PostShipment", "CALL", 1))
    before = (search.read_bytes(), graph.read_bytes())
    first = discover_nav_entrypoint_candidates("datascrip", "shipment", str(tmp_path))
    assert first == discover_nav_entrypoint_candidates("datascrip", "shipment", str(tmp_path))
    assert before == (search.read_bytes(), graph.read_bytes())


def test_master_stage4_fusion_ranks_name_above_behavior_independent_of_edge_order(tmp_path):
    _indexed_case(tmp_path)
    search = tmp_path / "search" / "datascrip" / "search.db"
    with sqlite3.connect(search) as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", (
            "procedure", "Execute", "Codeunit", 60055, "XYZ_7",
            "codeunit/Codeunit60055.txt", 17))
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    with sqlite3.connect(graph) as db:
        db.execute("INSERT INTO edges VALUES (?,?,?,?)", (
            "Codeunit 60055.Execute", "Codeunit 80.PostShipment", "CALL", 1))
    result = discover_nav_entrypoint_candidates("datascrip", "shipment", str(tmp_path), limit=20)
    assert result["status"] == "found"
    names = [c["identity"] for c in result["candidates"]]
    assert "Codeunit 60055.Execute" in names
    assert "Codeunit 60010.PostShipment" in names
    assert result["candidates"][0]["score"] >= result["candidates"][-1]["score"]
    assert result["total_ranked"] == len(names)
    assert result == discover_nav_entrypoint_candidates("datascrip", "shipment", str(tmp_path), limit=20)


def test_master_stage4_legacy_graph_fails_soft_with_source_evidence(tmp_path):
    _indexed_case(tmp_path)
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    graph.unlink()
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE legacy(id INT)")
    result = discover_nav_entrypoint_candidates("datascrip", "PostShipment", str(tmp_path))
    assert result["status"] == "found"
    assert result["graph_status"] == "unavailable"
    assert result["candidates"][0]["graph_status"] == "unavailable"
    assert result["candidates"][0]["source_evidence"]["line"] == 31


def test_master_stage4_candidate_manifest_fusion_is_optional_and_source_anchored(tmp_path):
    import json
    _indexed_case(tmp_path)
    root = tmp_path / "candidate-results"
    root.mkdir()
    manifest = {
        "schema_version": 1, "total_candidate_count": 1,
        "completed_candidate_count": 1, "remaining_candidate_count": 0,
        "source_sha": "source-1", "analysis_fingerprint": "analysis-1",
        "global_analysis_fingerprint": "global-1",
        "candidates": {
            "Codeunit 80": {
                "candidate_id": "Codeunit 80", "status": "completed",
                "source_sha": "source-1", "analysis_fingerprint": "analysis-1",
                "global_analysis_fingerprint": "global-1",
                "domain": "sales", "role_hint": "posting_or_transaction_candidate",
                "evidence_class": "source_dependency_evidence",
            }
        },
    }
    (root / "candidate_manifest.json").write_text(json.dumps(manifest))
    result = discover_nav_entrypoint_candidates(
        "datascrip", "sales posting", str(tmp_path), candidate_results_dir=str(root))
    assert result["candidate_inventory"]["status"] == "validated"
    candidate = result["candidates"][0]
    assert candidate["candidate_evidence"]["candidate_id"] == "Codeunit 80"
    assert candidate["candidate_evidence"]["domain"] == "sales"
    assert candidate["candidate_evidence"]["runtime_executed"] is False
    assert "candidate_evidence" not in discover_nav_entrypoint_candidates(
        "datascrip", "sales posting", str(tmp_path))["candidates"][0]
    manifest["completed_candidate_count"] = 0
    manifest["remaining_candidate_count"] = 1
    (root / "candidate_manifest.json").write_text(json.dumps(manifest))
    partial = discover_nav_entrypoint_candidates(
        "datascrip", "sales posting", str(tmp_path), candidate_results_dir=str(root))
    assert partial["candidate_inventory"]["status"] == "unavailable"  # Invalid coverage counters fail closed.
    assert "candidate_evidence" not in partial["candidates"][0]


def test_master_stage4_candidate_manifest_does_not_fabricate_source_objects(tmp_path):
    import json
    _indexed_case(tmp_path)
    root = tmp_path / "candidate-results"
    root.mkdir()
    manifest = {
        "total_candidate_count": 1, "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
        "candidates": {"Codeunit 99999": {
            "candidate_id": "Codeunit 99999", "status": "completed",
            "candidate_name": "OpaqueCustom"}},
    }
    (root / "candidate_manifest.json").write_text(json.dumps(manifest))
    result = discover_nav_entrypoint_candidates(
        "datascrip", "OpaqueCustom", str(tmp_path), candidate_results_dir=str(root))
    assert result["status"] == "not_found"
    assert result["candidates"] == []

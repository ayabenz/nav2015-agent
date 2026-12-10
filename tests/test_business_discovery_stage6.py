"""Stage 6: evidence-grounded business query acceptance, no analyzer retracing."""
import sqlite3
import time

from nav_ai.business_discovery import discover_business_process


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
    result = discover_business_process("datascrip", "sales posting", str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Codeunit 80"
    assert result["candidates"][0]["match_reason"].startswith("business_alias:")
    assert result["candidates"][0]["source_evidence"] == {"file": "codeunit/Codeunit80.txt", "line": 1}
    assert result["limitations"].startswith("Static references only")


def test_custom_entrypoint_graph_and_table_usage(tmp_path):
    _indexed_case(tmp_path)
    result = discover_business_process("datascrip", "PostShipment", str(tmp_path))
    candidate = result["candidates"][0]
    assert candidate["identity"] == "Codeunit 60010.PostShipment"
    assert candidate["entrypoint"] is False  # a caller exists; do not invent root entrypoint
    assert candidate["callers"][0]["node"] == "Page 60011.OnAction"
    assert candidate["callees"][0]["node"] == "Codeunit 80.Post"
    assert candidate["table_usage"][0] == {"table": "Table 36", "operation": "WRITE", "count": 2}
    assert candidate["source_evidence"]["line"] == 31


def test_unrelated_query_has_no_false_positive(tmp_path):
    _indexed_case(tmp_path)
    result = discover_business_process("datascrip", "credit limit", str(tmp_path))
    assert result["status"] == "not_found"
    assert result["candidates"] == []


def test_repeat_queries_are_read_only_and_deterministic(tmp_path):
    _indexed_case(tmp_path)
    db = tmp_path / "search" / "datascrip" / "search.db"
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    before = (db.stat().st_mtime_ns, graph.stat().st_mtime_ns)
    start = time.monotonic()
    first = discover_business_process("datascrip", "PostShipment", str(tmp_path))
    for _ in range(30):
        assert discover_business_process("datascrip", "PostShipment", str(tmp_path)) == first
    assert (db.stat().st_mtime_ns, graph.stat().st_mtime_ns) == before
    assert time.monotonic() - start < 10  # generous CI regression guard, not a benchmark


def test_master_stage4_confidence_is_explicit_and_evidence_bounded(tmp_path):
    _indexed_case(tmp_path)
    result = discover_business_process("datascrip", "PostShipment", str(tmp_path))
    item = result["candidates"][0]
    assert item["confidence"] == "high"
    assert item["confidence_basis"] == {
        "name_score": item["score"], "source_indexed": True,
        "graph_evidence": True, "runtime_executed": False,
    }
    graph = tmp_path / "depgraph" / "datascrip" / "depgraph.db"
    graph.unlink()
    without_graph = discover_business_process("datascrip", "PostShipment", str(tmp_path))
    item = without_graph["candidates"][0]
    assert item["confidence"] == "medium"
    assert item["confidence_basis"]["graph_evidence"] is False
    assert item["graph_status"] == "missing"

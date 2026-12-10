"""Focused source/graph business discovery tests."""
import sqlite3

from nav_ai.business_discovery import discover_business_process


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
    result = discover_business_process("datascrip", "PostShipment", str(tmp_path))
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
    result = discover_business_process("datascrip", "DSCustom", str(tmp_path))
    assert result["status"] == "found"
    assert result["graph_status"] == "missing"
    assert result["candidates"][0]["source_evidence"]["file"].endswith("Codeunit60011.txt")


def test_unknown_process_fails_closed(tmp_path):
    assert discover_business_process("datascrip", "unknown", str(tmp_path))["status"] == "index_missing"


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
    result = discover_business_process("datascrip", "insert", str(tmp_path))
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
    result = discover_business_process("datascrip", "insert", str(tmp_path))
    assert result["status"] == "index_missing"
    assert not result["candidates"]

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


def test_mcp_contract_discovery_tool(tmp_path):
    from nav_ai.agent_contract import call_tool, list_tools
    assert "discover_business_process" in {item["name"] for item in list_tools()}
    result = call_tool("discover_business_process", {
        "company": "datascrip", "query": "unknown", "data_dir": str(tmp_path),
    })
    assert result["status"] == "success"
    assert result["result"]["status"] == "index_missing"

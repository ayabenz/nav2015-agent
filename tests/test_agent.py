from __future__ import annotations

import json
import sqlite3
import zipfile
from pathlib import Path

from nav_ai.agent import answer_question, main


def _indexes(root):
    graph = root / "depgraph" / "demo" / "depgraph.db"
    symbols = root / "search" / "demo" / "search.db"
    graph.parent.mkdir(parents=True)
    symbols.parent.mkdir(parents=True)
    with sqlite3.connect(graph) as db:
        db.executescript("""
            CREATE TABLE objects(node TEXT PRIMARY KEY,type TEXT,id INT,name TEXT,origin TEXT,
                in_original INT,semantic_change INT,procedures INT,out_edges INT,in_edges INT);
            CREATE TABLE procedures(node TEXT PRIMARY KEY,object_node TEXT,name TEXT,line INT,is_local INT,origin TEXT);
            CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INT,new_vs_original INT,src_object TEXT,dst_object TEXT);
            CREATE TABLE table_usage(src TEXT,src_origin TEXT,table_node TEXT,table_name TEXT,usage TEXT,
                count INT,new_vs_original INT,src_object TEXT);
            INSERT INTO objects VALUES
                ('Codeunit 80','Codeunit',80,'Sales-Post','MODIFIED_STANDARD',1,1,1,0,1),
                ('Table 36','Table',36,'Sales Header','STANDARD',1,0,0,0,1);
            INSERT INTO procedures VALUES
                ('Codeunit 80.PostItemJnlLine','Codeunit 80','PostItemJnlLine',100,0,'CHANGED'),
                ('Codeunit 50081.Receive','Codeunit 50081','Receive',20,0,'CUSTOM');
            INSERT INTO edges VALUES
                ('Codeunit 50081.Receive','Codeunit 80.PostItemJnlLine','CALL',1,1,'Codeunit 50081','Codeunit 80');
            INSERT INTO table_usage VALUES
                ('Codeunit 80.PostItemJnlLine','CHANGED','Table 36','Sales Header','READ',2,1,'Codeunit 80');
        """)
    with sqlite3.connect(symbols) as db:
        db.execute("""CREATE TABLE symbols(kind TEXT,name TEXT,num INT,object_type TEXT,object_id INT,
                      object_name TEXT,detail TEXT,source_file TEXT,line INT,line_end INT)""")
        db.execute("INSERT INTO symbols VALUES(?,?,?,?,?,?,?,?,?,?)",
                   ("procedure", "PostItemJnlLine", None, "Codeunit", 80, "Sales-Post",
                    "PostItemJnlLine()", "Codeunit_80.txt", 100, 180))
    source_dir = root / "input" / "demo"
    source_dir.mkdir(parents=True)
    source_lines = [f"// source line {number}" for number in range(1, 201)]
    source_lines[99] = "PROCEDURE PostItemJnlLine()"
    source_lines[100] = "BEGIN"
    source_lines[101] = "  // posting logic"
    (source_dir / "Codeunit_80.txt").write_text("\n".join(source_lines), encoding="utf-8")
    return root


def test_agent_routes_direct_caller_question(tmp_path):
    root = _indexes(tmp_path)
    result = answer_question("demo", "Siapa memanggil Codeunit 80.PostItemJnlLine?", root)
    assert result["intent"] == "direct_callers"
    assert result["evidence"][0]["node"] == "Codeunit 50081.Receive"
    assert result["runtime_executed"] is False


def test_agent_routes_procedure_detail(tmp_path):
    root = _indexes(tmp_path)
    result = answer_question("demo", "Jelaskan Codeunit 80.PostItemJnlLine", root)
    assert result["intent"] == "procedure_detail"
    assert result["evidence"]["line"] == 100


def test_agent_routes_object_detail(tmp_path):
    root = _indexes(tmp_path)
    result = answer_question("demo", "Tampilkan Codeunit 80", root)
    assert result["intent"] == "object_detail"
    assert result["evidence"]["name"] == "Sales-Post"


def test_agent_routes_symbol_search_without_canonical_node(tmp_path):
    root = _indexes(tmp_path)
    result = answer_question("demo", "Cari PostItemJnlLine", root)
    assert result["intent"] == "symbol_search"
    assert result["evidence"][0]["source_file"] == "Codeunit_80.txt"



def test_agent_returns_line_numbered_source_for_symbol_search(tmp_path):
    root = _indexes(tmp_path)
    result = answer_question("demo", "Cari PostItemJnlLine", root)
    evidence = result["evidence"][0]
    assert evidence["source_resolution"] == "resolved"
    assert evidence["source_citation"] == "Codeunit_80.txt:100-180"
    assert "100: PROCEDURE PostItemJnlLine()" in evidence["source_snippet"]


def test_agent_returns_source_for_procedure_detail(tmp_path):
    root = _indexes(tmp_path)
    result = answer_question("demo", "Jelaskan Codeunit 80.PostItemJnlLine", root)
    assert result["evidence"]["source_resolution"] == "resolved"
    assert result["evidence"]["source_citation"] == "Codeunit_80.txt:100-180"
    assert "101: BEGIN" in result["evidence"]["source_snippet"]



def test_nav_agent_question_benchmark(tmp_path):
    root = _indexes(tmp_path)
    benchmark_path = Path(__file__).parent / "fixtures" / "nav_agent_benchmark.json"
    cases = json.loads(benchmark_path.read_text(encoding="utf-8"))
    for case in cases:
        result = answer_question("demo", case["question"], root)
        assert result["intent"] == case["intent"], case["question"]
        assert result["runtime_executed"] is False
        expected = case["expected_evidence"]
        serialized = json.dumps(result["evidence"], ensure_ascii=False)
        if expected:
            assert expected in serialized, case["question"]
        else:
            assert result["evidence"] == [], case["question"]



def test_agent_interactive_read_only_session(tmp_path, monkeypatch, capsys):
    root = _indexes(tmp_path)
    prompts = iter(["Cari PostItemJnlLine", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(prompts))
    exit_code = main(["--company", "demo", "--data-dir", str(root), "--interactive", "--json"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "NAV Agent ready for demo" in output
    assert '"intent": "symbol_search"' in output
    assert '"runtime_executed": false' in output



def test_agent_resolves_source_snippet_from_zip_export(tmp_path):
    root = _indexes(tmp_path)
    source_dir = root / "input" / "demo"
    source_path = source_dir / "Codeunit_80.txt"
    source_text = source_path.read_text(encoding="utf-8")
    source_path.unlink()
    archive = source_dir / "nav_export.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("objects/Codeunit_80.txt", source_text)
    result = answer_question("demo", "Cari PostItemJnlLine", root)
    evidence = result["evidence"][0]
    assert evidence["source_resolution"] == "resolved"
    assert evidence["source_citation"] == "nav_export.zip!/objects/Codeunit_80.txt:100-180"
    assert "100: PROCEDURE PostItemJnlLine()" in evidence["source_snippet"]



def test_agent_routes_condition_explanation_to_existing_control_flow_analyzer(tmp_path):
    root = _indexes(tmp_path)
    source = """OBJECT Codeunit 80 Sales-Post
{
  OBJECT-PROPERTIES
  {
  }
  CODE
  {
    PROCEDURE PostItemJnlLine()
    BEGIN
      IF TRUE THEN
        MESSAGE('posting');
    END;
  }
}
"""
    source_path = root / "input" / "demo" / "Codeunit_80.txt"
    source_path.write_text(source, encoding="utf-8")
    lines = source.splitlines()
    procedure_line = next(i for i, line in enumerate(lines, 1) if "PROCEDURE PostItemJnlLine" in line)
    with sqlite3.connect(root / "search" / "demo" / "search.db") as db:
        db.execute("UPDATE symbols SET source_file=?,line=?,line_end=? WHERE name=?",
                   ("Codeunit_80.txt", procedure_line, len(lines), "PostItemJnlLine"))
    result = answer_question("demo", "Jelaskan kondisi Codeunit 80.PostItemJnlLine", root)
    assert result["intent"] == "condition_explanation"
    assert result["evidence"]["control_flow"]["analysis"] == "static_source_structure"
    assert result["evidence"]["control_flow"]["nodes"]
    assert result["evidence"]["runtime_evaluated"] is False


def test_agent_routes_process_trace_to_existing_call_graph_tracer(tmp_path, monkeypatch):
    root = _indexes(tmp_path)
    called = {}

    def fake_trace(graph, start, source_roots, **kwargs):
        called["start"] = start
        called["source_roots"] = source_roots
        called["kwargs"] = kwargs
        return {"start": start, "procedures": [], "truncated": False}

    monkeypatch.setattr("nav_ai.agent.trace_call_graph", fake_trace)
    result = answer_question("demo", "Telusuri alur proses Codeunit 80", root)
    assert result["intent"] == "process_trace"
    assert called["start"] == "Codeunit 80"
    assert called["source_roots"] == [str(root / "input" / "demo")]
    assert called["kwargs"]["max_depth"] == 5
    assert called["kwargs"]["max_nodes"] == 5000
    assert called["kwargs"]["analyze_conditions"] is False
    assert called["kwargs"]["max_interprocedural_depth"] == 2
    assert isinstance(called["kwargs"]["symbols"], sqlite3.Connection)
    assert result["runtime_executed"] is False


def test_agent_process_trace_honors_remote_execution_budget(tmp_path, monkeypatch):
    root = _indexes(tmp_path)
    called = {}

    def fake_trace(graph, start, source_roots, **kwargs):
        called.update(kwargs)
        return {"start": start, "procedures": [], "truncated": True}

    monkeypatch.setenv("NAV_MCP_TRACE_MAX_DEPTH", "2")
    monkeypatch.setenv("NAV_MCP_TRACE_MAX_NODES", "1000")
    monkeypatch.setenv("NAV_MCP_TRACE_INTERPROCEDURAL_DEPTH", "1")
    monkeypatch.setattr("nav_ai.agent.trace_call_graph", fake_trace)
    result = answer_question("demo", "Telusuri alur proses Codeunit 80", root)
    assert result["intent"] == "process_trace"
    assert called["max_depth"] == 2
    assert called["max_nodes"] == 1000
    assert called["analyze_conditions"] is False
    assert called["max_interprocedural_depth"] == 1

"""Exact production candidate-trace checkpoint and output parity with Rust BFS."""
import os
import sqlite3

from nav_ai.analysis.source_discovery import trace_call_graph
from nav_ai.analysis import entrypoint_extended


def _graph():
    db=sqlite3.connect(":memory:")
    db.row_factory=sqlite3.Row
    db.executescript("""
    CREATE TABLE objects(node TEXT, type TEXT, id INTEGER, name TEXT);
    CREATE TABLE procedures(node TEXT, object_node TEXT, name TEXT, line INT, is_local INT, origin TEXT);
    CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
    CREATE TABLE table_usage(src TEXT, table_node TEXT, table_name TEXT, usage TEXT, count INT, new_vs_original INT, src_object TEXT);
    INSERT INTO objects VALUES ('Codeunit 80', 'Codeunit',80,'Sales Post');
    INSERT INTO objects VALUES ('Codeunit 81', 'Codeunit',81,'Other');
    INSERT INTO procedures VALUES ('Codeunit 80.A','Codeunit 80','A',1,0,'CUSTOM');
    INSERT INTO procedures VALUES ('Codeunit 80.B','Codeunit 80','B',1,0,'CUSTOM');
    INSERT INTO procedures VALUES ('Codeunit 81.C','Codeunit 81','C',1,0,'CUSTOM');
    INSERT INTO procedures VALUES ('Codeunit 81.D','Codeunit 81','D',1,0,'CUSTOM');
    INSERT INTO edges VALUES ('Codeunit 80.A','Codeunit 80.B','CALL');
    INSERT INTO edges VALUES ('Codeunit 80.A','Codeunit 81','CALL');
    INSERT INTO edges VALUES ('Codeunit 80.A','Missing.Proc','CALL');
    INSERT INTO edges VALUES ('Codeunit 80.B','Codeunit 81.C','CALL');
    INSERT INTO edges VALUES ('Codeunit 81.C','Codeunit 80.A','CALL');
    INSERT INTO edges VALUES ('Codeunit 81.C','Codeunit 81.D','CALL');
    """)
    return db


def test_native_candidate_call_graph_exact_checkpoint_resume_parity(tmp_path, monkeypatch):
    db=_graph()
    try:
        def trace(mode, depth, budget, checkpoint=None):
            monkeypatch.setenv("NAV_CALL_GRAPH_BACKEND",mode)
            return trace_call_graph(db,"Codeunit 80",[str(tmp_path)],
                                    max_depth=depth,max_nodes=budget,
                                    checkpoint=checkpoint,checkpoint_identity="native-parity-v1")
        for depth,budget in ((0,10),(1,10),(2,10),(5,10),(5,2),(2,3)):
            py=trace("python",depth,budget)
            rs=trace("rust",depth,budget)
            assert rs==py, f"candidate report differs: depth={depth}, nodes={budget}"
        py_first=trace("python",1,10)
        rs_first=trace("rust",1,10)
        assert py_first["traversal_checkpoint"] == rs_first["traversal_checkpoint"]
        py_resumed=trace("python",5,10,py_first["traversal_checkpoint"])
        rs_resumed=trace("rust",5,10,rs_first["traversal_checkpoint"])
        assert py_resumed == rs_resumed
        assert py_resumed == trace("python",5,10)
        assert rs_resumed == trace("rust",5,10)
    finally:
        db.close()


def test_receiver_scanner_backend_is_used_and_fail_closed(monkeypatch):
    monkeypatch.setenv("NAV_RECEIVER_CALL_SCANNER","rust")
    assert entrypoint_extended._native_receiver_calls is not None
    import re
    sample="SalesCU.Post(); Rec.GET(1);"
    pattern=re.compile(r"\b([A-Za-z_][\w]*)\s*\.\s*([A-Za-z_][\w]*)\s*(?:\(|;)",re.I)
    expected=[(m.group(1),m.group(2),m.start()) for m in pattern.finditer(sample)]
    assert entrypoint_extended._receiver_calls(sample)==expected
    monkeypatch.setenv("NAV_RECEIVER_CALL_SCANNER","python")
    assert entrypoint_extended._receiver_calls(sample)==expected
    monkeypatch.setenv("NAV_RECEIVER_CALL_SCANNER","rust")
    # Unicode source safely uses Python offset counting without pretending bytes match.
    assert entrypoint_extended._receiver_calls("Ä.B(); SalesCU.Post();")==[
        (m.group(1),m.group(2),m.start()) for m in pattern.finditer("Ä.B(); SalesCU.Post();")
    ]

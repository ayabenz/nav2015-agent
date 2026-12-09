import json
import runpy
import sqlite3
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/postprocessing/recursive_cycles.py"
scc = runpy.run_path(str(SCRIPT))


def test_direct_mutual_and_shared_callee():
    edges = [("A.f", "A.f"), ("B.f", "C.f"), ("C.f", "B.f"),
             ("A.f", "D.f"), ("B.f", "D.f")]
    result = scc["analyze_cycles"]([], edges)
    assert [c["kind"] for c in result["cycles"]] == ["direct", "mutual"]
    assert result["cycles"][1]["objects"] == ["B", "C"]
    assert result == scc["analyze_cycles"]([], reversed(edges))


def test_large_cycle_without_python_recursion():
    nodes = [f"A.f{i}" for i in range(3000)]
    result = scc["analyze_cycles"](nodes, zip(nodes, nodes[1:] + nodes[:1]))
    assert result["cycle_count"] == 1
    assert len(result["cycles"][0]["members"]) == 3000


def test_partial_graph_and_fingerprint():
    trace = {"call_edges": [{"src": "A.f", "dst": "A.f"}],
             "traversal_checkpoint": {"frontier": ["A.f"]}}
    partial = scc["analyze_trace"](trace)
    assert partial["coverage"] == "partial"
    trace["traversal_checkpoint"]["frontier"] = []
    complete = scc["analyze_trace"](trace)
    assert partial["scc_fingerprint"] != complete["scc_fingerprint"]


def test_zip_and_sqlite_are_read_only(tmp_path):
    archive = tmp_path / "candidate.zip"
    trace = {"call_edges": [{"src": "A.f", "dst": "A.f"}]}
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("process_inventory.json", json.dumps({"traces": {"A": trace}}))
    before = archive.read_bytes()
    output = tmp_path / "cycles.json"
    subprocess.run([sys.executable, str(SCRIPT), str(archive), "--output", str(output)], check=True)
    assert json.loads(output.read_text())["A"]["cycle_count"] == 1
    assert archive.read_bytes() == before
    db_path = tmp_path / "graph.sqlite"
    with sqlite3.connect(db_path) as db:
        db.executescript("CREATE TABLE procedures(node TEXT); CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT); INSERT INTO procedures VALUES ('A.f'); INSERT INTO edges VALUES ('A.f','A.f','CALL');")
    before = db_path.read_bytes()
    output = tmp_path / "global.json"
    subprocess.run([sys.executable, str(SCRIPT), str(db_path), "--output", str(output)], check=True)
    assert json.loads(output.read_text())["cycle_count"] == 1
    assert db_path.read_bytes() == before

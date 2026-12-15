"""Stage 7 deterministic business-process graph acceptance."""
import sqlite3

import pytest

from nav_ai.business_process_analysis import analyze_business_process
try:
    from tests.test_business_discovery_stage6 import _indexed_case
except ModuleNotFoundError:
    from test_business_discovery_stage6 import _indexed_case


def test_flow_and_table_mutations_are_static_and_source_backed(tmp_path):
    _indexed_case(tmp_path)
    result = analyze_business_process("datascrip", "PostShipment", str(tmp_path))
    assert result["status"] == "found"
    assert result["runtime_executed"] is False
    flow = result["processes"][0]
    assert flow["root"] == "Codeunit 60010.PostShipment"
    assert flow["source_evidence"] == {"file": "codeunit/Codeunit60010.txt", "line": 31}
    assert flow["steps"] == [
        {"node": "Codeunit 60010.PostShipment", "depth": 0},
        {"node": "Codeunit 80.Post", "depth": 1},
    ]
    assert flow["table_usage"] == [{"table": "Table 36", "operation": "WRITE", "count": 2}]
    assert flow["truncated"] is False


def test_depth_limit_and_cycle_do_not_loop(tmp_path):
    _indexed_case(tmp_path)
    with sqlite3.connect(tmp_path / "depgraph" / "datascrip" / "depgraph.db") as db:
        db.execute("INSERT INTO edges VALUES ('Codeunit 80.Post','Codeunit 60010.PostShipment','CALL',1)")
    depth0 = analyze_business_process("datascrip", "PostShipment", str(tmp_path), max_depth=0)
    assert depth0["processes"][0]["visited_count"] == 1
    assert depth0["processes"][0]["truncated"] is True
    depth5 = analyze_business_process("datascrip", "PostShipment", str(tmp_path), max_depth=5)
    assert depth5["processes"][0]["visited_count"] == 2
    assert depth5["processes"][0]["truncated"] is False


def test_missing_graph_is_explicit_partial(tmp_path):
    _indexed_case(tmp_path)
    (tmp_path / "depgraph" / "datascrip" / "depgraph.db").unlink()
    result = analyze_business_process("datascrip", "PostShipment", str(tmp_path))
    assert result["status"] == "partial"
    assert result["reason"] == "dependency_graph_missing"
    assert result["processes"][0]["source_evidence"]["line"] == 31


def test_no_evidence_is_not_found(tmp_path):
    _indexed_case(tmp_path)
    result = analyze_business_process("datascrip", "not a real process", str(tmp_path))
    assert result["status"] == "not_found"
    assert result["processes"] == []


@pytest.mark.parametrize("options", [
    {"max_depth": -1}, {"max_depth": True}, {"max_nodes": 0},
    {"max_nodes": True}, {"limit": 21},
])
def test_reject_invalid_bounds(tmp_path, options):
    with pytest.raises(ValueError):
        analyze_business_process("datascrip", "PostShipment", str(tmp_path), **options)


def test_explicit_object_query_does_not_trace_unrelated_roots(monkeypatch):
    import nav_ai.business_process_analysis as analysis
    def fake_discovery(*args, **kwargs):
        return {"status": "found", "candidates": [
            {"identity": "Codeunit 100.CheckGLAcc", "object_identity": "Codeunit 100",
             "source_evidence": {"file": "codeunit/Codeunit100.txt", "line": 1}},
            {"identity": "Codeunit 80.Post", "object_identity": "Codeunit 80",
             "source_evidence": {"file": "codeunit/Codeunit80.txt", "line": 1}}]}
    seen = []
    monkeypatch.setattr(analysis, "discover_business_process", fake_discovery)
    def fake_roots(company, candidates, data_dir, **kwargs):
        seen.extend(candidates)
        return {"status": "found", "processes": [c["identity"] for c in candidates]}
    monkeypatch.setattr(analysis, "analyze_indexed_roots", fake_roots)
    result = analysis.analyze_business_process("datascrip", "Apa dampak perubahan Codeunit 80?")
    assert result["processes"] == ["Codeunit 80.Post"]
    assert len(seen) == 1


def test_explicit_object_query_fails_closed_without_matching_root(monkeypatch):
    import nav_ai.business_process_analysis as analysis
    monkeypatch.setattr(analysis, "discover_business_process", lambda *a, **k: {
        "status": "found", "candidates": [{"identity": "Codeunit 100.CheckGLAcc",
        "object_identity": "Codeunit 100"}]})
    result = analysis.analyze_business_process("datascrip", "Codeunit 80 Sales-Post")
    assert result["status"] == "insufficient_evidence"
    assert result["processes"] == []
    assert result["requested_object"] == "codeunit 80"


def test_explicit_object_uses_only_canonical_source_index_fallback(monkeypatch):
    import nav_ai.business_process_analysis as analysis
    monkeypatch.setattr(analysis, "discover_business_process", lambda *a, **k: {
        "status": "found", "candidates": [{"identity": "Codeunit 100.CheckGLAcc",
        "object_identity": "Codeunit 100"}]})
    observed = []
    def canonical(*args, **kwargs):
        observed.append((args, kwargs))
        return {"status": "found", "candidates": [{"identity": "Codeunit 80",
            "object_identity": "Codeunit 80", "source_file": "codeunit/Codeunit80.txt",
            "line": 1, "kind": "object"}]}
    monkeypatch.setattr(analysis, "discover", canonical)
    monkeypatch.setattr(analysis, "analyze_indexed_roots", lambda company, candidates, data_dir, **kwargs: {
        "status": "found", "processes": [x["identity"] for x in candidates],
        "resolution": kwargs["result"].get("resolution")})
    result = analysis.analyze_business_process("datascrip", "Codeunit 80 Sales-Post")
    assert result["processes"] == ["Codeunit 80"]
    assert result["resolution"] == "canonical_source_index_fallback"
    assert observed[0][0][1] == "Codeunit 80"
    assert observed[0][1]["kind"] == "object"

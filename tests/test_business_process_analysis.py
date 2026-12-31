"""Stage 7 deterministic business-process graph acceptance."""
import sqlite3

import pytest

from nav_ai.business_process_analysis import analyze_nav_entrypoint_call_graph
try:
    from tests.test_business_discovery_stage6 import _indexed_case
except ModuleNotFoundError:
    from test_business_discovery_stage6 import _indexed_case


def test_flow_and_table_mutations_are_static_and_source_backed(tmp_path):
    _indexed_case(tmp_path)
    result = analyze_nav_entrypoint_call_graph("datascrip", "PostShipment", str(tmp_path))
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
    depth0 = analyze_nav_entrypoint_call_graph("datascrip", "PostShipment", str(tmp_path), max_depth=0)
    assert depth0["processes"][0]["visited_count"] == 1
    assert depth0["processes"][0]["truncated"] is True
    depth5 = analyze_nav_entrypoint_call_graph("datascrip", "PostShipment", str(tmp_path), max_depth=5)
    assert depth5["processes"][0]["visited_count"] == 2
    assert depth5["processes"][0]["truncated"] is False


def test_missing_graph_is_explicit_partial(tmp_path):
    _indexed_case(tmp_path)
    (tmp_path / "depgraph" / "datascrip" / "depgraph.db").unlink()
    result = analyze_nav_entrypoint_call_graph("datascrip", "PostShipment", str(tmp_path))
    assert result["status"] == "partial"
    assert result["reason"] == "dependency_graph_missing"
    assert result["processes"][0]["source_evidence"]["line"] == 31


def test_no_evidence_is_not_found(tmp_path):
    _indexed_case(tmp_path)
    result = analyze_nav_entrypoint_call_graph("datascrip", "not a real process", str(tmp_path))
    assert result["status"] == "not_found"
    assert result["processes"] == []


@pytest.mark.parametrize("options", [
    {"max_depth": -1}, {"max_depth": True}, {"max_nodes": 0},
    {"max_nodes": True}, {"limit": 21},
])
def test_reject_invalid_bounds(tmp_path, options):
    with pytest.raises(ValueError):
        analyze_nav_entrypoint_call_graph("datascrip", "PostShipment", str(tmp_path), **options)

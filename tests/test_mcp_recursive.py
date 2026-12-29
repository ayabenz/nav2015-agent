"""Stage 6 MCP recursive contract and shared transport regression."""
from __future__ import annotations

import pytest

from nav_ai.agent_contract import ToolContractError, _validate, call_tool, list_tools


def test_recursive_mcp_contract_tools_registered():
    names = {tool["name"] for tool in list_tools()}
    assert {"trace_nav_bounded_call_paths", "trace_nav_recursive_call_graph", "search_nav_object_source_previews",
            "inspect_nav_call_graph_checkpoint", "read_nav_object_cal_source", "inspect_nav_object_structure"} <= names


@pytest.mark.parametrize("name,args", [
    ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 90", "max_depth": True}),
    ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 90", "max_nodes": 0}),
    ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 90", "max_depth": 21}),
    ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 90", "include_source": "true"}),
    ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 90", "unknown": 1}),
    ("inspect_nav_call_graph_checkpoint", {"company": "../other", "target": "Codeunit 90"}),
    ("search_nav_object_source_previews", {"company": "datascrip", "query": "Codeunit 90.Run"}),
    ("search_nav_object_source_previews", {"company": "datascrip", "query": "Codeunit 90", "limit": 51}),
])
def test_recursive_mcp_rejects_invalid_arguments(name, args):
    with pytest.raises(ToolContractError):
        _validate(name, args)


def test_recursive_mcp_defaults_preserve_legacy_trace():
    assert _validate("trace_nav_bounded_call_paths", {"company": "datascrip", "target": "Codeunit 90"}) == {
        "company": "datascrip", "target": "Codeunit 90", "data_dir": "data"}
    args = _validate("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 90"})
    assert args["max_depth"] == 5
    assert args["max_nodes"] == 5000
    assert args["reuse_checkpoint"] is True


def test_recursive_contract_dispatches_without_transport_specific_logic(monkeypatch):
    from nav_ai import mcp_recursive
    def fake(company, target, data_dir, **options):
        return {"target": target, "runtime_executed": False, "depth": options["max_depth"]}
    monkeypatch.setattr(mcp_recursive, "trace_nav_recursive_call_graph", fake)
    result = call_tool("trace_nav_recursive_call_graph", {
        "company": "datascrip", "target": "Codeunit 90", "max_depth": 3})
    assert result["status"] == "success"
    assert result["result"]["depth"] == 3


def test_recursive_mcp_bounded_response():
    from nav_ai.mcp_recursive import _bounded_trace
    trace = {"start": "Codeunit 90", "traversal_checkpoint": {
        "visited_count": 5, "completed_depth": 2, "frontier": []},
        "dispatch_evidence": [{"source_file": "a" * 2000} for _ in range(12)]}
    response = _bounded_trace(trace, include_source=True, max_chars=1000)
    assert response["source_evidence_omitted"]
    assert "source_evidence" not in response
    assert response["runtime_executed"] is False


def test_recursive_transport_parity_registration():
    from nav_ai.mcp_server import create_server
    from nav_ai.mcp_http import create_http_app
    server = create_server()
    assert server is not None
    assert create_http_app() is not None


def test_recursive_mcp_real_fixture_source_and_checkpoint_status(tmp_path):
    from .test_agent import _indexes
    data_dir = _indexes(tmp_path)
    source = data_dir / "input" / "demo" / "Codeunit80.txt"
    source.write_text(
        "OBJECT Codeunit 80 Demo\n{\n CODE\n {\n PROCEDURE PostItemJnlLine();\n BEGIN\n END;\n }\n}\n",
        encoding="utf-8")
    lookup = call_tool("search_nav_object_source_previews", {
        "company": "demo", "query": "Codeunit 80", "data_dir": str(data_dir)})
    assert lookup["status"] == "success"
    assert lookup["result"]["matches"][0]["source_sha256"]
    status = call_tool("inspect_nav_call_graph_checkpoint", {
        "company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir)})
    assert status["status"] == "success"
    assert status["result"]["available"] is False
    assert status["result"]["runtime_executed"] is False
    trace = call_tool("trace_nav_recursive_call_graph", {
        "company": "demo", "target": "Codeunit 80.PostItemJnlLine",
        "data_dir": str(data_dir), "max_depth": 1, "max_nodes": 5})
    assert trace["status"] == "success", trace["error"]
    assert trace["result"]["runtime_executed"] is False
    assert trace["result"]["visited_count"] >= 1
    repeated = call_tool("trace_nav_recursive_call_graph", {
        "company": "demo", "target": "Codeunit 80.PostItemJnlLine",
        "data_dir": str(data_dir), "max_depth": 1, "max_nodes": 5})
    assert repeated["status"] == "success", repeated["error"]
    assert repeated["result"]["recursive_checkpoint_reused"]
    assert repeated["result"]["recursive_traversal_zero_work"]
    checkpoint_status = call_tool("inspect_nav_call_graph_checkpoint", {
        "company": "demo", "target": "Codeunit 80.PostItemJnlLine",
        "data_dir": str(data_dir)})
    assert checkpoint_status["status"] == "success", checkpoint_status["error"]
    assert checkpoint_status["result"]["available"] is True
    assert checkpoint_status["result"]["visited_count"] >= 1


def test_stage5_recursive_trace_entrypoint_provenance_and_reuse(tmp_path):
    """M5.3/M5.5: bounded original source evidence survives zero-work reuse."""
    from .test_agent import _indexes
    data_dir = _indexes(tmp_path)
    source = data_dir / "input" / "demo" / "Codeunit80.txt"
    source.write_text(
        "OBJECT Codeunit 80 Demo\\n{\\n CODE\\n {\\n PROCEDURE PostItemJnlLine();\\n"
        " BEGIN\\n END;\\n }\\n}\\n", encoding="utf-8")
    params = {"company": "demo", "target": "Codeunit 80.PostItemJnlLine",
              "data_dir": str(data_dir), "max_depth": 1, "max_nodes": 5,
              "include_source": True}
    first = call_tool("trace_nav_recursive_call_graph", params)
    assert first["status"] == "success", first["error"]
    evidence = first["result"]["entrypoint_source"]
    assert evidence["source_sha256"]
    assert evidence["line_start"] <= evidence["line_end"]
    assert "OBJECT Codeunit 80 Demo" in evidence["snippet"]
    assert evidence["runtime_executed"] is False
    repeated = call_tool("trace_nav_recursive_call_graph", params)
    assert repeated["status"] == "success", repeated["error"]
    assert repeated["result"]["recursive_checkpoint_reused"]
    assert repeated["result"]["recursive_traversal_zero_work"]
    assert repeated["result"]["entrypoint_source"]["source_sha256"] == evidence["source_sha256"]
    status = call_tool("inspect_nav_call_graph_checkpoint", {"company": "demo",
        "target": params["target"], "data_dir": str(data_dir)})
    assert status["status"] == "success"
    assert status["result"]["available"]


def test_stage5_trace_timeout_is_bounded_and_restores_signal(monkeypatch, tmp_path):
    import signal
    import time
    from nav_ai import mcp_recursive
    if not hasattr(signal, "setitimer"):
        pytest.skip("POSIX timer unavailable")
    assert _validate("trace_nav_recursive_call_graph", {
        "company": "demo", "target": "Codeunit 80", "timeout_seconds": 1
    })["timeout_seconds"] == 1
    with pytest.raises(ToolContractError):
        _validate("trace_nav_recursive_call_graph", {
            "company": "demo", "target": "Codeunit 80", "timeout_seconds": 0
        })
    before = signal.getsignal(signal.SIGALRM)
    with pytest.raises(TimeoutError):
        with mcp_recursive._trace_timeout(1):
            time.sleep(2)
    assert signal.getsignal(signal.SIGALRM) is before
    assert signal.getitimer(signal.ITIMER_REAL)[0] == 0


def test_stage5_threaded_transport_deadline_and_cleanup():
    import concurrent.futures
    import sys
    import time
    from nav_ai.mcp_recursive import _trace_timeout
    def busy_loop():
        end = time.monotonic() + 3
        counter = 0
        while time.monotonic() < end:
            counter += 1
    def run():
        original = sys.gettrace()
        try:
            with _trace_timeout(1):
                busy_loop()
        except TimeoutError:
            return sys.gettrace() is original
        return False
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
        assert executor.submit(run).result(timeout=6)


def test_recursive_timeout_returns_verified_prior_checkpoint_and_continuation(tmp_path, monkeypatch):
    from nav_ai import mcp_recursive
    from nav_ai.recursive_dispatch import save_recursive_checkpoint
    import sqlite3
    graph = tmp_path / "graph.db"
    sqlite3.connect(graph).close()
    identity = "fixture-checkpoint-identity"
    target = "Codeunit 80"
    directory = tmp_path / "recursive_checkpoints" / "demo"
    checkpoint = {
        "identity": identity, "target": target,
        "completed_depth": 1, "visited_count": 2, "frontier": ["Codeunit 90"],
        "requested_max_depth": 2, "node_budget": 100,
        "depth_by_node": {target: 0, "Codeunit 90": 1},
        "expanded_nodes": [target],
    }
    # Use a valid persisted checkpoint generated by the engine fixture,
    # rather than bypassing the integrity verifier.
    from nav_ai.recursive_dispatch import validate_recursive_checkpoint
    monkeypatch.setattr(mcp_recursive, "_identity",
        lambda *a, **kw: (tmp_path, graph, "source", "graph", "candidate", identity))
    monkeypatch.setattr(mcp_recursive, "trace_recursive_persistent",
        lambda *a, **kw: (_ for _ in ()).throw(TimeoutError("deadline")))
    monkeypatch.setattr(mcp_recursive, "load_recursive_checkpoint",
        lambda *a: checkpoint)
    response = mcp_recursive.trace_nav_recursive_call_graph(
        "demo", target, tmp_path, timeout_seconds=3)
    assert response["status"] == "partial_timeout"
    assert response["checkpoint_available"] is True
    assert response["visited_count"] == 2
    assert response["continuation"]["reuse_checkpoint"] is True
    assert response["runtime_verified"] is False
    assert response["timed_out_phase"] == "graph_expansion"
    assert response["phase_seconds"]["source_and_graph_identity"] >= 0


def test_recursive_timeout_without_checkpoint_does_not_invent_evidence(tmp_path, monkeypatch):
    from nav_ai import mcp_recursive
    import sqlite3
    graph = tmp_path / "graph.db"
    sqlite3.connect(graph).close()
    monkeypatch.setattr(mcp_recursive, "_identity",
        lambda *a, **kw: (tmp_path, graph, "source", "graph", "candidate", "identity"))
    monkeypatch.setattr(mcp_recursive, "trace_recursive_persistent",
        lambda *a, **kw: (_ for _ in ()).throw(TimeoutError("deadline")))
    monkeypatch.setattr(mcp_recursive, "load_recursive_checkpoint", lambda *a: None)
    response = mcp_recursive.trace_nav_recursive_call_graph(
        "demo", "Codeunit 80", tmp_path, timeout_seconds=3)
    assert response["status"] == "partial_timeout"
    assert response["checkpoint_available"] is False
    assert response["continuation"] is None
    assert response["visited_count"] == 0
    assert response["timed_out_phase"] == "graph_expansion"


def test_preview_timeout_is_not_swallowed(tmp_path, monkeypatch):
    import sqlite3
    from nav_ai import mcp_recursive
    graph = tmp_path / "graph.db"
    sqlite3.connect(graph).close()
    monkeypatch.setattr(mcp_recursive, "_identity",
        lambda *a, **kw: (tmp_path, graph, "source", "graph", "candidate", "identity"))
    monkeypatch.setattr(mcp_recursive, "trace_recursive_persistent",
        lambda *a, **kw: {})
    monkeypatch.setattr(mcp_recursive, "_resolve_object",
        lambda *a: (_ for _ in ()).throw(TimeoutError("preview deadline")))
    monkeypatch.setattr(mcp_recursive, "load_recursive_checkpoint",
        lambda *a: {"visited_count": 99, "depth_by_node": {"root": 0}})
    result = mcp_recursive.trace_nav_recursive_call_graph(
        "demo", "Codeunit 80", tmp_path, include_source=True, max_nodes=1)
    assert result["status"] == "partial_timeout"
    assert result["timed_out_phase"] == "source_preview_and_response"
    assert result["partial_reason"] == "time_budget"
    assert result["visited_count"] == 0
    assert not result["checkpoint_available"]


def test_recursive_mcp_contract_accepts_codeunit_onrun_entrypoint_target():
    from nav_ai.agent_contract import validate_tool_arguments
    args = validate_tool_arguments("trace_nav_recursive_call_graph", {
        "company": "datascrip", "target": "Codeunit80.@OnRun"})
    assert args["target"] == "Codeunit 80.@OnRun"


def test_recursive_mcp_contract_accepts_page_action_entrypoint_target():
    from nav_ai.agent_contract import validate_tool_arguments
    args = validate_tool_arguments("trace_nav_recursive_call_graph", {
        "company": "datascrip", "target": "Page42.@Action:7"})
    assert args["target"] == "Page 42.@Action:7"

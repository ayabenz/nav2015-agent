"""Stage 6 MCP recursive contract and shared transport regression."""
from __future__ import annotations

import pytest

from nav_ai.agent_contract import ToolContractError, _validate, call_tool, list_tools


def test_recursive_mcp_contract_tools_registered():
    names = {tool["name"] for tool in list_tools()}
    assert {"trace_process", "trace_process_recursive", "search_object_source",
            "get_trace_status", "get_object_source", "audit_object"} <= names


@pytest.mark.parametrize("name,args", [
    ("trace_process_recursive", {"company": "datascrip", "target": "Codeunit 90", "max_depth": True}),
    ("trace_process_recursive", {"company": "datascrip", "target": "Codeunit 90", "max_nodes": 0}),
    ("trace_process_recursive", {"company": "datascrip", "target": "Codeunit 90", "max_depth": 21}),
    ("trace_process_recursive", {"company": "datascrip", "target": "Codeunit 90", "include_source": "true"}),
    ("trace_process_recursive", {"company": "datascrip", "target": "Codeunit 90", "unknown": 1}),
    ("get_trace_status", {"company": "../other", "target": "Codeunit 90"}),
    ("search_object_source", {"company": "datascrip", "query": "Codeunit 90.Run"}),
    ("search_object_source", {"company": "datascrip", "query": "Codeunit 90", "limit": 51}),
]):
def test_recursive_mcp_rejects_invalid_arguments(name, args):
    with pytest.raises(ToolContractError):
        _validate(name, args)


def test_recursive_mcp_defaults_preserve_legacy_trace():
    assert _validate("trace_process", {"company": "datascrip", "target": "Codeunit 90"}) == {
        "company": "datascrip", "target": "Codeunit 90", "data_dir": "data"}
    args = _validate("trace_process_recursive", {"company": "datascrip", "target": "Codeunit 90"})
    assert args["max_depth"] == 5
    assert args["max_nodes"] == 5000
    assert args["reuse_checkpoint"] is True


def test_recursive_contract_dispatches_without_transport_specific_logic(monkeypatch):
    from nav_ai import mcp_recursive
    def fake(company, target, data_dir, **options):
        return {"target": target, "runtime_executed": False, "depth": options["max_depth"]}
    monkeypatch.setattr(mcp_recursive, "trace_process_recursive", fake)
    result = call_tool("trace_process_recursive", {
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

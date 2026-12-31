"""Focused P1 trace contracts, independent of NAV data and MCP dependencies."""
import inspect
import re

import pytest

from nav_ai.investigation_trace import trace_tool


def test_trace_preserves_signature_and_redacts_sensitive_inputs():
    def search_nav_source_symbols(company: str, query: str, data_dir: str = "data",
                       limit: int = 10):
        return {"status": "success", "evidence": [{"kind": "object"}],
                "knowledge_generation": "a" * 64}
    wrapped = trace_tool(search_nav_source_symbols)
    assert inspect.signature(wrapped) == inspect.signature(search_nav_source_symbols)
    result = wrapped(company="datascrip", query="secret customer search",
                     data_dir="/private/nav", limit=4)
    event = result["investigation_trace"]
    assert event["tool"] == "search_nav_source_symbols"
    assert event["schema_version"] == "nav-mcp-tool-trace-v1"
    assert event["observed_parameters"]["limit"] == 4
    assert event["observed_parameters"]["company"] == "datascrip"
    assert set(event["observed_parameters"]["redacted_argument_names"]) == {
        "query", "data_dir"}
    assert event["observed_result"]["knowledge_generation"] == "a" * 64
    assert event["observed_result"]["evidence_returned"] == 1
    assert event["observed_result"]["semantic_answer_verified"] is False
    assert "secret" not in repr(event) and "/private/nav" not in repr(event)
    assert result["evidence"] == [{"kind": "object"}]


def test_independent_calls_have_distinct_client_correlatable_events():
    def read_nav_procedure_cal_source(target: str):
        return {"status": "success", "sha256": "b" * 64}
    wrapped = trace_tool(read_nav_procedure_cal_source)
    a = wrapped("Codeunit80.Post")["investigation_trace"]
    b = wrapped("Codeunit80.Post")["investigation_trace"]
    assert a["event_id"] != b["event_id"]
    assert all(re.fullmatch("[0-9a-f]{32}", item["event_id"])
               for item in (a, b))
    assert a["observed_parameters"]["target_format"] == (
        "canonical_object_or_procedure")
    assert a["observed_result"]["source_sha256"] == "b" * 64
    assert a["session_correlation"] == "client_managed"
    assert a["trace_scope"] == "single_tool_call"
    assert a["model_decision_rationale"] == "not_observed_by_mcp"
    assert a["trace_persisted"] is False


def test_partial_source_response_does_not_become_semantic_proof():
    def helper(max_steps: int):
        return {
            "status": "partial_source_evidence",
            "truncated": True,
            "answer_contract": {"answer_semantically_verified": False},
            "runtime_verified": False,
            "source": "unredacted original source",
        }
    event = trace_tool(helper)(3)["investigation_trace"]
    assert event["observed_parameters"]["max_steps"] == 3
    assert event["observed_result"]["status"] == "partial_source_evidence"
    assert event["observed_result"]["truncated"] is True
    assert event["observed_result"]["semantic_answer_verified"] is False
    assert "unredacted" not in repr(event)


def test_original_tool_failure_is_preserved_and_has_safe_correlation_note():
    def fail(query: str):
        raise ValueError("invalid search")
    wrapped = trace_tool(fail)
    with pytest.raises(ValueError, match="invalid search") as exc:
        wrapped("private query text")
    assert any(re.fullmatch(r"NAV_MCP_TRACE_ID=[0-9a-f]{32}", x)
               for x in exc.value.__notes__)
    assert all("private query" not in x for x in exc.value.__notes__)


def test_trace_does_not_override_original_fields_or_return_values():
    def response():
        return {"status": "success",
                "investigation_trace": {"external": "value"}}
    result = trace_tool(response)()
    assert "external" not in result["investigation_trace"]
    assert result["status"] == "success"
    assert trace_tool(lambda: 42)() == 42

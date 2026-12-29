"""Reusable MCP error guidance; does not invent NAV source facts."""
import json
import inspect
import pytest
from nav_ai.mcp_outcome import normalize_outcome, readable_tool


@pytest.mark.parametrize(("status", "expected"), [
    ("success", "success"), ("answered", "success"), ("analyzed", "success"),
    ("partial", "partial"), ("needs_clarification", "partial"),
    ("unavailable", "error"), ("error", "error"),
])
def test_stable_status_and_actions_without_changing_original_result(status, expected):
    payload = {"status": status, "result": {"target": "Codeunit 11.DateNotAllowed",
                                          "source_sha256": "abc"}, "error": None}
    result = normalize_outcome(payload)
    assert result["status"] == status
    assert result["result"] == payload["result"]
    assert result["tool_outcome"]["state"] == expected
    assert result["tool_outcome"]["cause"]
    assert result["tool_outcome"]["next_action"]
    assert result["tool_outcome"]["business_answer_verified"] is False


@pytest.mark.parametrize("code", [
    "NAV_SOURCE_UNAVAILABLE", "NAV_ANALYSIS_ERROR", "ROUTING_MISMATCH",
    "INDEX_UNAVAILABLE", "AMBIGUOUS_NAV_TARGET", "CANDIDATE_RESULT_UNAVAILABLE",
    "RECURSIVE_TRACE_UNAVAILABLE", "BUSINESS_ANALYSIS_UNAVAILABLE",
    "DISCOVERY_UNAVAILABLE",
])
def test_known_error_code_contains_explanation_and_resolution(code):
    result = normalize_outcome({"status": "error", "error": {
        "code": code, "message": "test error", "retryable": False,
    }, "result": None})
    assert result["error"]["code"] == code
    assert result["error"]["cause"]
    assert result["error"]["remediation"]
    assert result["tool_outcome"]["next_action"] == result["error"]["remediation"]


def test_raw_unavailable_reports_action_without_discarding_payload():
    payload = {"status": "unavailable", "reason": "NAV_KNOWLEDGE_DB not configured",
               "results": []}
    result = normalize_outcome(payload)
    assert result["reason"] == payload["reason"]
    assert result["tool_outcome"]["state"] == "error"
    assert "remediation" in result["error_guidance"]


def test_wrapper_preserves_signature_and_invalid_params_protocol_error():
    def tool(company: str, target: str) -> dict:
        raise ValueError('{"code":"INVALID_TARGET","message":"invalid target"}')
    wrapped = readable_tool(tool)
    assert inspect.signature(wrapped) == inspect.signature(tool)
    with pytest.raises(ValueError) as err:
        wrapped("datascrip", "no identity")
    payload = json.loads(str(err.value))
    assert payload["code"] == "INVALID_TARGET"
    assert payload["cause"]
    assert payload["remediation"]


def test_bounded_partial_is_not_semantic_answer_verification():
    result = normalize_outcome({"status": "success", "result": {
        "status": "partial", "truncated": True,
        "source_file": "datascrip.zip!/codeunit/codeunit11.txt"}})
    assert result["tool_outcome"]["state"] == "partial"
    assert result["tool_outcome"]["business_answer_verified"] is False

"""P3/P5 preserve source-bound candidate diagnostics under MCP response budget."""
import json

from nav_ai.mcp_recursive import _bounded_trace


def test_source_dispatch_compaction_keeps_sha_and_record_origin_without_runtime_proof():
    candidate = {
        "source_file": "source.txt", "source_sha256": "a" * 64,
        "callsite_line": 42, "resolution": "dynamic_expression_unresolved",
        "candidate_executed": False,
        "target_invocation_verified": False,
        "runtime_record_field_origin": {
            "source_file": "original-table.txt",
            "source_sha256": "b" * 64, "field_id": 10,
            "runtime_value_known": False, "runtime_dispatch_verified": False,
        },
        "candidate_onrun_possible_effects": "large optional detail " * 1500,
    }
    trace = {
        "start": "Codeunit 70000", "call_edges": [],
        "source_bound_dynamic_dispatch": {
            "analysis": "bounded_original_source_dynamic_dispatch_candidates",
            "candidate_count": 1, "candidates": [candidate],
            "runtime_evaluated": False,
            "indirect_calls_executed_verified": False},
    }
    result = _bounded_trace(trace, include_source=False, max_chars=16000)
    data = result["source_bound_dynamic_dispatch"]
    assert data["candidate_count"] == 1
    assert data["candidates_compacted_response_budget"] is True
    assert data["candidates"][0]["source_sha256"] == "a" * 64
    assert data["candidates"][0]["runtime_record_field_origin"]["source_sha256"] == "b" * 64
    assert data["candidates"][0]["candidate_executed"] is False
    assert data["candidates"][0]["target_invocation_verified"] is False
    assert result["coverage_complete"] is False
    assert result["recovery_required"] is True
    assert "response_evidence_compacted" in result["incomplete_reasons"]
    assert len(json.dumps(result)) < 16000


def test_small_original_dispatch_response_is_byte_semantically_unchanged():
    candidate = {"source_file": "source.txt", "source_sha256": "a" * 64,
                 "candidate_executed": False, "target_invocation_verified": False}
    trace = {"start": "Codeunit 73000", "call_edges": [],
             "source_bound_dynamic_dispatch": {
                 "candidate_count": 1, "candidates": [candidate]}}
    result = _bounded_trace(trace, include_source=False, max_chars=16000)
    assert result["source_bound_dynamic_dispatch"]["candidates"] == [candidate]
    assert "candidates_compacted_response_budget" not in result["source_bound_dynamic_dispatch"]

"""P0/P1 metadata is observational and independent of business domains."""
from __future__ import annotations

import inspect
import pytest

from nav_ai.evidence_metadata import build_evidence_metadata, with_evidence_metadata


@pytest.mark.parametrize("payload,expected", [
    ({"status": "success", "result": {"source_file": "a", "source_sha256": "b" * 64},
      "contract_version": "1.1"}, "original_source"),
    ({"status": "success", "nodes": [], "edges": []}, "derived_analysis"),
    ({"status": "success", "matches": []}, "tool_result_only"),
    ({"status": "error", "result": None, "error": {"code": "NOT_FOUND"}}, "tool_result_only"),
])
def test_metadata_is_scoped_to_observed_tool_result(payload, expected):
    item = build_evidence_metadata(payload)
    assert item["evidence_kind"] == expected
    assert item["scope"] == "single_tool_result"
    assert item["answer_semantically_verified"] is False
    assert item["source_line_independently_attested"] is False
    assert item["coverage_complete_for_user_question"] == "not_assessed"
    assert item["stop_decision"] == "model_owned"


def test_reported_partial_and_pagination_are_detected_without_invented_gaps():
    item = build_evidence_metadata({
        "status": "partial_source_evidence", "truncated": True,
        "next_line": 66, "unresolved_calls": ["unknown"]})
    codes = {gap["code"] for gap in item["observed_gaps"]}
    assert {"reported_truncated", "reported_partial_status",
            "continuation_available", "reported_unresolved"}.issubset(codes)
    assert "caller_context_not_examined" not in codes
    assert all(gap["observed_field"] for gap in item["observed_gaps"])


def test_success_does_not_mean_no_other_evidence_needed():
    item = build_evidence_metadata({"status": "success", "source_citation": "a:1-1"})
    assert item["observed_gaps"] == []
    assert item["next_investigation"] == "model_assesses_question_requirements"
    assert item["causal_claim_verified"] is False


def test_error_is_a_gap_not_absence_proof():
    item = build_evidence_metadata({"contract_version": "1.1", "status": "error",
                                     "result": None, "error": {"code": "INDEX_UNAVAILABLE"}})
    assert item["observed_gaps"][0]["code"] == "tool_error"
    assert item["runtime_verified"] is False


def test_callback_preserves_signature_data_and_privacy():
    def read_nav_procedure_cal_source(company: str, target: str, max_chars: int = 10):
        return {"status": "success", "result": {"source_sha256": "b" * 64,
                "source_file": "private/customer/codeunit.txt",
                "source": "private line for customer"}}
    wrapped = with_evidence_metadata(read_nav_procedure_cal_source)
    assert inspect.signature(wrapped) == inspect.signature(read_nav_procedure_cal_source)
    result = wrapped("datascrip", "Codeunit80.Process", max_chars=99)
    assert result["result"]["source"] == "private line for customer"
    assert "private" not in repr(result["evidence_metadata"])
    assert result["evidence_metadata"]["source_reference_present"] is True


def test_wrapper_does_not_override_existing_metadata_or_non_mapping():
    def fn(): return {"evidence_metadata": {"client": "managed"}, "status": "success"}
    assert with_evidence_metadata(fn)()["evidence_metadata"] == {"client": "managed"}
    assert with_evidence_metadata(lambda: 42)() == 42


def test_unresolved_obligations_only_if_reported():
    result = build_evidence_metadata({"status": "success", "result": {
        "unmet_requirements": ["lineage"], "truncated": False}, "contract_version": "1.1"})
    assert result["observed_gaps"] == [{"code": "reported_unresolved",
                                         "observed_field": "unmet_requirements"}]


def test_p5_canonical_handoff_avoids_private_paths_and_does_not_certify_source():
    result = build_evidence_metadata({
        "status": "success",
        "result": {
            "matches": [
                {"target": "Codeunit80.Post", "source_sha256": "a" * 64,
                 "source_file": "private/secret.txt", "line_start": 10},
                {"target": "unknown name", "source_sha256": "b" * 64,
                 "source_file": "private/more.txt"},
            ],
        },
    })
    assert result["source_handoffs"] == [{
        "target": "Codeunit 80.Post",
        "source_identity_verified": False,
        "runtime_verified": False,
        "source_sha256": "a" * 64, "line": 10,
    }]
    assert "private" not in repr(result)
    assert result["handoffs_are_source_claims"] is False
    assert result["stop_decision"] == "model_owned"


def test_p8_pagination_and_nested_analysis_gaps_are_observed_without_plan():
    result = build_evidence_metadata({
        "status": "success",
        "result": {
            "pagination": {"fields": {"next_offset": 25}, "procedures": {"next_offset": None}},
            "next_candidate_offset": 12,
            "source_bound_var_lineage": {"coverage_gaps": ["unresolved_alias"]},
            "source_bound_dynamic_dispatch": {"candidates_omitted_response_budget": True},
        },
    })
    assert {"field": "pagination.fields.next_offset", "value": 25} in result["continuation_pointers"]
    assert {"field": "next_candidate_offset", "value": 12} in result["continuation_pointers"]
    assert {"reported_nested_analysis_gap", "reported_nested_evidence_omitted"}.issubset({
        row["code"] for row in result["observed_gaps"]
    })
    assert result["coverage_complete_for_user_question"] == "not_assessed"

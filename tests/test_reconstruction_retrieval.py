"""Focused Stage 4 retrieval regression tests."""
import json
from pathlib import Path

from nav_ai.reconstruction_retrieval import retrieve_business_evidence
from tests.test_process_reconstruction_reader import _fixture


def test_warm_artifact_first_avoids_trace(tmp_path):
    root, _ = _fixture(tmp_path, "# Sales Order\n## Posting order\nCodeunit 80 handles sales posting.\n")
    result = retrieve_business_evidence("posting order", str(root))
    assert result["status"] == "success"
    assert result["trace_executed"] is False
    assert result["trace_required"] is False
    assert result["evidence"][0]["artifact_id"] == "datascrip:bpr:sales_order"
    assert result["evidence"][0]["sections"]
    assert result["evidence"][0]["coverage_complete"] is False
    assert result["evidence"][0]["runtime_verified"] is False


def test_missing_artifact_diagnostic(tmp_path):
    result = retrieve_business_evidence("posting order", str(tmp_path))
    assert result["status"] == "unresolved"
    assert result["trace_required"] is True
    assert result["trace_executed"] is False
    assert result["diagnostics"][0]["status"] == "artifact_unavailable"


def test_stale_source_fails_closed(tmp_path):
    root, _ = _fixture(tmp_path)
    result = retrieve_business_evidence("posting order", str(root),
                                        expected_source_sha="f" * 40)
    assert result["status"] == "unresolved"
    assert result["evidence"] == []
    assert result["diagnostics"][0]["status"] == "artifact_stale"
    assert result["diagnostics"][0]["mismatched_fields"] == ["source_sha"]


def test_tampering_fails_closed(tmp_path):
    root, path = _fixture(tmp_path)
    path.write_text("tampered")
    result = retrieve_business_evidence("posting order", str(root))
    assert result["status"] == "unresolved"
    assert result["evidence"] == []
    assert result["diagnostics"][0]["status"] == "artifact_invalid"


def test_invalid_source_identity_rejected(tmp_path):
    result = retrieve_business_evidence("posting order", str(tmp_path),
                                        expected_source_sha="not a sha")
    assert result["status"] == "invalid_source_identity"


def test_real_sales_order_evidence_has_provenance_and_no_runtime_claim():
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    result = retrieve_business_evidence("jelaskan alur posting order di datascrip",
                                        str(root))
    assert result["status"] == "success", result
    assert result["trace_executed"] is False
    assert result["evidence"][0]["source_sha"]
    assert result["evidence"][0]["artifact_sha256"]
    assert result["evidence"][0]["confidence"] == "verified_report_inferred_business_flow"
    assert result["evidence"][0]["unresolved"]

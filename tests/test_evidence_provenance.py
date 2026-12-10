"""Focused provenance identity and coverage regressions."""
from pathlib import Path

from nav_ai.evidence_provenance import evidence_provenance

ROOT = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")


def test_identity_is_independent_and_stable():
    first = evidence_provenance("datascrip:bpr:sales_order", ROOT)
    second = evidence_provenance("datascrip:bpr:sales_order", ROOT)
    assert first["status"] == "success", first
    assert first["retrieval_index_fingerprint"] == second["retrieval_index_fingerprint"]
    assert first["semantic_candidate_fingerprint"] == second["semantic_candidate_fingerprint"]
    assert first["artifact_sha256"] == second["artifact_sha256"]
    assert first["source_sha"]
    assert first["source_zip_sha256"]
    assert first["retrieval_index_fingerprint"] != first["semantic_candidate_fingerprint"]
    assert first["coverage"]["report_sections"] > 0
    assert first["coverage"]["verified_source_lines"] == 0
    assert first["source_lines_verified"] is False


def test_missing_artifact_has_no_fabricated_coverage(tmp_path):
    result = evidence_provenance("datascrip:bpr:sales_order", str(tmp_path))
    assert result["status"] != "success"
    assert result["source_lines_verified"] is False
    assert "retrieval_index_fingerprint" not in result


def test_unknown_artifact_rejected():
    result = evidence_provenance("datascrip:bpr:nonexistent", ROOT)
    assert result["status"] == "invalid_artifact_id"

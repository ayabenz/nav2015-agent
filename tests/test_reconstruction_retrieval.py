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
    assert result["fallback_priority"] == ["compatible_analysis_artifacts", "source_object_inspection", "bounded_targeted_trace"]
    assert result["fallback_executed"] is False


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


def test_conflicting_verified_reports_are_not_merged(tmp_path):
    import hashlib
    root, _ = _fixture(tmp_path, "# Sales Order\n## Posting order\nSales posting.\n")
    warehouse = "# Warehouse\n## WMS posting\nWarehouse shipment posting.\n"
    (root / "reconstructed" / "warehouse.md").write_text(warehouse)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    state["processes"]["warehouse"] = {
        "fingerprint": "e" * 64,
        "output": str(root / "reconstructed" / "warehouse.md"),
        "output_sha256": hashlib.sha256(warehouse.encode()).hexdigest(),
        "status": "partial_source_traced",
    }
    state_path.write_text(json.dumps(state))
    result = retrieve_business_evidence("posting order WMS", str(root))
    assert result["status"] == "success"
    assert {item["process"] for item in result["evidence"]} == {"sales_order", "warehouse"}
    assert result["ambiguous"] is True
    assert result["related_paths"] == ["sales_order", "warehouse"]


def test_missing_query_does_not_trace(tmp_path):
    result = retrieve_business_evidence("unknown private workflow", str(tmp_path))
    assert result["status"] == "unresolved"
    assert result["trace_executed"] is False
    assert result["evidence"] == []


def test_provenance_conflict_is_fail_closed(tmp_path, monkeypatch):
    import hashlib
    from nav_ai import reconstruction_registry
    root, _ = _fixture(tmp_path, "# Sales Order\n## Posting order\nSales posting.\n")
    warehouse = "# Warehouse\n## WMS posting\nWarehouse shipment posting.\n"
    (root / "reconstructed" / "warehouse.md").write_text(warehouse)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    state["processes"]["warehouse"] = {
        "fingerprint": "e" * 64,
        "output": str(root / "reconstructed" / "warehouse.md"),
        "output_sha256": hashlib.sha256(warehouse.encode()).hexdigest(),
        "status": "partial_source_traced",
    }
    state_path.write_text(json.dumps(state))
    original = reconstruction_registry.get_reconstruction_artifact

    def conflicting_identity(artifact_id, *args, **kwargs):
        result = original(artifact_id, *args, **kwargs)
        if artifact_id == "datascrip:bpr:warehouse" and result["status"] == "success":
            result["source_sha"] = "f" * 40
        return result

    monkeypatch.setattr(reconstruction_registry, "get_reconstruction_artifact",
                        conflicting_identity)
    result = retrieve_business_evidence("posting order WMS", str(root))
    assert result["status"] == "unresolved"
    assert result["evidence"] == []
    assert {x["status"] for x in result["diagnostics"]} == {"artifact_conflict"}


def test_section_digest_mismatch_fails_closed(tmp_path, monkeypatch):
    from nav_ai import reconstruction_retrieval
    root, _ = _fixture(tmp_path, "# Sales Order\nPosting order")
    original = reconstruction_retrieval.search_reconstruction_sections

    def changed(*args, **kwargs):
        result = original(*args, **kwargs)
        result["artifact_sha256"] = "0" * 64
        return result

    monkeypatch.setattr(reconstruction_retrieval, "search_reconstruction_sections", changed)
    result = retrieve_business_evidence("posting order", str(root))
    assert result["status"] == "unresolved"
    assert result["evidence"] == []
    assert result["diagnostics"][0]["reason"] == "section_digest_mismatch"
    assert result["trace_executed"] is False


def test_stage17_3_candidate_lineage_matches_historical_but_fusion_stays_blocked():
    from nav_ai.candidate_results import assess_candidate_lineage_compatibility
    manifest = {"analysis_fingerprint": "a" * 64,
                "global_analysis_fingerprint": "b" * 64,
                "source_sha": "c" * 40}
    snapshot = {"historical_candidate_lineage": dict(manifest),
                "historical_analysis_fingerprint": "d" * 64,
                "lifecycle_compatibility": "unproved"}
    result = assess_candidate_lineage_compatibility(manifest, snapshot)
    assert result["status"] == "historical_lineage_matched"
    assert result["historical_lineage_matched"] is True
    assert result["fusion_allowed"] is False
    assert result["reason"] == "generation_equivalence_not_verified"


def test_stage17_3_candidate_lineage_mismatch_and_missing_fields_fail_closed():
    from nav_ai.candidate_results import assess_candidate_lineage_compatibility
    manifest = {"analysis_fingerprint": "a" * 64,
                "global_analysis_fingerprint": "b" * 64,
                "source_sha": "c" * 40}
    snapshot = {"historical_candidate_lineage": dict(manifest)}
    snapshot["historical_candidate_lineage"]["source_sha"] = "f" * 40
    mismatch = assess_candidate_lineage_compatibility(manifest, snapshot)
    assert mismatch["status"] == "incompatible"
    assert mismatch["fields"] == ["source_sha"]
    assert mismatch["fusion_allowed"] is False
    missing = assess_candidate_lineage_compatibility(manifest, {})
    assert missing["status"] == "unproved"
    assert missing["fusion_allowed"] is False


def test_stage17_3_active_candidate_generation_reports_unproved_without_fusing():
    from nav_ai.candidate_results import assess_active_candidate_generation
    result = assess_active_candidate_generation(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")
    assert result["status"] == "unproved"
    assert result["source_identity_match"] is False
    assert result["fusion_allowed"] is False
    assert result["candidate_source_zip_sha256"] is None
    assert result["fingerprint_scopes_comparable"] is False
    coverage = result["candidate_dependency_proof_coverage"]
    assert coverage["total"] == 785
    assert coverage["manifest_attested"] == 785
    assert coverage["not_attested"] == 0
    assert coverage["independently_rehashed"] is False

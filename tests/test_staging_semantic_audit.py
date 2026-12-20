"""Focused negative controls for MCP staging structural and citation audit.

These checks do not imply independent business-claim semantic proof.
"""
import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts/workflows/evaluate_staging_mcp_answers.py"
spec = importlib.util.spec_from_file_location("staging_quality", MODULE_PATH)
quality = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quality)


def response(roots=("Codeunit 80.Post",), *, verified=True, citations=()):
    return {
        "evidence_consumption": {"dependency_graph": {
            "roots": list(roots),
            "provenance": {"graph_source_verified": verified}}},
        "claim_citations": list(citations),
    }


def citation(**changes):
    entry = {
        "verification_scope": "excerpt_token_only",
        "semantic_verified": False,
        "runtime_verified": False,
        "source_path": "codeunit/Codeunit80.txt",
        "source_line_start": 100,
        "source_line_end": 102,
    }
    entry.update(changes)
    return entry


def test_root_normalization_keeps_object_numbers_exact():
    assert quality.normalized_root(" Codeunit 80.Post") == "Codeunit80"
    assert quality.normalized_root("Page42.Release") == "Page42"
    assert quality.normalized_root("Codeunit 8") != "Codeunit80"
    assert quality.normalized_root("bogus") == ""


def test_structural_evidence_accepts_source_bound_expected_roots():
    check = quality.audit_structural_evidence(
        "sales_order", response(citations=(citation(),)))
    assert check["structural_evidence_pass"] is True
    assert check["claim_citations_checked"] == 1
    assert check["semantic_claims_independently_verified"] == 0
    assert check["semantic_accuracy_status"] == "not_measured"


def test_structural_evidence_rejects_wrong_roots_and_unverified_graph():
    assert not quality.audit_structural_evidence(
        "sales_order", response(roots=("Codeunit 8",))
    )["structural_evidence_pass"]
    assert not quality.audit_structural_evidence(
        "sales_order", response(verified=False)
    )["structural_evidence_pass"]


def test_structural_evidence_rejects_semantic_overclaim_and_invalid_citations():
    for bad in ({"semantic_verified": True}, {"runtime_verified": True},
                {"source_line_end": 99}, {"verification_scope": "semantic_verified"},
                {"source_path": ""}):
        check = quality.audit_structural_evidence(
            "sales_order", response(citations=(citation(**bad),)))
        assert check["malformed_or_overclaimed_citations"] == 1
        assert not check["structural_evidence_pass"]


def test_scenario_specific_roots():
    assert quality.audit_structural_evidence(
        "warehouse", response(roots=("Page42.Release", "Codeunit 80.Post"))
    )["structural_evidence_pass"]
    assert quality.audit_structural_evidence(
        "p2b", response(roots=("Codeunit 50100.UpdateStatusP2BLine",))
    )["structural_evidence_pass"]
    assert not quality.audit_structural_evidence(
        "purchase_order", response(roots=("Codeunit 80",))
    )["structural_evidence_pass"]

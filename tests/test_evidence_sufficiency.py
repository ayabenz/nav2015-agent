"""Generic P0 evidence sufficiency contracts: no NAV business-question mappings."""
from __future__ import annotations

import pytest

from nav_ai import evidence_sufficiency as audit

SHA = "a" * 64


@pytest.mark.parametrize("kind,target,line", [
    ("source_statement", "Table37", 19),
    ("branch_condition", "Codeunit80", 103),
    ("mutation", "Report50061", 701),
    ("call_relation", "Page42", 55),
])
def test_original_line_attestation_is_cross_domain_and_not_semantic_approval(
        monkeypatch, kind, target, line):
    canonical = audit.canonical_nav_identity(target)
    def structure(company, resolved, root):
        assert resolved == canonical
        return {"source": {"object_line_start": line-2, "object_line_end": line+2}}
    def read(company, resolved, root, *, start_line, end_line, max_chars):
        assert resolved == canonical
        assert start_line == end_line == 3
        return {"source_sha256": SHA, "source": f"{line}: IF Condition THEN Field := Value;",
                "source_citation": f"sample.zip!/{canonical}.txt:{line}-{line}"}
    monkeypatch.setattr(audit, "inspect_nav_object_structure", structure)
    monkeypatch.setattr(audit, "read_nav_object_cal_source", read)
    result = audit.assess_nav_evidence_sufficiency(
        "datascrip", [{"id": "r", "evidence_kind": kind}],
        [{"requirement_id": "r", "target": target, "line": line,
          "source_sha256": SHA, "statement": "Field := Value"}])
    assert result["source_reference_coverage"] == 1
    assert result["observations"][0]["status"] == "source_location_attested"
    assert result["independent_semantic_answer_verified"] is False
    assert result["runtime_verified"] is False
    assert result["stop_decision"] == "model_owned"
    if kind != "source_statement":
        assert result["status"] == "partial"
        assert result["unresolved"]


@pytest.mark.parametrize("failure", ["hash", "statement", "line", "target"])
def test_client_supplied_evidence_is_never_trusted(monkeypatch, failure):
    def structure(*a):
        return {"source": {"object_line_start": 1, "object_line_end": 500}}
    def reader(*a, **kw):
        return {"source_sha256": SHA, "source": "22: VALIDATE(Quantity);",
                "source_citation": "fixture:22-22"}
    monkeypatch.setattr(audit, "inspect_nav_object_structure", structure)
    monkeypatch.setattr(audit, "read_nav_object_cal_source", reader)
    obs = {"requirement_id": "r", "target": "Table37", "line": 22,
           "source_sha256": SHA, "statement": "VALIDATE(Quantity)"}
    if failure == "hash":
        obs["source_sha256"] = "b" * 64
    elif failure == "statement":
        obs["statement"] = "DELETEALL"
    elif failure == "line":
        obs["line"] = 900
    else:
        obs["target"] = "Sales Line"
    result = audit.assess_nav_evidence_sufficiency(
        "datascrip", [{"id": "r", "evidence_kind": "mutation"}], [obs])
    assert result["status"] == "partial"
    assert result["source_reference_coverage"] == 0
    assert result["unresolved"]


def test_missing_or_unresolved_requirement_is_exposed():
    result = audit.assess_nav_evidence_sufficiency(
        "datascrip",
        [{"id": "a", "evidence_kind": "call_relation"},
         {"id": "b", "evidence_kind": "runtime"}],
        [], [{"requirement_id": "a", "reason": "caller target unresolved"}])
    assert result["source_reference_coverage"] == 0
    assert len(result["unresolved"]) == 2
    assert "find_nav_direct_callers" in result["unresolved"][0]["suggested_tools"]
    assert result["unresolved"][1]["suggested_tools"] == []
    assert all(not entry["semantic_verified"] for entry in result["requirements"])


@pytest.mark.parametrize("requirements,observations", [
    ([], []),
    ([{"id": "a", "evidence_kind": "unknown"}], []),
    ([{"id": "a", "evidence_kind": "mutation"},
      {"id": "a", "evidence_kind": "mutation"}], []),
    ([{"id": "a", "evidence_kind": "mutation"}],
     [{"requirement_id": "unknown"}]),
])
def test_invalid_contract_fails_closed(requirements, observations):
    with pytest.raises(ValueError):
        audit.assess_nav_evidence_sufficiency("datascrip", requirements, observations)

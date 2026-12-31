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


@pytest.mark.parametrize("target,line,procedure_start,procedure_end,expected", [
    ("Table 38.QtyToReceiveIsZero", 3105, 3100, 3107, True),
    ("Codeunit 22.CheckItemTracking", 3931, 3925, 3937, True),
    ("Codeunit 22.CheckItemTracking", 3940, 3925, 3937, False),
    ("Table 38.DoesNotExist", 3105, 3100, 3107, False),
])
def test_qualified_procedure_references_attest_only_within_real_source_scope(
    monkeypatch, target, line, procedure_start, procedure_end, expected,
):
    object_target, procedure = target.split(".", 1)

    def structure(company, resolved, root):
        assert resolved == object_target
        return {
            "source": {
                "object_line_start": 1, "object_line_end": 5000,
            },
            "procedures": [{
                "name": "CheckItemTracking" if "Codeunit" in object_target
                        else "QtyToReceiveIsZero",
                "line_start": procedure_start, "line_end": procedure_end,
            }],
        }

    def reader(company, resolved, root, *, start_line, end_line, max_chars):
        assert resolved == object_target
        assert start_line == end_line == line
        return {"source_sha256": SHA, "source": f"{line}: FIELDERROR(Quantity);",
                "source_citation": f"original.zip!/{object_target}.txt:{line}-{line}"}

    monkeypatch.setattr(audit, "inspect_nav_object_structure", structure)
    monkeypatch.setattr(audit, "read_nav_object_cal_source", reader)
    result = audit.assess_nav_evidence_sufficiency(
        "datascrip", [{"id": "r", "evidence_kind": "source_statement"}],
        [{"requirement_id": "r", "target": target, "line": line,
          "source_sha256": SHA, "statement": "FIELDERROR(Quantity)"}])
    assert result["source_reference_coverage"] == int(expected)
    assert result["observations"][0]["status"] == (
        "source_location_attested" if expected else "not_attested")
    assert result["independent_semantic_answer_verified"] is False


def test_qualified_trigger_uses_actual_original_entrypoint_bounds(monkeypatch):
    def structure(company, target, root):
        assert target == "Page 57"
        return {"source": {"object_line_start": 1, "object_line_end": 200}}
    def entry(company, target, root, max_chars):
        assert target == "Page 57.@OnAction"
        return {"line_start": 10, "line_end": 15, "source_sha256": SHA}
    def reader(company, target, root, *, start_line, end_line, max_chars):
        assert target == "Page 57"
        return {"source_sha256": SHA, "source": f"{start_line}: ERROR('invalid');",
                "source_citation": f"source.zip!/Page57.txt:{start_line}-{end_line}"}
    monkeypatch.setattr(audit, "inspect_nav_object_structure", structure)
    monkeypatch.setattr(audit, "read_nav_procedure_cal_source", entry)
    monkeypatch.setattr(audit, "read_nav_object_cal_source", reader)
    for line, expected in ((12, 1), (19, 0)):
        result = audit.assess_nav_evidence_sufficiency(
            "datascrip", [{"id": "r", "evidence_kind": "source_statement"}],
            [{"requirement_id": "r", "target": "Page 57.@OnAction",
              "line": line, "source_sha256": SHA,
              "statement": "ERROR('invalid')"}])
        assert result["source_reference_coverage"] == expected


def test_p7_guarded_call_claim_attests_static_relation_not_runtime(monkeypatch):
    from nav_ai import source_audit
    from nav_ai.analysis.interprocedural import _object

    source = """OBJECT Codeunit 62450 Operator
{
  CODE
  {
    PROCEDURE Process@1();
    BEGIN
      IF Allowed THEN BEGIN
        Worker.Execute(Rec);
      END;
    END;
  }
}"""
    parsed, normalized = _object(source, "fixture.txt")
    line = next(i for i, value in enumerate(normalized.splitlines(), 1)
                if "Worker.Execute" in value)

    monkeypatch.setattr(source_audit, "_resolve_object", lambda *_: {
        "source_sha256": SHA, "object_line_start": 1, "parsed": parsed,
        "object_text": normalized,
    })
    monkeypatch.setattr(audit, "inspect_nav_object_structure", lambda *_: {
        "source": {"object_line_start": 1, "object_line_end": len(normalized.splitlines())},
        "procedures": [{
            "name": "Process", "line_start": parsed["procedures"][0]["line_start"],
            "line_end": parsed["procedures"][0]["line_end"],
        }],
    })
    monkeypatch.setattr(audit, "read_nav_object_cal_source",
                        lambda *_a, **_kw: {
                            "source_sha256": SHA,
                            "source": f"{line}: Worker.Execute(Rec);",
                            "source_citation": f"fixture:{line}-{line}",
                        })
    claim = {"kind": "guarded_call", "condition": "Allowed",
             "outcome": True, "receiver": "Worker", "procedure": "Execute"}
    row = {"requirement_id": "r", "target": "Codeunit62450.Process",
           "line": line, "source_sha256": SHA,
           "statement": "Worker.Execute(Rec)", "structural_claim": claim}

    result = audit.assess_nav_evidence_sufficiency(
        "example", [{"id": "r", "evidence_kind": "call_relation"}], [row])
    relation = result["observations"][0]["structural_relation"]
    assert relation["status"] == "Verified"
    assert relation["verification_scope"] == "static_lexical_guard_only"
    assert relation["runtime_verified"] is False
    assert result["independent_semantic_answer_verified"] is False
    assert result["requirements"][0]["semantic_verified"] is False

    row["structural_claim"] = {**claim, "outcome": False}
    opposite = audit.assess_nav_evidence_sufficiency(
        "example", [{"id": "r", "evidence_kind": "call_relation"}], [row])
    assert opposite["observations"][0]["structural_relation"]["status"] == "Contradicted"

    row["structural_claim"] = {**claim, "condition": "UnknownCondition"}
    unknown = audit.assess_nav_evidence_sufficiency(
        "example", [{"id": "r", "evidence_kind": "call_relation"}], [row])
    assert unknown["observations"][0]["structural_relation"]["status"] == "Unknown"

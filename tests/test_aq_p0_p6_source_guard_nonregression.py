"""P0-P6 regression: source facts, causal guards, VAR, non-evidence, memory safety."""
from __future__ import annotations

import pytest

from nav_ai.analysis.source_claim_verification import (
    _assignment_statements,
    _if_expressions,
    _guarded_source_call,
    attest_procedure_source_statements,
    attest_structured_source_claims,
)


def source(text):
    return {"source": text, "source_sha256": "a" * 64,
            "source_citation": "synthetic:C/AL", "truncated": False}


PROCEDURE = """PROCEDURE Check@1(VAR Qty@2 : Decimal);
BEGIN
  Qty := Qty + 1;
  IF Qty > 0 THEN BEGIN
    Worker.Validate(Qty);
  END ELSE
    ERROR('Bad Qty');
END;"""


def test_p1_comments_are_not_executable_source_evidence():
    src = """PROCEDURE Check@1();
BEGIN
  // Ghost := 18;
  (* Another := 20; IF Forged THEN Eject(); *)
  MESSAGE('IF Fake THEN Pretend;');
  Actual := 3;
END;"""
    assert "ghost:=18" not in _assignment_statements(src)
    assert "another:=20" not in _assignment_statements(src)
    assert "actual:=3" in _assignment_statements(src)
    assert "fake" not in _if_expressions(src)
    claims = [
        {"source_role": "callee", "claim_kind": "assignment",
         "expression": "Ghost:=18"},
        {"source_role": "callee", "claim_kind": "if_condition",
         "expression": "Forged"},
        {"source_role": "callee", "claim_kind": "assignment",
         "expression": "Actual:=3"},
    ]
    verdict = attest_procedure_source_statements(claims, {"callee": source(src)})
    assert [item["source_attested"] for item in verdict["claims"]] == [
        False, False, True]
    assert verdict["business_semantic_correctness_verified"] is False


def test_p1_if_literal_does_not_fake_guard():
    src = "BEGIN\n  MESSAGE('IF Quantity > 7 THEN');\n  IF Active THEN Post();\nEND;"
    assert _if_expressions(src) == ["active"]
    verdict = attest_procedure_source_statements(
        [{"source_role": "callee", "claim_kind": "if_condition",
          "expression": "Quantity > 7"}],
        {"callee": source(src)})
    assert verdict["verified_original_statements"] == 0


def test_p1_p2_guarded_call_requires_same_true_cfg_branch():
    direct = source(PROCEDURE)
    cases = [
        ("Qty > 0", "Worker.Validate(Qty)", True),
        ("Qty > 0", "ERROR('Bad Qty')", False),
        ("Qty < 0", "Worker.Validate(Qty)", False),
        ("Qty > 0", "Worker.Unknown(Qty)", False),
    ]
    for guard, call, good in cases:
        verdict = attest_procedure_source_statements(
            [{"claim_kind": "guarded_call", "source_role": "callee",
              "condition": guard, "expression": call}],
            {"callee": direct})
        assert verdict["claims"][0]["source_attested"] is good, (
            guard, call, verdict)
        assert verdict["claims"][0]["causal_path_verified"] is False
        assert verdict["causal_path_feasibility_verified"] is False
        assert verdict["runtime_verified"] is False


def test_p2_var_assignment_requires_actual_formal_var():
    good = attest_procedure_source_statements([
        {"claim_kind": "var_assignment", "source_role": "callee",
         "expression": "Qty:=Qty+1"},
    ], {"callee": source(PROCEDURE)})
    assert good["claims"][0]["by_reference_mutation_possible"] is True
    assert good["claims"][0]["reaching_definition_verified"] is False
    by_value = source(PROCEDURE.replace("VAR Qty@", "Qty@"))
    no_var = attest_procedure_source_statements([
        {"claim_kind": "var_assignment", "source_role": "callee",
         "expression": "Qty:=Qty+1"},
    ], {"callee": by_value})
    assert no_var["verified_original_statements"] == 0
    assert no_var["runtime_verified"] is False


def test_p3_unknown_source_refuses_fabricated_links():
    sample = source(PROCEDURE)
    sample["truncated"] = True
    result = attest_procedure_source_statements(
        [{"claim_kind": "guarded_call", "source_role": "callee",
          "condition": "Qty > 0", "expression": "Worker.Validate(Qty)"}],
        {"callee": sample})
    assert result["status"] == "PartialOrUnknown"
    assert result["claims"][0]["status"] == "Unknown"


def test_p4_prior_six_fact_gold_contract_keeps_source_attestation():
    caller = source("""PROCEDURE Submit@1(Input@1000 : Decimal);
BEGIN
  Qty := Input;
  IF Qty > 0 THEN
    Worker.Check(Qty);
END;""")
    callee = source("""PROCEDURE Check@1(VAR Qty@1000 : Decimal);
BEGIN
  IF Qty = 0 THEN ERROR('bad');
  Qty := Qty + 1;
END;""")
    facts = {"origin": "Input", "call_guard": "Qty > 0",
             "by_reference": True, "error_guard": "Qty = 0",
             "callee_assignment": "Qty:=Qty+1",
             "runtime_executed": False}
    review = attest_structured_source_claims(
        facts, {"caller": caller, "callee": callee})
    assert review["accepted"], review
    assert len(review["checked"]) == 6
    assert review["runtime_verified"] is False


def test_p6_repeated_review_stable_and_no_mutation_of_source_snapshot():
    snap = source(PROCEDURE)
    first = attest_procedure_source_statements(
        [{"claim_kind": "var_assignment", "source_role": "callee",
          "expression": "Qty:=Qty+1"}], {"callee": snap})
    second = attest_procedure_source_statements(
        [{"claim_kind": "var_assignment", "source_role": "callee",
          "expression": "Qty:=Qty+1"}], {"callee": snap})
    assert first == second
    assert snap["source_sha256"] == "a" * 64
    assert snap["source"] == PROCEDURE


def test_p1_quoted_nav_identifier_if_then_tokens_never_form_fake_control_flow():
    src = '''PROCEDURE Probe@1();
BEGIN
  Rec."IF Imaginary THEN" := 1;
  IF Rec."Document No." <> '' THEN
    Record.MODIFY;
END;'''
    matches = _if_expressions(src)
    assert "imaginary" not in str(matches)
    assert len(matches) == 1
    assert matches[0] == "rec.\"documentno.\"<>''"

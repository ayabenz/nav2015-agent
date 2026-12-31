"""General symbolic numeric contradiction logic with fail-closed C/AL CFG guards."""
from nav_ai.analysis.static_guard_constraints import check_simple_numeric_guard_path
from nav_ai.analysis.source_claim_verification import (
    attest_procedure_source_statements,
)


def guards(*items):
    return [{"condition": condition, "outcome": outcome}
            for condition, outcome in items]


def test_p1_opposing_numeric_guards_prove_only_contradiction():
    result = check_simple_numeric_guard_path(
        guards(("Count > 10", True), ("Count < 5", True)))
    assert result["status"] == "Contradicted"
    assert result["runtime_feasibility_verified"] is False


def test_p1_false_branch_inverts_simple_guard():
    result = check_simple_numeric_guard_path(
        guards(("Quantity > 5", False), ("Quantity > 10", True)))
    assert result["status"] == "Contradicted"


def test_p1_equality_against_previous_constraint_is_not_reset():
    result = check_simple_numeric_guard_path(
        guards(("Amount >= 20", True), ("Amount = 10", True)))
    assert result["status"] == "Contradicted"


def test_p1_open_numeric_boundary_has_no_shared_value():
    result = check_simple_numeric_guard_path(
        guards(("Value > 10", True), ("Value <= 10", True)))
    assert result["status"] == "Contradicted"


def test_p1_not_equal_conflicts_with_exact_equal():
    result = check_simple_numeric_guard_path(
        guards(("Value <> 10", True), ("Value = 10", True)))
    assert result["status"] == "Contradicted"


def test_p1_non_contradictory_and_unsupported_are_unknown_not_runtime_true():
    for predicates in (
        guards(("Qty >= 10", True), ("Qty <= 12", True)),
        guards(("Record.State::Open = 1", True)),
        guards(("Qty = GetQuantity()", True)),
    ):
        result = check_simple_numeric_guard_path(predicates)
        assert result["status"] == "Unknown"
        assert result["runtime_feasibility_verified"] is False


def test_p1_caller_branch_contradiction_detected_from_source_cfg():
    text = """PROCEDURE Post@1(Qty@2 : Decimal);
BEGIN
  IF Qty > 10 THEN BEGIN
    IF Qty < 5 THEN
      Worker.Validate(Qty);
  END;
END;"""
    receipt = {
        "source": text, "source_sha256": "a" * 64,
        "truncated": False,
    }
    result = attest_procedure_source_statements(
        [{"claim_kind": "guarded_call", "source_role": "caller",
          "condition": "Qty > 10", "expression": "Worker.Validate(Qty)"}],
        {"caller": receipt})
    item = result["claims"][0]
    assert item["source_attested"] is True
    assert item["status"] == "ContradictedSourcePath"
    assert item["guard_path_status"] == "Contradicted"
    assert item["source_path_count"] == 1
    assert item["contradicted_source_paths"] == 1
    assert item["causal_path_verified"] is False
    assert item["runtime_verified"] is False


def test_p1_safe_nested_numeric_guard_remains_unknown_feasibility():
    text = """PROCEDURE Post@1(Qty@2 : Decimal);
BEGIN
  IF Qty > 10 THEN
    IF Qty < 50 THEN Worker.Validate(Qty);
END;"""
    result = attest_procedure_source_statements(
        [{"claim_kind": "guarded_call", "source_role": "caller",
          "condition": "Qty > 10", "expression": "Worker.Validate(Qty)"}],
        {"caller": {"source": text, "source_sha256": "a" * 64,
                    "truncated": False}})
    assert result["claims"][0]["status"] == "VerifiedSourceStatement"
    assert result["claims"][0]["guard_path_status"] == "Unknown"
    assert result["causal_path_feasibility_verified"] is False

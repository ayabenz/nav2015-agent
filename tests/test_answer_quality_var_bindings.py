"""P5/P9 new generalized VAR mapping and holdout acceptance regression.

Synthetic source fixtures; do not count as original NAV semantic accuracy.
"""
from nav_ai.answer_quality_var_bindings import bind_var_actuals


def test_var_formal_actual_mapping_with_nested_expression_arguments():
    result = bind_var_actuals(
        callee_target="Codeunit 91327.UpdateTotals",
        declaration=('PROCEDURE UpdateTotals@9(VAR Bal@1000 : Decimal; '
                     'VAR Tmp@1001 : Record 27; Count@1002 : Integer);'),
        call_statement='UpdateTotals(Balance, TempEntry, Amount + GetAmount(Rec));',
        call_edge_resolved=True,
        source_identity={"call_graph_sha256": "a" * 64})
    assert result["status"] == "possible_VAR_bindings"
    assert [(b["formal"], b["actual"], b["assignable_syntax"])
            for b in result["bindings"]] == [
                ("Bal", "Balance", True), ("Tmp", "TempEntry", True)]
    assert all(not b["call_reachability_verified"] for b in result["bindings"])
    assert result["transitive_VAR_verified"] is False


def test_var_mapping_requires_resolved_edge_and_exact_arity():
    kwargs = dict(
        callee_target="Table 98731.CheckField",
        declaration='PROCEDURE CheckField@1(VAR Field@1000 : Text[50]; Limit@1001 : Integer);',
        call_statement='CheckField(Rec.Description);')
    assert bind_var_actuals(**kwargs, call_edge_resolved=False)[
        "reason"] == "call_target_not_resolved"
    assert bind_var_actuals(**kwargs, call_edge_resolved=True)[
        "reason"] == "formal_actual_arity_mismatch"


def test_var_mapping_never_promotes_expression_actual_to_verified_alias():
    result = bind_var_actuals(
        callee_target="Report 90041.SetValue",
        declaration='PROCEDURE SetValue@1(VAR Output@1000 : Decimal);',
        call_statement='SetValue(Rec.Quantity + 1);',
        call_edge_resolved=True)
    assert result["bindings"][0]["status"] == "unresolved_expression_actual"
    assert not result["bindings"][0]["record_type_verified"]

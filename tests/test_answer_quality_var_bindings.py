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


def test_interprocedural_var_candidates_require_exact_graph_provenance():
    from nav_ai.answer_quality_interprocedural import compose_static_call_effects
    frontier = {"procedures": [
        {"target": "Codeunit 91327.UpdateTotals", "execution_verified": False}]}
    call = {"callee_target": "Codeunit 91327.UpdateTotals",
            "declaration": "PROCEDURE UpdateTotals@9(VAR Total@1000 : Decimal);",
            "call_statement": "UpdateTotals(CurrentTotal);",
            "source_identity": {"call_graph_sha256": "d" * 64}}
    bound = compose_static_call_effects(
        frontier, [], callsite_evidence=[call])
    mapping = bound["source_bound_VAR_candidates"][0]["resolution"]
    assert mapping["status"] == "possible_VAR_bindings"
    assert mapping["bindings"][0]["actual"] == "CurrentTotal"
    assert mapping["transitive_VAR_verified"] is False
    failed = compose_static_call_effects(
        frontier, [], callsite_evidence=[
            {**call, "source_identity": {"call_graph_sha256": "not-a-digest"}}])
    assert failed["source_bound_VAR_candidates"][0]["resolution"][
        "reason"] == "call_target_not_resolved"

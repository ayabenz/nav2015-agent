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



def _bind(call, declaration=None):
    return bind_var_actuals(
        callee_target="Codeunit 92340.UpdateTotals",
        declaration=declaration or (
            "PROCEDURE UpdateTotals@1(VAR First@1 : Decimal; "
            "VAR Second@2 : Decimal);"),
        call_statement=call,
        call_edge_resolved=True,
        source_identity={"call_graph_sha256": "c" * 64},
    )


def test_var_mapping_ignores_call_names_inside_strings_and_comments():
    result = _bind(
        "MESSAGE('UpdateTotals(Wrong, Values)'); // UpdateTotals(Fake, Fake)\n"
        "UpdateTotals(Balance, Available);"
    )
    assert result["status"] == "possible_VAR_bindings"
    assert [x["actual"] for x in result["bindings"]] == ["Balance", "Available"]


def test_var_mapping_ignores_nested_block_comments_with_false_calls():
    result = _bind(
        "{ explanation { UpdateTotals(Fake, Fake) } still a comment }\n"
        "UpdateTotals(Actual, Other);"
    )
    assert [x["actual"] for x in result["bindings"]] == ["Actual", "Other"]


def test_var_mapping_rejects_two_real_call_sites_as_ambiguous():
    result = _bind("UpdateTotals(A, B); UpdateTotals(C, D);")
    assert result["status"] == "unresolved"
    assert result["reason"] == "callsite_not_located"
    assert result["bindings"] == []


def test_var_mapping_distinguishes_text_from_an_executable_call():
    result = _bind(
        "MESSAGE('UpdateTotals(Fake, Fake)');",
    )
    assert result["reason"] == "callsite_not_located"
    assert result["bindings"] == []


def test_var_mapping_splits_nested_array_subscripts_and_function_args():
    result = _bind(
        'UpdateTotals(Selections[1,2], ROUND(Amount, 0.01));'
    )
    assert result["status"] == "possible_VAR_bindings"
    assert len(result["bindings"]) == 2
    assert result["bindings"][0]["actual"] == "Selections[1,2]"
    assert result["bindings"][0]["status"] == "unresolved_expression_actual"
    assert result["bindings"][1]["actual"] == "ROUND(Amount, 0.01)"
    assert result["bindings"][1]["status"] == "unresolved_expression_actual"


def test_var_mapping_preserves_doubled_quotes_and_quoted_field_arguments():
    result = _bind(
        'UpdateTotals(Rec."Remaining Amount", Current);'
    )
    assert [x["actual"] for x in result["bindings"]] == [
        'Rec."Remaining Amount"', "Current"
    ]
    assert all(x["assignable_syntax"] for x in result["bindings"])
    result = _bind(
        "MESSAGE('Shouldn''t call UpdateTotals(A,B)'); "
        "UpdateTotals(Amount, Current);"
    )
    assert [x["actual"] for x in result["bindings"]] == ["Amount", "Current"]


def test_var_mapping_refuses_unclosed_string_and_unbalanced_arguments():
    for statement in (
        "UpdateTotals('unterminated, Value);",
        "UpdateTotals(Amount[1,2), Current);",
        "UpdateTotals(Amount, Current;",
    ):
        result = _bind(statement)
        assert result["status"] == "unresolved"
        assert result["bindings"] == []


def test_var_mapping_ignores_similarly_named_procedures():
    result = _bind(
        "ReUpdateTotals(Fake, Fake); UpdateTotals(Real, Value);"
    )
    assert [x["actual"] for x in result["bindings"]] == ["Real", "Value"]


def test_resolved_call_graph_does_not_map_literals_into_var_arguments():
    from nav_ai.answer_quality_interprocedural import compose_static_call_effects
    target = "Codeunit 92340.UpdateTotals"
    frontier = {"procedures": [{"target": target, "execution_verified": False}]}
    call = {
        "callee_target": target,
        "declaration": ("PROCEDURE UpdateTotals@1("
                        "VAR First@1 : Decimal; VAR Second@2 : Decimal);"),
        "call_statement": "MESSAGE('UpdateTotals(Fake, Fake)');",
        "source_identity": {"call_graph_sha256": "c" * 64},
    }
    response = compose_static_call_effects(frontier, [], callsite_evidence=[call])
    resolution = response["source_bound_VAR_candidates"][0]["resolution"]
    assert resolution["status"] == "unresolved"
    assert resolution["bindings"] == []



def test_declaration_must_name_the_resolved_callee():
    result = _bind(
        "UpdateTotals(Actual, Other);",
        declaration=("PROCEDURE DifferentRoutine@1(VAR First@1 : Decimal; "
                     "VAR Second@2 : Decimal);")
    )
    assert result["status"] == "unresolved"
    assert result["reason"] == "declaration_target_mismatch"
    assert result["bindings"] == []


def test_multiple_procedure_declarations_are_not_silently_mixed():
    result = _bind(
        "UpdateTotals(Actual, Other);",
        declaration=("PROCEDURE UpdateTotals@1(VAR First@1 : Decimal; "
                     "VAR Second@2 : Decimal);\n"
                     "PROCEDURE AnotherRoutine@2(VAR Wrong@1 : Decimal);")
    )
    assert result["status"] == "unresolved"
    assert result["reason"] == "declaration_target_mismatch"


def test_exact_procedure_declaration_handles_quoted_name_and_return_type():
    result = _bind(
        "UpdateTotals(Actual, Other);",
        declaration=('PROCEDURE "UpdateTotals"@25(VAR First@1 : Decimal; '
                     'VAR Second@2 : Decimal) : Boolean;')
    )
    assert [x["actual"] for x in result["bindings"]] == ["Actual", "Other"]

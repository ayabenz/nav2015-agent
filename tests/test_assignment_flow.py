from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from nav_ai.analysis.control_flow import analyze_control_flow


def run(source):
    tree = analyze_control_flow(source)
    result = analyze_assignment_flow(tree["nodes"], "sample.txt")
    return tree["nodes"], result


def test_literal_assignment_is_attached_to_later_condition():
    nodes, result = run("Status := 'Released';\nIF Status = 'Released' THEN Post;")
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"][0]["target"] == "Status"
    assert context["known_assignments"][0]["expression"] == "'Released'"
    assert context["known_assignments"][0]["evaluated"] is False


def test_record_field_assignment_is_tracked():
    nodes, _ = run('SalesHeader.Status := SalesHeader.Status::Released;\nIF SalesHeader.Status = SalesHeader.Status::Released THEN Post;')
    known = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"]
    assert any(x["target"] == "SalesHeader.Status" for x in known)


def test_reassignment_uses_latest_assignment():
    nodes, _ = run("Status := 'Open';\nStatus := 'Released';\nIF Status = 'Released' THEN Post;")
    known = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"]
    status = next(x for x in known if x["target"] == "Status")
    assert status["expression"] == "'Released'"
    assert status["line"] == 2


def test_if_else_assignments_remain_separate_after_branch():
    nodes, _ = run("IF Flag THEN Status := 'Open' ELSE Status := 'Released';\nIF Status = 'Open' THEN Post;")
    context = nodes[1]["assignment_context"]
    assert context["state"] == "multiple_incoming_paths"
    values = {a["known_assignments"][0]["expression"] for a in context["alternatives"]}
    assert values == {"'Open'", "'Released'"}


def test_unknown_call_invalidates_known_assignments():
    nodes, result = run("Status := 'Open';\nMutate(Status);\nIF Status = 'Open' THEN Post;")
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"] == []
    assert any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_call_inside_assignment_invalidates_other_tracked_values():
    nodes, result = run("Status := 'Open';\nOther := GetStatus();\nIF Status = 'Open' THEN Post;")
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"] == []
    assert any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_transitive_assignment_provenance_reaches_condition_context():
    nodes, _ = run(
        "Status := 'Released';\n"
        "SalesHeader.Status := Status;\n"
        "IF SalesHeader.Status = SalesHeader.Status::Released THEN Post;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    direct = next(x for x in context["known_assignments"]
                  if x["target"] == "SalesHeader.Status")
    upstream = direct["dependency_chain"]
    assert upstream[0]["state"] == "resolved"
    assert upstream[0]["reference"] == "Status"
    assert upstream[0]["assignment"]["expression"] == "'Released'"


def test_assignment_provenance_does_not_treat_string_contents_as_variables():
    nodes, _ = run(
        "Status := 'Released';\n"
        "Description := 'Status is Released';\n"
        "IF Description = 'Status is Released' THEN Post;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    description = next(x for x in context["known_assignments"]
                       if x["target"] == "Description")
    assert description["dependency_chain"] == []


def test_builtin_record_filter_call_preserves_scalar_assignment():
    nodes, result = run(
        "TransactionType := 'IN';\n"
        'StocktakeRule.SETRANGE("Jenis Transaksi", TransactionType);\n'
        "IF TransactionType = 'IN' THEN Post;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assignment = next(x for x in context["known_assignments"]
                      if x["target"] == "TransactionType")
    assert assignment["expression"] == "'IN'"
    assert not any(
        event["kind"] == "unknown_call_invalidation"
        for event in result["events"]
    )


def test_condition_context_ignores_record_function_and_quoted_filter_argument():
    nodes, _ = run('IF GETFILTER("Date Filter") <> \'\' THEN Post;')
    context = nodes[0]["assignment_context"]["alternatives"][0]
    assert context["unresolved_references"] == []
    assert context["known_assignments"] == []


def test_condition_context_keeps_qualified_quoted_record_field_as_one_reference():
    nodes, _ = run(
        'IF SalesHeader."Document Type" = SalesHeader."Document Type"::Order THEN Post;'
    )
    context = nodes[0]["assignment_context"]["alternatives"][0]
    assert context["unresolved_references"] == ['SalesHeader."Document Type"']


def test_condition_context_does_not_treat_method_name_as_variable():
    nodes, _ = run(
        "IF NOT PeriodFormMgt.FindDate('+',Calendar,ItemPeriodLength) THEN EXIT;"
    )
    context = nodes[0]["assignment_context"]["alternatives"][0]
    assert "PeriodFormMgt.FindDate" not in context["unresolved_references"]
    assert "NOT" not in context["unresolved_references"]


def test_sequential_branches_are_compacted_at_configured_path_limit():
    source = "\n".join(
        f"IF Flag{i} THEN Value{i} := {i};"
        for i in range(20)
    )
    nodes, result = run(source)
    assert result["retained_path_state_count"] <= 128
    assert result["max_path_states"] == 128
    assert result["path_compaction_count"] > 0
    assert result["final_path_count"] == 2 ** 20
    assert result["compacted_path_count"] > 0
    last_context = nodes[-1]["assignment_context"]
    assert len(last_context["alternatives"]) <= 128



def test_early_exit_removes_true_path_from_later_condition():
    nodes, result = run(
        "IF Invalid THEN EXIT(0);\n"
        "IF Later THEN Value := 1;"
    )
    alternatives = nodes[1]["assignment_context"]["alternatives"]
    assert len(alternatives) == 1
    assert alternatives[0]["path"] == [{"if": "Invalid", "outcome": False}]
    assert result["terminated_path_count"] == 1
    assert result["final_path_count"] == 2


def test_nested_early_errors_prune_only_reached_paths():
    nodes, result = run(
        "IF Enabled THEN BEGIN\n"
        "  IF Missing THEN ERROR('Missing data');\n"
        "  Value := 1;\n"
        "END;\n"
        "IF Value = 1 THEN Process;"
    )
    alternatives = nodes[1]["assignment_context"]["alternatives"]
    assert len(alternatives) == 2
    assert result["terminated_path_count"] == 1
    assert all(not ({"if": "Enabled", "outcome": True} in a["path"]
                   and {"if": "Missing", "outcome": True} in a["path"])
               for a in alternatives)


def test_literal_and_nonterminal_method_do_not_prune_paths():
    nodes, result = run(
        "Description := 'EXIT; ERROR(''fake'')';\n"
        "Rec.TESTFIELD(\"Some Field\");\n"
        "IF Enabled THEN Value := 1;"
    )
    assert result["terminated_path_count"] == 0
    assert len(nodes[2]["assignment_context"]["alternatives"]) == 1


def test_inline_error_prevents_downstream_assignments():
    nodes, result = run("ERROR('Stop now');\nAfter := 1;")
    assert result["final_path_count"] == 0
    assert result["terminated_path_count"] == 1
    assert not any(e.get("target") == "After" for e in result["events"])


def test_else_path_stays_reachable_after_exit_on_true_branch():
    nodes, result = run("IF A THEN EXIT ELSE X := 2;\nIF X = 2 THEN DoSomething;")
    alternatives = nodes[1]["assignment_context"]["alternatives"]
    assert len(alternatives) == 1
    assert alternatives[0]["path"] == [{"if": "A", "outcome": False}]
    assert result["terminated_path_count"] == 1


def test_compound_subtraction_preserves_previous_value_and_operand_sign():
    nodes, result = run(
        "Remaining := 20;\n"
        "Remaining -= Discount;\n"
        "IF Remaining > 0 THEN Post;"
    )
    current = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"][0]
    assert current["assignment_operator"] == "-="
    assert current["expression"] == "(Remaining) - (Discount)"
    assert current["value_change"]["operator"] == "-="
    assert current["value_change"]["runtime_result_verified"] is False
    assert current["previous_target_assignment"]["expression"] == "20"
    assert any(x["state"] == "resolved_previous_value"
               and x["assignment"]["expression"] == "20"
               for x in current["dependency_chain"])
    assert any(x["kind"] == "explicit_assignment"
               and x.get("assignment_operator") == "-="
               for x in result["events"])


def test_compound_addition_to_quoted_nav_field_is_tracked():
    nodes, result = run(
        '"Remaining Amt. Incl. Discount" := 100;\n'
        '"Remaining Amt. Incl. Discount" += AddedValue;\n'
        'IF "Remaining Amt. Incl. Discount" > 0 THEN Post;'
    )
    update = next(x for x in result["events"]
                  if x.get("assignment_operator") == "+=")
    assert update["target"] == '"Remaining Amt. Incl. Discount"'
    assert update["previous_target_assignment"]["expression"] == "100"
    assert update["reads_previous_target"] is True
    assert update["value_change"]["operand"] == "AddedValue"
    assert update["value_change"]["runtime_result_verified"] is False


def test_compound_update_without_prior_value_cannot_invent_numeric_origin():
    nodes, result = run("Amount -= Difference;\nIF Amount <> 0 THEN Post;")
    current = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"][0]
    assert current["previous_target_assignment"] is None
    assert any(x["state"] == "unresolved_previous_value"
               for x in current["dependency_chain"])


def test_compound_arithmetic_changes_remain_separate_on_if_else_paths():
    nodes, result = run(
        "Amount := Base;\n"
        "IF Credit THEN Amount -= Difference ELSE Amount += Difference;\n"
        "IF Amount <> 0 THEN Post;"
    )
    alternatives = nodes[-1]["assignment_context"]["alternatives"]
    assert len(alternatives) == 2
    operators = {
        next(a for a in case["known_assignments"] if a["target"] == "Amount")["assignment_operator"]
        for case in alternatives
    }
    assert operators == {"-=", "+="}
    assert all(
        next(a for a in case["known_assignments"] if a["target"] == "Amount")
        ["previous_target_assignment"]["expression"] == "Base"
        for case in alternatives
    )


def test_unknown_call_in_compound_update_invalidates_old_values():
    nodes, result = run(
        "Amount := 100;\n"
        "Amount -= ComputeDiscount();\n"
        "IF Amount > 0 THEN Post;"
    )
    current = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"][0]
    assert current["previous_target_assignment"] is None
    assert any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_compound_multiply_divide_remain_symbolic_without_evaluating():
    nodes, result = run(
        "Quantity := 8;\n"
        "Quantity *= Scale;\n"
        "Quantity /= Divisor;\n"
        "IF Quantity > 0 THEN Post;"
    )
    updates = [e for e in result["events"]
               if e.get("assignment_operator") in {"*=", "/="}]
    assert [e["assignment_operator"] for e in updates] == ["*=", "/="]
    assert all(e["evaluated"] is False and
               e["value_change"]["runtime_result_verified"] is False for e in updates)


def test_builtin_round_does_not_erase_prior_compound_update_value():
    nodes, result = run(
        '"Remaining Amt. Incl. Discount" := "Remaining Amount";\n'
        '"Remaining Amt. Incl. Discount" -= ROUND(Discount / Factor);\n'
        'IF "Remaining Amt. Incl. Discount" > 0 THEN Post;'
    )
    update = next(event for event in result["events"]
                  if event.get("assignment_operator") == "-=")
    assert update["previous_target_assignment"]["expression"] == '"Remaining Amount"'
    assert update["value_change"]["operand"] == "ROUND(Discount / Factor)"
    assert update["value_change"]["runtime_result_verified"] is False
    assert not any(event["kind"] == "unknown_call_invalidation"
                   for event in result["events"] if event["line"] == 2)


def test_nested_pure_numeric_functions_preserve_prior_assignment():
    nodes, result = run(
        "Amount := 100;\n"
        "Amount -= ABS(ROUND(Discount));\n"
        "IF Amount > 0 THEN Post;"
    )
    update = next(e for e in result["events"] if e.get("assignment_operator") == "-=")
    assert update["previous_target_assignment"]["expression"] == "100"


def test_unknown_nested_call_remains_conservative():
    nodes, result = run(
        "Amount := 100;\n"
        "Amount -= ROUND(CustomDiscount());\n"
        "IF Amount > 0 THEN Post;"
    )
    update = next(e for e in result["events"] if e.get("assignment_operator") == "-=")
    assert update["previous_target_assignment"] is None
    assert any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_record_method_named_like_numeric_builtin_is_not_assumed_pure():
    nodes, result = run(
        "Amount := 100;\n"
        "Amount -= Calculator.ROUND(Discount);\n"
        "IF Amount > 0 THEN Post;"
    )
    update = next(e for e in result["events"] if e.get("assignment_operator") == "-=")
    assert update["previous_target_assignment"] is None


def test_function_like_characters_in_literal_are_not_calls():
    nodes, result = run(
        "Amount := 100;\n"
        "Description := 'CustomDiscount()';\n"
        "IF Amount > 0 THEN Post;"
    )
    assert not any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_unknown_repeat_iterations_do_not_export_an_assignment_as_proven_value():
    nodes, result = run(
        "Remaining := 100;\n"
        "REPEAT\n"
        "  Remaining -= UsedQuantity;\n"
        "UNTIL Line.NEXT = 0;\n"
        "IF Remaining > 0 THEN Post;"
    )
    loop = nodes[1]
    assert loop["type"] == "loop"
    assert any(x["kind"] == "explicit_assignment" and
               x.get("path") and
               x["path"][-1].get("iteration_count_verified") is False
               for x in result["events"])
    context = nodes[2]["assignment_context"]
    assert context["alternatives"][0]["known_assignments"] == []
    assert any(x["kind"] == "loop_iteration_invalidation" and
               x["invalidated"] == ["remaining"]
               for x in result["events"])


def test_zero_or_more_while_loop_must_not_preserve_stale_assignment_claim():
    nodes, result = run(
        "Price := Base;\n"
        "WHILE More DO Price += Delta;\n"
        "IF Price > 0 THEN Post;"
    )
    assert nodes[1]["loop_kind"] == "while_do"
    assert nodes[2]["assignment_context"]["alternatives"][0]["known_assignments"] == []
    assert any(x["kind"] == "loop_iteration_invalidation" and
               x["iteration_count_verified"] is False for x in result["events"])


def test_record_writes_keep_static_operation_and_guard_without_claiming_execution():
    for operation in ("INSERT", "MODIFY", "DELETE", "RENAME", "DELETEALL", "MODIFYALL"):
        nodes, flow = run(
            "IF Allowed THEN BEGIN\n"
            f"  Document.{operation};\n"
            "END;"
        )
        candidates = [e for e in flow["events"]
                      if e["kind"] == "record_mutation_candidate"]
        assert len(candidates) == 1
        candidate = candidates[0]
        assert candidate["operation"] == operation
        assert candidate["path"] == [{"if": "Allowed", "outcome": True}]
        assert candidate["scope"] == "possible_persistent_record_operation"
        assert candidate["database_write_verified"] is False
        assert candidate["trigger_side_effects_verified"] is False
        assert candidate["runtime_executed"] is False
        assert flow["record_mutation_candidate_count"] == 1


def test_validate_and_transferfields_keep_non_persistent_scope():
    nodes, flow = run(
        'Header.VALIDATE("Posting Date",DateValue);\n'
        'Invoice.TRANSFERFIELDS(Header);'
    )
    operations = [e for e in flow["events"]
                  if e["kind"] == "record_mutation_candidate"]
    assert [e["operation"] for e in operations] == ["VALIDATE", "TRANSFERFIELDS"]
    assert all(e["scope"] == "possible_record_field_or_buffer_mutation"
               and e["database_write_verified"] is False for e in operations)


def test_record_trigger_boundary_invalidates_previous_scalar_assignment():
    nodes, flow = run(
        "PostingNumber := 'OLD';\n"
        'Header.VALIDATE("Posting No.",PostingNumber);\n'
        "IF PostingNumber <> '' THEN Process;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"] == []
    assert any(e["kind"] == "record_trigger_invalidation"
               and e["invalidated"] == ["postingnumber"] for e in flow["events"])


def test_strings_and_nested_calls_are_not_claimed_as_database_mutations():
    nodes, flow = run(
        "Description := 'Header.MODIFY;';\n"
        "Process(Header.DELETE);\n"
        "IF Ready THEN Continue;"
    )
    assert flow["record_mutation_candidate_count"] == 0


def test_record_trigger_request_respects_explicit_and_default_nav_flag():
    cases = [
        ("Journal.MODIFY;", "default_false", False, "OnModify"),
        ("Journal.MODIFY(FALSE);", "explicit_false", False, "OnModify"),
        ("Journal.MODIFY(TRUE);", "explicit_true", True, "OnModify"),
        ("Journal.DELETE(TRUE);", "explicit_true", True, "OnDelete"),
        ("Journal.INSERT;", "default_false", False, "OnInsert"),
        ("Journal.DELETEALL(FALSE);", "explicit_false", False, "OnDelete"),
        ("Journal.MODIFYALL(\"Status\",'Open');", "default_false", False, "OnModify"),
        ("Journal.MODIFYALL(\"Status\",'Open',TRUE);", "explicit_true", True, "OnModify"),
        ("Journal.MODIFY(ShouldRun);", "unresolved_boolean_expression", None, "OnModify"),
        ("Journal.VALIDATE(\"Posting Date\",TODAY);", "field_validation", True, "OnValidate"),
    ]
    for source, request, may_run, trigger in cases:
        _, flow = run(source)
        events = [e for e in flow["events"]
                  if e["kind"] == "record_mutation_candidate"]
        assert len(events) == 1, source
        event = events[0]
        assert event["trigger_request"] == request, source
        assert event["trigger_may_run"] is may_run, source
        assert event["trigger"] == trigger, source
        assert event["trigger_code_execution_verified"] is False
        assert event["database_write_verified"] is False
        assert event["runtime_executed"] is False


def test_record_trigger_parser_handles_comma_inside_string_and_nested_calls():
    _, flow = run('Journal.MODIFYALL("Comment",' +
                  "'A,B' + Format(10,0,9),TRUE);")
    event = next(e for e in flow["events"]
                 if e["kind"] == "record_mutation_candidate")
    assert event["trigger_request"] == "explicit_true"
    assert event["trigger_may_run"] is True


def test_record_mutation_with_malformed_trigger_args_remains_unresolved():
    _, flow = run("Journal.MODIFY(TRUE,FALSE);")
    event = next(e for e in flow["events"]
                 if e["kind"] == "record_mutation_candidate")
    assert event["trigger_request"] == "unresolved_arguments"
    assert event["trigger_may_run"] is None


def test_rename_has_no_invented_runtrigger_policy():
    _, flow = run("Journal.RENAME('NewCode');")
    event = next(e for e in flow["events"]
                 if e["kind"] == "record_mutation_candidate")
    assert event["trigger_request"] == "unresolved_operation"
    assert event["trigger_may_run"] is None

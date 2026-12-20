"""Independent source syntax witnesses; no hardcoded business process identifiers."""
from nav_ai.local_control_flow import local_guarded_effects


def test_next_statement_if_is_only_condition_for_adjacent_error():
    lines = [
        "PROCEDURE ValidateLimit()",
        "BEGIN",
        "  IF Limit <= 0 THEN",
        "    ERROR('Limit missing');",
        "  OtherProcedure;",
        "  ERROR('Unconditional error');",
        "END;",
    ]
    result = local_guarded_effects("codeunit/Codeunit983.txt", lines,
                                   source_sha256="a"*64)
    assert len(result["rules"]) == 1
    entry = result["rules"][0]
    assert entry["source_line"] == 4
    assert entry["condition_chain"][0]["line"] == 3
    assert entry["caller_procedure"] == "ValidateLimit"
    assert entry["branch_feasibility_verified"] is False


def test_nested_balanced_begin_end_retains_two_source_guards():
    lines = [
        "PROCEDURE VerifyAvailability()",
        "BEGIN",
        "  IF Status = Status::Open THEN BEGIN",
        "    IF Quantity <= 0 THEN",
        "      Doc.TESTFIELD(Quantity);",
        "  END;",
        "  ERROR('Not conditional');",
        "END;",
    ]
    result = local_guarded_effects("codeunit/Codeunit912.txt", lines,
                                   source_sha256="b"*64)
    matching = [r for r in result["rules"] if r["kind"] == "validation"]
    assert len(matching) == 1
    assert [c["line"] for c in matching[0]["condition_chain"]] == [3, 4]
    assert matching[0]["structure"] == "IF_THEN_NEXT_STATEMENT"
    assert not any(r["source_line"] == 7 for r in result["rules"])


def test_else_and_case_do_not_steal_preceding_if_guard():
    lines = [
        "PROCEDURE Evaluate()",
        "BEGIN",
        "  IF Approved THEN",
        "    Header.MODIFY;",
        "  ELSE",
        "    ERROR('Rejected');",
        "  CASE PostingType OF",
        "    1: Header.DELETE;",
        "  END;",
        "END;",
    ]
    result = local_guarded_effects("codeunit/Codeunit940.txt", lines,
                                   source_sha256="c"*64)
    assert [x["source_line"] for x in result["rules"]] == [4]
    assert result["ignored_unsupported_control_statements"] >= 2
    assert result["complete_cfg_verified"] is False


def test_false_code_inside_string_or_comment_is_not_error():
    lines = [
        "PROCEDURE Check()",
        "BEGIN",
        "  IF IsReady THEN BEGIN",
        "    MESSAGE('ERROR(''not real'');');",
        "    // ERROR('comment');",
        "    ErrorFlag := TRUE;",
        "  END;",
        "END;",
    ]
    result = local_guarded_effects("codeunit/Codeunit952.txt", lines,
                                   source_sha256="d"*64)
    assert len(result["rules"]) == 1
    assert result["rules"][0]["kind"] == "assignment"
    assert result["rules"][0]["source_line"] == 6


def test_separate_procedures_cannot_share_old_conditional_scope():
    lines = [
        "PROCEDURE First()",
        "BEGIN",
        "  IF Ready THEN BEGIN",
        "    Ledger.MODIFY;",
        "  END;",
        "END;",
        "PROCEDURE Second()",
        "BEGIN",
        "  Ledger.MODIFY;",
        "END;",
    ]
    result = local_guarded_effects("codeunit/Codeunit973.txt", lines,
                                   source_sha256="e"*64)
    assert [x["caller_procedure"] for x in result["rules"]] == ["First"]
    assert all(not x["runtime_verified"] for x in result["rules"])


def test_late_unseen_procedure_guard_survives_bounded_question_ranking():
    lines = []
    for n in range(35):
        lines.extend([
            f"PROCEDURE CheckProcess{n}()",
            "BEGIN",
            f"  IF Status{n} = 0 THEN",
            "    ERROR('Rejected');",
            "END;",
        ])
    target_line = len(lines) + 3
    lines.extend([
        "PROCEDURE CriticalPaymentHandler()",
        "BEGIN",
        "  IF Amount <= 0 THEN",
        "    ERROR('Payment cannot proceed');",
        "END;",
    ])
    result = local_guarded_effects(
        "codeunit/Codeunit997.txt", lines, source_sha256="f"*64,
        max_rules=4,
        ranking_query="Mengapa CriticalPaymentHandler menghasilkan error?")
    assert result["selection"] == "question_relevance_ranking"
    assert result["discarded_bounded_rules"] > 0
    assert any(rule["caller_procedure"] == "CriticalPaymentHandler"
               and rule["source_line"] == target_line + 1
               for rule in result["rules"])
    assert len(result["rules"]) <= 4
    assert all(not rule["branch_feasibility_verified"] for rule in result["rules"])


def test_independent_if_after_case_is_not_discarded():
    lines = [
        "PROCEDURE VerifyCustomerCredit()",
        "BEGIN",
        "  CASE CreditPolicy OF",
        "    CreditPolicy::None: EXIT;",
        "  END;",
        "  IF CreditBalance < 0 THEN",
        "    ERROR('Over credit limit');",
        "END;",
    ]
    result = local_guarded_effects(
        "codeunit/Codeunit988.txt", lines, source_sha256="a"*64)
    assert any(rule["source_line"] == 7
               and rule["condition_chain"][0]["line"] == 6
               for rule in result["rules"])
    assert result["ignored_unsupported_control_statements"] >= 1
    assert result["complete_cfg_verified"] is False


def test_independent_if_after_else_does_not_inherit_false_guard():
    lines = [
        "PROCEDURE ValidateLocation()",
        "BEGIN",
        "  IF FirstCondition THEN",
        "    Entry.MODIFY;",
        "  ELSE",
        "    Entry.DELETE;",
        "  IF SecondCondition THEN",
        "    ERROR('Rejected');",
        "END;",
    ]
    result = local_guarded_effects(
        "codeunit/Codeunit989.txt", lines, source_sha256="b"*64)
    assert [(item["source_line"],
             [guard["line"] for guard in item["condition_chain"]])
            for item in result["rules"]] == [(4, [3]), (8, [7])]
    assert not any(item["source_line"] == 6 for item in result["rules"])

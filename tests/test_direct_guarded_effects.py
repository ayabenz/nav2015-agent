"""Cross-domain C/AL syntax tests; none count as untouched questions."""
import pytest
from nav_ai.direct_guarded_effects import direct_guarded_effects


def analyze(lines):
    return direct_guarded_effects(
        "\n".join(f"{i}: {s}" for i, s in enumerate(lines, 100)),
        source_file="original.zip!/codeunit/CAL.txt", source_sha256="sourcehash")


@pytest.mark.parametrize("body,kind", [
    ("SomeLine.VALIDATE(\"Post Date\",Date);", "operation"),
    ("MyRecord.\"Reserved Qty.\" := Quantity;", "assignment"),
    ("ERROR('Journal cannot be posted');", "operation"),
])
def test_direct_guard_with_next_statement(body, kind):
    result = analyze(["IF \"Document No.\" = '' THEN", body])
    edge = result["edges"][0]
    assert edge["condition_line"] == 100
    assert edge["effect_line"] == 101
    assert edge["effect_kind"] == kind
    assert edge["source_guard_verified"]
    assert not edge["enclosing_path_verified"]
    assert not edge["runtime_branch_verified"]
    assert not result["causal_answer_verified"]


def test_inline_guard_and_escaped_literal():
    result = analyze(["IF Status = 'NOT THEN' THEN ERROR('bad ''document''');"])
    assert len(result["edges"]) == 1
    assert result["edges"][0]["condition"] == "Status = 'NOT THEN'"


@pytest.mark.parametrize("lines", [
    ["IF a THEN", "BEGIN", "Rec.MODIFY;", "END;"],
    ["IF a THEN", "ELSE", "Rec.MODIFY;"],
    ["IF a THEN", "SomeUnresolvedCall;"],
    ["IF a THEN", "CASE b OF", "1: Rec.MODIFY;", "END;"],
])
def test_unsupported_indirect_guard_abstains(lines):
    result = analyze(lines)
    assert not result["edges"]
    assert result["unsupported_guard_count"] == 1


def test_control_literals_and_comments_do_not_create_edges():
    result = analyze(["// IF bad THEN", "ERROR('IF fake THEN DELETE;');"])
    assert not result["edges"]


def test_bounded_and_provenance_required():
    with pytest.raises(ValueError):
        direct_guarded_effects("1: IF A THEN B := 1;", source_file="", source_sha256="x")
    with pytest.raises(ValueError):
        direct_guarded_effects("", source_file="x", source_sha256="x", max_edges=0)


def test_nested_if_inner_guard_is_only_syntactic_not_full_path():
    result = analyze(["IF a THEN", "IF b THEN", "Rec.MODIFY;"])
    assert len(result["edges"]) == 1
    assert result["edges"][0]["condition"] == "b"
    assert result["edges"][0]["source_guard_verified"] is True
    assert result["edges"][0]["enclosing_path_verified"] is False
    assert result["causal_answer_verified"] is False


def test_relevant_guards_exclude_unrelated_earlier_conditions():
    from nav_ai.direct_guarded_effects import select_relevant_direct_guards
    raw = analyze([
        "IF Temp.Status = Temp.Status::Open THEN",
        "  Temp.VALIDATE(Status);",
        "IF Ledger.\"Posting Date\" < AllowedDate THEN",
        "  Ledger.ERROR('Posting date too early');",
    ])
    selected = select_relevant_direct_guards(
        raw["edges"], {"posting", "date"})
    assert len(selected["edges"]) == 1
    assert selected["edges"][0]["condition_line"] == 102
    assert selected["edges"][0]["matched_query_terms"] == ["date", "posting"]
    assert selected["causal_answer_verified"] is False

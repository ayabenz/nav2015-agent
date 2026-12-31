"""Predicate semantic generalization tests on unrelated source snippets.

The observed WMS discrepancy is a regression, never untouched holdout.
"""
from __future__ import annotations

import pytest
from nav_ai.semantic_relationships import (
    _predicate, _match, analyze_predicate_source, verify_relationship_claims,
    analyze_nav_semantic_claims,
)


@pytest.mark.parametrize("expression,value,selected", [
    ("'<>A&<>B&<>C'", "A", False),
    ("'<>A&<>B&<>C'", "D", True),
    ("'A|B|C'", "B", True),
    ("'A|B|C'", "Z", False),
    ("'A&B'", "A", False),
    ("'A|B&<>C'", "B", True),
    ("'A|B&<>C'", "C", False),
    ("'A'", "A", True),
])
def test_generic_c_al_filter_algebra(expression, value, selected):
    pred = _predicate(expression)
    assert _match(pred, value) is selected


@pytest.mark.parametrize("expression", [
    "DynamicFilter", "'@A*'", "'A..Z'", "'<100'", "'%1'",
])
def test_unsupported_filters_fail_closed(expression):
    assert _predicate(expression)["status"] == "Unknown"


def test_purchase_like_filter_exclusion_does_not_prove_business_classification():
    result = analyze_predicate_source(
        "30: PurchLine.SETFILTER(\"Location Code\",'<>PLG&<>CKG&<>STR&<>DSBYW&<>DJGJW&<>DMKSW&<>GNP');\n"
        "31: EXIT(PurchLine.FINDFIRST);\n",
        "fixture_source", "a" * 64)
    predicates = result["predicates"]
    assert predicates[0]["predicate"]["status"] == "Verified"
    assert result["record_operations"][0]["meaning"] == "matching_record_exists"
    assert result["record_operations"][0]["record_predicate_lines"] == [30]
    verified = verify_relationship_claims(result, [
        {"claim_id": "a", "kind": "excluded_by_filter", "field": "Location Code",
         "value": "PLG"},
        {"claim_id": "b", "kind": "selected_by_filter", "field": "Location Code",
         "value": "PLG"},
        {"claim_id": "c", "kind": "entity_classification", "field": "Location Code",
         "value": "PLG"},
    ])
    assert [x["status"] for x in verified["claims"]] == [
        "Verified", "Contradicted", "Unknown"]
    assert "record_selection_filter_is_not_entity_classification" in verified["claims"][2]["reasons"]


def test_independent_sales_inventory_and_finance_style_predicates():
    for record, field, values in [
        ("SalesLine", "Document Type", "'Order|Invoice'"),
        ("ItemLedger", "Open", "'<>No'"),
        ("GenJnlLine", "Posting Group", "'A&B'"),
    ]:
        result = analyze_predicate_source(
            f"101: {record}.SETFILTER(\"{field}\",{values});\n"
            f"102: EXIT({record}.FINDFIRST);\n",
            "fixture", "b" * 64)
        assert result["predicates"][0]["record"] == record
        assert result["record_operations"][0]["record_predicate_lines"] == [101]
        assert result["semantic_answer_verified"] is False


def test_caller_relation_carries_branch_polarity_but_no_runtime_proof():
    source = (
        "11: IF NOT EvaluateLine(Header) THEN\n"
        "12: BEGIN\n"
        "13:   Posted.\"Receipt No.\" := GetNextNo('RP');\n"
        "14: END;\n"
    )
    result = analyze_predicate_source(
        "2: RETURN(Line.FINDFIRST);\n", "fixture-source", "a"*64,
        caller_source=source, caller_file="fixture-caller",
        caller_sha256="b"*64, procedure_name="EvaluateLine")
    assert result["caller_relations"][0]["required_boolean"] is False
    assert result["caller_relations"][0]["effect_assignments_syntactically_nearby"][0]["field"] == '"Receipt No."'
    assert result["caller_relations"][0]["effect_execution_verified"] is False


def test_missing_relation_and_dynamic_filter_are_unknown():
    result = analyze_predicate_source(
        "1: ItemLine.SETFILTER(\"Location Code\",FilterValue);\n",
        "fixture", "a"*64)
    assert verify_relationship_claims(result, [
        {"claim_id": "1", "kind": "selected_by_filter",
         "field": "Location Code", "value": "A"}])["claims"][0]["status"] == "Unknown"
    assert result["predicates"][0]["predicate"]["status"] == "Unknown"


def test_reader_and_caller_pagination_are_generic(monkeypatch):
    from nav_ai import source_audit
    proc = {
        "source": "100: ItemLine.SETFILTER(\"Location Code\",'<>A');\n"
                  "101: EXIT(ItemLine.FINDFIRST);",
        "source_file": "fixture", "source_sha256": "c"*64,
        "source_citation": "fixture:100-101",
        "truncated": False,
        "procedure": {"name": "InspectLine"},
    }
    observed_pages = []
    def read_proc(company, target, root, max_chars=16000):
        assert target == "Codeunit 80.InspectLine"
        return proc
    def read_obj(company, target, root, start_line=1, max_chars=16000):
        assert target == "Codeunit 80"
        observed_pages.append(start_line)
        if start_line == 1:
            return {**proc, "source": "1: unrelated\n", "next_line": 2, "truncated": True}
        return {**proc, "source": "2: IF InspectLine(Header) THEN\n"
                                   "3: BEGIN\n"
                                   "4: Posted.Flag := TRUE;\n"
                                   "5: END;", "next_line": None}
    monkeypatch.setattr(source_audit, "read_nav_procedure_cal_source", read_proc)
    monkeypatch.setattr(source_audit, "read_nav_object_cal_source", read_obj)
    result = analyze_nav_semantic_claims("demo", "Codeunit80.InspectLine",
                                         [{"claim_id": "x", "kind": "excluded_by_filter",
                                           "field": "Location Code", "value": "A"}],
                                         caller_target="Codeunit80")
    assert observed_pages == [1, 2]
    assert result["caller_scan_complete"] is True
    assert result["caller_relations"][0]["required_boolean"] is True
    assert result["claim_verification"]["claims"][0]["status"] == "Verified"


def test_repeated_filters_are_not_assumed_unique_or_classification():
    source = (
        "1: SalesLine.SETFILTER(\"Location Code\",'A|B');\n"
        "2: SalesLine.SETFILTER(\"Location Code\",'<>A');\n"
        "3: EXIT(SalesLine.FINDFIRST);\n"
    )
    result = analyze_predicate_source(source, "src", "a"*64)
    ambiguous = verify_relationship_claims(result, [
        {"kind": "selected_by_filter", "field": "Location Code", "value": "A"}])
    assert ambiguous["claims"][0]["status"] == "Unknown"
    assert "multiple_matching_field_predicates_require_line_or_record" in ambiguous["claims"][0]["reasons"]
    scoped = verify_relationship_claims(result, [
        {"kind": "excluded_by_filter", "field": "Location Code", "value": "A", "line": 2}])
    assert scoped["claims"][0]["status"] == "Verified"


def test_comment_and_multiple_setrange_bounds_cannot_be_source_proof():
    result = analyze_predicate_source(
        "1: // SalesLine.SETFILTER(\"Location Code\",'<>A');\n"
        "2: SalesLine.SETRANGE(\"Location Code\",'A','Z');\n",
        "src", "b"*64)
    assert not result["predicates"] or all(
        row["predicate"]["status"] == "Unknown" for row in result["predicates"])



def test_multiline_filter_with_source_line_provenance_across_domains():
    for record, field in (
        ("GenJnlLine", "Posting Group"),
        ("TransferLine", "Source Code"),
        ("ProdLine", "Status"),
    ):
        source = (
            "1: PROCEDURE Inspect()\n"
            "2: BEGIN\n"
            f"3:   {record}.SETFILTER(\n"
            f"4:     \"{field}\",\n"
            "5:     '<>A&<>B');\n"
            f"6:   EXIT({record}.FINDFIRST);\n"
            "7: END;\n"
        )
        result = analyze_predicate_source(source, "original_source", "a" * 64)
        assert result["status"] == "analyzed"
        assert result["predicate_scan_gaps"] == []
        assert result["predicates"][0]["line"] == 3
        assert result["record_operations"][0]["record_predicate_lines"] == [3]
        assert result["predicates"][0]["predicate"]["alternatives"][0][0] == {
            "operator": "not_equal", "value": "A"
        }


def test_commented_filters_do_not_create_verification_evidence():
    source = (
        "1: PROCEDURE CheckLine()\n"
        "2: BEGIN\n"
        "3: // Line.SETFILTER(\"Code\",'FAIL');\n"
        "4: {\n"
        "5:   Line.SETFILTER(\"Code\",'ALSO_FAIL');\n"
        "6: }\n"
        "7: Line.SETFILTER(\"Code\",'PASS'); // ignored Line.SETFILTER(\"Code\",'FAIL');\n"
        "8: EXIT(Line.FINDFIRST);\n"
        "9: END;\n"
    )
    result = analyze_predicate_source(source, "source", "b" * 64)
    assert len(result["predicates"]) == 1
    assert result["predicates"][0]["line"] == 7
    assert result["record_operations"][0]["record_predicate_lines"] == [7]


def test_unclosed_multiline_filter_reports_gap_without_inventing_predicate():
    source = (
        "1: PROCEDURE Analyze()\n"
        "2: BEGIN\n"
        "3: InvoiceLine.SETFILTER(\n"
        "4:   \"Vendor Code\",'<A'\n"
        "5: END;\n"
    )
    result = analyze_predicate_source(source, "source", "c" * 64)
    assert not result["predicates"]
    assert result["status"] == "partial"
    assert result["predicate_scan_gaps"][0]["line"] == 3


def test_later_filter_does_not_change_earlier_find_predicates():
    source = (
        "1: PROCEDURE Analyze()\n"
        "2: BEGIN\n"
        "3: EXIT(SalesLine.FINDFIRST);\n"
        "4: SalesLine.SETFILTER(\"Status\",'<>Closed');\n"
        "5: END;\n"
    )
    result = analyze_predicate_source(source, "source", "d" * 64)
    assert result["record_operations"][0]["record_predicate_lines"] == []
    assert len(result["predicates"]) == 1

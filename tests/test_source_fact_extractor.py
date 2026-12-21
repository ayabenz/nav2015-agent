"""Independent structural C/AL source-fact contract tests."""
from nav_ai.source_fact_extractor import classify_line, extract_structural_facts


def test_exclusion_filter_is_never_claimed_as_membership():
    source = 'CekPurchLine.SETFILTER("Location Code",\'<>AA&<>BB&<>CC\');'
    fact = classify_line(source)
    assert fact["kind"] == "filter"
    assert fact["field"] == "Location Code"
    assert fact["operator_class"] == "all_exclusions"
    assert fact["conjunctions"] == ["<>AA", "<>BB", "<>CC"]
    assert fact["meaning"] == "records_matching_filter_only"


def test_branch_preserves_quoted_canonical_values_and_executable_semantics():
    src = "IF Location.Code = 'A1' THEN"
    out = classify_line(src)
    assert out["kind"] == "branch"
    assert out["condition_text"] == "Location.Code = 'A1'"
    assert out["meaning"] == "static_branch_condition_not_feasibility"


def test_decoys_comments_strings_are_not_runtime_evidence():
    for statement in [
        "// Location.SETFILTER(Code,'<>A&<>B');",
        "MESSAGE('Location.SETFILTER(Code,''<>A&<>B'');');",
        "MESSAGE('IF TRUE THEN');",
        "// Item.INSERT;",
        "MESSAGE('COMMIT;');",
    ]:
        assert classify_line(statement) is None


def test_source_bound_fact_emission_and_limit():
    rows = [{
        "path": "codeunit/Codeunit17.txt", "procedure": "ValidateEverything",
        "source_sha256": "a" * 64,
        "context": [
            {"line": 10, "statement": "IF Qty = 0 THEN"},
            {"line": 11, "statement": "ERROR('Quantity missing');"},
            {"line": 12, "statement": "ItemLine.MODIFY;"},
            {"line": 13, "statement": "ItemLine.SETRANGE(Status,Status::Open);"},
        ],
    }]
    extracted = extract_structural_facts(rows)
    assert [f["kind"] for f in extracted] == ["branch", "error", "write_token", "range"]
    assert all(f["runtime_verified"] is False and f["semantic_execution_verified"] is False
               for f in extracted)
    assert all(f["source_citation"].startswith("datascrip.zip!/codeunit/Codeunit17.txt:")
               for f in extracted)
    assert len(extract_structural_facts(rows, 2)) == 2


def test_exit_return_source_extraction_is_domain_independent():
    for statement in (
        "EXIT(OrderLine.FINDFIRST);",
        "EXIT(Amount > 0);",
        "EXIT(PurchaseHeader.Status = PurchaseHeader.Status::Released);",
    ):
        fact = classify_line(statement)
        assert fact["kind"] == "exit"
        assert fact["expression"] == statement
        assert fact["meaning"] == "return_expression_in_original_source_not_runtime_result"
    for decoy in ("// EXIT(TRUE);", "MESSAGE('EXIT(TRUE)');"):
        assert classify_line(decoy) is None

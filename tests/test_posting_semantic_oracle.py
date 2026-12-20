"""Independent negative controls for static Sales Posting oracle."""
from nav_ai.posting_semantic_oracle import clean_source, witnesses


def test_mask_literals_comments_and_escaped_quotes():
    text = "MESSAGE('IF SalesHeader.Ship THEN ''COMMIT;'''); // SalesHeader.Invoice"
    assert not witnesses([text], "fixture")["guards"]
    assert not witnesses([text], "fixture")["commits"]
    assert "SalesHeader" not in clean_source(text)


def test_guard_witness_without_runtime_inference():
    lines = ["IF SalesHeader.Ship OR SalesHeader.Invoice THEN BEGIN",
             "  COMMIT;", "END;"]
    seen = witnesses(lines, "codeunit/Codeunit80.txt")
    assert [x["field"] for x in seen["guards"]] == ["Ship"]
    assert seen["guards"][0]["line"] == 1
    assert seen["commits"][0]["line"] == 2
    assert seen["guards"][0]["verification"] == "literal_guard_statement_only"


def test_ledger_write_requires_declared_record_table():
    lines = ["ItemLedgEntry@123 : Record 32;",
             "GLentry@9 : Record 17;",
             "CustLedger@4 : Record 21;",
             "NoType.INSERT(TRUE);",
             "ItemLedgEntry.INSERT(TRUE); // GLentry.MODIFY;",
             "GLentry.MODIFY;",
             "CustLedger.DELETE;"]
    matches = witnesses(lines, "codeunit/Codeunit22.txt")["ledger_writes"]
    assert [(r["table_id"], r["operation"], r["line"]) for r in matches] == [
        (32, "INSERT", 5), (17, "MODIFY", 6), (21, "DELETE", 7)]
    assert all(r["verification"] == "typed_record_write_statement_only" for r in matches)


def test_comment_and_literals_do_not_create_calls():
    lines = ["x := 'GenJnlPostLine.RUN(x)' ; // Faux.RUN()",
             "GenJnlPostLine.RUNWITHCHECK(MyLine);"]
    calls = witnesses(lines, "fixture")["calls"]
    assert [(c["receiver"], c["method"]) for c in calls] == [
        ("GenJnlPostLine", "RUNWITHCHECK")]

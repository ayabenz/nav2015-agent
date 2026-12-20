"""General NAV symbol resolution and cross-object evidence, not WMS-specific."""
from nav_ai.source_navigation import source_edges, navigate_from_evidence


def test_declaration_resolves_sales_purchase_transfer_generic_records():
    lines = [
        "SalesHdr@120 : Record 36;",
        "PurchHdr@121 : Record 38;",
        "TransferLine@122 : Record 5741;",
        "SalesHdr.TESTFIELD(Status);",
        "PurchHdr.VALIDATE(\"Location Code\");",
        "TransferLine.MODIFY;",
        "CODEUNIT.RUN(80,SalesHdr);",
    ]
    result = source_edges("codeunit/Codeunit804.txt", lines, "a" * 64)
    actual = {(e["target_object"], e["method"]) for e in result["edges"]}
    assert ("Table36", "TESTFIELD") in actual
    assert ("Table38", "VALIDATE") in actual
    assert ("Table5741", "MODIFY") in actual
    assert ("Codeunit80", "") in actual
    assert all(e["runtime_verified"] is False for e in result["edges"])


def test_unknown_shadowed_and_comment_references_never_claim_certainty():
    lines = [
        "TransferDoc@11 : Record 5740;",
        "TransferDoc@12 : Record 5741;",
        "TransferDoc.VALIDATE(Status);",
        "// Codeunit.RUN(90);",
        "MESSAGE('Codeunit.RUN(80);');",
        "UnknownVar.MODIFY;",
    ]
    result = source_edges("page/Page417.txt", lines, "c" * 64)
    assert any(e["kind"] == "ambiguous_symbol" and
               e["target_object"] is None for e in result["edges"])
    assert not any(e["kind"] == "explicit_run" for e in result["edges"])
    assert not any(e["receiver"] == "UnknownVar" for e in result["edges"])


def test_external_source_navigation_requires_verified_member():
    data = [
        {"verified": True, "path": "codeunit/Codeunit812.txt", "source_sha256": "d" * 64},
        {"verified": False, "path": "codeunit/Codeunit999.txt", "source_sha256": "e" * 64},
    ]
    result = navigate_from_evidence(
        data, lambda path: ["OrderLine@1 : Record 37;", "OrderLine.VALIDATE(Status);"])
    assert len(result["edges"]) == 1
    assert result["edges"][0]["target_object"] == "Table37"
    assert result["interprocedural_feasibility_verified"] is False

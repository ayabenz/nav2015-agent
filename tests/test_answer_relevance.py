"""Held-out, answer-level negative controls: relevant code, not merely valid citations.

Cases intentionally use unrelated business domains and invented identifiers.
"""
from nav_ai.answer_relevance import assess_evidence
from nav_ai.evidence_synthesis import synthesize_evidence
from nav_ai.reasoning_evidence import reason_evidence


def _item(path, procedure, statements):
    return {
        "verified": True, "path": path, "line": 1, "procedure": procedure,
        "source_sha256": "c" * 64,
        "context": [
            {"line": i + 1, "statement": source}
            for i, source in enumerate(statements)
        ],
    }


def test_purchase_question_rejects_sales_order_status_distractor():
    items = [
        _item("codeunit/Codeunit18.txt", "VerifySalesOrder", [
            "PROCEDURE VerifySalesOrder()",
            "SalesOrder.TESTFIELD(Status);",
            "IF SalesOrder.Status = SalesOrder.Status::Released THEN",
            "  ERROR('Cannot post sales order');",
        ]),
        _item("codeunit/Codeunit716.txt", "VerifyPurchaseOrder", [
            "PROCEDURE VerifyPurchaseOrder()",
            "IF PurchaseOrder.Status = PurchaseOrder.Status::Open THEN",
            "  PurchaseOrder.TESTFIELD(Quantity);",
            "PurchaseOrder.VALIDATE(Status);",
        ]),
    ]
    question = "Apa yang memvalidasi Purchase Order?"
    quality = assess_evidence(question, items, ["purchase", "order"])
    cited = {rule["source_path"] for rule in quality["rules"]}
    assert "codeunit/Codeunit716.txt" in cited
    assert "codeunit/Codeunit18.txt" not in cited
    reasoning = reason_evidence(question, items, ["purchase", "order"])
    answer = synthesize_evidence(reasoning, relevance=quality)
    assert answer["status"] == "partial_supported"
    assert all("Codeunit18.txt" not in cite
               for claim in answer["claims"] for cite in claim["citations"])


def test_single_generic_keyword_does_not_certify_billing_reason():
    items = [_item("codeunit/Codeunit110.txt", "PostingSalesOrder", [
        "PROCEDURE PostingSalesOrder()",
        "Customer.CALCFIELDS(Balance);",
        "OrderStatus := OrderStatus::Released;",
    ])]
    quality = assess_evidence("Mengapa invoice payment gagal?", items, ["posting", "invoice", "payment"])
    assert quality["status"] == "insufficient_semantic_evidence"
    assert quality["rules"] == []
    answer = synthesize_evidence(
        reason_evidence("Mengapa invoice payment gagal?", items),
        relevance=quality,
    )
    assert answer["status"] == "insufficient_evidence"
    assert not answer["claims"]


def test_neighbor_error_is_context_only_not_proven_cfg_cause():
    data = [_item("codeunit/Codeunit91.txt", "ValidateVendorCredit", [
        "PROCEDURE ValidateVendorCredit()",
        "IF VendorCredit.Limit = 0 THEN",
        "  ERROR('Limit is zero');",
    ])]
    quality = assess_evidence("Mengapa Vendor Credit ditolak?", data)
    assert quality["status"] == "relevant_static_rules"
    assert all(not r["branch_feasibility_verified"] for r in quality["rules"])
    assert all(not r["execution_verified"] for r in quality["rules"])
    assert all(r["citations"] for r in quality["rules"])


def test_no_match_reports_semantic_gap_despite_verified_source_citation():
    data = [_item("table/Table247.txt", "RunInventory", [
        "PROCEDURE RunInventory()",
        "InventoryLine.MODIFY;",
    ])]
    quality = assess_evidence("Kenapa customer limit berubah?", data)
    assert quality["status"] == "insufficient_semantic_evidence"
    assert quality["answer_ready"] is False


def test_comment_and_printed_pseudocode_not_promoted_as_business_rule():
    data = [_item("codeunit/Codeunit800.txt", "VerifyPurchaseOrder", [
        "// IF PurchaseOrder.Status = Released THEN",
        "MESSAGE('PurchaseOrder.TESTFIELD(Status);');",
        "PurchaseOrder.TESTFIELD(Quantity);",
    ])]
    quality = assess_evidence("Bagaimana validasi Purchase Order?", data)
    assert len(quality["rules"]) == 1
    assert quality["rules"][0]["kind"] == "validation_or_error"
    assert quality["rules"][0]["source_line"] == 3

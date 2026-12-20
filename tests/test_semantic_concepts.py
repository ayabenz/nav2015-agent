"""Unseen bilingual concept generalization and false positive controls."""
from nav_ai.semantic_concepts import matched_concepts, concepts
from nav_ai.answer_relevance import assess_evidence


def _verified(procedure, lines, path):
    return [{"verified": True, "procedure": procedure, "path": path,
             "source_sha256": "f"*64,
             "context": [{"line": n+1, "statement": line}
                         for n, line in enumerate(lines)]}]


def test_bilingual_question_matches_two_independent_business_concepts():
    result = matched_concepts("Bagaimana validasi jumlah persediaan?",
                              'InventoryLine.TESTFIELD(Quantity);')
    assert result["grounded"] is True
    assert result["coverage"] > 0
    assert {"jumlah", "persediaan"} <= {x["concept"] for x in result["matched"]}


def test_english_domain_is_not_confused_by_shared_generic_order():
    wrong = matched_concepts("Validasi purchase order", "SalesOrder.TESTFIELD(Status);")
    right = matched_concepts("Validasi purchase order", "PurchaseOrder.TESTFIELD(Status);")
    assert not wrong["grounded"]
    assert right["grounded"]


def test_synonyms_of_same_concept_do_not_count_as_two_matches():
    wrong = matched_concepts("Mengapa purchase invoice ditolak?",
                             "PurchasePurchVendor.MODIFY;")
    assert len(wrong["matched"]) == 1
    assert wrong["grounded"] is False


def test_evidence_alignment_from_bilingual_question_without_code_hint():
    verified = _verified("InventoryCheck", [
        "PROCEDURE InventoryCheck()",
        "IF InventoryLine.Quantity = 0 THEN",
        "  InventoryLine.TESTFIELD(Quantity);",
    ], "codeunit/Codeunit419.txt")
    result = assess_evidence("Bagaimana pemeriksaan jumlah persediaan?", verified)
    assert result["status"] == "relevant_static_rules"
    assert any(x["kind"] == "conditional_predicate" for x in result["rules"])
    assert all(not x["execution_verified"] for x in result["rules"])

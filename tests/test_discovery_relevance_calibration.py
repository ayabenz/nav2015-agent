"""Discovery candidate retrieval is not question/causal answer verification.

Synthetic multi-domain text fixtures; no question-specific routing or source IDs.
"""
from __future__ import annotations

import sqlite3

import pytest

from nav_ai.business_discovery import discover_nav_entrypoint_candidates


@pytest.mark.parametrize("question,partial_name,full_name", [
    ("Payment reconciliation settlement amount",
     "PaymentReconciliation", "PaymentReconciliationSettlementAmount"),
    ("Transfer receipt quantity adjustment",
     "TransferQuantity", "TransferReceiptQuantityAdjustment"),
    ("Asset depreciation posting validation",
     "AssetPosting", "AssetDepreciationPostingValidation"),
])
def test_ranking_reports_missing_intent_terms_without_proving_causality(
        tmp_path, question, partial_name, full_name):
    folder = tmp_path / "search" / "demo"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("procedure", partial_name, "Codeunit", 61000, "Workflow",
             "codeunit/Codeunit61000.txt", 11),
            ("procedure", full_name, "Codeunit", 61001, "Workflow",
             "codeunit/Codeunit61001.txt", 13),
        ])
    result = discover_nav_entrypoint_candidates(
        "demo", question, str(tmp_path), limit=10)
    assert result["status"] == "found"
    assert result["question_answer_verified"] is False
    assert result["next_investigation"] == "select_and_audit_original_source_and_causal_path"
    indexed = {x["name"]: x for x in result["candidates"]}
    partial = indexed[partial_name]
    full = indexed[full_name]
    assert partial["question_relevance"]["unmatched_query_terms"]
    assert partial["question_relevance"]["query_term_coverage"] < (
        full["question_relevance"]["query_term_coverage"])
    assert full["question_relevance"]["causal_answer_verified"] is False
    assert full["confidence_basis"]["causal_relevance_verified"] is False
    assert partial["question_relevance"]["next_investigation"] == (
        "expand_source_and_resolve_unmatched_question_terms")


def test_no_identity_name_match_is_never_answer_proof(tmp_path):
    search = tmp_path / "search" / "demo"
    search.mkdir(parents=True)
    with sqlite3.connect(search / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES "
                   "('procedure','CheckInvoice','Codeunit',60001,"
                   "'Invoicing','codeunit/Codeunit60001.txt',20)")
    result = discover_nav_entrypoint_candidates(
        "demo", "CheckInvoice", str(tmp_path), limit=5)
    assert result["status"] == "found"
    assert result["candidates"][0]["question_relevance"]["causal_answer_verified"] is False
    assert result["candidates"][0]["question_relevance"]["complete_question_answer_verified"] is False

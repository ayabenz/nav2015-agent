"""Unseen-style generic recovery regression across unrelated symbol names.

These synthetic fixtures validate mechanics, not untouched business-answer gold.
"""
from __future__ import annotations

import sqlite3

import pytest

from nav_ai.hybrid_retrieval_recovery import (
    lexical_root, matched_query_tokens, recover_indexed_symbols)
from nav_ai.business_discovery import discover_nav_entrypoint_candidates
from nav_ai.object_resolver import discover


@pytest.mark.parametrize("term,expected", [
    ("removing", "remov"),
    ("remove", "remov"),
    ("matching", "match"),
    ("matched", "match"),
    ("receiving", "receiv"),
    ("receive", "receiv"),
    ("transfer", "transfer"),
    ("transferred", "transfer"),
    ("ledger", "ledger"),
    ("posting", "post"),
    ("posted", "post"),
])
def test_conservative_inflection_without_business_dictionary(term, expected):
    assert lexical_root(term) == expected


@pytest.mark.parametrize("query,name", [
    ("removing matched entries", "RemoveMatch"),
    ("receiving transferred stock", "ReceiveTransferStock"),
    ("posting validated charges", "PostValidateCharge"),
])
def test_index_recovery_is_source_attested_across_unrelated_queries(
        tmp_path, query, name):
    folder = tmp_path / "search" / "demo"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute(
            "INSERT INTO symbols VALUES (?,?,?,?,?,?,?)",
            ("procedure", name, "Codeunit", 65110, "Process Handler",
             "codeunit/Codeunit65110.txt", 40))
    # Compare the original resolver without making source-identifier assumptions.
    baseline = discover("demo", query, str(tmp_path), limit=10)
    recovered = recover_indexed_symbols(
        "demo", query, data_dir=str(tmp_path), ignored_terms={"process"})
    assert recovered["status"] == "found"
    assert recovered["candidates"][0]["identity"] == f"Codeunit 65110.{name}"
    assert recovered["candidates"][0]["provenance"]["origin"] == "indexed_source"
    assert recovered["candidates"][0]["recovery_evidence"]["causal_claim_verified"] is False
    integrated = discover_nav_entrypoint_candidates(
        "demo", query, data_dir=str(tmp_path), limit=10)
    assert integrated["status"] == "found"
    assert integrated["candidates"][0]["identity"] == f"Codeunit 65110.{name}"
    if not baseline["candidates"]:
        assert integrated["candidates"][0]["match_reason"] == "indexed_morphology_recovery"
    assert integrated["question_answer_verified"] is False
    assert integrated["alternate_retrieval"]["method"] == "indexed_morphology_v1"
    assert integrated["candidates"][0]["question_relevance"]["causal_answer_verified"] is False


def test_unrelated_source_match_does_not_invent_entity_or_execution(tmp_path):
    folder = tmp_path / "search" / "demo"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
            ("procedure", "ReceiveTransferStock", "Codeunit", 65111, "Stock",
             "codeunit/Codeunit65111.txt", 9),
            ("procedure", "ReceiveTransferStock", "Codeunit", 65112, "Stock",
             None, 8),
            ("procedure", "Unrelated", "Codeunit", 65113, "Other",
             "codeunit/Codeunit65113.txt", 20),
        ])
    out = recover_indexed_symbols(
        "demo", "receiving transferred stock", data_dir=str(tmp_path))
    assert {x["identity"] for x in out["candidates"]} == {
        "Codeunit 65111.ReceiveTransferStock"}
    assert all(x["recovery_evidence"]["causal_claim_verified"] is False
               for x in out["candidates"])


def test_missing_index_and_single_term_fail_closed(tmp_path):
    assert recover_indexed_symbols(
        "demo", "removing matched entries", data_dir=str(tmp_path))["status"] == "index_missing"
    assert recover_indexed_symbols(
        "demo", "matched", data_dir=str(tmp_path))["status"] == "not_applicable"


def test_source_label_inflections_are_not_classification_proof():
    tokens = {"removing", "matched", "entries"}
    assert matched_query_tokens("RemoveMatch", tokens) == {"removing", "matched"}
    assert lexical_root("vendor") == "vendor"



@pytest.mark.parametrize("query,signature", [
    ("closing validated ledger entries",
     "LOCAL PROCEDURE QX(VAR LedgerEntries: Record 17; Validated: Boolean; Closed: Boolean)"),
    ("receiving transferred quantities",
     "PROCEDURE QX(VAR TransferQuantity: Decimal; ReceiveQuantity: Decimal)"),
    ("matching pending invoice payments",
     "PROCEDURE QX(VAR MatchedInvoice: Record 112; PendingPayment: Boolean)"),
])
def test_indexed_signature_recovers_opaque_procedure_without_business_mapping(
        tmp_path, query, signature):
    folder = tmp_path / "search" / "demo"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,source_file TEXT,line INT,"
                   "detail TEXT)")
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", (
            "procedure", "QX", "Codeunit", 65000, "Opaque Handler",
            "codeunit/Codeunit65000.txt", 140, signature))
    assert not discover("demo", query, str(tmp_path))["candidates"]
    recovered = recover_indexed_symbols(
        "demo", query, data_dir=str(tmp_path))
    assert recovered["status"] == "found"
    row = recovered["candidates"][0]
    assert row["identity"] == "Codeunit 65000.QX"
    assert len(row["recovery_evidence"]["signature_match"]) >= 2
    assert row["recovery_evidence"]["signature_source_line_independently_attested"] is False
    assert row["recovery_evidence"]["causal_claim_verified"] is False
    assert row["provenance"]["alias_origin"] == "source_signature_inflection"
    integrated = discover_nav_entrypoint_candidates(
        "demo", query, str(tmp_path), limit=10)
    assert integrated["status"] == "found"
    assert integrated["candidates"][0]["identity"] == "Codeunit 65000.QX"
    assert integrated["candidates"][0]["question_relevance"]["query_term_coverage"] > 0
    assert integrated["candidates"][0]["question_relevance"]["causal_answer_verified"] is False


def test_signature_coverage_is_not_behavioral_proof(tmp_path):
    folder = tmp_path / "search" / "demo"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,source_file TEXT,line INT,"
                   "detail TEXT)")
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", (
            "procedure", "A9", "Report", 60002, "Opaque",
            "report/Report60002.txt", 14,
            "PROCEDURE A9(VAR PostedInvoice: Record 112; ValidatedLine: Boolean)"))
    response = discover_nav_entrypoint_candidates(
        "demo", "posted validated invoice lines", str(tmp_path))
    assert response["question_answer_verified"] is False
    assert response["candidates"]
    assert response["candidates"][0]["recovery_evidence"]["signature_indexed"]
    assert response["candidates"][0]["question_relevance"]["complete_question_answer_verified"] is False


def test_source_concept_coherence_prefers_related_source_terms_over_generic_word():
    from nav_ai.hybrid_retrieval_recovery import source_concept_coherence
    groups = ["release transfer shipment", "warehouse outbound confirmation"]
    unrelated = source_concept_coherence(
        groups, identity_terms={"transfer"}, statement_terms={"posting"})
    aligned = source_concept_coherence(
        groups, identity_terms={"transfer", "shipment"},
        statement_terms={"release", "quantity"})
    assert unrelated["score"] == 0
    assert aligned["score"] > unrelated["score"]
    assert aligned["source_scope"].startswith("source_attested")
    assert aligned["causal_claim_verified"] is False
    assert aligned["process_context_verified"] is False


def test_source_concept_coherence_is_domain_independent_and_bounded():
    from nav_ai.hybrid_retrieval_recovery import source_concept_coherence
    for phrase in (
        "calculate sales discount",
        "validate vendor balance",
        "allocate manufacturing consumption",
        "post transfer shipment",
        "release warehouse receipt",
        "reconcile finance ledger",
    ):
        tokens = set(phrase.split())
        score = source_concept_coherence(
            [phrase], identity_terms={next(iter(tokens))},
            statement_terms=tokens)
        assert 0 < score["score"] <= 24


def test_source_concept_coherence_does_not_infer_business_equivalence():
    from nav_ai.hybrid_retrieval_recovery import source_concept_coherence
    score = source_concept_coherence(
        ["invoice posting number assignment"], identity_terms={"posting"},
        statement_terms={"number", "assignment"})
    assert score["process_context_verified"] is False
    assert score["causal_claim_verified"] is False
    assert score["matched_groups"]

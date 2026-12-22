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
def test_index_recovery_finds_source_attested_procedure_missed_by_raw_query(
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
    # The original exact/partial resolver is insufficient for these inflections.
    baseline = discover("demo", query, str(tmp_path), limit=10)
    assert not baseline["candidates"]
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

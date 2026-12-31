"""Generic native-catalog retrieval and cross-tool argument interoperability.

Fixtures use independent names and synthetic NAV-like references so no
question-specific search mapping can make the tests pass.
"""
from __future__ import annotations

import sqlite3

from nav_ai import native_candidate_catalog as catalog


def _catalog(tmp_path, monkeypatch):
    directory = tmp_path / "catalog"
    directory.mkdir()
    with sqlite3.connect(directory / "catalog.sqlite") as db:
        db.executescript("""
            CREATE TABLE candidates (
                candidate_id TEXT PRIMARY KEY, source_sha TEXT,
                analysis_fingerprint TEXT, zip_sha256 TEXT);
            CREATE TABLE symbols (
                id INTEGER PRIMARY KEY, candidate_id TEXT, section TEXT,
                ordinal INTEGER, name TEXT, context TEXT);
            CREATE VIRTUAL TABLE symbols_fts USING fts5(
                name, context, section, content='symbols', content_rowid='id');
        """)
        rows = [
            ("Codeunit 841", "procedures", 4, "CheckTransferLimit",
             "Codeunit 841.CheckTransferLimit stock transfer amount"),
            ("Codeunit 842", "procedures", 8, "CheckTransferAuthorization",
             "Codeunit 842.CheckTransferAuthorization stock transfer authorization"),
            ("Codeunit 843", "procedures", 2, "RegisterInboundDelivery",
             "Codeunit 843.RegisterInboundDelivery warehouse inbound receipt"),
            ("Codeunit 844", "call_edges", 3, "Call reference",
             "Codeunit 844.VerifyPosting Codeunit 845.UpdateLedger"),
            ("Codeunit 846", "procedures", 5, "unnamed",
             "warehouse receipt without any NAV qualified identifier"),
        ]
        for number, (candidate, section, ordinal, name, context) in enumerate(rows, 1):
            db.execute("INSERT INTO candidates VALUES (?,?,?,?)",
                       (candidate, "source", "analysis", "zip"))
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?)",
                       (number, candidate, section, ordinal, name, context))
            db.execute("INSERT INTO symbols_fts(rowid,name,context,section) VALUES(?,?,?,?)",
                       (number, name, context, section))
    monkeypatch.setattr(catalog, "_root", lambda: directory)
    monkeypatch.setattr(catalog, "catalog_provenance", lambda root: {
        "generation": "synthetic-source"})
    return directory


def test_all_terms_rank_ahead_of_partial_results(tmp_path, monkeypatch):
    _catalog(tmp_path, monkeypatch)
    result = catalog.search("stock transfer amount absent", limit=5)
    assert result["status"] == "ok"
    assert result["partial_match_recovery_used"] is True
    assert result["results"][0]["candidate_id"] == "Codeunit 841"
    assert result["results"][0]["match_kind"] == "partial_terms"
    assert result["results"][0]["matched_terms"] == ["stock", "transfer", "amount"]
    assert any(item["candidate_id"] == "Codeunit 842" for item in result["results"])
    assert result["source_claims_verified"] is False


def test_exact_matches_precede_relaxed_even_when_not_every_slot_is_filled(tmp_path, monkeypatch):
    _catalog(tmp_path, monkeypatch)
    result = catalog.search("stock transfer", limit=5)
    assert result["status"] == "ok"
    assert [hit["candidate_id"] for hit in result["results"][:2]] == [
        "Codeunit 841", "Codeunit 842",
    ]
    assert all(hit["match_kind"] == "all_terms" for hit in result["results"][:2])


def test_native_hit_exposes_lossless_next_tool_arguments_and_source_identity(
    tmp_path, monkeypatch,
):
    _catalog(tmp_path, monkeypatch)
    result = catalog.search("CheckTransferLimit", limit=1)
    hit = result["results"][0]
    assert hit["candidate_id"] == "Codeunit 841"
    assert hit["section"] == "procedures"
    assert hit["ordinal"] == 4
    assert hit["procedure_target"] == "Codeunit 841.CheckTransferLimit"
    assert hit["next_tool_arguments"]["list_native_candidate_sections"] == {
        "candidate_id": "Codeunit 841",
    }
    assert hit["next_tool_arguments"]["read_native_candidate_evidence_by_ordinal"] == {
        "candidate_id": "Codeunit 841", "section": "procedures",
        "ordinal": 4,
    }
    assert hit["next_tool_arguments"]["read_nav_procedure_cal_source"] == {
        "company": "datascrip", "target": "Codeunit 841.CheckTransferLimit",
    }


def test_caller_callee_references_do_not_invent_unique_procedure(tmp_path, monkeypatch):
    _catalog(tmp_path, monkeypatch)
    hit = catalog.search("VerifyPosting", limit=1)["results"][0]
    assert len(hit["referenced_source_targets"]) == 2
    assert hit["procedure_target"] is None
    assert "read_nav_procedure_cal_source" not in hit["next_tool_arguments"]


def test_index_does_not_promote_candidate_to_guessed_source(tmp_path, monkeypatch):
    _catalog(tmp_path, monkeypatch)
    hit = catalog.search("warehouse receipt", limit=5)["results"][-1]
    if hit["candidate_id"] == "Codeunit 846":
        assert hit["procedure_target"] is None
        assert "read_nav_procedure_cal_source" not in hit["next_tool_arguments"]


def test_search_budget_is_bounded_and_rejects_invalid_values(tmp_path, monkeypatch):
    _catalog(tmp_path, monkeypatch)
    assert catalog.search("warehouse", limit=0)["status"] == "invalid_limit"
    assert catalog.search("warehouse", limit=True)["status"] == "invalid_limit"
    assert catalog.search("", limit=1)["status"] == "invalid_query"
    assert catalog.search("warehouse", section=14)["status"] == "invalid_section"
    assert catalog.search("warehouse' OR 1=1", limit=5)["status"] == "ok"

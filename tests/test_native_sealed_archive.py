"""Focused sealed native catalog retrieval tests with synthetic SQLite fixtures."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import zipfile
from pathlib import Path

import pytest

from nav_ai import native_candidate_archive as sealed
from nav_ai import native_candidate_catalog as catalog


def _fixture(tmp_path: Path, monkeypatch, *, corrupt_detail=False, wrong_provenance=False):
    root = tmp_path / "volume"
    root.mkdir()
    build = tmp_path / "builder"
    build.mkdir()
    candidate = build / "candidate.sqlite"
    payload = json.dumps({"conditional": True}, separators=(",", ":"))
    with sqlite3.connect(candidate) as db:
        db.execute("PRAGMA user_version=2")
        db.execute("CREATE TABLE fields(pos INTEGER,name TEXT,kind TEXT)")
        db.execute("CREATE TABLE members(pos INTEGER,field_pos INTEGER,name TEXT,payload BLOB)")
        db.execute("INSERT INTO fields VALUES(1,'procedures','array')")
        db.execute("INSERT INTO members VALUES(0,1,'Check',?)", (bytes([0]) + payload.encode(),))
    candidate_bytes = candidate.read_bytes()
    expected = hashlib.sha256(candidate_bytes).hexdigest()
    index = build / "catalog.sqlite"
    with sqlite3.connect(index) as db:
        db.executescript("""
            CREATE TABLE candidates(
                candidate_id TEXT, detail_path TEXT, detail_sha256 TEXT,
                detail_bytes INTEGER, source_sha TEXT, analysis_fingerprint TEXT,
                zip_sha256 TEXT, kind TEXT, status TEXT);
            CREATE TABLE symbols(
                id INTEGER PRIMARY KEY, candidate_id TEXT, section TEXT,
                ordinal INTEGER, name TEXT, context TEXT);
            CREATE TABLE fields(candidate_id TEXT,section TEXT,kind TEXT,member_count INTEGER);
            CREATE VIRTUAL TABLE symbols_fts USING fts5(name,context);
        """)
        db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?)", (
            "Codeunit 880", "candidates/test.sqlite", expected, len(candidate_bytes),
            "source-abc", "analysis-abc", "nested-sha", "Codeunit", "completed",
        ))
        db.execute("INSERT INTO fields VALUES('Codeunit 880','procedures','array',1)")
        db.execute("INSERT INTO symbols VALUES(1,'Codeunit 880','procedures',0,'Check','Check')")
        db.execute("INSERT INTO symbols_fts(rowid,name,context) VALUES(1,'Check','Check')")
    receipt = {
        "mcp_projection_version": 2, "candidate_count": 1,
        "indexed_candidates": 1, "catalog_sha256": hashlib.sha256(index.read_bytes()).hexdigest(),
        "producer_run_id": 123, "source_sha": "source-abc",
    }
    bpr = tmp_path / "reports" / "datascrip" / "business_process" / "verified_aggregate_bpr"
    bpr.mkdir(parents=True)
    (bpr / "verified-bpr-receipt.json").write_text(json.dumps({
        "producer_run_id": 123, "source_sha": "incorrect" if wrong_provenance else "source-abc",
        "analysis_fingerprint": "analysis-abc",
    }), encoding="utf-8")
    with zipfile.ZipFile(root / "sealed.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        prefix = "knowledge/native-candidates/"
        archive.write(index, prefix + "catalog.sqlite")
        archive.writestr(prefix + "receipt.json", json.dumps(receipt))
        archive.writestr(prefix + "candidates/test.sqlite",
                         b"corrupt" if corrupt_detail else candidate_bytes)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("NAV_CANDIDATE_CATALOG_DIR", raising=False)
    monkeypatch.delenv("NAV_CANDIDATE_ARCHIVE_PATH", raising=False)
    monkeypatch.setenv("RAILWAY_VOLUME_MOUNT_PATH", str(root))
    sealed._STORES.clear()
    sealed._ROOTS.clear()
    return payload, expected


def test_sealed_zip_supports_readonly_catalog_sections_records_and_exact_evidence(tmp_path, monkeypatch):
    payload, sha = _fixture(tmp_path, monkeypatch)
    result = catalog.search("Check")
    assert result["status"] == "ok"
    assert result["results"][0]["candidate_id"] == "Codeunit 880"
    assert result["catalog_provenance"]["storage_mode"] == "sealed_zip_lazy"

    sections = catalog.sections("Codeunit 880")
    assert sections["status"] == "ok" and sections["detail_sha256"] == sha
    assert sections["candidate_file_verified"] is False
    assert sections["evidence_scope"] == "verified_catalog_metadata_only"
    assert sections["sections"][0]["section"] == "procedures"
    records = catalog.records("Codeunit 880", "procedures", limit=1)
    assert records["status"] == "ok" and len(records["records"]) == 1
    record = records["records"][0]
    detail = catalog.evidence(
        "Codeunit 880", "procedures", record["ordinal"],
        expected_sha256=record["evidence_sha256"],
    )
    assert detail["status"] == "ok"
    assert detail["payload_chunk"] == payload
    assert detail["complete"] is True
    assert detail["analysis_fingerprint"] == "analysis-abc"
    assert len(list(tmp_path.rglob("candidate.sqlite"))) == 1  # source fixture only


def test_sealed_zip_rejects_tampered_candidate_payload(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch, corrupt_detail=True)
    assert catalog.search("Check")["status"] == "ok"
    # The index-only section listing never asserts candidate file integrity;
    # the first actual evidence/record read must still reject tampered bytes.
    assert catalog.sections("Codeunit 880")["candidate_file_verified"] is False
    with pytest.raises(ValueError, match="size mismatch|SHA-256 mismatch"):
        catalog.records("Codeunit 880", "procedures")


def test_sealed_zip_rejects_mismatched_bpr_generation(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch, wrong_provenance=True)
    with pytest.raises(ValueError, match="source/provenance"):
        catalog.search("Check")


def test_explicit_directory_configuration_does_not_silently_use_sealed_archive(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch)
    monkeypatch.setenv("NAV_CANDIDATE_CATALOG_DIR", str(tmp_path / "missing"))
    assert catalog.search("Check")["status"] == "unavailable"

def test_section_listing_avoids_opening_large_candidate_file(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch)

    def forbidden(*args, **kwargs):
        raise AssertionError("Native SQLite extraction is not needed for catalog sections")

    monkeypatch.setattr(catalog, "candidate_file", forbidden)
    result = catalog.sections("Codeunit 880")
    assert result["status"] == "ok"
    assert result["sections"][0]["section"] == "procedures"
    assert result["candidate_file_verified"] is False


def test_sealed_candidate_cache_reuses_verified_file_without_reextracting(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch)
    assert catalog.search("Check")["status"] == "ok"
    original = sealed._extract_member
    calls = []

    def track(zf, member, target, size, digest):
        if member.endswith("test.sqlite"):
            calls.append(member)
        return original(zf, member, target, size, digest)

    monkeypatch.setattr(sealed, "_extract_member", track)
    first = catalog.records("Codeunit 880", "procedures", limit=1)
    item = first["records"][0]
    second = catalog.evidence("Codeunit 880", "procedures", item["ordinal"],
                              expected_sha256=item["evidence_sha256"])
    assert second["status"] == "ok" and second["complete"] is True
    assert calls == ["knowledge/native-candidates/candidates/test.sqlite"]
    assert sealed.cache_diagnostics()["cached_files"] >= 1


def test_sealed_cache_tampering_never_returns_evidence(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch)
    assert catalog.search("Check")["status"] == "ok"
    assert catalog.records("Codeunit 880", "procedures")["status"] == "ok"
    entries = [entry for key, entry in sealed._CACHE.items()
               if key[1] == "candidates/test.sqlite"
               and key[0] == str(catalog._root().resolve())]
    assert len(entries) == 1
    path = Path(entries[0]["path"])
    path.chmod(0o600)
    path.write_bytes(path.read_bytes() + b"tampered")
    with pytest.raises(ValueError, match="cache SHA-256 mismatch"):
        catalog.evidence("Codeunit 880", "procedures", 0)


def test_large_sealed_member_never_enters_verified_cache(tmp_path, monkeypatch):
    _fixture(tmp_path, monkeypatch)
    assert catalog.search("Check")["status"] == "ok"
    monkeypatch.setattr(sealed, "_CACHE_MAX_MEMBER_BYTES", 1)
    before = sealed.cache_diagnostics()["cached_files"]
    assert catalog.records("Codeunit 880", "procedures")["status"] == "ok"
    assert sealed.cache_diagnostics()["cached_files"] == before

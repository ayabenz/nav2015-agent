#!/usr/bin/env python3
"""Read accepted SQLite candidate conditional metrics for experimental Hardened summary.

Opt-in only. Every selected SQLite candidate must match the authoritative
candidate ZIP digest, previously SHA256-exact canonical report, SQLite integrity,
and canonical candidate identity. No silent fallback on an invalid SQLite input.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sqlite3


def metrics_from_verified_sqlite(candidate_id, candidate_sha256, sqlite_dir, summary_module):
    from sqlite_candidate_aggregate_parity import from_sqlite
    from sqlite_canonical_bounded import load

    root=Path(sqlite_dir)/candidate_id.replace(" ","_")
    expected_id=candidate_id.replace(" ","_")
    report_path=root/"complete-canonical-report.json"
    db_path=root/(expected_id.lower()+"-complete.sqlite")
    if not report_path.is_file() or not db_path.is_file():
        raise ValueError(f"{candidate_id}: missing paired SQLite database and canonical verification report")
    report=json.loads(report_path.read_text(encoding="utf-8"))
    if report.get("candidate_id",expected_id)!=expected_id:
        raise ValueError(f"{candidate_id}: stale SQLite candidate report identity")
    if report.get("exact_canonical_sha256_equal") is not True:
        raise ValueError(f"{candidate_id}: SQLite artifact lacks exact canonical proof")
    if report.get("source_sha256")!=report.get("roundtrip_sha256"):
        raise ValueError(f"{candidate_id}: SQLite original/roundtrip canonical mismatch")
    if report.get("zip_bytes",0)<=0 or report.get("source_bytes",0)<=0:
        raise ValueError(f"{candidate_id}: incomplete canonical source report")
    if report.get("source_zip_sha256") and report["source_zip_sha256"]!=candidate_sha256:
        raise ValueError(f"{candidate_id}: SQLite candidate ZIP identity mismatch")
    if not report.get("source_zip_sha256"):
        # Older report versions did not store the candidate ZIP hash. These
        # cannot authorize production reuse by themselves: only the isolated
        # benchmark may opt in with a separately verified immutable ZIP manifest.
        raise ValueError(f"{candidate_id}: report lacks source ZIP SHA256 for safe reuse")
    if db_path.stat().st_size!=report.get("sqlite_bytes"):
        raise ValueError(f"{candidate_id}: SQLite file size mismatch")
    con=sqlite3.connect("file:"+db_path.resolve().as_posix()+"?mode=ro",uri=True)
    try:
        if con.execute("PRAGMA integrity_check").fetchone()!=("ok",):
            raise ValueError(f"{candidate_id}: SQLite integrity check failed")
        detail=con.execute("SELECT COUNT(*) FROM top_fields").fetchone()[0]
        checkpoint=con.execute("SELECT COUNT(*) FROM checkpoint_fields").fetchone()[0]
        if detail!=report.get("top_level_fields") or checkpoint!=report.get("checkpoint_fields"):
            raise ValueError(f"{candidate_id}: canonical field coverage mismatch")
        metrics=from_sqlite(con,summary_module)
    finally:
        con.close()
    return metrics

"""Independent read-only original-source audit for actual history model transcripts.

Source citations must exist in an indexed historical commit AND match the
unaltered original NAV BLOB SHA. Signed answer review is separate; this module
is never an AI reviewer or a source of expected business answers.
"""
from __future__ import annotations

import hashlib
import re
import sqlite3
from pathlib import Path

from .history_integrity import verify_history_database

_COMMIT = re.compile(r"^[0-9a-f]{40,64}$")
_SHA = re.compile(r"^[0-9a-f]{64}$")
_OBJECT = re.compile(r"^(?:Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)[0-9]+$")


def audit_historical_model_sources(
    database: Path,
    gold: list[dict],
    model_answers: list[dict],
) -> dict:
    """Audit authentic source citations separately from candidate assertions."""
    verified_db = verify_history_database(Path(database))
    questions = {q.get("question_id"): q for q in gold if isinstance(q, dict)}
    checks = []
    with sqlite3.connect(f"file:{Path(database).resolve()}?mode=ro", uri=True) as db:
        for answer in model_answers:
            ident = answer.get("question_id")
            question = questions.get(ident, {})
            refs = answer.get("evidence_refs", [])
            reasons = []
            seen = set()
            if not refs or not isinstance(refs, list):
                reasons.append("no_source_references")
                refs = []
            for ref in refs:
                if not isinstance(ref, dict):
                    reasons.append("invalid_source_reference")
                    continue
                commit = ref.get("snapshot_commit")
                key = ref.get("object_key")
                digest = ref.get("source_sha256")
                if not (isinstance(commit, str) and _COMMIT.fullmatch(commit)
                        and isinstance(key, str) and _OBJECT.fullmatch(key)
                        and isinstance(digest, str) and _SHA.fullmatch(digest)):
                    reasons.append("missing_or_invalid_provenance_fields")
                    continue
                row = db.execute(
                    """SELECT v.source_data FROM snapshot_objects o
                         JOIN object_versions v ON v.source_sha256=o.source_sha256
                        WHERE o.commit_sha=? AND o.object_key=? AND o.source_sha256=?""",
                    (commit, key, digest),
                ).fetchone()
                if row is None:
                    reasons.append("source_version_not_in_cited_snapshot")
                elif hashlib.sha256(row[0]).hexdigest() != digest:
                    reasons.append("source_blob_sha_mismatch")
                else:
                    seen.add(commit)
            requested_commits = {
                question.get("before_commit"), question.get("after_commit")
            } - {None, ""}
            if not requested_commits:
                reasons.append("unsealed_comparison_snapshots")
            elif not requested_commits.issubset(seen):
                reasons.append("missing_before_or_after_snapshot_source")
            if answer.get("original_source_independent_attestation") is not True:
                reasons.append("answer_did_not_declare_source_attestation")
            checks.append({
                "question_id": ident,
                "verified": not reasons,
                "errors": sorted(set(reasons)),
                "original_source_references": len(refs),
                "source_snapshot_count": len(seen),
            })
    return {
        "status": "verified" if checks and all(x["verified"] for x in checks)
                  else "NOT_ACCEPTED",
        "verified_answer_count": sum(x["verified"] for x in checks),
        "total_answer_count": len(checks),
        "source_commit": verified_db["source_commit"],
        "source_database_sha256": hashlib.sha256(Path(database).read_bytes()).hexdigest()
                                   if Path(database).stat().st_size <= 10_000_000 else None,
        "database_logical_integrity": verified_db["status"],
        "checks": checks,
    }

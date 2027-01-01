"""Independent, bounded logical integrity verification for NAV history SQLite.

SQLite integrity_check verifies database pages, *not* the historical source
hashes, snapshot lineage, object membership, FTS mapping or change journal.
Use the same check at checkpoint publication, restore and private MCP install.

This is a read-only verifier. It cannot repair source evidence or promote
historical snapshots as an active NAV production source.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from pathlib import Path

_SHA256 = re.compile(r"^[a-f0-9]{64}$")
_COMMIT = re.compile(r"^[a-f0-9]{40,64}$")
_OBJECT = re.compile(rb"^OBJECT[ \t]+(Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)[ \t]+([0-9]+)\b", re.I)
_ALLOWED_KINDS = frozenset({"baseline", "added", "removed", "modified"})
_MAX_DATABASE_BYTES = 3_000_000_000


def _ensure(condition: bool, message: str):
    if not condition:
        raise ValueError("NAV history logical integrity: " + message)


def _json(value: str, label: str):
    try:
        parsed = json.loads(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("NAV history logical integrity: invalid " + label) from exc
    _ensure(isinstance(parsed, (dict, list)), "unexpected " + label + " shape")
    return parsed


def _source_identity(raw: bytes) -> str:
    found = _OBJECT.match(raw)
    _ensure(found is not None, "object source header missing")
    names = {
        "table": "Table", "page": "Page", "codeunit": "Codeunit",
        "report": "Report", "query": "Query", "xmlport": "XMLport",
        "form": "Form", "dataport": "Dataport", "menusuite": "MenuSuite",
    }
    return names[found.group(1).decode("ascii").casefold()] + str(int(found.group(2)))


def verify_history_database(path: Path, *, expected_commit: str | None = None) -> dict:
    """Verify all stored source bytes and all snapshot-to-version relationships.

    Uses a read-only SQLite connection and bounded fetchmany; no schema upgrade,
    WAL mutation, network requests, file writes or source version inference.
    """
    path = Path(path)
    size = path.stat().st_size
    _ensure(0 < size <= _MAX_DATABASE_BYTES, "database size outside permitted range")
    if expected_commit is not None:
        _ensure(isinstance(expected_commit, str)
                and _COMMIT.fullmatch(expected_commit) is not None,
                "invalid expected source commit")
    with sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True) as db:
        _ensure(db.execute("PRAGMA integrity_check").fetchone()[0] == "ok",
                "SQLite integrity_check failed")
        _ensure(db.execute("PRAGMA user_version").fetchone()[0] == 2,
                "unsupported history schema")
        _ensure(not db.execute("PRAGMA foreign_key_check").fetchone(),
                "snapshot foreign key integrity failed")
        snapshots = db.execute(
            """SELECT commit_sha,parent_snapshot,zip_sha256,object_count
                 FROM snapshots ORDER BY rowid"""
        ).fetchall()
        _ensure(bool(snapshots), "empty historical snapshots")
        _ensure(len({x[0] for x in snapshots}) == len(snapshots),
                "duplicate snapshot commit")
        for i, (commit, parent, zip_sha, count) in enumerate(snapshots):
            _ensure(isinstance(commit, str) and _COMMIT.fullmatch(commit) is not None,
                    "invalid snapshot commit")
            _ensure(parent == (snapshots[i - 1][0] if i else None),
                    "nonlinear or missing snapshot parent")
            _ensure(isinstance(zip_sha, str) and _SHA256.fullmatch(zip_sha) is not None,
                    "invalid snapshot ZIP SHA")
            _ensure(type(count) is int and count > 0,
                    "invalid snapshot object count")
        latest = snapshots[-1][0]
        if expected_commit is not None:
            _ensure(latest == expected_commit, "HEAD does not match source commit")
        versions_count = db.execute("SELECT COUNT(*) FROM object_versions").fetchone()[0]
        _ensure(versions_count > 0, "no historical source versions")
        _ensure(db.execute("SELECT COUNT(*) FROM history_fts_sources").fetchone()[0]
                == versions_count, "FTS source mapping count mismatch")
        _ensure(db.execute("SELECT COUNT(*) FROM history_source_fts").fetchone()[0]
                == versions_count, "FTS postings count mismatch")
        _ensure(db.execute(
            """SELECT COUNT(*) FROM history_fts_sources m
                 LEFT JOIN history_source_fts f ON f.rowid=m.rowid
                WHERE f.rowid IS NULL"""
        ).fetchone()[0] == 0, "FTS source mapping points to absent postings")
        _ensure(db.execute(
            """SELECT COUNT(*) FROM history_source_fts f
                 LEFT JOIN history_fts_sources m ON m.rowid=f.rowid
                WHERE m.rowid IS NULL"""
        ).fetchone()[0] == 0, "FTS postings contain unmapped source")
        _ensure(db.execute(
            """SELECT COUNT(*) FROM history_fts_sources m
                 LEFT JOIN object_versions v ON m.source_sha256=v.source_sha256
                WHERE v.source_sha256 IS NULL"""
        ).fetchone()[0] == 0, "FTS source version missing")
        _ensure(db.execute(
            """SELECT COUNT(*) FROM history_fts_sources m
                 JOIN object_versions v ON m.source_sha256=v.source_sha256
                WHERE m.object_key != v.object_type || v.object_id"""
        ).fetchone()[0] == 0, "FTS object identity mismatch")
        _ensure(db.execute(
            """SELECT COUNT(*) FROM snapshot_objects o
                 LEFT JOIN object_versions v ON v.source_sha256=o.source_sha256
                WHERE v.source_sha256 IS NULL"""
        ).fetchone()[0] == 0, "snapshot source versions missing")
        _ensure(db.execute(
            """SELECT COUNT(*) FROM snapshot_objects o
                 JOIN object_versions v ON v.source_sha256=o.source_sha256
                WHERE o.object_key != v.object_type || v.object_id"""
        ).fetchone()[0] == 0, "snapshot object identity differs from source")

        # Iterate immutable BLOB versions once, not once per snapshot. This
        # protects both deduplication and the entire original-source lineage.
        verified = 0
        source_code_sha = {}
        cursor = db.execute(
            """SELECT source_sha256,object_type,object_id,code_sha256,
                      metadata_json,procedures_json,operations_json,
                      procedure_map_json,field_map_json,source_data
                 FROM object_versions ORDER BY source_sha256"""
        )
        while rows := cursor.fetchmany(24):
            for (digest, obj_type, obj_id, code_sha, metadata,
                 procedures, operations, proc_map, field_map, data) in rows:
                _ensure(isinstance(data, bytes), "historical source BLOB invalid")
                _ensure(isinstance(digest, str) and _SHA256.fullmatch(digest) is not None,
                        "historical source digest invalid")
                _ensure(hashlib.sha256(data).hexdigest() == digest,
                        "historical original-source SHA mismatch")
                actual_key = _source_identity(data)
                _ensure(actual_key == f"{obj_type}{obj_id}",
                        "historical source object identity mismatch")
                _ensure(isinstance(code_sha, str) and _SHA256.fullmatch(code_sha) is not None,
                        "canonical source SHA invalid")
                # Independent recomputation of the code-only fingerprint is
                # essential: a changed code_sha256 could falsely classify a
                # functional source change as a metadata-only revision.
                decoded = data.decode("utf-8", "surrogateescape")
                executable = re.sub(
                    r"(?m)^\s*(Date|Time|Modified|Version List)\s*=\s*[^;\r\n]*;",
                    "", decoded,
                ).replace("\r\n", "\n").strip().encode(
                    "utf-8", "surrogateescape"
                )
                _ensure(hashlib.sha256(executable).hexdigest() == code_sha,
                        "canonical executable source SHA mismatch")
                source_code_sha[digest] = code_sha
                for label, raw in (
                    ("metadata", metadata), ("procedures", procedures),
                    ("operations", operations), ("procedure map", proc_map),
                    ("field map", field_map),
                ):
                    _json(raw, label)
                verified += 1
        _ensure(verified == versions_count, "source verification incomplete")

        # Detect intact SQLite pages with silently rewritten mappings,
        # missing changes, stale checkpoints and orphaned rows.
        counts = dict(db.execute(
            "SELECT commit_sha,COUNT(*) FROM snapshot_objects GROUP BY commit_sha"
        ))
        changes_count = 0
        previous = {}
        for index, (commit, _parent, _zip_sha, expected_count) in enumerate(snapshots):
            items = dict(db.execute(
                "SELECT object_key,source_sha256 FROM snapshot_objects WHERE commit_sha=?",
                (commit,),
            ).fetchall())
            _ensure(len(items) == expected_count == counts.get(commit, 0),
                    "snapshot object mapping count mismatch")
            changed = {key for key in (set(previous) | set(items))
                       if previous.get(key) != items.get(key)}
            journal = db.execute(
                """SELECT object_key,kind,old_sha256,new_sha256,
                          semantic_status,details_json
                     FROM changes WHERE commit_sha=?""",
                (commit,),
            ).fetchall()
            _ensure(len(journal) == len(changed), "change journal count mismatch")
            for key, kind, old, new, status, details in journal:
                _ensure(key in changed, "change journal contains unchanged object")
                expected_kind = (
                    "baseline" if index == 0 else
                    "added" if key not in previous else
                    "removed" if key not in items else "modified"
                )
                _ensure(kind in _ALLOWED_KINDS and kind == expected_kind,
                        "change journal kind incorrect")
                _ensure(old == previous.get(key) and new == items.get(key),
                        "change journal version lineage mismatch")
                predicted_status = (
                    "verified_initial_snapshot" if index == 0 else
                    "metadata_only" if old is not None and new is not None
                    and source_code_sha.get(old) == source_code_sha.get(new)
                    else "unverified_structural_change"
                )
                _ensure(status == predicted_status,
                        "change journal semantic status differs from source code")
                _json(details, "change details")
            changes_count += len(journal)
            previous = items
        _ensure(db.execute(
            "SELECT COUNT(*) FROM changes"
        ).fetchone()[0] == changes_count, "orphaned change journal rows")
        _ensure(db.execute(
            "SELECT COUNT(*) FROM snapshot_objects"
        ).fetchone()[0] == sum(count for _, _, _, count in snapshots),
                "orphaned snapshot object rows")
        checkpoint = db.execute(
            "SELECT commit_sha FROM checkpoints WHERE name='last_indexed'"
        ).fetchone()
        _ensure(checkpoint is not None and checkpoint[0] == latest,
                "last indexed checkpoint does not match latest snapshot")
        return {
            "status": "verified",
            "source_commit": latest,
            "source_zip_sha256": snapshots[-1][2],
            "snapshot_count": len(snapshots),
            "latest_object_count": snapshots[-1][3],
            "unique_original_source_versions": verified,
            "source_mapping_count": sum(count for _, _, _, count in snapshots),
            "change_count": changes_count,
            "fts_version_count": versions_count,
            "source_deduplicated": True,
            "history_sha256_semantically_verified": True,
            "runtime_execution_verified": False,
        }



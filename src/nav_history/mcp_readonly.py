"""Read-only history MCP backend using only server-configured private SQLite.

Never accepts filesystem paths from model arguments. No database write or
runtime-effect assertion is performed by this module.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
from pathlib import Path

from .query_history import get_original_object_source, query_history

_OBJECT_KEY = re.compile(r"^(?:Table|Codeunit|Page|Report|Query|XMLport|Form|Dataport|MenuSuite)[0-9]+$")
_SHA = re.compile(r"^[a-f0-9]{40,64}$")

def _database() -> Path:
    configured = os.environ.get("NAV_HISTORY_DATABASE", "")
    return Path(configured) if configured else Path("data/history/nav_source_history.sqlite")

def _error(message: str, code: str) -> dict:
    return {"status": "error", "error": {"code": code, "message": message,
            "retryable": False}, "runtime_verified": False}

def history_status() -> dict:
    db = _database()
    if not db.is_file():
        return _error("Private NAV history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        conn = sqlite3.connect(f"file:{db.resolve()}?mode=ro", uri=True)
        try:
            row = conn.execute(
                "SELECT commit_sha, commit_time, object_count FROM snapshots ORDER BY rowid DESC LIMIT 1"
            ).fetchone()
            count = conn.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0]
            return {"status": "success", "indexed_snapshots": count,
                    "last_indexed_commit": row[0] if row else None,
                    "last_snapshot_commit_time": row[1] if row else None,
                    "object_count": row[2] if row else 0,
                    "freshness": "unknown_without_live_git_comparison",
                    "semantic_impact_verified": False,
                    "runtime_verified": False}
        finally:
            conn.close()
    except (sqlite3.DatabaseError, OSError) as exc:
        return _error(type(exc).__name__, "NAV_HISTORY_CORRUPT")

def search_history(query: str = "", object_key: str = "", limit: int = 20,
                   offset: int = 0) -> dict:
    if type(limit) is not int or not 1 <= limit <= 100:
        return _error("limit must be 1..100", "NAV_HISTORY_ARGUMENT")
    if type(offset) is not int or not 0 <= offset <= 1_000_000:
        return _error("offset must be 0..1000000", "NAV_HISTORY_ARGUMENT")
    if not isinstance(query, str) or len(query) > 256:
        return _error("query must be a string up to 256 characters", "NAV_HISTORY_ARGUMENT")
    if not isinstance(object_key, str) or len(object_key) > 100:
        return _error("object_key too long", "NAV_HISTORY_ARGUMENT")
    if object_key and not _OBJECT_KEY.fullmatch(object_key):
        return _error("object_key must be canonical NAV ObjectTypeID", "NAV_HISTORY_ARGUMENT")
    db = _database()
    if not db.is_file():
        return _error("Private NAV history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        text = query.strip()
        with sqlite3.connect(f"file:{db.resolve()}?mode=ro", uri=True) as conn:
            conn.row_factory = sqlite3.Row
            # Search the entire indexed history in SQL, not only a first page
            # of 1000 changes that could hide relevant older evidence.
            where = "WHERE (? = '' OR c.object_key = ?)"
            args: list = [object_key, object_key]
            if text:
                # Literal case-insensitive ASCII LIKE; escape user wildcards.
                literal = (text.replace("!", "!!").replace("%", "!%")
                           .replace("_", "!_"))
                where += (" AND (c.object_key LIKE ? ESCAPE '!' OR "
                          "c.details_json LIKE ? ESCAPE '!' OR "
                          "v.metadata_json LIKE ? ESCAPE '!')")
                args.extend(["%" + literal + "%"] * 3)
            rows = conn.execute(
                """SELECT c.commit_sha,c.object_key,c.kind,c.old_sha256,
                          c.new_sha256,c.semantic_status,c.details_json,
                          s.commit_time,s.author,s.message
                     FROM changes c JOIN snapshots s ON s.commit_sha=c.commit_sha
                     LEFT JOIN object_versions v ON v.source_sha256=c.new_sha256
                 """ + where + " ORDER BY s.rowid DESC,c.object_key LIMIT ? OFFSET ?",
                (*args, limit + 1, offset),
            ).fetchall()
            changes_more = len(rows) > limit
            changes = [
                {**{k: row[k] for k in row.keys() if k != "details_json"},
                 "details": json.loads(row["details_json"])}
                for row in rows[:limit]
            ]
            source_hits = []
            source_more = False
            tokens = re.findall(r"[A-Za-z0-9_]{3,}", text)[:8]
            if tokens:
                expression = " OR ".join('"' + token + '"' for token in tokens)
                fts_rows = conn.execute(
                    """SELECT m.object_key,m.source_sha256,v.source_data
                         FROM history_source_fts f
                         JOIN history_fts_sources m ON m.rowid=f.rowid
                         JOIN object_versions v ON v.source_sha256=m.source_sha256
                        WHERE history_source_fts MATCH ?
                          AND (? = '' OR m.object_key = ?)
                        ORDER BY m.rowid LIMIT ? OFFSET ?""",
                    (expression, object_key, object_key, limit + 1, offset),
                ).fetchall()
                source_more = len(fts_rows) > limit
                for row in fts_rows[:limit]:
                    key, source_sha, original_bytes = row
                    body = original_bytes.decode("utf-8", errors="replace")
                    positions = [body.casefold().find(token.casefold())
                                 for token in tokens]
                    positions = [position for position in positions if position >= 0]
                    center = min(positions) if positions else 0
                    excerpt = ("..." if center > 0 else "") + body[
                        max(0, center - 64):center + 176
                    ] + ("..." if center + 176 < len(body) else "")
                    commits = conn.execute(
                        """SELECT commit_sha FROM snapshot_objects
                            WHERE object_key=? AND source_sha256=?
                            ORDER BY rowid DESC LIMIT 13""",
                        (key, source_sha),
                    ).fetchall()
                    source_hits.append({
                        "object_key": key, "source_sha256": source_sha,
                        "excerpt": excerpt,
                        "snapshot_commits": [entry[0] for entry in commits[:12]],
                        "snapshot_commits_truncated": len(commits) > 12,
                        "evidence_status": "fulltext_candidate_not_semantic_proof",
                    })
            return {
                "status": "success", "results": changes, "source_hits": source_hits,
                "returned": len(changes), "offset": offset,
                "next_offset": offset + limit if changes_more or source_more else None,
                "truncated": changes_more or source_more,
                "change_results_truncated": changes_more,
                "source_hits_truncated": source_more,
                "search_scope": "indexed_source_change_metadata_and_fts_not_semantic_proof",
                "runtime_verified": False,
            }
    except (sqlite3.DatabaseError, OSError, ValueError) as exc:
        return _error(type(exc).__name__, "NAV_HISTORY_READ_ERROR")

def source_change_report(commit_sha: str = "", limit: int = 50) -> dict:
    from .change_report import report
    db = _database()
    if not db.is_file():
        return _error("Private NAV history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        return report(db, commit_sha or None, limit)
    except LookupError:
        return _error("Snapshot not indexed", "NAV_HISTORY_SNAPSHOT_NOT_FOUND")
    except (ValueError, TypeError):
        return _error("Invalid commit SHA or limit", "NAV_HISTORY_ARGUMENT")
    except (sqlite3.DatabaseError, OSError):
        return _error("History report cannot be read", "NAV_HISTORY_READ_ERROR")

def read_historical_source(commit_sha: str, object_key: str,
                           offset: int = 0, max_chars: int = 4000) -> dict:
    if not isinstance(commit_sha, str) or not _SHA.fullmatch(commit_sha):
        return _error("commit_sha must be full Git SHA", "NAV_HISTORY_ARGUMENT")
    if not isinstance(object_key, str) or not _OBJECT_KEY.fullmatch(object_key):
        return _error("object_key must be canonical NAV ObjectTypeID", "NAV_HISTORY_ARGUMENT")
    if type(offset) is not int or offset < 0 or offset > 10_000_000:
        return _error("offset out of range", "NAV_HISTORY_ARGUMENT")
    if type(max_chars) is not int or max_chars < 200 or max_chars > 12000:
        return _error("max_chars must be 200..12000", "NAV_HISTORY_ARGUMENT")
    db = _database()
    if not db.is_file():
        return _error("Private NAV history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        data = get_original_object_source(db, commit_sha, object_key)
        source = data.pop("source")
        data["source"] = source[offset:offset + max_chars]
        data["total_chars"] = len(source)
        data["offset"] = offset
        data["next_offset"] = offset + max_chars if offset + max_chars < len(source) else None
        data["truncated"] = data["next_offset"] is not None
        return {"status": "success", "result": data}
    except LookupError:
        return _error("Historical object not indexed at this commit", "NAV_HISTORY_OBJECT_NOT_FOUND")
    except (sqlite3.DatabaseError, OSError, ValueError):
        return _error("Historical source integrity or read failed", "NAV_HISTORY_INTEGRITY_ERROR")

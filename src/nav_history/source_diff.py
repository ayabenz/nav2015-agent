"""Git-style, SHA-attested NAV C/AL history diffs and paginated change logs.

All diffs derive from original immutable SQLite source BLOBs. Never treat
source history as a claim of deployed code or observed business execution.
Caller supplies only indexed Git SHA and canonical NAV object identity; the
history database path always comes from server configuration.
"""
from __future__ import annotations

import difflib
import hashlib
import json
import re
import sqlite3

from .mcp_readonly import _database, _error, _OBJECT_KEY, _SHA

_PROCEDURE = re.compile(
    r'^[ \t]*(?:(?:LOCAL)[ \t]+)?(?:PROCEDURE|TRIGGER)[ \t]+'
    r'(?P<name>"(?:[^"]|"")*"|[A-Za-z_@][A-Za-z0-9_@.]*)'
    r'[ \t]*(?:@[0-9]+)?[ \t]*\(', re.IGNORECASE | re.MULTILINE,
)
_HUNK = re.compile(r'^@@ -(\d+)(,\d+)? \+(\d+)(,\d+)? @@(.*)$')
_MAX_BYTES = 2_000_000
_MAX_LINES = 30_000


class HistoryDiffError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


def _strict_source(blob: bytes) -> tuple[str, str]:
    """Decode strictly; never quietly replace source bytes with U+FFFD."""
    try:
        return blob.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        try:
            return blob.decode("cp1252"), "cp1252"
        except UnicodeDecodeError:
            return blob.decode("latin-1"), "iso-8859-1_lossless_fallback"


def _load_snapshot(conn: sqlite3.Connection, commit: str) -> dict:
    row = conn.execute(
        """SELECT commit_sha,commit_time,parent_snapshot,zip_sha256
             FROM snapshots WHERE commit_sha=?""",
        (commit,),
    ).fetchone()
    if row is None:
        raise HistoryDiffError("NAV_HISTORY_SNAPSHOT_NOT_FOUND", "Requested snapshot is not indexed")
    return dict(zip(("commit_sha", "commit_time", "parent_snapshot", "zip_sha256"), row))


def _source(conn: sqlite3.Connection, commit: str, key: str) -> dict | None:
    row = conn.execute(
        """SELECT o.source_sha256,v.source_data
             FROM snapshot_objects o
             JOIN object_versions v ON v.source_sha256=o.source_sha256
            WHERE o.commit_sha=? AND o.object_key=?""",
        (commit, key),
    ).fetchone()
    if row is None:
        return None
    digest, blob = row
    if not isinstance(blob, bytes) or not isinstance(digest, str):
        raise HistoryDiffError("NAV_HISTORY_INTEGRITY_ERROR", "Invalid historical source blob")
    if hashlib.sha256(blob).hexdigest() != digest:
        raise HistoryDiffError("NAV_HISTORY_INTEGRITY_ERROR", "Original historical source SHA mismatch")
    if len(blob) > _MAX_BYTES:
        raise HistoryDiffError("NAV_HISTORY_DIFF_TOO_LARGE", "Source object too large for bounded diff")
    text, encoding = _strict_source(blob)
    return {"text": text, "sha256": digest, "encoding": encoding, "size_bytes": len(blob)}


def _procedure_lines(source: str, name: str) -> tuple[list[str], int] | None:
    """Return exact source lines and 1-based origin, without altering indentation.

    A procedure section ends at the next declaration or the CODE section
    closing brace. This is a lexical source slice, not an AST/call-graph proof.
    """
    lines = source.splitlines()
    matches = []
    for i, line in enumerate(lines):
        m = _PROCEDURE.match(line)
        if m:
            matches.append((i, len(line) - len(line.lstrip(" \t")),
                            m.group("name").strip('"').replace('""', '"')))
    selected = [item for item in matches if item[2].casefold() == name.casefold()]
    if len(selected) > 1:
        raise HistoryDiffError("NAV_HISTORY_PROCEDURE_AMBIGUOUS",
                               "More than one matching procedure declaration")
    if not selected:
        return None
    start, indent, _ = selected[0]
    end = min((idx for idx, _, _ in matches if idx > start), default=len(lines))
    for idx in range(start + 1, end):
        line = lines[idx]
        if line.strip() == "}" and len(line) - len(line.lstrip(" \t")) < indent:
            end = idx
            break
    return lines[start:end], start + 1


def _hunk_global(diff_line: str, old_line: int, new_line: int) -> str:
    m = _HUNK.match(diff_line)
    if not m:
        return diff_line
    # For empty-side hunks, zero is a valid anchor: do not add a line offset.
    old = int(m.group(1))
    new = int(m.group(3))
    if old:
        old += old_line - 1
    if new:
        new += new_line - 1
    return "@@ -" + str(old) + (m.group(2) or "") + " +" + str(new) + (m.group(4) or "") + " @@" + m.group(5)


def _compute_diff(
    old: dict | None, new: dict | None, key: str, procedure: str, context: int,
) -> dict:
    before_text = old["text"] if old else ""
    after_text = new["text"] if new else ""
    if procedure:
        before_piece = _procedure_lines(before_text, procedure) if old else None
        after_piece = _procedure_lines(after_text, procedure) if new else None
        if before_piece is None and after_piece is None:
            raise HistoryDiffError("NAV_HISTORY_PROCEDURE_NOT_FOUND",
                                   "Procedure is absent from both indexed source versions")
        before_lines, before_line = before_piece if before_piece else ([], 0)
        after_lines, after_line = after_piece if after_piece else ([], 0)
    else:
        before_lines, after_lines = before_text.splitlines(), after_text.splitlines()
        before_line, after_line = 1, 1
    if len(before_lines) > _MAX_LINES or len(after_lines) > _MAX_LINES:
        raise HistoryDiffError("NAV_HISTORY_DIFF_TOO_LARGE",
                               "Too many source lines; select a procedure")
    fromfile = f"a/{key}" + (f".{procedure}" if procedure else "")
    tofile = f"b/{key}" + (f".{procedure}" if procedure else "")
    lines = difflib.unified_diff(
        before_lines, after_lines, fromfile=fromfile, tofile=tofile,
        n=context, lineterm="",
    )
    result_lines = []
    for line in lines:
        if line.startswith("@@ "):
            line = _hunk_global(line, before_line, after_line)
        result_lines.append(line)
    patch = "\n".join(result_lines) + ("\n" if result_lines else "")
    # A change limited to CRLF/EOF encoding has different original SHA, but
    # no textual changed lines. Explicitly report this instead of pretending
    # that source bytes were unchanged.
    byte_change_without_visible_hunk = bool(
        old and new and old["sha256"] != new["sha256"] and not patch
    )
    return {
        "patch": patch,
        "hunks": sum(line.startswith("@@ ") for line in result_lines),
        "byte_change_without_visible_hunk": byte_change_without_visible_hunk,
        "note": ("Only source bytes/line endings or encoding changed; unified "
                 "line-level content is identical."
                 if byte_change_without_visible_hunk else None),
        "before_procedure_line": before_line if before_lines else None,
        "after_procedure_line": after_line if after_lines else None,
    }


def _compare(conn: sqlite3.Connection, before_commit: str, after_commit: str,
             object_key: str, procedure: str, context_lines: int,
             offset: int, max_chars: int) -> dict:
    old_snapshot = _load_snapshot(conn, before_commit)
    new_snapshot = _load_snapshot(conn, after_commit)
    old = _source(conn, before_commit, object_key)
    new = _source(conn, after_commit, object_key)
    if old is None and new is None:
        raise HistoryDiffError("NAV_HISTORY_OBJECT_NOT_FOUND",
                               "Object missing in both selected snapshots")
    diff = _compute_diff(old, new, object_key, procedure, context_lines)
    all_text = diff.pop("patch")
    if offset > len(all_text):
        raise HistoryDiffError("NAV_HISTORY_ARGUMENT", "offset exceeds total patch characters")
    end = min(len(all_text), offset + max_chars)
    result = {
        "status": "success",
        "object_key": object_key,
        "procedure": procedure or None,
        "diff_format": "unified",
        "before": {
            "commit_sha": before_commit,
            "commit_time": old_snapshot["commit_time"],
            "source_sha256": old["sha256"] if old else None,
            "source_encoding": old["encoding"] if old else None,
            "present": old is not None,
        },
        "after": {
            "commit_sha": after_commit,
            "commit_time": new_snapshot["commit_time"],
            "source_sha256": new["sha256"] if new else None,
            "source_encoding": new["encoding"] if new else None,
            "present": new is not None,
        },
        "change_kind": (
            "added" if old is None else "removed" if new is None else
            "unchanged" if old["sha256"] == new["sha256"] else "modified"
        ),
        "unified_diff": all_text[offset:end],
        "total_diff_chars": len(all_text),
        "offset": offset,
        "next_offset": end if end < len(all_text) else None,
        "truncated": end < len(all_text),
        "context_lines": context_lines,
        "source_verified": True,
        "source_scope": "indexed_immutable_original_NAV_C_AL_source",
        "runtime_verified": False,
        "deployment_verified": False,
        **diff,
    }
    return result


def get_nav_source_diff(
    before_commit: str, after_commit: str, object_key: str,
    procedure: str = "", context_lines: int = 3,
    offset: int = 0, max_chars: int = 8000,
) -> dict:
    if (not isinstance(before_commit, str) or not _SHA.fullmatch(before_commit)
            or not isinstance(after_commit, str) or not _SHA.fullmatch(after_commit)
            or not isinstance(object_key, str) or not _OBJECT_KEY.fullmatch(object_key)
            or not isinstance(procedure, str) or len(procedure) > 120
            or type(context_lines) is not int or not 0 <= context_lines <= 20
            or type(offset) is not int or not 0 <= offset <= 5_000_000
            or type(max_chars) is not int or not 200 <= max_chars <= 12000):
        return _error("Invalid commits, NAV object, procedure, context or pagination",
                      "NAV_HISTORY_ARGUMENT")
    db = _database()
    if not db.is_file():
        return _error("Private history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        with sqlite3.connect(f"file:{db.resolve()}?mode=ro", uri=True) as conn:
            return _compare(conn, before_commit, after_commit, object_key,
                            procedure, context_lines, offset, max_chars)
    except HistoryDiffError as exc:
        return _error(str(exc), exc.code)
    except (sqlite3.DatabaseError, OSError, ValueError, TypeError):
        return _error("Historical diff source integrity or query failed",
                      "NAV_HISTORY_INTEGRITY_ERROR")


def get_nav_change_log(
    object_key: str = "", limit: int = 20, offset: int = 0,
    include_diff: bool = False, context_lines: int = 3,
) -> dict:
    """Paginate actual historical transitions; optionally attach bounded patch.

    The first indexed commit is a baseline, not a source modification.
    """
    if (not isinstance(object_key, str)
            or (object_key and not _OBJECT_KEY.fullmatch(object_key))
            or type(limit) is not int or not 1 <= limit <= 50
            or type(offset) is not int or not 0 <= offset <= 1_000_000
            or type(include_diff) is not bool
            or type(context_lines) is not int or not 0 <= context_lines <= 20
            or (include_diff and (not object_key or limit > 5))):
        return _error("limit 1..50, offset 0..1000000; include_diff requires "
                      "object_key and limit <=5", "NAV_HISTORY_ARGUMENT")
    db = _database()
    if not db.is_file():
        return _error("Private history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        with sqlite3.connect(f"file:{db.resolve()}?mode=ro", uri=True) as conn:
            rows = conn.execute(
                """SELECT c.commit_sha,c.object_key,c.kind,c.old_sha256,c.new_sha256,
                          c.semantic_status,s.commit_time,s.author,s.message,
                          s.parent_snapshot
                     FROM changes c JOIN snapshots s ON s.commit_sha=c.commit_sha
                    WHERE s.parent_snapshot IS NOT NULL
                      AND (? = '' OR c.object_key=?)
                    ORDER BY s.rowid DESC,c.object_key
                    LIMIT ? OFFSET ?""",
                (object_key, object_key, limit + 1, offset),
            ).fetchall()
            has_more = len(rows) > limit
            results = []
            for commit, key, kind, oldsha, newsha, semantic, timestamp, author, message, parent in rows[:limit]:
                entry = {
                    "commit_sha": commit, "parent_commit": parent,
                    "object_key": key, "change_kind": kind,
                    "before_source_sha256": oldsha,
                    "after_source_sha256": newsha,
                    "semantic_status": semantic,
                    "commit_time": timestamp, "author": author,
                    "message": message,
                    "baseline": False,
                    "source_diff_available": True,
                }
                if include_diff:
                    entry["diff"] = _compare(
                        conn, parent, commit, key, "", context_lines, 0, 4000)
                results.append(entry)
            return {
                "status": "success",
                "entries": results, "returned": len(results),
                "offset": offset,
                "next_offset": offset + limit if has_more else None,
                "truncated": has_more,
                "baseline_excluded": True,
                "runtime_verified": False,
                "deployment_verified": False,
            }
    except HistoryDiffError as exc:
        return _error(str(exc), exc.code)
    except (sqlite3.DatabaseError, OSError, ValueError, TypeError):
        return _error("Historical change log integrity or query failed",
                      "NAV_HISTORY_INTEGRITY_ERROR")

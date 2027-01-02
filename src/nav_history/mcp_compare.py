"""Source-verified comparison of two indexed NAV ZIP snapshots.

Never infers production deployment or runtime execution from Git history.
No model-controlled filesystem paths; repository history SQLite is opened read-only.
"""
from __future__ import annotations

import hashlib
import re
import sqlite3

from .mcp_readonly import _database, _error, _OBJECT_KEY, _SHA
from .query_history import get_original_object_source
from .procedure_diff import symbol_sections, field_declarations, structural_delta
from .temporal_analysis import compare_versions

def compare_historical_versions(before_commit: str, after_commit: str,
                                object_key: str, max_symbols: int = 24) -> dict:
    if (not isinstance(before_commit, str) or not _SHA.fullmatch(before_commit)
            or not isinstance(after_commit, str) or not _SHA.fullmatch(after_commit)
            or not isinstance(object_key, str) or not _OBJECT_KEY.fullmatch(object_key)
            or type(max_symbols) is not int or not 1 <= max_symbols <= 32):
        return _error("Supply two full Git SHAs, canonical NAV ObjectTypeID and max_symbols 1..32",
                      "NAV_HISTORY_ARGUMENT")
    db = _database()
    if not db.is_file():
        return _error("Private NAV history database is not configured", "NAV_HISTORY_UNAVAILABLE")
    try:
        with sqlite3.connect(f"file:{db.resolve()}?mode=ro", uri=True) as conn:
            snapshots = [conn.execute(
                "SELECT commit_sha,commit_time,zip_sha256 FROM snapshots WHERE commit_sha=?",
                (commit,),
            ).fetchone() for commit in (before_commit, after_commit)]
            if not all(snapshots):
                return _error("One or both snapshots are not indexed", "NAV_HISTORY_SNAPSHOT_NOT_FOUND")
            # An object can be added/removed between versions, so do not require both.
            versions = []
            for commit in (before_commit, after_commit):
                try:
                    versions.append(get_original_object_source(db, commit, object_key))
                except LookupError:
                    versions.append(None)
        before, after = versions
        if before is None and after is None:
            return _error("Object not found in either selected snapshot", "NAV_HISTORY_OBJECT_NOT_FOUND")
        previous = before["source"] if before else ""
        current = after["source"] if after else ""
        before_symbols = symbol_sections(previous) if before else {}
        after_symbols = symbol_sections(current) if after else {}
        procedures = structural_delta(before_symbols, after_symbols)
        object_type = re.match(r"^[A-Za-z]+", object_key).group()
        fields = structural_delta(
            field_declarations(previous, object_type) if before else {},
            field_declarations(current, object_type) if after else {},
        )
        changed = sorted(set(procedures.get("added", []))
                         | set(procedures.get("removed", []))
                         | set(procedures.get("code_token_modified", [])))
        try:
            flow = compare_versions(previous, current, changed, max_symbols)
        except (ValueError, TypeError, RecursionError):
            flow = {"partial": True, "reason": "unresolved_static_analysis",
                    "runtime_verified": False}
        kind = ("added" if before is None else "removed" if after is None else
                "unchanged" if before["source_sha256"] == after["source_sha256"] else "modified")
        from .historical_reasoning import summarize_historical_changes
        from .historical_dataflow import compare_historical_dataflow
        dataflow = compare_historical_dataflow(
            previous, current,
            before_source_sha256=before["source_sha256"] if before else None,
            after_source_sha256=after["source_sha256"] if after else None,
            symbols=changed, max_symbols=max_symbols,
        )
        from .historical_cfg import compare_historical_cfg
        cfg_paths = compare_historical_cfg(
            previous, current,
            before_source_sha256=before["source_sha256"] if before else None,
            after_source_sha256=after["source_sha256"] if after else None,
            symbols=changed, max_symbols=max_symbols,
        )
        semantic = summarize_historical_changes(
            procedures, fields, flow,
            before_source_sha256=before["source_sha256"] if before else None,
            after_source_sha256=after["source_sha256"] if after else None,
        )
        return {
            "status": "success", "object_key": object_key, "change_kind": kind,
            "before": {"commit_sha": before_commit, "commit_time": snapshots[0][1],
                       "zip_sha256": snapshots[0][2],
                       "source_sha256": before["source_sha256"] if before else None,
                       "present": before is not None},
            "after": {"commit_sha": after_commit, "commit_time": snapshots[1][1],
                      "zip_sha256": snapshots[1][2],
                      "source_sha256": after["source_sha256"] if after else None,
                      "present": after is not None},
            "procedure_changes": procedures, "field_changes": fields,
            "control_and_dataflow": flow,
            "semantic_change_evidence": semantic,
            "historical_dataflow": dataflow,
            "historical_cfg_paths": cfg_paths, "runtime_verified": False,
            "deployment_verified": False,
            "evidence_class": "source_verified_static_comparison",
            "note": "Static differences are possible effects, not proven runtime causes.",
        }
    except (sqlite3.DatabaseError, OSError, ValueError, TypeError) as exc:
        return _error(type(exc).__name__, "NAV_HISTORY_INTEGRITY_ERROR")

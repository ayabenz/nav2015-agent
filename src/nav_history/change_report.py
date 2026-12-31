"""Source-backed NAV change report for one immutable ZIP snapshot.

A baseline is not a day of changes. Reports preserve NAV object modification
metadata separately from Git commit timestamps and runtime deployment state.
"""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import re
import sqlite3

SHA = re.compile(r"^[0-9a-f]{40,64}$")

def report(database: Path, commit_sha: str | None = None, limit: int = 50) -> dict:
    if commit_sha is not None and not SHA.fullmatch(commit_sha):
        raise ValueError("Invalid full Git commit SHA")
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("limit must be 1..100")
    with sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        if commit_sha is None:
            snapshot = db.execute(
                "SELECT * FROM snapshots ORDER BY rowid DESC LIMIT 1"
            ).fetchone()
        else:
            snapshot = db.execute(
                "SELECT * FROM snapshots WHERE commit_sha=?", (commit_sha,)
            ).fetchone()
        if snapshot is None:
            raise LookupError("Requested NAV source snapshot was not indexed")
        rows = db.execute(
            """SELECT c.object_key,c.kind,c.semantic_status,c.old_sha256,
                      c.new_sha256,c.details_json,v.metadata_json
                 FROM changes c LEFT JOIN object_versions v
                   ON v.source_sha256=c.new_sha256
                WHERE c.commit_sha=? ORDER BY c.object_key""",
            (snapshot["commit_sha"],),
        ).fetchall()
        kinds = Counter(x["kind"] for x in rows)
        baseline = snapshot["parent_snapshot"] is None
        findings = []
        for row in rows[:limit]:
            details = json.loads(row["details_json"])
            metadata = json.loads(row["metadata_json"]) if row["metadata_json"] else {}
            findings.append({
                "object_key": row["object_key"],
                "kind": row["kind"], "evidence_status": row["semantic_status"],
                "before_source_sha256": row["old_sha256"],
                "after_source_sha256": row["new_sha256"],
                "nav_object_date": metadata.get("Date"),
                "nav_object_time": metadata.get("Time"),
                "version_list": metadata.get("Version List"),
                "procedure_changes": details.get("procedure_changes"),
                "field_changes": details.get("field_changes"),
                "versioned_control_dataflow": details.get("versioned_control_dataflow"),
            })
        return {
            "status": "success",
            "commit_sha": snapshot["commit_sha"],
            "git_commit_time": snapshot["commit_time"],
            "git_author": snapshot["author"],
            "git_message": snapshot["message"],
            "zip_sha256": snapshot["zip_sha256"],
            "baseline_snapshot": baseline,
            "objects_in_snapshot": snapshot["object_count"],
            "counts": {key: kinds.get(key, 0) for key in (
                "baseline", "added", "removed", "modified"
            )},
            "reported_objects": findings,
            "total_object_changes": len(rows),
            "truncated": len(rows) > limit,
            "runtime_executed": False,
            "deployed_to_production": "unknown_without_deployment_record",
            "semantic_impact_verified": False,
        }

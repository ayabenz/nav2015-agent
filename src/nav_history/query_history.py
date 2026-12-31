"""Read-only queries over verified NAV ZIP snapshot metadata.

Outputs structural facts with provenance; it does not claim runtime effects.
"""
from __future__ import annotations
import argparse
import json
import sqlite3
from pathlib import Path

def query_history(database: Path, object_key: str | None = None,
                  limit: int = 100) -> dict:
    if limit < 1 or limit > 1000:
        raise ValueError("limit must be 1..1000")
    conn = sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        if object_key:
            rows = conn.execute(
                """SELECT c.commit_sha,c.object_key,c.kind,c.old_sha256,c.new_sha256,
                          c.semantic_status,c.details_json,s.commit_time,s.author,s.message
                     FROM changes c JOIN snapshots s ON s.commit_sha=c.commit_sha
                    WHERE c.object_key=? ORDER BY s.rowid DESC LIMIT ?""",
                (object_key, limit)
            ).fetchall()
        else:
            rows = conn.execute(
                """SELECT c.commit_sha,c.object_key,c.kind,c.old_sha256,c.new_sha256,
                          c.semantic_status,c.details_json,s.commit_time,s.author,s.message
                     FROM changes c JOIN snapshots s ON s.commit_sha=c.commit_sha
                    ORDER BY s.rowid DESC LIMIT ?""", (limit,)
            ).fetchall()
        return {
            "evidence_scope": "git_zip_snapshot_structural_history",
            "runtime_impact_verified": False,
            "changes": [
                {**{k: row[k] for k in row.keys() if k != "details_json"},
                 "details": json.loads(row["details_json"])}
                for row in rows
            ],
        }
    finally:
        conn.close()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--database", required=True, type=Path)
    p.add_argument("--object-key")
    p.add_argument("--limit", type=int, default=100)
    a = p.parse_args()
    print(json.dumps(query_history(a.database, a.object_key, a.limit), indent=2))

if __name__ == "__main__":
    main()

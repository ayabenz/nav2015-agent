"""Verify complete native NAV candidate catalog and every original SQLite detail.

The global SQLite catalog is NOT the entire Native evidence generation.
Every catalog row must resolve a checksummed per-candidate SQLite file; optional
structural extras must also be present. Catalog source_sha is a Git commit
identity, NOT necessarily the SHA-256 of Datascrip.zip. The caller must prove
that source commit separately before claiming it is current.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sqlite3


def _digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _metadata(db):
    raw = dict(db.execute("SELECT key,value FROM metadata"))
    result = {}
    for key, value in raw.items():
        try:
            result[key] = json.loads(value)
        except (ValueError, TypeError):
            result[key] = value
    return result


def verify_native_candidate_catalog(catalog: Path, evidence_root: Path,
                                    expected_source_commit: str | None = None):
    root = Path(evidence_root).resolve(strict=True)
    catalog = Path(catalog).resolve(strict=True)
    catalog.relative_to(root)
    with catalog.open("rb") as stream:
        header = stream.read(16)
    if header != b"SQLite format 3\x00":
        raise ValueError("Native catalog is not SQLite")
    inventory = []
    used = set()
    with sqlite3.connect(f"file:{catalog}?immutable=1", uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchone() != ("ok",):
            raise ValueError("Native candidate catalog SQLite corrupted")
        meta = _metadata(db)
        rows = db.execute(
            "SELECT candidate_id,source_sha,detail_path,detail_sha256,"
            "detail_bytes,extra_path,extra_sha256,status FROM candidates"
        ).fetchall()
        if (meta.get("schema_version") not in (1, "1")
                or not isinstance(meta.get("candidate_count"), int)
                or meta.get("inventory_count") != meta["candidate_count"]
                or len(rows) != meta["candidate_count"]
                or len({row[0] for row in rows}) != len(rows)
                or not rows):
            raise ValueError("Incomplete or ambiguous global Native candidate inventory")
        source_commit = meta.get("source_sha")
        if not isinstance(source_commit, str) or len(source_commit) != 40:
            raise ValueError("Native catalog source commit unavailable")
        if expected_source_commit is not None and source_commit != expected_source_commit:
            raise ValueError("Native candidate catalog belongs to a different source commit")

        def check(relative, sha, byte_size=None, sqlite_required=False):
            if (not isinstance(relative, str) or not relative or "\\" in relative):
                raise ValueError("Untrusted native candidate path")
            rel = Path(relative)
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError("Native candidate path escapes evidence root")
            path = (root / rel).resolve(strict=True)
            path.relative_to(root)
            if not path.is_file() or relative in used:
                raise ValueError("Missing or duplicate Native candidate file")
            used.add(relative)
            if _digest(path) != sha or (
                byte_size is not None and path.stat().st_size != byte_size
            ):
                raise ValueError("Native candidate artifact checksum mismatch")
            if sqlite_required:
                with sqlite3.connect(f"file:{path}?immutable=1", uri=True) as con:
                    if con.execute("PRAGMA integrity_check").fetchone() != ("ok",):
                        raise ValueError("Native per-candidate SQLite integrity failed")
                    if not con.execute(
                        "SELECT 1 FROM sqlite_master WHERE type='table' LIMIT 1"
                    ).fetchone():
                        raise ValueError("Native per-candidate SQLite has no indexed tables")
            return {"path": relative, "sha256": sha}

        for identity, commit, detail, detail_sha, size, extra, extra_sha, status in rows:
            if (commit != source_commit or status != "generated"
                    or not isinstance(detail_sha, str) or len(detail_sha) != 64
                    or not isinstance(size, int) or size <= 0):
                raise ValueError("Inconsistent candidate source/production metadata")
            record = {
                "candidate": identity,
                "sqlite": check(detail, detail_sha, size, sqlite_required=True),
            }
            if extra is not None:
                if not isinstance(extra_sha, str) or len(extra_sha) != 64:
                    raise ValueError("Unverified structural candidate attachment")
                record["structural"] = check(extra, extra_sha)
            inventory.append(record)
    return {
        "schema": "nav-native-complete-candidate-inventory-v1",
        "candidate_count": len(inventory),
        "per_candidate_sqlite_verified": len(inventory),
        "structural_extras_verified": sum("structural" in row for row in inventory),
        "catalog_sha256": _digest(catalog),
        "catalog_source_commit": source_commit,
        "source_commit_relation_verified": (
            expected_source_commit is not None and
            source_commit == expected_source_commit
        ),
        "artifacts": inventory,
        "activation_authorized": False,
    }

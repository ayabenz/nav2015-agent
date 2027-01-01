"""P11 independent runtime-usable evidence validation, no generation promotion.

SHA alone only proves that bytes match a manifest; it does not prove SQLite
files can be opened or are linked to the correct original source. This gate
checks physical artifacts before authenticated staging acceptance.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

_SQLITE_ROLES = frozenset(
    ("native_sqlite", "semantic_index", "dependency_graph", "symbol_index")
)


def verify_runtime_evidence_roles(evidence: dict, root: Path,
                                  source_zip_sha256: str,
                                  semantic_manifest_path: str | None = None) -> dict:
    """Validate all four real SQLite artifacts, and source-bound semantic map.

    Every SQLite is independently opened read-only. A syntactically valid
    manifest or a renamed text file is not sufficient.
    """
    if not isinstance(evidence, dict) or not _SQLITE_ROLES.issubset(evidence):
        raise ValueError("P11 runtime evidence roles incomplete")
    receipts = {}
    verified_root = root.resolve(strict=True)
    for role in sorted(_SQLITE_ROLES):
        details = evidence[role]
        if not isinstance(details, dict):
            raise ValueError(f"{role}: invalid evidence receipt")
        relative = Path(details.get("path") or "")
        if not str(relative) or relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"{role}: path outside evidence root")
        file = (verified_root / relative).resolve(strict=True)
        file.relative_to(verified_root)
        if not file.is_file():
            raise ValueError(f"{role}: SQLite evidence missing")
        digest = hashlib.sha256()
        with file.open("rb") as stream:
            if stream.read(16) != b"SQLite format 3\x00":
                raise ValueError(f"{role}: not SQLite")
            stream.seek(0)
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        if (digest.hexdigest() != details.get("sha256")
                or details.get("source_zip_sha256") != source_zip_sha256):
            raise ValueError(f"{role}: source or file SHA mismatch")
        # immutable=1 avoids creating -wal/-shm files in read-only generation.
        with sqlite3.connect(f"file:{file}?immutable=1", uri=True) as conn:
            try:
                integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
                objects = conn.execute(
                    "SELECT COUNT(*) FROM sqlite_master WHERE type IN ('table','view')"
                ).fetchone()[0]
            except sqlite3.Error as exc:
                raise ValueError(f"{role}: SQLite schema/integrity unreadable") from exc
        if integrity != "ok" or objects < 1:
            raise ValueError(f"{role}: SQLite content integrity failed")
        receipts[role] = {"sha256": digest.hexdigest(), "sqlite_integrity": integrity}
    if semantic_manifest_path:
        relative = Path(semantic_manifest_path)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unsafe semantic manifest path")
        file = (verified_root / relative).resolve(strict=True)
        file.relative_to(verified_root)
        content = json.loads(file.read_text(encoding="utf-8"))
        if (content.get("original_source_zip_sha256") != source_zip_sha256
                or content.get("semantic_index_sha256") !=
                    receipts["semantic_index"]["sha256"]):
            raise ValueError("Semantic manifest does not bind index to original source")
        if not isinstance(content.get("units_in_semantic_index"), int):
            raise ValueError("Semantic index has no unit coverage attestation")
        if content.get("units_in_semantic_index") < 1:
            raise ValueError("Semantic index contains no attested source units")
        receipts["semantic_manifest_sha256"] = hashlib.sha256(file.read_bytes()).hexdigest()
    return {
        "schema": "nav-runtime-evidence-integrity-v1",
        "original_source_zip_sha256": source_zip_sha256,
        "roles": receipts,
        "runtime_mcp_execution_verified": False,
        "activation_authorized": False,
    }

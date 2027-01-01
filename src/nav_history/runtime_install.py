"""Optional, checksum-attested historical evidence at private MCP startup.

Never replaces current source/graph evidence or silently calls historical source
current. Only an identical source ZIP digest may activate history alongside the
currently verified NAV evidence generation.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile

MAX_HISTORY_DB_BYTES = 350_000_000

def install_history(client, bucket: str, private_root: Path,
                    current_source_sha256: str) -> dict:
    from .private_store import history_prefix
    try:
        response = client.get_object(
            Bucket=bucket, Key=f"{history_prefix()}/active.json"
        )
    except Exception as exc:
        # A missing historical layer must not break existing verified MCP tools.
        # Explicit status avoids claiming temporal evidence availability.
        if getattr(exc, "response", {}).get("Error", {}).get("Code") in {"NoSuchKey", "404"}:
            return {"status": "not_configured"}
        raise
    payload = response["Body"].read(32_769)
    if len(payload) > 32_768:
        raise ValueError("Oversized history manifest")
    manifest = json.loads(payload)
    if (manifest.get("schema_version") != 1
            or manifest.get("source_zip_sha256") != current_source_sha256):
        return {"status": "stale_or_incompatible", "active": False}
    key = manifest.get("database_key")
    expected = manifest.get("database_sha256")
    size = manifest.get("database_size")
    if (not isinstance(key, str)
            or not key.startswith(f"{history_prefix()}/generations/")
            or not key.endswith(".sqlite")
            or not isinstance(expected, str) or len(expected) != 64
            or any(ch not in "0123456789abcdef" for ch in expected)
            or type(size) is not int or size < 1 or size > MAX_HISTORY_DB_BYTES):
        raise ValueError("Unsafe or incompatible history artifact manifest")
    dest = private_root / "data/history/nav_source_history.sqlite"
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=dest.parent, prefix=".history-",
                                         suffix=".part", delete=False) as writer:
            temp = Path(writer.name)
            sha = hashlib.sha256()
            count = 0
            stream = client.get_object(Bucket=bucket, Key=key)["Body"]
            for chunk in stream.iter_chunks(chunk_size=1024 * 1024):
                if not chunk:
                    continue
                count += len(chunk)
                if count > size or count > MAX_HISTORY_DB_BYTES:
                    raise ValueError("History artifact exceeds bounded bytes")
                sha.update(chunk)
                writer.write(chunk)
        if count != size or sha.hexdigest() != expected:
            raise ValueError("History SQLite checksum/size mismatch")
        # SQLite page checks do not prove original NAV BLOB hashes, source
        # membership, historical ancestry or FTS. Fail before activating.
        from .history_integrity import verify_history_database
        logical = verify_history_database(temp, expected_commit=manifest.get("source_commit"))
        if logical["source_zip_sha256"] != current_source_sha256:
            raise ValueError("History SQLite ZIP SHA differs from active NAV evidence")
        latest_commit = logical["source_commit"]
        os.replace(temp, dest)
        os.environ["NAV_HISTORY_DATABASE"] = str(dest)
        return {"status": "verified", "source_commit": latest_commit,
                "source_sha256": manifest["source_zip_sha256"], "active": True}
    finally:
        if temp:
            temp.unlink(missing_ok=True)

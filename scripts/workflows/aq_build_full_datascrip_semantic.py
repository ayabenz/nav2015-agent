"""Build the complete multilingual Datascrip source discovery index.

Manual offline job. Never changes original NAV source or native candidate files.
A partial generation is an error, not a successful index.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sqlite3
import time

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_semantic_index import (
    MODEL_ID, build_semantic_index, semantic_candidates, _load_encoder,
)

PINNED_MODEL_REVISION = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def build(root: Path) -> dict:
    archive = root / "data/input/datascrip/datascrip.zip"
    index_dir = root / "data/search/datascrip"
    body = index_dir / "source_body.db"
    semantic = index_dir / "source_semantic.db"
    manifest_path = index_dir / "source_semantic_manifest.json"
    if not archive.is_file():
        raise FileNotFoundError("Original Datascrip source ZIP is missing")
    started = time.monotonic()
    manifest_path.unlink(missing_ok=True)
    # Rebuild original-source FTS from the exact same source in this run.
    # The semantic index must not point at any other FTS generation.
    original_manifest = build_source_body_index(archive, body)
    if int(original_manifest.get("unit_count", 0)) < 1:
        raise ValueError("No original NAV units found")
    print(json.dumps({"phase": "original_source_index_ready",
                      "unit_count": original_manifest["unit_count"],
                      "source_sha256": original_manifest["source_sha256"]}),
          flush=True)
    encoder = _load_encoder(PINNED_MODEL_REVISION)
    result = build_semantic_index(
        body, semantic, encoder=encoder,
        model_revision=PINNED_MODEL_REVISION)
    if (result["indexed_units"] != original_manifest["unit_count"]
            or result["indexed_vectors"] < result["indexed_units"]
            or result["dimension"] != 384
            or result["source_sha256"] != original_manifest["source_sha256"]
            or result["body_index_sha256"] != digest(body)):
        raise ValueError("Incomplete or mismatched complete semantic index")
    with sqlite3.connect(semantic.as_uri() + "?mode=ro", uri=True) as db:
        integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
        count, unique_units = db.execute(
            "SELECT COUNT(*),COUNT(DISTINCT unit_id) FROM vectors").fetchone()
    if (integrity != "ok" or count != result["indexed_vectors"]
            or unique_units != result["indexed_units"]):
        raise ValueError("SQLite integrity/whole-corpus coverage failure")
    # Independent query-time check: actual pinned encoder and exact source/FTS.
    query = semantic_candidates(
        "datascrip", "kapan validasi jurnal dan pengiriman dilakukan",
        str(root / "data"),
        source_sha256=result["source_sha256"], encoder=encoder, limit=10)
    if query["status"] != "ready" or not query["candidates"]:
        raise ValueError("Multilingual lookup failed after complete indexing")
    receipt = {
        "status": "FULL_DATASCRIP_SEMANTIC_INDEX_VERIFIED",
        "company": "datascrip",
        "original_source_zip_sha256": digest(archive),
        "source_sha256": result["source_sha256"],
        "source_body_index_sha256": digest(body),
        "semantic_index_sha256": digest(semantic),
        "model": MODEL_ID,
        "model_revision": PINNED_MODEL_REVISION,
        "units_in_original_fts": original_manifest["unit_count"],
        "units_in_semantic_index": result["indexed_units"],
        "vectors": result["indexed_vectors"],
        "truncated_source_units": result["truncated_units"],
        "embedding_dimensions": result["dimension"],
        "sqlite_integrity_check": integrity,
        "semantic_query_status": query["status"],
        "semantic_query_result_count": len(query["candidates"]),
        "body_index_bytes": body.stat().st_size,
        "semantic_index_bytes": semantic.stat().st_size,
        "elapsed_seconds": round(time.monotonic() - started, 2),
        "workflow_commit_sha": os.getenv("GITHUB_SHA", "local"),
        "semantic_is_business_answer_proof": False,
        "runtime_execution_verified": False,
    }
    manifest_path.write_text(
        json.dumps(receipt, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8")
    print(json.dumps(receipt, ensure_ascii=False, sort_keys=True), flush=True)
    return receipt


if __name__ == "__main__":
    build(Path(".").resolve())

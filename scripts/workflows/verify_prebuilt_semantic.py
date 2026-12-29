"""Fail-closed promotion of a prebuilt, immutable Datascrip semantic index.

No embedding, source re-indexing, or model download is performed here.
The GitHub Actions producer owns those operations. This is a read-only
verification of its exact artifact against the consumer source archive.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sqlite3

MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
REVISION = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
HEX40 = re.compile(r"^[a-f0-9]{40}$")
HEX64 = re.compile(r"^[a-f0-9]{64}$")
EXPECTED_BODY_SCHEMA = "nav-source-body-fts-v4"
EXPECTED_SEMANTIC_SCHEMA = "nav-source-semantic-v3"


def _hash(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _metadata(path: Path) -> tuple[dict, sqlite3.Connection]:
    db = sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True)
    try:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError(f"SQLite integrity check failed for {path.name}")
        values = dict(db.execute("SELECT key,value FROM metadata"))
        return values, db
    except Exception:
        db.close()
        raise


def verify(root: Path, *, expected_producer_commit: str | None = None) -> dict:
    root = Path(root).resolve()
    folder = root / "data/search/datascrip"
    original = root / "data/input/datascrip/datascrip.zip"
    body = folder / "source_body.db"
    semantic = folder / "source_semantic.db"
    manifest_path = folder / "source_semantic_manifest.json"
    for file in (original, body, semantic, manifest_path):
        if not file.is_file():
            raise FileNotFoundError(f"Missing original source or index artifact: {file.name}")
    receipt = json.loads(manifest_path.read_text(encoding="utf-8"))
    if receipt.get("status") != "FULL_DATASCRIP_SEMANTIC_INDEX_VERIFIED":
        raise ValueError("Producer did not complete the full semantic index")
    if receipt.get("company") != "datascrip":
        raise ValueError("Artifact belongs to the wrong NAV company")
    if receipt.get("model") != MODEL or receipt.get("model_revision") != REVISION:
        raise ValueError("Model ID or pinned revision mismatch")
    producer = receipt.get("workflow_commit_sha")
    if not isinstance(producer, str) or not HEX40.fullmatch(producer):
        raise ValueError("Missing immutable producer commit SHA")
    if expected_producer_commit is not None and expected_producer_commit != producer:
        raise ValueError("Downloaded artifact was produced from another commit")
    digest_checks = {
        "original_source_zip_sha256": original,
        "source_body_index_sha256": body,
        "semantic_index_sha256": semantic,
    }
    for key, path in digest_checks.items():
        expected = receipt.get(key)
        if not isinstance(expected, str) or not HEX64.fullmatch(expected):
            raise ValueError(f"Missing or malformed {key}")
        if _hash(path) != expected:
            raise ValueError(f"{key} mismatch: reject stale or tampered index")
    bmeta, bdb = _metadata(body)
    smeta, sdb = _metadata(semantic)
    try:
        if bmeta.get("schema") != EXPECTED_BODY_SCHEMA:
            raise ValueError("Original-source FTS schema mismatch")
        if smeta.get("schema") != EXPECTED_SEMANTIC_SCHEMA:
            raise ValueError("Multilingual vector schema mismatch")
        if bmeta.get("source_sha256") != receipt["original_source_zip_sha256"]:
            raise ValueError("Original archive identity differs from FTS metadata")
        if smeta.get("source_sha256") != receipt["original_source_zip_sha256"]:
            raise ValueError("Original archive identity differs from vectors metadata")
        if (smeta.get("body_index_sha256") != receipt["source_body_index_sha256"]
                or smeta.get("source_body_schema") != EXPECTED_BODY_SCHEMA):
            raise ValueError("Semantic index references a different lexical generation")
        if smeta.get("model") != MODEL or smeta.get("model_revision") != REVISION:
            raise ValueError("SQLite vector metadata model differs from producer receipt")
        units = int(bmeta["unit_count"])
        if (units <= 0 or int(receipt["units_in_original_fts"]) != units
                or int(receipt["units_in_semantic_index"]) != units
                or int(smeta["unit_count"]) != units):
            raise ValueError("Some original NAV units are missing from the semantic index")
        if int(bdb.execute("SELECT COUNT(*) FROM units").fetchone()[0]) != units:
            raise ValueError("Original FTS unit count mismatch")
        count, distinct, invalid = sdb.execute(
            "SELECT COUNT(*), COUNT(DISTINCT unit_id), "
            "SUM(CASE WHEN length(embedding)<>? THEN 1 ELSE 0 END) "
            "FROM vectors",
            (4 * 384,),
        ).fetchone()
        if (count != int(receipt["vectors"]) or count != int(smeta["vector_count"])
                or distinct != units or count < units or invalid):
            raise ValueError("Vector count, coverage or embedding length mismatch")
        if int(smeta["dimension"]) != 384 or int(receipt["embedding_dimensions"]) != 384:
            raise ValueError("Embedding model dimension mismatch")
        if (int(receipt["truncated_source_units"]) != int(smeta["truncated_units"])
                or not 0 <= int(smeta["truncated_units"]) <= units):
            raise ValueError("Truncated source-unit provenance mismatch")
        if (receipt["sqlite_integrity_check"] != "ok"
                or receipt["semantic_query_status"] != "ready"):
            raise ValueError("Producer has not verified its own semantic query")
    finally:
        bdb.close()
        sdb.close()
    return {
        "status": "VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX",
        "unit_count": units, "vector_count": count,
        "source_sha256": receipt["original_source_zip_sha256"],
        "body_sha256": receipt["source_body_index_sha256"],
        "semantic_sha256": receipt["semantic_index_sha256"],
        "producer_commit": producer, "model_revision": REVISION,
        "truncated_units": int(receipt["truncated_source_units"]),
        "built_embeddings_during_verification": False,
        "source_answer_quality_verified": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--producer-commit", required=True)
    args = parser.parse_args()
    result = verify(args.root, expected_producer_commit=args.producer_commit)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()

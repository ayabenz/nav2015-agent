"""Build an isolated, complete NAV semantic generation with selective embedding.

Previous and current source roots must be immutable, independently staged
original-source generations. Never updates active Railway, sealed, or GHCR
pointers. Does not download a model: only the pinned local encoder is accepted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_semantic_index import (
    MODEL_ID, build_incremental_semantic_index, semantic_candidates,
    _load_encoder,
)
from verify_prebuilt_semantic import verify, MODEL, REVISION

_SHA40 = re.compile(r"^[a-f0-9]{40}$")


def digest(path: Path) -> str:
    with Path(path).open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def build(previous_root: Path, current_root: Path, *,
          producer_commit: str, encoder=None, verify_query=True) -> dict:
    """Stage new FTS and semantic DB; return precise original-source receipt."""
    previous_root, current_root = previous_root.resolve(), current_root.resolve()
    if previous_root == current_root or not _SHA40.fullmatch(producer_commit):
        raise ValueError("P11 requires distinct immutable roots and a pinned producer commit")
    # Previous semantic evidence is independently verified, including source,
    # body index, vector model SHA, row counts and source coverage.
    previous = verify(previous_root)
    old_folder = previous_root / "data/search/datascrip"
    folder = current_root / "data/search/datascrip"
    archive = current_root / "data/input/datascrip/datascrip.zip"
    if not archive.is_file():
        raise ValueError("Missing new original NAV ZIP")
    if folder.exists() and any(folder.iterdir()):
        raise ValueError("P11 target evidence folder must start empty")
    folder.mkdir(parents=True, exist_ok=True)
    body = folder / "source_body.db"
    semantic = folder / "source_semantic.db"
    manifest = folder / "source_semantic_manifest.json"
    try:
        # Full FTS extraction is source-backed and avoids inference of omitted
        # object/source line offsets. Expensive *embedding* work is incremental.
        fts = build_source_body_index(archive, body)
        if not fts["unit_count"]:
            raise ValueError("No NAV source units in proposed generation")
        if encoder is None:
            encoder = _load_encoder(REVISION)
        delta = build_incremental_semantic_index(
            old_folder / "source_body.db",
            old_folder / "source_semantic.db",
            body, semantic, encoder=encoder, model_revision=REVISION,
        )
        with sqlite3.connect(semantic) as db:
            count, distinct = db.execute(
                "SELECT COUNT(*),COUNT(DISTINCT unit_id) FROM vectors"
            ).fetchone()
            if count != delta["indexed_vectors"] or distinct != fts["unit_count"]:
                raise ValueError("Incremental semantic vectors are incomplete")
        if verify_query:
            # A smoke test must discover its probe from the current *actual*
            # source, never from a hardcoded business question or object ID.
            with sqlite3.connect(body) as db:
                discovered = db.execute(
                    "SELECT object_type,object_id,procedure "
                    "FROM units WHERE trim(procedure)<>'' ORDER BY id LIMIT 1"
                ).fetchone()
            if not discovered:
                raise ValueError("No discoverable original NAV procedure for semantic smoke test")
            probe = " ".join(str(part) for part in discovered if part is not None)
            query = semantic_candidates(
                "datascrip", probe,
                str(current_root / "data"),
                source_sha256=delta["source_sha256"], encoder=encoder, limit=10,
            )
            if query.get("status") != "ready" or not query.get("candidates"):
                raise ValueError("New NAV semantic index cannot answer bounded source query")
            query_count = len(query["candidates"])
        else:
            query_count = 0
        record = {
            "status": "FULL_DATASCRIP_SEMANTIC_INDEX_VERIFIED",
            "company": "datascrip",
            "original_source_zip_sha256": digest(archive),
            "source_sha256": delta["source_sha256"],
            "source_body_index_sha256": digest(body),
            "semantic_index_sha256": digest(semantic),
            "model": MODEL,
            "model_revision": REVISION,
            "units_in_original_fts": fts["unit_count"],
            "units_in_semantic_index": delta["indexed_units"],
            "vectors": delta["indexed_vectors"],
            "truncated_source_units": delta["truncated_units"],
            "embedding_dimensions": delta["dimension"],
            "sqlite_integrity_check": "ok",
            "semantic_query_status": "ready" if verify_query else "not_run",
            "semantic_query_result_count": query_count,
            "body_index_bytes": body.stat().st_size,
            "semantic_index_bytes": semantic.stat().st_size,
            "workflow_commit_sha": producer_commit,
            "semantic_is_business_answer_proof": False,
            "runtime_execution_verified": False,
            "incremental": {
                "mode": "full_source_fts_incremental_pinned_semantic_embeddings",
                "previous_original_source_zip_sha256": previous["source_sha256"],
                "reused_units": delta["reused_units"],
                "reencoded_units": delta["reencoded_units"],
                "activation_authorized": False,
            },
        }
        manifest.write_text(
            json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        if verify_query:
            verified = verify(current_root, expected_producer_commit=producer_commit)
            if (verified["source_sha256"] != record["source_sha256"]
                    or verified["unit_count"] != fts["unit_count"]):
                raise ValueError("Complete semantic producer failed independent consumer")
        return record
    except BaseException:
        for file in (manifest, semantic, body):
            file.unlink(missing_ok=True)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous-root", type=Path, required=True)
    parser.add_argument("--current-root", type=Path, required=True)
    parser.add_argument("--producer-commit",
                        default=os.environ.get("GITHUB_SHA", ""))
    args = parser.parse_args()
    result = build(args.previous_root, args.current_root,
                   producer_commit=args.producer_commit)
    print("NAV_P11_INCREMENTAL_SEMANTIC_SOURCE_BOUND",
          result["source_sha256"],
          "reused", result["incremental"]["reused_units"],
          "reencoded", result["incremental"]["reencoded_units"],
          "activation_authorized=false")


if __name__ == "__main__":
    main()

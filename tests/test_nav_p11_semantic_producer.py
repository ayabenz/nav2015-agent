"""P11 isolated source-to-complete semantic generation producer integration."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import zipfile
from pathlib import Path

import pytest

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_semantic_index import build_semantic_index
from build_nav_incremental_semantic import build as build_delta, digest
from verify_prebuilt_semantic import verify, MODEL, REVISION

PRODUCER_SHA = "e" * 40


def codeunit(oid, number):
    return (
        f"OBJECT Codeunit {oid} Universal Posting\n"
        "{\n  CODE\n  {\n"
        "    PROCEDURE ValidateQuantity()\n    BEGIN\n"
        f'      IF Rec."Qty" <> 0 THEN Rec.VALIDATE("Qty",{number});\n'
        "    END;\n  }\n}\n"
    )


class Encoder:
    def __init__(self):
        self.count = 0

    def encode(self, texts, **kwargs):
        self.count += len(texts)
        return [[float(1 + hashbyte / 255)
                 for hashbyte in (hashlib.sha256(text.encode()).digest() * 12)]
                for text in texts]


def prepare(root: Path, values: tuple[int, ...]):
    archive = root / "data/input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    with zipfile.ZipFile(archive, "w") as target:
        target.writestr("all-objects.txt", "".join(
            codeunit(60000 + index, value) for index, value in enumerate(values)
        ))
    return archive


def previous_generation(root: Path):
    archive = root / "data/input/datascrip/datascrip.zip"
    body = root / "data/search/datascrip/source_body.db"
    source_receipt = build_source_body_index(archive, body)
    assert source_receipt["unit_count"] > 0, "Original NAV fixture contains no parsed procedures"
    semantic = body.with_name("source_semantic.db")
    encoder = Encoder()
    output = build_semantic_index(
        body, semantic, encoder=encoder, model_revision=REVISION
    )
    manifest = {
        "status": "FULL_DATASCRIP_SEMANTIC_INDEX_VERIFIED",
        "company": "datascrip", "model": MODEL, "model_revision": REVISION,
        "workflow_commit_sha": PRODUCER_SHA,
        "original_source_zip_sha256": digest(archive),
        "source_body_index_sha256": digest(body),
        "semantic_index_sha256": digest(semantic),
        "units_in_original_fts": output["indexed_units"],
        "units_in_semantic_index": output["indexed_units"],
        "vectors": output["indexed_vectors"],
        "truncated_source_units": output["truncated_units"],
        "embedding_dimensions": 384,
        "sqlite_integrity_check": "ok",
        "semantic_query_status": "ready",
    }
    body.with_name("source_semantic_manifest.json").write_text(json.dumps(manifest))
    verify(root)
    return body, semantic


def content(path: Path):
    with sqlite3.connect(path) as db:
        return db.execute(
            "SELECT unit_id,chunk_index,embedding FROM vectors "
            "ORDER BY unit_id,chunk_index"
        ).fetchall()


def test_incremental_complete_semantic_consumer_and_independent_full_parity(tmp_path, monkeypatch):
    prior_root = tmp_path / "previous"
    current_root = tmp_path / "current"
    prepare(prior_root, (11, 13))
    prepare(current_root, (11, 89))
    old_body, old_semantic = previous_generation(prior_root)
    import build_nav_incremental_semantic as producer
    original_query = producer.semantic_candidates
    query_probes = []
    def observe_query(company, query, *args, **kwargs):
        query_probes.append(query)
        return original_query(company, query, *args, **kwargs)
    monkeypatch.setattr(producer, "semantic_candidates", observe_query)
    encoder = Encoder()
    receipt = build_delta(
        prior_root, current_root,
        producer_commit=PRODUCER_SHA, encoder=encoder
    )
    new_body_path = current_root / "data/search/datascrip/source_body.db"
    with sqlite3.connect(new_body_path) as db:
        source_probe = db.execute(
            "SELECT object_type,object_id,procedure FROM units "
            "WHERE trim(procedure)<>'' ORDER BY id LIMIT 1"
        ).fetchone()
    assert query_probes == [" ".join(str(x) for x in source_probe if x is not None)]
    assert receipt["incremental"]["reused_units"] == 1
    assert receipt["incremental"]["reencoded_units"] == 1
    assert encoder.count == 2  # one changed C/AL procedure + query validation
    assert receipt["semantic_is_business_answer_proof"] is False
    assert verify(current_root)["source_sha256"] == receipt["source_sha256"]
    new_body = current_root / "data/search/datascrip/source_body.db"
    full = new_body.with_name("independently-full.db")
    full_encoder = Encoder()
    build_semantic_index(
        new_body, full, encoder=full_encoder, model_revision=REVISION
    )
    assert content(full) == content(new_body.with_name("source_semantic.db"))
    assert full_encoder.count == 2


def test_corrupt_prior_source_refuses_without_partial_current_generation(tmp_path):
    previous_root = tmp_path / "previous"
    current_root = tmp_path / "current"
    archive = prepare(previous_root, (11, 13))
    prepare(current_root, (11, 14))
    previous_generation(previous_root)
    with zipfile.ZipFile(archive, "a") as target:
        target.writestr("bad.txt", codeunit(60300, 123))
    with pytest.raises(ValueError, match="mismatch"):
        build_delta(previous_root, current_root,
                    producer_commit=PRODUCER_SHA, encoder=Encoder())
    assert not (current_root / "data/search/datascrip/source_semantic.db").exists()


def test_existing_target_generation_cannot_be_overwritten(tmp_path):
    previous_root = tmp_path / "previous"
    current_root = tmp_path / "current"
    prepare(previous_root, (11, 13))
    prepare(current_root, (11, 14))
    previous_generation(previous_root)
    folder = current_root / "data/search/datascrip"
    folder.mkdir(parents=True)
    (folder / "other.db").write_bytes(b"must preserve")
    with pytest.raises(ValueError, match="must start empty"):
        build_delta(previous_root, current_root,
                    producer_commit=PRODUCER_SHA, encoder=Encoder())
    assert (folder / "other.db").read_bytes() == b"must preserve"

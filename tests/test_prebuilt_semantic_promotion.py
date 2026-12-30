"""Read-only exact producer promotion; no model or embeddings required."""
import hashlib
import json
from pathlib import Path
import sqlite3
import struct

import pytest

from scripts.workflows.verify_prebuilt_semantic import verify, MODEL, REVISION


def digest(file: Path) -> str:
    return hashlib.sha256(file.read_bytes()).hexdigest()


def fixture(tmp_path):
    folder = tmp_path / "data/search/datascrip"
    folder.mkdir(parents=True)
    source = tmp_path / "data/input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"independent-small-source-for-provenance")
    body, semantic = folder / "source_body.db", folder / "source_semantic.db"
    sha = digest(source)
    with sqlite3.connect(body) as db:
        db.execute("CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT)")
        db.executemany("INSERT INTO metadata VALUES (?,?)", [
            ("schema", "nav-source-body-fts-v4"),
            ("source_sha256", sha), ("unit_count", "2")])
        db.execute("CREATE TABLE units(id INTEGER PRIMARY KEY)")
        db.executemany("INSERT INTO units VALUES (?)", [(1,), (2,)])
    body_sha = digest(body)
    with sqlite3.connect(semantic) as db:
        db.execute("CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT)")
        db.executemany("INSERT INTO metadata VALUES (?,?)", [
            ("schema", "nav-source-semantic-v3"), ("source_sha256", sha),
            ("body_index_sha256", body_sha),
            ("source_body_schema", "nav-source-body-fts-v4"),
            ("model", MODEL), ("model_revision", REVISION),
            ("unit_count", "2"), ("vector_count", "2"),
            ("dimension", "384"), ("truncated_units", "0")])
        db.execute("CREATE TABLE vectors(unit_id INTEGER, chunk_index INTEGER, embedding BLOB)")
        db.executemany("INSERT INTO vectors VALUES (?,?,?)", [
            (1, 0, struct.pack("<384f", *([0.1] * 384))),
            (2, 0, struct.pack("<384f", *([0.2] * 384)))])
    producer = "a" * 40
    receipt = {
        "status": "FULL_DATASCRIP_SEMANTIC_INDEX_VERIFIED",
        "company": "datascrip", "workflow_commit_sha": producer,
        "model": MODEL, "model_revision": REVISION,
        "original_source_zip_sha256": sha,
        "source_body_index_sha256": digest(body),
        "semantic_index_sha256": digest(semantic),
        "units_in_original_fts": 2, "units_in_semantic_index": 2,
        "vectors": 2, "truncated_source_units": 0,
        "embedding_dimensions": 384,
        "sqlite_integrity_check": "ok",
        "semantic_query_status": "ready"}
    path = folder / "source_semantic_manifest.json"
    path.write_text(json.dumps(receipt))
    return source, body, semantic, path, producer


def test_verified_artifact_can_be_promoted_without_embedding(tmp_path):
    *files, producer = fixture(tmp_path)
    result = verify(tmp_path, expected_producer_commit=producer)
    assert result["status"] == "VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX"
    assert result["unit_count"] == 2
    assert result["built_embeddings_during_verification"] is False
    assert result["source_answer_quality_verified"] is False


@pytest.mark.parametrize("changed", ["original", "body", "semantic"])
def test_tampered_source_or_either_index_fails_closed(tmp_path, changed):
    source, body, semantic, manifest, producer = fixture(tmp_path)
    target = {"original": source, "body": body, "semantic": semantic}[changed]
    target.write_bytes(target.read_bytes() + b"extra")
    with pytest.raises(ValueError, match="mismatch"):
        verify(tmp_path, expected_producer_commit=producer)


def test_wrong_producer_or_partial_coverage_is_rejected(tmp_path):
    source, body, semantic, manifest, producer = fixture(tmp_path)
    with pytest.raises(ValueError, match="another commit"):
        verify(tmp_path, expected_producer_commit="b" * 40)
    receipt = json.loads(manifest.read_text())
    receipt["units_in_semantic_index"] = 1
    manifest.write_text(json.dumps(receipt))
    with pytest.raises(ValueError, match="missing"):
        verify(tmp_path, expected_producer_commit=producer)


def test_semantic_build_is_separate_from_deployment_dockerfile():
    contents = Path("Dockerfile.semantic.prebuilt").read_text()
    assert "verify_prebuilt_semantic.py" in contents
    assert "aq_build_full_datascrip_semantic.py" not in contents
    assert "build_source_body_index" not in contents
    assert "COPY .cache/huggingface/" in contents
    workflow = Path(".github/workflows/aq-promote-prebuilt-semantic-staging.yml").read_text()
    assert "GHCR_PRIVATE_PUSH_TOKEN" in workflow
    assert "visibility" in workflow and "private" in workflow
    assert "SOURCE_ARTIFACT_RUN" in workflow
    assert "production" not in workflow.lower() or "production_deployed" in workflow.lower()


def test_deploy_only_reuses_existing_private_digest_and_never_rebuilds():
    workflow = Path(".github/workflows/aq-deploy-existing-semantic-image-staging.yml").read_text()
    assert "52643209700" in workflow
    assert "actions/download-artifact@v4" in workflow
    assert "private_registry_verified" in workflow
    assert "aq-semantic-private-image-receipt-" in workflow
    assert "source connect" in workflow and "--image" in workflow
    assert 'env -u RAILWAY_TOKEN railway service source connect' in workflow
    assert "--environment \"$RAILWAY_STAGING_ENVIRONMENT_ID\"" in workflow
    assert "--service \"$RAILWAY_STAGING_SERVICE_ID\"" in workflow
    assert "RAILWAY_API_TOKEN" in workflow and "secrets.RAILWAY_API_TOKEN" in workflow
    assert "secrets.RAILWAY_STAGING_TOKEN" in workflow
    assert "aq_verify_remote_semantic.py" in workflow
    for forbidden in (
        "docker/build-push-action",
        "aq_build_full_datascrip_semantic.py",
        "docker buildx build",
        "snapshot_download",
        "create_service",
    ):
        assert forbidden not in workflow


def test_source_update_in_original_promotion_requires_separate_authorization():
    workflow = Path(".github/workflows/aq-promote-prebuilt-semantic-staging.yml").read_text()
    marker = "      - name: Deploy only digest-pinned PRIVATE image to Railway staging"
    update = workflow[workflow.index(marker):]
    assert "RAILWAY_API_TOKEN" in update
    assert "env -u RAILWAY_TOKEN railway service source connect" in update
    assert "secrets.RAILWAY_STAGING_TOKEN" not in update.split("      - uses: actions/setup-python@v5")[0]
    assert "PRIVATE image" in update or "PRIVATE_IMAGE" in update

def test_deploy_receipt_differentiates_image_build_from_source_producer_run():
    workflow = Path(".github/workflows/aq-deploy-existing-semantic-image-staging.yml").read_text()
    assert "BUILD_RUN_ID: '52643209700'" in workflow
    assert "SOURCE_ARTIFACT_RUN: '52636543083'" in workflow
    assert "v['producer_run']==int(os.environ['SOURCE_ARTIFACT_RUN'])" in workflow
    assert "v['producer_run']==int(os.environ['BUILD_RUN_ID'])" not in workflow


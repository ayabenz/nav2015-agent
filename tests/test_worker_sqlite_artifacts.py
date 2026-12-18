"""Focused immutable Worker SQLite artifact download contract without GitHub API access."""
from __future__ import annotations
import hashlib
import io
import json
from pathlib import Path
import zipfile

import pytest

from scripts.workflows import download_worker_sqlite_artifacts as sqlite_dl


def zipped(name: str, data: bytes) -> bytes:
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(name, data)
    return stream.getvalue()


def worker_artifact(slug: str, *, modified: bool = False):
    db = b"SQLite format 3\x00" + bytes(96)
    sha = hashlib.sha256(db).hexdigest()
    receipt = {
        "schema": "nav-sqlite-canonical-reuse-v1",
        "candidate_id": slug,
        "source_commit_sha": "f" * 40,
        "sqlite_sha256": "a" * 64 if modified else sha,
    }
    members = {
        f"{slug}/{slug.lower()}-complete.sqlite": db,
        f"{slug}/complete-canonical-report.json": json.dumps({"candidate_id":slug}).encode(),
        f"{slug}/sqlite-reuse-receipt.json": json.dumps(receipt).encode(),
    }
    inner = io.BytesIO()
    with zipfile.ZipFile(inner, "w", zipfile.ZIP_DEFLATED) as archive:
        for key,value in members.items():
            archive.writestr(key,value)
    bundle = inner.getvalue()
    outer = zipped(f"{slug}-sqlite.zip",bundle)
    return outer,hashlib.sha256(outer).hexdigest(),hashlib.sha256(bundle).hexdigest()


def test_worker_sqlite_artifact_can_be_reused_and_digest_attested(tmp_path: Path, monkeypatch):
    outer, outer_sha, bundle_sha = worker_artifact("Codeunit_80")
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    artifact={"id":11,"name":"candidate-sqlite-Codeunit_80","digest":"sha256:"+outer_sha}
    report=sqlite_dl.unpack_one("Codeunit 80",artifact,bundle_sha,tmp_path)
    assert report["candidate_id"]=="Codeunit 80"
    assert report["bundle_sha256"]==bundle_sha
    assert (tmp_path/"Codeunit_80"/"codeunit_80-complete.sqlite").exists()


def test_worker_sqlite_artifact_rejects_corrupt_receipt(tmp_path: Path, monkeypatch):
    outer, outer_sha, bundle_sha=worker_artifact("Codeunit_80",modified=True)
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    with pytest.raises(ValueError,match="sqlite payload hash mismatch"):
        sqlite_dl.unpack_one("Codeunit 80",{"id":2,"name":"candidate-sqlite-Codeunit_80","digest":"sha256:"+outer_sha},bundle_sha,tmp_path)
    assert not (tmp_path/"Codeunit_80").exists()


def test_worker_sqlite_artifact_rejects_wrong_generation_bundle(tmp_path: Path, monkeypatch):
    outer,outer_sha,_=worker_artifact("Codeunit_80")
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    with pytest.raises(ValueError,match="bundle digest mismatch"):
        sqlite_dl.unpack_one("Codeunit 80",{"id":3,"name":"candidate-sqlite-Codeunit_80","digest":"sha256:"+outer_sha},"0"*64,tmp_path)

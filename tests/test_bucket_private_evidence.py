"""Source-neutral fail-closed contracts for Railway private S3 evidence loading."""
from __future__ import annotations
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import sys
import zipfile

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/workflows"))
import load_bucket_evidence as adapter


def _archive(path: Path, *, malicious=None, no_native=False):
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for item in adapter.REQUIRED:
            if item.endswith("depgraph.db"):
                tmp = path.parent / "graph.db"
                with sqlite3.connect(tmp) as db:
                    db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT)")
                data = tmp.read_bytes()
            elif item.endswith("depgraph_manifest.json"):
                continue
            elif item.endswith("datascrip.zip"):
                data = b"test-original-nav-source-fixture"
            else:
                data = b"{}"
            bundle.writestr(item, data)
        graph = path.parent / "graph.db"
        hash_graph = hashlib.sha256(graph.read_bytes()).hexdigest()
        hash_source = hashlib.sha256(b"test-original-nav-source-fixture").hexdigest()
        bundle.writestr("data/depgraph/datascrip/depgraph_manifest.json", json.dumps({
            "source_zip_sha256": hash_source, "graph_sha256": hash_graph,
        }))
        if not no_native:
            bundle.writestr("knowledge/native-candidates/catalog.sqlite", b"catalog")
            bundle.writestr("knowledge/native-candidates/candidates/Codeunit1.sqlite", b"candidate")
        if malicious:
            bundle.writestr(malicious, b"hidden")
    return hash_source


def test_sealed_archive_keeps_native_sqlite_lazy_and_extracts_required_indexes(tmp_path):
    archive = tmp_path / "sealed-active.zip"
    _archive(archive)
    root = tmp_path / "private"
    root.mkdir()
    receipt = adapter._extract_sealed(archive, root)
    assert receipt["unpacked_bytes"] > 0
    assert all((root / file).is_file() for file in adapter.REQUIRED)
    assert not (root / "knowledge").exists(), "Native SQLite must remain ZIP-backed"
    assert not (root / "sealed-active.zip").exists(), "Test archive lives outside the root"


def test_private_archive_rejects_path_traversal(tmp_path):
    archive = tmp_path / "sealed-active.zip"
    _archive(archive, malicious="data/../unauthorized.sqlite")
    with pytest.raises(ValueError, match="Unsafe"):
        adapter._extract_sealed(archive, tmp_path / "private")
    assert not (tmp_path / "unauthorized.sqlite").exists()


def test_missing_native_candidate_is_not_accepted(tmp_path):
    archive = tmp_path / "sealed-active.zip"
    _archive(archive, no_native=True)
    with pytest.raises(ValueError, match="Native SQLite"):
        adapter._extract_sealed(archive, tmp_path / "private")


def test_partial_or_tampered_bucket_file_fails_before_activation(tmp_path):
    class FakeStream:
        def iter_chunks(self, chunk_size):
            yield b"verified-ish-but-wrong"
    class FakeBucket:
        def get_object(self, **kwargs):
            return {"Body": FakeStream()}
    dest = tmp_path / "private.db"
    with pytest.raises(ValueError, match="SHA-256"):
        adapter._download(FakeBucket(), "private", "nav2015/generations/one/source_body.db",
                          dest, hashlib.sha256(b"other-content").hexdigest(), len(b"verified-ish-but-wrong"))
    assert not dest.exists()
    assert not (tmp_path / "private.db.partial").exists()


def test_mutable_or_escaping_bucket_key_is_rejected(tmp_path):
    class NoNetwork:
        def get_object(self, **kwargs):
            raise AssertionError("Unsafe key must fail before network IO")
    for key in ("nav2015/active.json", "nav2015/generations/../private.db",
                "not-nav/other.db"):
        with pytest.raises(ValueError, match="Unsafe"):
            adapter._download(NoNetwork(), "private", key, tmp_path / "value",
                              "0" * 64, 1)


def test_public_build_allowlist_includes_only_runtime_loader():
    from prepare_public_mcp_context import ALLOWED_RUNTIME
    assert "scripts/workflows/load_bucket_evidence.py" in ALLOWED_RUNTIME
    text = Path("Dockerfile.public.onnx").read_text()
    assert "load_bucket_evidence.py" in text
    assert '"boto3==1.35.99"' in text
    assert "COPY data/" not in text and "COPY knowledge/" not in text

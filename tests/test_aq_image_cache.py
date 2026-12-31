"""Focused generic contracts for immutable, encrypted AQ Docker image reuse."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess

import pytest

from scripts.workflows.aq_image_cache import (
    decrypt_file, encrypt_file, image_fingerprint,
)


def _git(repo: Path, *args: str):
    return subprocess.run(["git", *args], cwd=repo, check=True,
                          capture_output=True, text=True)


def test_image_fingerprint_excludes_test_and_trigger_only_commits(tmp_path):
    repo = tmp_path
    _git(repo, "init")
    tracked = {
        "Dockerfile": "FROM scratch\n",
        ".dockerignore": "tests/\n",
        "pyproject.toml": "[project]\nname='example'\n",
        "src/engine.py": "VALUE = 1\n",
        "scripts/workflows/aq_isolated_authenticated_smoke.py": "print(1)\n",
        "tests/test_aq_image_cache.py": "test-only\n",
        ".github/manual-triggers/aq-source-e2e.trigger": "first\n",
        ".github/workflows/answer-quality-isolated-e2e.yml": "on: workflow_dispatch\n",
        "data/input/datascrip/datascrip.zip": "synthetic source fixture\n",
        "reports/example.json": "{}\n",
    }
    for path, data in tracked.items():
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(data)
    _git(repo, "add", ".")
    baseline = image_fingerprint(repo)
    for name in ("tests/test_aq_image_cache.py",
                 "scripts/workflows/aq_isolated_authenticated_smoke.py",
                 ".github/manual-triggers/aq-source-e2e.trigger"):
        (repo / name).write_text("changed\n")
    _git(repo, "add", ".")
    assert image_fingerprint(repo) == baseline
    (repo / "src/engine.py").write_text("VALUE = 2\n")
    _git(repo, "add", ".")
    assert image_fingerprint(repo) != baseline
    changed = image_fingerprint(repo)
    (repo / "data/input/datascrip/datascrip.zip").write_text("updated source\n")
    _git(repo, "add", ".")
    assert image_fingerprint(repo) != changed


def test_encrypted_cache_round_trip_and_authenticated_rejection(tmp_path, monkeypatch):
    pytest.importorskip("cryptography")
    monkeypatch.setenv("AQ_IMAGE_CACHE_KEY", "a" * 64)
    source, sealed, restored = (
        tmp_path / "image.tar", tmp_path / "image.enc", tmp_path / "restored.tar")
    source.write_bytes(os.urandom(1024 * 1024 + 11))
    encrypt_file(source, sealed)
    assert source.read_bytes() not in sealed.read_bytes()
    decrypt_file(sealed, restored)
    assert restored.read_bytes() == source.read_bytes()
    tampered = bytearray(sealed.read_bytes())
    tampered[len(tampered) // 2] ^= 1
    sealed.write_bytes(tampered)
    restored.unlink()
    from cryptography.exceptions import InvalidTag
    with pytest.raises(InvalidTag):
        decrypt_file(sealed, restored)
    assert not restored.exists()


def test_reuse_requires_a_real_repository_secret(tmp_path, monkeypatch):
    monkeypatch.delenv("AQ_IMAGE_CACHE_KEY", raising=False)
    with pytest.raises(ValueError, match="AQ_IMAGE_CACHE_KEY"):
        encrypt_file(tmp_path / "missing.tar", tmp_path / "cache.enc")

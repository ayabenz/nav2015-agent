"""Fail-closed source commit identity in checkout and Docker build contexts."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts' / 'workflows'))
from knowledge_lifecycle import source_commit_identity


def test_explicit_build_commit_identity(monkeypatch, tmp_path):
    sha = 'a' * 40
    monkeypatch.setenv('NAV_SOURCE_COMMIT_SHA', sha)
    assert source_commit_identity(tmp_path) == sha


@pytest.mark.parametrize('sha', ['bad', 'A' * 40, 'g' * 40, 'a' * 39])
def test_invalid_build_commit_fails_closed(monkeypatch, tmp_path, sha):
    monkeypatch.setenv('NAV_SOURCE_COMMIT_SHA', sha)
    with pytest.raises(ValueError, match='invalid build source commit'):
        source_commit_identity(tmp_path)


def test_missing_git_and_commit_fails_closed(monkeypatch, tmp_path):
    monkeypatch.delenv('NAV_SOURCE_COMMIT_SHA', raising=False)
    def missing(*args, **kwargs):
        raise FileNotFoundError('git')
    monkeypatch.setattr(subprocess, 'check_output', missing)
    with pytest.raises(ValueError, match='source commit SHA unavailable'):
        source_commit_identity(tmp_path)

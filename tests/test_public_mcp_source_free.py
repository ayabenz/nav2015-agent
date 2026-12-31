"""Public MCP release must never carry proprietary NAV evidence."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest


def _import_script(name: str):
    scripts = Path("scripts/workflows").resolve()
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    path = scripts / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


def test_public_build_context_includes_application_only(tmp_path):
    context = _import_script("prepare_public_mcp_context")
    repo = tmp_path / "repository"
    repo.mkdir()
    (repo / "pyproject.toml").write_text("[project]\nname='clean'\n")
    (repo / "Dockerfile.public").write_text("FROM scratch\n")
    (repo / "Dockerfile.public.onnx").write_text("FROM scratch\n")
    src = repo / "src/nav_ai"
    src.mkdir(parents=True)
    (src / "mcp_http.py").write_text("value = 'public application'\n")
    script = repo / "scripts/workflows"
    script.mkdir(parents=True)
    for name in ("start_public_mcp.py", "verify_prebuilt_semantic.py", "load_bucket_evidence.py"):
        (script / name).write_text("pass\n")
    (repo / "data/input/datascrip").mkdir(parents=True)
    (repo / "data/input/datascrip/datascrip.zip").write_bytes(b"PROPRIETARY")
    (repo / "data/search/datascrip").mkdir(parents=True)
    (repo / "data/search/datascrip/source_semantic.db").write_bytes(b"SECRET_VECTOR")
    (repo / "reports").mkdir()
    (repo / "reports/secret.txt").write_text("SECRET_BPR")
    result = context.make_context(repo, tmp_path / "public")
    assert result["status"] == "SOURCE_FREE_CONTEXT_VERIFIED"
    assert result["source_archive_included"] is False
    assert result["sqlite_included"] is False
    assert not (tmp_path / "public/data").exists()
    assert not (tmp_path / "public/reports").exists()
    assert b"PROPRIETARY" not in b"".join(p.read_bytes() for p in
        (tmp_path / "public").rglob("*") if p.is_file())


def test_public_context_rejects_extra_application_binary(tmp_path):
    context = _import_script("prepare_public_mcp_context")
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "pyproject.toml").write_text("ok")
    (repo / "Dockerfile.public").write_text("FROM scratch")
    (repo / "Dockerfile.public.onnx").write_text("FROM scratch")
    scr = repo / "scripts/workflows"
    scr.mkdir(parents=True)
    for name in ("start_public_mcp.py", "verify_prebuilt_semantic.py", "load_bucket_evidence.py"):
        (scr / name).write_text("pass")
    src = repo / "src/nav_ai"
    src.mkdir(parents=True)
    (src / "mcp_http.py").write_text("ok")
    (src / "unsafe.sqlite").write_bytes(b"secret")
    with pytest.raises(ValueError, match="non-Python"):
        context.make_context(repo, tmp_path / "public")


def test_public_mcp_fails_closed_without_private_mount(tmp_path, monkeypatch):
    launcher = _import_script("start_public_mcp")
    monkeypatch.delenv("NAV_PRIVATE_EVIDENCE_ROOT", raising=False)
    with pytest.raises(RuntimeError, match="NAV_PRIVATE_EVIDENCE_ROOT"):
        launcher.prepare_private_evidence(tmp_path / "app")


def test_public_mcp_rejects_wrong_private_evidence_source(tmp_path, monkeypatch):
    launcher = _import_script("start_public_mcp")
    mount = tmp_path / "private"
    (mount / "data").mkdir(parents=True)
    app = tmp_path / "app"
    app.mkdir()
    monkeypatch.setenv("NAV_PRIVATE_EVIDENCE_ROOT", str(mount))
    def fail(*args, **kwargs):
        raise ValueError("Semantic source SHA does not match original NAV")
    monkeypatch.setattr(launcher, "verify", fail)
    with pytest.raises(ValueError, match="does not match"):
        launcher.prepare_private_evidence(app)
    assert not (app / "data").exists()


def test_public_mcp_binds_verified_private_data_not_image_bytes(tmp_path, monkeypatch):
    launcher = _import_script("start_public_mcp")
    mount = tmp_path / "private"
    private_data = mount / "data"
    private_data.mkdir(parents=True)
    app = tmp_path / "app"
    app.mkdir()
    monkeypatch.setenv("NAV_PRIVATE_EVIDENCE_ROOT", str(mount))
    monkeypatch.setattr(launcher, "verify", lambda root: {
        "status": "VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX",
        "unit_count": 39788, "vector_count": 63072,
        "source_sha256": "a" * 64, "model_revision": "pinned",
    })
    receipt = launcher.prepare_private_evidence(app)
    assert receipt["status"] == "PRIVATE_SOURCE_VERIFIED"
    assert (app / "data").is_symlink()
    assert (app / "data").resolve() == private_data.resolve()
    assert receipt["evidence_root"] == "private_volume"


def test_public_dockerfile_never_copies_proprietary_repositories():
    docker = Path("Dockerfile.public").read_text()
    assert "COPY src/" in docker
    assert "COPY data/" not in docker
    assert "COPY reports/" not in docker
    assert "COPY knowledge/" not in docker
    assert "COPY . ./" not in docker
    assert "build_source_body_index" not in docker
    assert "aq_build_full_datascrip_semantic" not in docker
    assert "start_public_mcp.py" in docker
    assert "HF_HUB_OFFLINE=1" in docker


def test_public_image_does_not_mutate_production_or_private_ghcr():
    workflow = Path(".github/workflows/aq-public-mcp-image.yml").read_text()
    assert "nav2015-agent-mcp-public" in workflow
    assert "nav2015-agent-mcp-private" not in workflow
    assert "railway service source connect" not in workflow
    assert "railway up" not in workflow
    assert "github.event.head_commit" not in workflow
    assert "SOURCE_FREE_CONTEXT_VERIFIED" in workflow
    assert "Dockerfile.public" in workflow

def test_public_context_ignores_only_generated_python_bytecode(tmp_path):
    context = _import_script("prepare_public_mcp_context")
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "pyproject.toml").write_text("ok")
    (repo / "Dockerfile.public").write_text("FROM scratch")
    (repo / "Dockerfile.public.onnx").write_text("FROM scratch")
    scripts = repo / "scripts/workflows"
    scripts.mkdir(parents=True)
    for name in ("start_public_mcp.py", "verify_prebuilt_semantic.py", "load_bucket_evidence.py"):
        (scripts / name).write_text("pass")
    app = repo / "src/nav_ai"
    app.mkdir(parents=True)
    (app / "mcp_http.py").write_text("value = 1")
    bytecode = app / "__pycache__"
    bytecode.mkdir()
    (bytecode / "mcp_http.cpython-311.pyc").write_bytes(b"generated")
    prepared = tmp_path / "app-only"
    result = context.make_context(repo, prepared)
    assert result["source_archive_included"] is False
    assert not (prepared / "src/nav_ai/__pycache__").exists()
    # An unknown file under __pycache__ is NOT granted a free pass.
    (bytecode / "secret.sqlite").write_bytes(b"private data")
    with pytest.raises(ValueError, match="non-Python"):
        context.make_context(repo, tmp_path / "second-context")


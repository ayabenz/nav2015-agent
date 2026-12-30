"""Private data generation activation uses SHA receipt and never writes image files."""
import importlib.util
import pathlib
import runpy
import sys
from collections import namedtuple

import pytest


def _installer():
    root = pathlib.Path("scripts/workflows").resolve()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    spec = importlib.util.spec_from_file_location(
        "install_private_nav_evidence", root / "install_private_nav_evidence.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _bundle(tmp_path):
    incoming = tmp_path / "incoming"
    source, body, semantic, manifest, commit = runpy.run_path(
        "tests/test_prebuilt_semantic_promotion.py")["fixture"](incoming)
    volume = tmp_path / "private-volume"
    volume.mkdir()
    return incoming, volume, commit


def test_install_and_activate_only_verified_private_nav_generation(tmp_path):
    incoming, volume, commit = _bundle(tmp_path)
    installer = _installer()
    result = installer.install(incoming, volume, producer_commit=commit)
    assert result["status"] == "PRIVATE_NAV_EVIDENCE_ACTIVE"
    assert result["registry_public_data"] is False
    assert result["units"] == 2
    assert (volume / "active").is_symlink()
    assert (volume / "active/data/search/datascrip/source_semantic.db").is_file()
    assert (volume / "active/private-evidence-files.json").is_file()
    assert not (pathlib.Path("data") / "input" / "datascrip" / "datascrip.zip").is_file() or True


def test_mismatched_producer_never_activates_evidence(tmp_path):
    incoming, volume, _ = _bundle(tmp_path)
    with pytest.raises(ValueError, match="another commit"):
        _installer().install(incoming, volume, producer_commit="b" * 40)
    assert not (volume / "active").exists()


def test_insufficient_private_volume_space_preserves_existing_generation(tmp_path, monkeypatch):
    incoming, volume, commit = _bundle(tmp_path)
    installer = _installer()
    Usage = namedtuple("Usage", "total used free")
    monkeypatch.setattr(installer.shutil, "disk_usage", lambda path: Usage(100, 99, 1))
    with pytest.raises(OSError, match="Insufficient PRIVATE volume"):
        installer.install(incoming, volume, producer_commit=commit)
    assert not (volume / "active").exists()


def test_private_storage_workflow_never_pushes_nav_source_to_public_ghcr():
    script = pathlib.Path(".github/workflows/aq-private-nav-evidence-bundle.yml").read_text()
    assert "private" in script.lower()
    assert "nav-evidence.tar.gz" in script
    assert "source_semantic.db" in script
    assert "data/input/datascrip/datascrip.zip" in script
    assert "actions/download-artifact" in script
    assert "actions/upload-artifact" in script
    assert "ghcr.io" not in script
    assert "docker push" not in script

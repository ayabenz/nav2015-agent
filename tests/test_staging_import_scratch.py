from pathlib import Path
import pytest
from nav_ai.staging_import import _transfer_dir


def test_transfer_scratch_is_not_on_persistent_volume(tmp_path, monkeypatch):
    volume=tmp_path/"volume"; volume.mkdir()
    scratch=tmp_path/"scratch"
    monkeypatch.setenv("NAV_STAGING_UPLOAD_SCRATCH", str(scratch))
    assert _transfer_dir(volume)==scratch
    assert scratch.is_dir()
    assert not scratch.is_relative_to(volume)


def test_transfer_scratch_cannot_be_on_volume(tmp_path, monkeypatch):
    volume=tmp_path/"volume"; volume.mkdir()
    monkeypatch.setenv("NAV_STAGING_UPLOAD_SCRATCH", str(volume/"incoming"))
    with pytest.raises(ValueError,match="must not reside"):
        _transfer_dir(volume)


def test_transfer_scratch_rejects_volume_root(tmp_path, monkeypatch):
    volume=tmp_path/"volume"; volume.mkdir()
    monkeypatch.setenv("NAV_STAGING_UPLOAD_SCRATCH", str(volume))
    with pytest.raises(ValueError):
        _transfer_dir(volume)



def test_matching_generation_receipts_are_stable_across_zip_metadata(tmp_path):
    import zipfile
    from nav_ai.staging_import import (
        RECEIPT_MEMBERS, _generation_receipt_digests, _uploaded_receipt_digests,
    )
    root = tmp_path / "generation"
    for i, member in enumerate(RECEIPT_MEMBERS):
        location = root / member
        location.parent.mkdir(parents=True, exist_ok=True)
        location.write_bytes(("receipt-" + str(i)).encode())
    archive = tmp_path / "transfer.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for member in RECEIPT_MEMBERS:
            zf.write(root / member, member)
    assert _generation_receipt_digests(root) == _uploaded_receipt_digests(archive)
    (root / RECEIPT_MEMBERS[0]).write_text("different-generation")
    assert _generation_receipt_digests(root) != _uploaded_receipt_digests(archive)

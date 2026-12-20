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



def test_persistent_cache_is_opt_in_and_fails_closed_on_missing_mount(tmp_path, monkeypatch):
    from nav_ai.staging_import import _archive_volume
    monkeypatch.delenv("NAV_STAGING_ARCHIVE_VOLUME", raising=False)
    assert _archive_volume() is None
    monkeypatch.setenv("NAV_STAGING_ARCHIVE_VOLUME", str(tmp_path / "absent"))
    with pytest.raises(ValueError, match="not_mounted"):
        _archive_volume()


def test_sealed_cache_idempotent_across_different_zip_timestamps(tmp_path, monkeypatch):
    import hashlib, json, zipfile
    from nav_ai.staging_import import (
        RECEIPT_MEMBERS, _persist_verified_archive, _archive_cache_receipt,
    )
    volume = tmp_path / "volume"; volume.mkdir()
    monkeypatch.setenv("NAV_STAGING_ARCHIVE_VOLUME", str(volume))
    files = {name: ("canonical-" + str(i)).encode()
             for i, name in enumerate(RECEIPT_MEMBERS)}
    bundles = []
    for index in (1, 2):
        zip_path = tmp_path / f"transfer-{index}.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for name, blob in files.items():
                member = zipfile.ZipInfo(name, date_time=(2025+index, 1, 1, 0, 0, 0))
                zf.writestr(member, blob)
        bundles.append(zip_path)
    digest1 = hashlib.sha256(bundles[0].read_bytes()).hexdigest()
    digest2 = hashlib.sha256(bundles[1].read_bytes()).hexdigest()
    assert digest1 != digest2
    assert _persist_verified_archive(bundles[0], digest1) == "sealed_archive_persisted"
    assert _persist_verified_archive(bundles[1], digest2) == "verified_existing_exact_generation"
    assert _archive_cache_receipt(volume)[1] == digest1
    assert (volume / "sealed-active.zip").read_bytes() == bundles[0].read_bytes()


def test_sealed_cache_never_replaces_different_generation(tmp_path, monkeypatch):
    import hashlib, zipfile
    from nav_ai.staging_import import RECEIPT_MEMBERS, _persist_verified_archive
    volume = tmp_path / "volume"; volume.mkdir()
    monkeypatch.setenv("NAV_STAGING_ARCHIVE_VOLUME", str(volume))
    for revision in ("a","b"):
        p = tmp_path / (revision+".zip")
        with zipfile.ZipFile(p,"w") as zf:
            for name in RECEIPT_MEMBERS:
                zf.writestr(name, revision)
        if revision == "a":
            assert _persist_verified_archive(p,hashlib.sha256(p.read_bytes()).hexdigest()) == "sealed_archive_persisted"
        else:
            with pytest.raises(ValueError,match="different_archive_generation"):
                _persist_verified_archive(p,hashlib.sha256(p.read_bytes()).hexdigest())



def test_streaming_expanded_archive_equivalence_ignores_zip_timestamps(tmp_path):
    import zipfile
    from nav_ai.staging_import import _expanded_archive_fingerprints
    paths=[]
    for y in (2024,2025):
        path=tmp_path / f"{y}.zip"
        with zipfile.ZipFile(path,"w") as zf:
            zf.writestr(zipfile.ZipInfo("data/a.txt",date_time=(y,1,1,0,0,0)),b"same")
        paths.append(path)
    assert paths[0].read_bytes() != paths[1].read_bytes()
    assert _expanded_archive_fingerprints(paths[0]) == _expanded_archive_fingerprints(paths[1])
    with zipfile.ZipFile(paths[1],"w") as zf:
        zf.writestr("data/a.txt",b"tampered")
    assert _expanded_archive_fingerprints(paths[0]) != _expanded_archive_fingerprints(paths[1])

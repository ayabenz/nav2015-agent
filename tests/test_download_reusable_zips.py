from __future__ import annotations

import hashlib
import io
import zipfile
import urllib.error
from email.message import Message

import pytest

from scripts.workflows import download_reusable_zips, inventory_utils
from scripts.workflows.download_reusable_zips import download_artifact_with_retry


def _http_error(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError(
        "https://api.github.com/repos/example/repo/actions/artifacts/123/zip",
        code,
        "Forbidden" if code == 403 else "Not Found",
        Message(),
        io.BytesIO(b"simulated response"),
    )


def test_download_artifact_with_retry_recovers_from_transient_403():
    calls = []
    delays = []

    def downloader(artifact_id: int) -> bytes:
        calls.append(artifact_id)
        if len(calls) < 3:
            raise _http_error(403)
        return b"candidate-zip"

    result = download_artifact_with_retry(
        123, downloader=downloader, sleep=delays.append, max_attempts=4
    )

    assert result == b"candidate-zip"
    assert calls == [123, 123, 123]
    assert delays == [2.0, 4.0]


def test_download_artifact_with_retry_does_not_retry_not_found():
    calls = []
    delays = []

    def downloader(artifact_id: int) -> bytes:
        calls.append(artifact_id)
        raise _http_error(404)

    with pytest.raises(urllib.error.HTTPError):
        download_artifact_with_retry(
            456, downloader=downloader, sleep=delays.append, max_attempts=6
        )

    assert calls == [456]
    assert delays == []


def test_download_artifact_with_retry_fails_after_bounded_attempts():
    calls = []
    delays = []

    def downloader(artifact_id: int) -> bytes:
        calls.append(artifact_id)
        raise _http_error(403)

    with pytest.raises(urllib.error.HTTPError):
        download_artifact_with_retry(
            789, downloader=downloader, sleep=delays.append, max_attempts=3
        )

    assert calls == [789, 789, 789]
    assert delays == [2.0, 4.0]



def test_download_one_reuses_verified_cached_candidate_zip(tmp_path, monkeypatch):
    candidate_zip = b"candidate-result-content"
    outer_buffer = io.BytesIO()
    with zipfile.ZipFile(outer_buffer, "w") as outer:
        outer.writestr("candidate-result.zip", candidate_zip)
    outer_payload = outer_buffer.getvalue()
    calls = []

    def downloader(artifact_id: int, **kwargs) -> bytes:
        calls.append(artifact_id)
        return outer_payload

    monkeypatch.setenv("NAV_ARTIFACT_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(download_reusable_zips, "download_artifact_with_retry", downloader)
    record = {
        "result_artifact_id": 9876,
        "result_artifact_name": "candidate-result-50000",
        "zip_size_bytes": len(candidate_zip),
        "zip_sha256": hashlib.sha256(candidate_zip).hexdigest(),
    }

    first = download_reusable_zips.download_one(("50000", record), tmp_path / "first")
    second = download_reusable_zips.download_one(("50000", record), tmp_path / "second")

    assert first == second == ("50000", len(candidate_zip))
    assert calls == [9876]
    assert (tmp_path / "second" / "50000" / "50000.zip").read_bytes() == candidate_zip



def test_manifest_download_uses_artifact_id_cache(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setenv("NAV_ARTIFACT_CACHE_DIR", str(tmp_path / "cache"))
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("candidate-manifest.json", "{}")
    manifest_artifact = buffer.getvalue()

    def downloader(artifact_id: int) -> bytes:
        calls.append(artifact_id)
        return manifest_artifact

    monkeypatch.setattr(inventory_utils, "_download_with_retry", downloader)
    first = inventory_utils.download_artifacts_parallel(
        [2468], artifact_sizes={2468: len(manifest_artifact)}
    )
    second = inventory_utils.download_artifacts_parallel(
        [2468], artifact_sizes={2468: len(manifest_artifact)}
    )

    assert first == second == {2468: manifest_artifact}
    assert calls == [2468]



def test_download_one_reuses_prepare_manifest_artifact_cache(tmp_path, monkeypatch):
    candidate_zip = b"candidate-result-from-prepare-cache"
    outer_buffer = io.BytesIO()
    with zipfile.ZipFile(outer_buffer, "w") as outer:
        outer.writestr("candidate-result.zip", candidate_zip)
    outer_payload = outer_buffer.getvalue()
    calls = []

    monkeypatch.setenv("NAV_ARTIFACT_CACHE_DIR", str(tmp_path / "cache"))
    inventory_utils.write_cached_artifact("manifests", 13579, outer_payload)

    def unexpected_download(artifact_id: int, **kwargs) -> bytes:
        calls.append(artifact_id)
        raise AssertionError("prepare cache should prevent a duplicate artifact download")

    monkeypatch.setattr(
        download_reusable_zips,
        "download_artifact_with_retry",
        unexpected_download,
    )
    record = {
        "result_artifact_id": 13579,
        "result_artifact_name": "candidate-result-Page_1",
        "zip_size_bytes": len(candidate_zip),
        "zip_sha256": hashlib.sha256(candidate_zip).hexdigest(),
    }

    result = download_reusable_zips.download_one(("Page 1", record), tmp_path / "output")

    assert result == ("Page 1", len(candidate_zip))
    assert calls == []
    assert (
        tmp_path / "output" / "Page_1" / "Page_1.zip"
    ).read_bytes() == candidate_zip
    assert inventory_utils.read_cached_artifact(
        "results", 13579, expected_size=len(candidate_zip)
    ) == candidate_zip

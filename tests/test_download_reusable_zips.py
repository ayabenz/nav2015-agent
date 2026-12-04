from __future__ import annotations

import io
import urllib.error
from email.message import Message

import pytest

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

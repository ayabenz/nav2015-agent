from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pytest

from scripts.workflows.download_reusable_zips import download_artifact_with_retry
from scripts.workflows.download_current_run_candidate_zips import (
    collect_candidate_artifacts,
    download_candidate_artifacts,
)


def _zip_bytes(name: str, content: bytes) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(name, content)
    return buffer.getvalue()


def test_collect_candidate_artifacts_paginates_and_filters_expired():
    pages = {
        1: {
            "artifacts": [
                {"id": 1, "name": "candidate-result-Page_1", "expired": False},
                {"id": 2, "name": "candidate-manifest-Page_1", "expired": False},
            ]
        },
        2: {
            "artifacts": [
                {"id": 3, "name": "candidate-result-Page_2", "expired": True},
                {"id": 4, "name": "candidate-result-Page_3", "expired": False},
            ]
        },
        3: {"artifacts": []},
    }

    result = collect_candidate_artifacts(
        lambda page: pages[page], per_page=2
    )

    assert [item["id"] for item in result] == [1, 4]


def test_download_candidate_artifacts_downloads_every_expected_zip(tmp_path: Path):
    artifacts = [
        {"id": 11, "name": "candidate-result-Page_1"},
        {"id": 12, "name": "candidate-result-Report_2"},
    ]
    payloads = {
        11: _zip_bytes("Page_1.zip", b"page-one"),
        12: _zip_bytes("Report_2.zip", b"report-two"),
    }
    downloaded = download_candidate_artifacts(
        artifacts,
        tmp_path,
        expected_count=2,
        downloader=lambda artifact_id: payloads[artifact_id],
        max_workers=2,
    )

    assert downloaded == 2
    assert (tmp_path / "Page_1" / "Page_1.zip").read_bytes() == b"page-one"
    assert (tmp_path / "Report_2" / "Report_2.zip").read_bytes() == b"report-two"


def test_download_candidate_artifacts_refuses_partial_download_set(tmp_path: Path):
    with pytest.raises(RuntimeError, match="artifact count mismatch"):
        download_candidate_artifacts(
            [{"id": 1, "name": "candidate-result-Page_1"}],
            tmp_path,
            expected_count=2,
            downloader=lambda _: b"",
        )


def test_current_run_downloads_use_bounded_retry_wrapper_by_default():
    defaults = download_candidate_artifacts.__kwdefaults__
    assert defaults["downloader"] is download_artifact_with_retry

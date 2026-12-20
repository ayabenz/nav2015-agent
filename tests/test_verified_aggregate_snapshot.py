"""Focused immutable snapshot integrity and provenance gates for Hardened Aggregate."""
import hashlib
import io
import json
import zipfile

import pytest

from scripts.workflows.restore_aggregate_snapshot import _verify_snapshot, NAMES


def _fixture():
    report = b"# Immutable candidate report\n"
    digest = lambda data: hashlib.sha256(data).hexdigest()
    registry = {
        "global_analysis_fingerprint": "global-v",
        "analysis_fingerprint": "analysis-v",
        "source_sha": "source-v",
        "total_candidate_count": 1,
        "candidates": {
            "Page 1": {
                "candidate_id": "Page 1", "status": "completed",
                "zip_sha256": "a" * 64,
                "report": "candidates/Page_1.md", "report_sha256": digest(report),
            },
        },
    }
    cache = {"identity": "candidate-summary-metrics-v1",
             "metrics": {"Page 1": {"sha256": "a" * 64, "trace": {}, "metrics": {}}}}
    summary = {
        "global_analysis_fingerprint": "global-v",
        "analysis_fingerprint": "analysis-v",
        "total_candidate_count": 1,
        "completed_candidate_count": 1,
    }
    files = {
        "candidate_manifest.json": json.dumps(registry).encode(),
        "candidate_inventory_summary.json": json.dumps(summary).encode(),
        "candidate_inventory_summary.md": b"# Summary\n",
        "candidate_summary_cache.json": json.dumps(cache).encode(),
        "candidates/Page_1.md": report,
    }
    expected = {"global": "global-v", "analysis": "analysis-v", "source": "source-v", "total": 1}
    reuse = {"Page 1": {"zip_sha256": "a" * 64}}
    return files, reuse, expected


def _archive(files):
    receipt = {name: hashlib.sha256(files[name]).hexdigest() for name in NAMES}
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)
        archive.writestr("candidate_zero_work_receipt.json", json.dumps(receipt))
    return buffer.getvalue()


def test_verified_aggregate_snapshot_accepts_exact_digest_bound_reuse():
    files, reuse, expected = _fixture()
    restored = _verify_snapshot(_archive(files), reuse, expected)
    assert restored["candidates/Page_1.md"] == files["candidates/Page_1.md"]
    assert all(name in restored for name in NAMES)


def test_verified_aggregate_snapshot_rejects_tampering_or_provenance_mismatch():
    files, reuse, expected = _fixture()
    archive = _archive(files)
    with pytest.raises(ValueError, match="candidate digest"):
        _verify_snapshot(archive, {"Page 1": {"zip_sha256": "b" * 64}}, expected)
    with pytest.raises(ValueError, match="fingerprint"):
        _verify_snapshot(archive, reuse, {**expected, "source": "different"})
    files["candidates/Page_1.md"] = b"tampered report"
    with pytest.raises(ValueError, match="report digest"):
        _verify_snapshot(_archive(files), reuse, expected)
    files["candidate_summary_cache.json"] = b'{"identity":"candidate-summary-metrics-v1","metrics":{"Page 1":{"sha256":"b"}}}'
    with pytest.raises(ValueError, match="candidate digest"):
        _verify_snapshot(_archive(files), reuse, expected)

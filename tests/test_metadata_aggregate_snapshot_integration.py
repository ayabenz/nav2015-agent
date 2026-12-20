"""Datasource-isolated Aggregate snapshot contract for the production integration branch."""
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import zipfile

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "workflows"))
import restore_aggregate_snapshot as mod


BRANCH = "integrate-metadata-aggregate-datascrip-20261219"


def _snapshot(zip_sha="a" * 64, source="source-verified"):
    report = b"# Candidate 12\n"
    registry = {
        "global_analysis_fingerprint": "global-verified",
        "analysis_fingerprint": "analysis-verified",
        "source_sha": source,
        "total_candidate_count": 1,
        "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
        "candidates": {
            "Codeunit 12": {
                "candidate_id": "Codeunit 12",
                "status": "completed",
                "zip_sha256": zip_sha,
                "report": "candidates/Codeunit_12.md",
                "report_sha256": hashlib.sha256(report).hexdigest(),
            }
        },
    }
    summary = {
        "global_analysis_fingerprint": "global-verified",
        "analysis_fingerprint": "analysis-verified",
        "source_sha": source,
        "total_candidate_count": 1,
        "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
    }
    files = {
        "candidate_manifest.json": json.dumps(registry).encode(),
        "candidate_inventory_summary.json": json.dumps(summary).encode(),
        "candidate_inventory_summary.md": b"# Summary\n",
        "candidate_summary_cache.json": json.dumps({
            "identity": "candidate-summary-metrics-v1",
            "metrics": {"Codeunit 12": {"sha256": zip_sha, "trace": {}, "metrics": {}}},
        }).encode(),
        "candidates/Codeunit_12.md": report,
    }
    receipt = {name: hashlib.sha256(files[name]).hexdigest()
               for name in ("candidate_manifest.json", "candidate_inventory_summary.json",
                            "candidate_inventory_summary.md", "candidate_summary_cache.json")}
    files["candidate_zero_work_receipt.json"] = json.dumps(receipt).encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    return buf.getvalue()


class _Response:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        return io.BytesIO(json.dumps(self.data).encode())

    def __exit__(self, *args):
        pass


def _run(monkeypatch, tmp_path, zip_sha="a"*64, pending="[]",
         source="source-verified", archive=None, corrupt_digest=False,
         conclusion="failure", aggregate_conclusion="success"):
    monkeypatch.chdir(tmp_path)
    (tmp_path/"candidate-reuse-index").mkdir()
    verified = {} if pending != "[]" else {"Codeunit 12": {"zip_sha256": zip_sha}}
    (tmp_path/"candidate-reuse-index"/"validated_candidate_artifacts.json").write_text(json.dumps(verified))
    monkeypatch.setenv("GH_TOKEN", "redacted")
    monkeypatch.setenv("GH_REPOSITORY", "ayabenz/nav2015-agent")
    monkeypatch.setenv("GITHUB_REF_NAME", BRANCH)
    monkeypatch.setenv("HARDENED_SNAPSHOT_REUSE", "true")
    monkeypatch.setenv("ALLOW_BASELINE_DATASCRIP_REUSE", "true")
    monkeypatch.setenv("EXPECTED_GLOBAL_FINGERPRINT", "global-verified")
    monkeypatch.setenv("ANALYSIS_FINGERPRINT", "analysis-verified")
    monkeypatch.setenv("SOURCE_SHA", "source-verified")
    monkeypatch.setenv("EXPECTED_CANDIDATE_COUNT", "1")
    monkeypatch.setenv("PENDING_CANDIDATE_IDS", pending)
    payload = archive if archive is not None else _snapshot(zip_sha, source)
    downloaded = []
    def download(artifact_id):
        downloaded.append(artifact_id)
        assert artifact_id == 42
        return payload

    def urlopen(request, timeout):
        url = request.full_url
        if "/workflows/" in url and "/runs?" in url:
            b = "datascrip" if "branch=datascrip" in url else BRANCH
            return _Response({"workflow_runs": ([{"id": 101, "head_branch": "datascrip",
                "status": "completed", "run_attempt": 1,
                "conclusion": conclusion,
                "path": ".github/workflows/datascrip-candidate-inventory-hardened.yml"}]
                if b == "datascrip" else [])})
        if "/runs/101/jobs?" in url:
            return _Response({"jobs": [{"name": "aggregate", "status": "completed",
                                         "conclusion": aggregate_conclusion}]})
        if "/artifacts?" in url and "name=candidate-aggregate-snapshot-101-1" in url:
            digest = "sha256:" + hashlib.sha256(payload).hexdigest()
            return _Response({"artifacts": [{
                "id": 42, "name": "candidate-aggregate-snapshot-101-1",
                "expired": False, "workflow_run": {"id": 101},
                "digest": ("sha256:" + "0"*64 if corrupt_digest else digest),
                "size_in_bytes": len(payload),
            }]})
        raise AssertionError("unexpected URL " + url)
    monkeypatch.setattr(mod.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(mod, "download_artifact", download)
    mod.main()
    return downloaded, tmp_path/"reports/datascrip/business_process"


def test_exact_datascrip_snapshot_restored_without_candidate_zips(tmp_path, monkeypatch):
    downloaded, root = _run(monkeypatch, tmp_path)
    assert downloaded == [42]
    assert (root/"candidate_inventory_summary.md").read_bytes() == b"# Summary\n"
    assert (root/"candidates/Codeunit_12.md").read_bytes() == b"# Candidate 12\n"


@pytest.mark.parametrize("variant", ["digest", "source", "candidate", "report"])
def test_snapshot_rejects_invalid_artifact_without_publication(tmp_path, monkeypatch, variant):
    if variant == "digest":
        downloaded, root = _run(monkeypatch, tmp_path, corrupt_digest=True)
    elif variant == "source":
        downloaded, root = _run(monkeypatch, tmp_path, source="unrelated-source")
    elif variant == "candidate":
        downloaded, root = _run(monkeypatch, tmp_path, zip_sha="b"*64, archive=_snapshot())
    else:
        data = _snapshot()
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            parts = {name: archive.read(name) for name in archive.namelist()}
        parts["candidates/Codeunit_12.md"] = b"tampered"
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as archive:
            for name, raw in parts.items():
                archive.writestr(name, raw)
        downloaded, root = _run(monkeypatch, tmp_path, archive=buf.getvalue())
    assert downloaded == [42]
    assert not (root/"candidate_manifest.json").exists()


def test_failed_downstream_run_reuses_successful_aggregate(tmp_path, monkeypatch):
    downloaded, root = _run(monkeypatch, tmp_path, conclusion="failure", aggregate_conclusion="success")
    assert downloaded == [42]
    assert (root/"candidate_manifest.json").is_file()


def test_failed_aggregate_is_never_reused(tmp_path, monkeypatch):
    downloaded, root = _run(monkeypatch, tmp_path, conclusion="failure", aggregate_conclusion="failure")
    assert downloaded == []
    assert not (root/"candidate_manifest.json").exists()


def test_zero_work_integration_never_implicitly_redownloads_candidate_zips():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text()
    assert "Reject warm zero-work reconstruction without a verified snapshot" in workflow
    assert "steps.plan.outputs.pending_count == '0'" in workflow
    assert "steps.zero_work.outputs.verified != 'true'" in workflow
    assert "[allow-warm-reconstruction]" in workflow
    assert "Refusing per-candidate ZIP downloads and streamed summary regeneration" in workflow
    assert "needs.prepare.outputs.zero_work_verified != 'true'" in workflow



def test_selective_snapshot_seeds_old_metrics_without_download_candidate_zips(tmp_path, monkeypatch):
    # The single candidate is pending, therefore its old digest may be obsolete.
    downloaded, root = _run(monkeypatch, tmp_path, zip_sha="b"*64,
                            pending='["Codeunit 12"]', archive=_snapshot(zip_sha="a"*64))
    assert downloaded == [42]
    registry = json.loads((root/"candidate_manifest.json").read_text())
    cache = json.loads((root/"candidate_summary_cache.json").read_text())
    assert registry["candidates"]["Codeunit 12"]["zip_sha256"] == "a"*64
    assert cache["metrics"]["Codeunit 12"]["sha256"] == "a"*64
    assert (root/"candidates/Codeunit_12.md").is_file()
    assert not (root/"candidate_zero_work_receipt.json").exists()
    assert not (tmp_path/"candidate-results").exists()


def test_selective_workflow_requires_verified_reuse_cache_before_zip_downloader():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text()
    assert "PENDING_CANDIDATE_IDS: ${{ needs.prepare.outputs.pending_candidate_ids }}" in workflow
    assert "Require digest-bound Summary cache for selective rebuild" in workflow
    assert "SE​​LECTIVE_VERIFIED_CACHE_SEED".replace("\u200b","") in workflow
    assert workflow.index("Require digest-bound Summary cache for selective rebuild") < workflow.index(
        "Download reusable ZIPs not covered by verified registry and report digests")

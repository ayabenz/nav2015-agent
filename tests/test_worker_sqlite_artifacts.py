"""Focused immutable Worker SQLite artifact download contract without GitHub API access."""
from __future__ import annotations
import hashlib
import io
import json
from pathlib import Path
import zipfile

import pytest

from scripts.workflows import download_worker_sqlite_artifacts as sqlite_dl


def zipped(name: str, data: bytes) -> bytes:
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(name, data)
    return stream.getvalue()


def worker_artifact(slug: str, *, modified: bool = False):
    db = b"SQLite format 3\x00" + bytes(96)
    sha = hashlib.sha256(db).hexdigest()
    receipt = {
        "schema": "nav-sqlite-canonical-reuse-v1",
        "candidate_id": slug,
        "source_commit_sha": "f" * 40,
        "sqlite_sha256": "a" * 64 if modified else sha,
    }
    members = {
        f"{slug}/{slug.lower()}-complete.sqlite": db,
        f"{slug}/complete-canonical-report.json": json.dumps({"candidate_id":slug}).encode(),
        f"{slug}/sqlite-reuse-receipt.json": json.dumps(receipt).encode(),
    }
    inner = io.BytesIO()
    with zipfile.ZipFile(inner, "w", zipfile.ZIP_DEFLATED) as archive:
        for key,value in members.items():
            archive.writestr(key,value)
    bundle = inner.getvalue()
    outer = zipped(f"{slug}-sqlite.zip",bundle)
    return outer,hashlib.sha256(outer).hexdigest(),hashlib.sha256(bundle).hexdigest()


def test_worker_sqlite_artifact_can_be_reused_and_digest_attested(tmp_path: Path, monkeypatch):
    outer, outer_sha, bundle_sha = worker_artifact("Codeunit_80")
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    artifact={"id":11,"name":"candidate-sqlite-Codeunit_80","digest":"sha256:"+outer_sha}
    report=sqlite_dl.unpack_one("Codeunit 80",artifact,bundle_sha,tmp_path)
    assert report["candidate_id"]=="Codeunit 80"
    assert report["bundle_sha256"]==bundle_sha
    assert (tmp_path/"Codeunit_80"/"codeunit_80-complete.sqlite").exists()


def test_worker_sqlite_artifact_rejects_corrupt_receipt(tmp_path: Path, monkeypatch):
    outer, outer_sha, bundle_sha=worker_artifact("Codeunit_80",modified=True)
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    with pytest.raises(ValueError,match="sqlite payload hash mismatch"):
        sqlite_dl.unpack_one("Codeunit 80",{"id":2,"name":"candidate-sqlite-Codeunit_80","digest":"sha256:"+outer_sha},bundle_sha,tmp_path)
    assert not (tmp_path/"Codeunit_80").exists()


def test_worker_sqlite_artifact_rejects_wrong_generation_bundle(tmp_path: Path, monkeypatch):
    outer,outer_sha,_=worker_artifact("Codeunit_80")
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    with pytest.raises(ValueError,match="bundle digest mismatch"):
        sqlite_dl.unpack_one("Codeunit 80",{"id":3,"name":"candidate-sqlite-Codeunit_80","digest":"sha256:"+outer_sha},"0"*64,tmp_path)


def test_worker_generated_sqlite_roundtrips_into_aggregate_without_retracing(tmp_path: Path, monkeypatch):
    """Canonical producer -> immutable GitHub bundle -> downloader -> Aggregate reader."""
    import subprocess
    import sys
    import zipfile
    from scripts.workflows.build_candidate_inventory_summary import _accumulate_condition_metrics_stream
    from scripts.workflows.sqlite_candidate_aggregate_parity import blank, normalized
    from scripts.workflows.sqlite_summary_integration import metrics_from_verified_sqlite

    monkeypatch.syspath_prepend(str(Path("scripts/workflows").resolve()))
    slug = "Codeunit_2"
    candidate_id = "Codeunit 2"
    detail = {
        "procedure_count": 1,
        "condition_analysis_count": 1,
        "procedures": [{"condition_analysis": {"status": "analyzed", "nodes": []}}],
        "process_summary": {"branch_effect_counts": {"record_filter": 2}},
    }
    original = (json.dumps(detail, ensure_ascii=False, indent=2) + "\n").encode()
    source_zip = tmp_path / "Codeunit_2.zip"
    with zipfile.ZipFile(source_zip,"w",zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("objects/Codeunit_2.json",original)
    source_sha = hashlib.sha256(source_zip.read_bytes()).hexdigest()
    worker = tmp_path / "worker" / slug
    subprocess.run([sys.executable, "scripts/workflows/sqlite_canonical_bounded.py",
                    "--candidate-id",slug,"--candidate-zip",str(source_zip),
                    "--expected-zip-sha256",source_sha,"--output-dir",str(worker)],
                   check=True)
    db_path = worker / "codeunit_2-complete.sqlite"
    report = json.loads((worker / "complete-canonical-report.json").read_text())
    assert report["exact_canonical_sha256_equal"]
    receipt = {
        "schema": "nav-sqlite-canonical-reuse-v1",
        "candidate_id": slug,
        "source_commit_sha": "a"*40,
        "candidate_zip_sha256": source_sha,
        "global_analysis_fingerprint": "global-a",
        "analysis_fingerprint": "analysis-a",
        "canonical_detail_sha256": report["source_sha256"],
        "canonical_detail_bytes": report["source_bytes"],
        "sqlite_sha256": hashlib.sha256(db_path.read_bytes()).hexdigest(),
        "sqlite_bytes": db_path.stat().st_size,
        "original_candidate_run_id": 42,
    }
    (worker/"sqlite-reuse-receipt.json").write_text(json.dumps(receipt))
    bundle = io.BytesIO()
    with zipfile.ZipFile(bundle,"w",zipfile.ZIP_DEFLATED) as archive:
        for name in ("codeunit_2-complete.sqlite","complete-canonical-report.json","sqlite-reuse-receipt.json"):
            archive.write(worker/name,f"{slug}/{name}")
    bundle_bytes = bundle.getvalue()
    outer = zipped(f"{slug}-sqlite.zip",bundle_bytes)
    monkeypatch.setattr(sqlite_dl,"download_artifact_with_retry",lambda _id:outer)
    recovered = tmp_path/"recovered"
    sqlite_dl.unpack_one(candidate_id,{"id":55,"name":"candidate-sqlite-"+slug,
       "digest":"sha256:"+hashlib.sha256(outer).hexdigest()},
       hashlib.sha256(bundle_bytes).hexdigest(),recovered)
    from scripts.workflows import build_candidate_inventory_summary as summary
    worker_metrics = metrics_from_verified_sqlite(candidate_id,source_sha,recovered,summary,
        global_fingerprint="global-a",analysis_fingerprint="analysis-a")
    original_metrics=blank()
    with zipfile.ZipFile(source_zip) as archive:
        _accumulate_condition_metrics_stream(archive,candidate_id,original_metrics)
    assert normalized(worker_metrics)==normalized(original_metrics)
    # New production path: same SQLite fold is published in an authenticated
    # Worker manifest. Aggregate consumes this tiny receipt, not the database.
    from scripts.workflows.download_current_run_candidate_zips import download_worker_manifest_metrics
    serialized_metrics = {
        name: list(value.items()) if hasattr(value, "items") else value
        for name, value in worker_metrics.items()
    }
    aggregate_receipt = {
        "schema": "nav-worker-aggregate-metrics-v1",
        "candidate_id": candidate_id,
        "candidate_zip_sha256": source_sha,
        "sqlite_sha256": receipt["sqlite_sha256"],
        "global_analysis_fingerprint": "global-a",
        "analysis_fingerprint": "analysis-a",
        "metrics": serialized_metrics,
    }
    metric_manifest = {
        "candidate_id": candidate_id,
        "status": "completed",
        "zip_sha256": source_sha,
        "sqlite_sha256": receipt["sqlite_sha256"],
        "global_analysis_fingerprint": "global-a",
        "analysis_fingerprint": "analysis-a",
        "aggregate_metrics": aggregate_receipt,
    }
    metric_outer = zipped("candidate-manifest.json",json.dumps(metric_manifest).encode())
    metric_artifact = {
        "id": 56,
        "name": "candidate-manifest-" + slug,
        "size_in_bytes": len(metric_outer),
        "digest": "sha256:" + hashlib.sha256(metric_outer).hexdigest(),
    }
    metric_dir = tmp_path / "aggregate-metrics"
    download_worker_manifest_metrics(
        [metric_artifact], [{"name": "candidate-result-" + slug}],
        metric_dir, downloader=lambda _: metric_outer,
    )
    assert summary._load_worker_aggregate_metrics(
        metric_dir / (slug + ".json"), candidate_id, source_sha,
        "global-a", "analysis-a", blank(),
    ) == json.loads(json.dumps(serialized_metrics))

def test_worker_manifest_metrics_reuse_without_sqlite_download(tmp_path: Path):
    """GitHub-authenticated Worker manifest carries exact summary counters."""
    from scripts.workflows.download_current_run_candidate_zips import download_worker_manifest_metrics
    from scripts.workflows.sqlite_candidate_aggregate_parity import blank
    from scripts.workflows import build_candidate_inventory_summary as summary

    metrics = {
        name: list(value.items()) if hasattr(value, "items") else value
        for name, value in blank().items()
    }
    metrics["call_graph_candidate_count"] = 1
    metrics["procedure_count"] = 2
    receipt = {
        "schema": "nav-worker-aggregate-metrics-v1",
        "candidate_id": "Codeunit 80",
        "candidate_zip_sha256": "f" * 64,
        "sqlite_sha256": "e" * 64,
        "global_analysis_fingerprint": "a" * 64,
        "analysis_fingerprint": "b" * 64,
        "metrics": metrics,
    }
    manifest = {
        "status": "completed",
        "candidate_id": "Codeunit 80",
        "zip_sha256": receipt["candidate_zip_sha256"],
        "sqlite_sha256": receipt["sqlite_sha256"],
        "global_analysis_fingerprint": receipt["global_analysis_fingerprint"],
        "analysis_fingerprint": receipt["analysis_fingerprint"],
        "aggregate_metrics": receipt,
    }
    outer = zipped("candidate-manifest.json", json.dumps(manifest).encode())
    artifact = {
        "id": 3,
        "name": "candidate-manifest-Codeunit_80",
        "size_in_bytes": len(outer),
        "digest": "sha256:" + hashlib.sha256(outer).hexdigest(),
    }
    zip_artifact = {"id": 2, "name": "candidate-result-Codeunit_80"}
    download_worker_manifest_metrics([artifact], [zip_artifact], tmp_path, downloader=lambda _: outer)
    path = tmp_path / "Codeunit_80.json"
    assert path.is_file()
    assert summary._load_worker_aggregate_metrics(
        path, "Codeunit 80", "f" * 64, "a" * 64, "b" * 64, blank()
    ) == metrics
    with pytest.raises(ValueError, match="identity/fingerprint"):
        summary._load_worker_aggregate_metrics(
            path, "Codeunit 80", "0" * 64, "a" * 64, "b" * 64, blank()
        )


def test_worker_manifest_metrics_reject_corrupt_artifact(tmp_path: Path):
    from scripts.workflows.download_current_run_candidate_zips import download_worker_manifest_metrics

    payload = zipped("candidate-manifest.json", b"{}")
    artifact = {
        "id": 1,
        "name": "candidate-manifest-Codeunit_80",
        "size_in_bytes": len(payload),
        "digest": "sha256:" + "0" * 64,
    }
    with pytest.raises(ValueError, match="checksum mismatch"):
        download_worker_manifest_metrics(
            [artifact], [{"name": "candidate-result-Codeunit_80"}],
            tmp_path, downloader=lambda _: payload,
        )

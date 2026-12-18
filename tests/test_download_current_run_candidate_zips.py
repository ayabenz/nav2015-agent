from __future__ import annotations

import hashlib
import io
import json
import urllib.error
import zipfile
from pathlib import Path

import pytest

from scripts.workflows.download_reusable_zips import download_artifact_with_retry
from scripts.workflows.download_current_run_candidate_zips import (
    collect_candidate_artifacts,
    download_candidate_artifacts,
    _download_one,
    _fetch_artifact_page,
    verified_artifact_run_id,
    validate_recovery_run_metadata,
    verify_recovery_run_with_github,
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
    payloads = {
        11: _zip_bytes("Page_1.zip", b"page-one"),
        12: _zip_bytes("Report_2.zip", b"report-two"),
    }
    artifacts = [
        {"id": 11, "name": "candidate-result-Page_1", "size_in_bytes": len(payloads[11]), "digest": "sha256:" + hashlib.sha256(payloads[11]).hexdigest()},
        {"id": 12, "name": "candidate-result-Report_2", "size_in_bytes": len(payloads[12]), "digest": "sha256:" + hashlib.sha256(payloads[12]).hexdigest()},
    ]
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


def test_download_one_rejects_artifact_digest_mismatch(tmp_path: Path):
    payload = _zip_bytes("Page_1.zip", b"page-one")
    artifact = {
        "id": 11,
        "name": "candidate-result-Page_1",
        "size_in_bytes": len(payload),
        "digest": "sha256:" + ("0" * 64),
    }
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        _download_one(artifact, tmp_path, lambda _: payload)


def test_fetch_artifact_page_retries_transient_http_error(monkeypatch):
    monkeypatch.setenv("GH_REPOSITORY", "ayabenz/nav2015-agent")
    monkeypatch.setenv("GITHUB_RUN_ID", "123")
    monkeypatch.setenv("GH_TOKEN", "token")
    calls = 0

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def read(self):
            return json.dumps({"artifacts": []}).encode("utf-8")

    def opener(request, timeout):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise urllib.error.HTTPError(request.full_url, 503, "Unavailable", {}, None)
        return Response()

    payload = _fetch_artifact_page(1, opener=opener, sleep=lambda _: None)
    assert payload == {"artifacts": []}
    assert calls == 2


def test_aggregate_download_worker_setting_is_bounded():
    from scripts.workflows.download_current_run_candidate_zips import configured_download_workers
    assert configured_download_workers("24") == 24
    assert configured_download_workers("1") == 1
    assert configured_download_workers("32") == 32
    for invalid in ("0", "33", "-1", "NaN", "", None):
        with pytest.raises(ValueError, match="CURRENT_RUN_DOWNLOAD_WORKERS"):
            configured_download_workers(invalid)


def test_aggregate_download_defaults_to_24_verified_workers():
    script = (Path(__file__).resolve().parents[1] / "scripts/workflows/download_current_run_candidate_zips.py").read_text()
    assert 'os.environ.get("CURRENT_RUN_DOWNLOAD_WORKERS", "24")' in script
    assert "max_workers=configured_download_workers(" in script

def test_cross_run_recovery_fails_closed_without_verified_provenance():
    base = {"GITHUB_RUN_ID": "10", "CANDIDATE_ARTIFACT_RUN_ID": "9"}
    assert verified_artifact_run_id({"GITHUB_RUN_ID": "10"}) == "10"
    with pytest.raises(ValueError, match="verified immutable"):
        verified_artifact_run_id(base)
    verified = {
        **base,
        "RECOVERY_VERIFIED_RUN_ID": "9",
        "SOURCE_SHA": "a" * 40,
        "RECOVERY_SOURCE_SHA": "a" * 40,
        "EXPECTED_GLOBAL_FINGERPRINT": "b" * 64,
        "RECOVERY_GLOBAL_FINGERPRINT": "b" * 64,
        "ANALYSIS_FINGERPRINT": "c" * 64,
        "RECOVERY_ANALYSIS_FINGERPRINT": "c" * 64,
    }
    assert verified_artifact_run_id(verified) == "9"
    for field in ("RECOVERY_SOURCE_SHA", "RECOVERY_GLOBAL_FINGERPRINT", "RECOVERY_ANALYSIS_FINGERPRINT"):
        changed = dict(verified)
        changed[field] = "different"
        with pytest.raises(ValueError, match="mismatch"):
            verified_artifact_run_id(changed)
    with pytest.raises(ValueError, match="positive integer"):
        verified_artifact_run_id({**verified, "CANDIDATE_ARTIFACT_RUN_ID": "../9"})

def test_recovery_run_metadata_requires_completed_pinned_successful_workers():
    sha = "a" * 40
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "inputs": {"expected_commit_sha": sha},
           "path": ".github/workflows/datascrip-candidate-inventory-hardened.yml",
           "repository": {"full_name": "ayabenz/nav2015-agent"}}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    validate_recovery_run_metadata(run, jobs, expected_run_id="42", expected_source_sha=sha)
    for changed_run in (
        {**run, "id": 43},
        {**run, "status": "in_progress"},
        {**run, "event": "push"},
        {**run, "head_branch": "main"},
        {**run, "inputs": {"expected_commit_sha": "b" * 40}},
    ):
        with pytest.raises(ValueError):
            validate_recovery_run_metadata(changed_run, jobs, expected_run_id="42", expected_source_sha=sha)
    for changed_jobs in (
        jobs[:2],
        jobs[:2] + [{"name": "worker(shard 0, 1 candidates)", "conclusion": "failure"}],
        jobs[1:],
    ):
        with pytest.raises(ValueError):
            validate_recovery_run_metadata(run, changed_jobs, expected_run_id="42", expected_source_sha=sha)


def _recovery_artifact_response(count=1):
    artifacts = []
    for i in range(count):
        artifacts.extend([
            {"name": f"candidate-result-Page_{i}", "expired": False, "size_in_bytes": 123, "digest": "sha256:" + "a" * 64},
            {"name": f"candidate-manifest-Page_{i}", "expired": False, "size_in_bytes": 123, "digest": "sha256:" + "a" * 64},
        ])
    artifacts.append({"name": "candidate-global-analysis-42", "expired": False, "size_in_bytes": 123, "digest": "sha256:" + "a" * 64})
    return {"artifacts": artifacts}


def test_authenticated_recovery_fetches_all_job_pages_and_rejects_failure():
    sha = "a" * 40
    env = {
        "GITHUB_RUN_ID": "99", "CANDIDATE_ARTIFACT_RUN_ID": "42",
        "GH_REPOSITORY": "ayabenz/nav2015-agent", "GH_TOKEN": "test",
        "SOURCE_SHA": sha, "EXPECTED_PENDING_COUNT": "1", "EXPECTED_GLOBAL_FINGERPRINT": "b" * 64,
        "ANALYSIS_FINGERPRINT": "c" * 64,
    }
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "inputs": {"expected_commit_sha": sha},
           "path": ".github/workflows/datascrip-candidate-inventory-hardened.yml",
           "repository": {"full_name": "ayabenz/nav2015-agent"}}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    calls = []
    def fetch(url):
        calls.append(url)
        if url.endswith("/42"):
            return run
        return _recovery_artifact_response() if "/artifacts?" in url else {"jobs": jobs}
    verify_recovery_run_with_github(env, fetch_json=fetch)
    assert env["RECOVERY_VERIFIED_RUN_ID"] == "42"
    assert len(calls) == 3
    assert verified_artifact_run_id(env) == "42"
    with pytest.raises(ValueError, match="incomplete"):
        verify_recovery_run_with_github(dict(env), fetch_json=lambda url: run if url.endswith("/42") else (_recovery_artifact_response() if "/artifacts?" in url else {"jobs": jobs[:-1]}))

def test_recovery_rejects_duplicate_or_missing_worker_shards():
    sha = "a" * 40
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "inputs": {"expected_commit_sha": sha}}
    base = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"}]
    for shard_names in (
        ["worker(shard 0, 25 candidates)", "worker(shard 0, 25 candidates)"],
        ["worker(shard 0, 25 candidates)", "worker(shard 2, 25 candidates)"],
        ["worker(shard zero, 25 candidates)"],
    ):
        jobs = base + [{"name": name, "conclusion": "success"} for name in shard_names]
        with pytest.raises(ValueError, match="shard"):
            validate_recovery_run_metadata(run, jobs, expected_run_id="42", expected_source_sha=sha)

def test_authenticated_recovery_rejects_unrelated_workflow():
    sha = "a" * 40
    env = {"GITHUB_RUN_ID": "99", "CANDIDATE_ARTIFACT_RUN_ID": "42",
           "GH_REPOSITORY": "ayabenz/nav2015-agent", "GH_TOKEN": "test",
           "SOURCE_SHA": sha, "EXPECTED_PENDING_COUNT": "1", "EXPECTED_GLOBAL_FINGERPRINT": "b" * 64,
           "ANALYSIS_FINGERPRINT": "c" * 64}
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "inputs": {"expected_commit_sha": sha},
           "path": ".github/workflows/unrelated.yml",
           "repository": {"full_name": "ayabenz/nav2015-agent"}}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    with pytest.raises(ValueError, match="workflow path mismatch"):
        verify_recovery_run_with_github(env, fetch_json=lambda url: run if url.endswith("/42") else {"jobs": jobs})

def test_aggregate_only_retry_workflow_never_dispatches_workers():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-aggregate-only-retry.yml").read_text()
    assert "reRunWorkflowFailedJobs" in workflow
    assert "aggregate?.conclusion !== \"failure\"" in workflow
    assert "workerJobs.some(job => job.conclusion !== \"success\")" in workflow
    assert "failures.length !== 1" in workflow
    assert "run.run_attempt > 3" in workflow
    assert "actions: write" in workflow
    assert "contents: read" in workflow
    assert "workflow_dispatch:" in workflow
    assert "strategy:" not in workflow
    assert "run_candidate_inventory_shard.py" not in workflow

def test_aggregate_retry_requires_unexpired_complete_artifact_pairs():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-aggregate-only-retry.yml").read_text()
    assert "listWorkflowRunArtifacts" in workflow
    assert "a.expired || a.size_in_bytes === 0" in workflow
    assert "uniqueResults.size !== results.length" in workflow
    assert "manifests.length !== results.length" in workflow
    assert "resultIds.some(id => !manifestIds.includes(id))" in workflow
    assert "candidate-global-analysis-" in workflow
    assert "reRunWorkflowFailedJobs" in workflow

def test_aggregate_retry_binds_artifact_count_to_worker_matrix():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-aggregate-only-retry.yml").read_text()
    assert "const expectedCandidateCount = workerJobs.reduce(" in workflow
    assert "results.length !== expectedCandidateCount" in workflow
    assert "manifests.length !== results.length" in workflow

def test_aggregate_retry_defaults_to_safe_preflight():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-aggregate-only-retry.yml").read_text()
    assert "dry_run:" in workflow
    assert "default: true" in workflow
    assert 'DRY_RUN: ${{ inputs.dry_run }}' in workflow
    assert 'if (process.env.DRY_RUN === "true")' in workflow
    assert "No jobs rerun." in workflow
    assert workflow.index('if (process.env.DRY_RUN === "true")') < workflow.index("reRunWorkflowFailedJobs")

def test_authenticated_recovery_rejects_partial_worker_count():
    sha = "a" * 40
    env = {
        "GITHUB_RUN_ID": "99", "CANDIDATE_ARTIFACT_RUN_ID": "42",
        "GH_REPOSITORY": "ayabenz/nav2015-agent", "GH_TOKEN": "test",
        "SOURCE_SHA": sha, "EXPECTED_PENDING_COUNT": "1",
        "EXPECTED_GLOBAL_FINGERPRINT": "b" * 64,
        "ANALYSIS_FINGERPRINT": "c" * 64,
    }
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "inputs": {"expected_commit_sha": sha},
           "path": ".github/workflows/datascrip-candidate-inventory-hardened.yml",
           "repository": {"full_name": "ayabenz/nav2015-agent"}}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 25 candidates)", "conclusion": "success"},
            {"name": "worker(shard 1, 12 candidates)", "conclusion": "success"}]
    fetch = lambda url: run if url.endswith("/42") else (_recovery_artifact_response(37) if "/artifacts?" in url else {"jobs": jobs})
    with pytest.raises(ValueError, match="pending candidate count mismatch"):
        verify_recovery_run_with_github(env, fetch_json=fetch)
    env["EXPECTED_PENDING_COUNT"] = "37"
    verify_recovery_run_with_github(env, fetch_json=fetch)
    assert env["RECOVERY_VERIFIED_RUN_ID"] == "42"

def test_recovery_rejects_ambiguous_prepare_and_bootstrap_jobs():
    sha = "a" * 40
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "inputs": {"expected_commit_sha": sha}}
    base = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    for duplicated in (base + [base[0]], base + [base[1]]):
        with pytest.raises(ValueError, match="uniquely verified"):
            validate_recovery_run_metadata(run, duplicated, expected_run_id="42", expected_source_sha=sha)


def test_authenticated_recovery_uses_latest_job_attempt_only():
    from pathlib import Path
    script = (Path(__file__).resolve().parents[1] / "scripts/workflows/download_current_run_candidate_zips.py").read_text()
    assert 'f"{base}/jobs?filter=latest&per_page=100&page={page}"' in script

def test_aggregate_retry_rejects_malformed_and_duplicate_job_identities():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-aggregate-only-retry.yml").read_text()
    assert 'const allWorkerJobs = jobs.filter(job => job.name.startsWith("worker("));' in workflow
    assert "workerJobs.length !== allWorkerJobs.length" in workflow
    assert "prepareJobs.length !== 1" in workflow
    assert "bootstrapJobs.length !== 1" in workflow
    assert "aggregateJobs.length !== 1" in workflow

def test_recovery_accepts_authenticated_run_head_when_dispatch_inputs_absent():
    sha = "a" * 40
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "head_sha": sha}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    validate_recovery_run_metadata(run, jobs, expected_run_id="42", expected_source_sha=sha)
    with pytest.raises(ValueError, match="not authenticated"):
        validate_recovery_run_metadata({**run, "head_sha": "b" * 40}, jobs,
                                       expected_run_id="42", expected_source_sha=sha)
    with pytest.raises(ValueError, match="pinned source revision mismatch"):
        validate_recovery_run_metadata({**run, "inputs": {"expected_commit_sha": "b" * 40}},
                                       jobs, expected_run_id="42", expected_source_sha=sha)


def test_aggregate_retry_accepts_immutable_run_head_without_dispatch_inputs():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-aggregate-only-retry.yml").read_text()
    assert "const pinnedSha = run.inputs?.expected_commit_sha;" in workflow
    assert 'run.head_sha || ""' in workflow
    assert "authenticated immutable commit SHA" in workflow

def test_authenticated_recovery_rejects_missing_manifest_pair():
    sha = "a" * 40
    env = {"GITHUB_RUN_ID": "99", "CANDIDATE_ARTIFACT_RUN_ID": "42",
           "GH_REPOSITORY": "ayabenz/nav2015-agent", "GH_TOKEN": "test",
           "SOURCE_SHA": sha, "EXPECTED_PENDING_COUNT": "1",
           "EXPECTED_GLOBAL_FINGERPRINT": "b" * 64, "ANALYSIS_FINGERPRINT": "c" * 64}
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "head_sha": sha,
           "path": ".github/workflows/datascrip-candidate-inventory-hardened.yml",
           "repository": {"full_name": "ayabenz/nav2015-agent"}}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    artifacts = _recovery_artifact_response()
    artifacts["artifacts"] = [a for a in artifacts["artifacts"] if not a["name"].startswith("candidate-manifest-")]
    def fetch(url):
        if url.endswith("/42"):
            return run
        return artifacts if "/artifacts?" in url else {"jobs": jobs}
    with pytest.raises(ValueError, match="artifact set incomplete"):
        verify_recovery_run_with_github(env, fetch_json=fetch)

def test_recovery_artifact_digest_required_for_every_manifest_and_global():
    from pathlib import Path
    script = Path("scripts/workflows/download_current_run_candidate_zips.py").read_text()
    assert 'Recovery artifact lacks authenticated SHA-256 digest' in script
    artifacts = _recovery_artifact_response()
    assert all(a["digest"].startswith("sha256:") for a in artifacts["artifacts"])

def test_cross_run_recovery_preflight_is_read_only():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-recovery-preflight.yml").read_text()
    assert "workflow_dispatch:" in workflow
    assert "verify_recovery_run_with_github(env)" in workflow
    assert "actions: read" in workflow
    assert "contents: read" in workflow
    assert "promotion" in workflow and "disabled" in workflow
    assert "download_candidate_artifacts(" not in workflow
    assert "merge_candidate_results.py" not in workflow
    assert "git push" not in workflow
    assert "run_candidate_inventory_shard.py" not in workflow

def test_cross_run_preflight_publishes_a_nonpromotion_receipt():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-recovery-preflight.yml").read_text()
    assert "recovery-preflight-receipt.json" in workflow
    assert "recovery-preflight-receipt-${{ github.run_id }}" in workflow
    assert '"aggregate_executed": False' in workflow
    assert '"production_promoted": False' in workflow
    assert "if-no-files-found: error" in workflow

def test_cross_run_preflight_never_claims_fingerprint_or_zip_verification():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-recovery-preflight.yml").read_text()
    assert '"fingerprints_verified": False' in workflow
    assert '"zip_content_verified": False' in workflow
    assert "metadata-preflight-unattested" in workflow

def test_cross_run_preflight_receipt_uses_real_newline():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-recovery-preflight.yml").read_text()
    assert 'json.dumps(receipt, indent=2, sort_keys=True) + chr(10)' in workflow
    assert 'json.dumps(receipt, indent=2, sort_keys=True) + "\\\\n"' not in workflow

def test_cross_run_aggregate_replay_is_isolated_and_nonpublishing():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert "workflow_dispatch:" in workflow
    assert "actions: read" in workflow and "contents: read" in workflow
    assert "download_current_run_candidate_zips.py" in workflow
    assert "merge_candidate_results.py" in workflow
    assert "build_candidate_inventory_summary.py" in workflow
    assert "run-id: ${{ inputs.source_run_id }}" in workflow or "run-id: ${{ github.event_name == 'push' && '49222851037' || inputs.source_run_id }}" in workflow
    assert '"equivalence_verified": False' in workflow
    assert '"production_promoted": False' in workflow
    assert "candidate_manifest_sha256" in workflow
    assert "git push" not in workflow
    assert "deploy" not in workflow.lower().split("steps:")[0]
    assert "run_candidate_inventory_shard.py" not in workflow

def test_cross_run_replay_requires_catalog_and_manifest_provenance():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert 'Source candidate catalog identity/count mismatch' in workflow
    assert 'Downloaded candidate ZIP count mismatch' in workflow
    assert 'Replay manifest global fingerprint mismatch' in workflow
    assert 'Replay manifest analysis fingerprint mismatch' in workflow
    assert 'Replay manifest source SHA mismatch' in workflow
    assert 'remaining_candidate_count' in workflow

def test_cross_run_replay_checks_all_embedded_candidate_provenance():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert "for path in zips:" in workflow
    assert 'metadata.get("source_commit_sha") != os.environ["SOURCE_SHA"]' in workflow
    assert 'metadata.get("global_analysis_fingerprint") != os.environ["EXPECTED_GLOBAL_FINGERPRINT"]' in workflow
    assert 'metadata.get("analysis_fingerprint") != os.environ["ANALYSIS_FINGERPRINT"]' in workflow
    assert 'metadata.get("fingerprint_contract_version") != 3' in workflow
    assert "Unknown or duplicate recovered candidate" in workflow

def test_cross_run_replay_fails_early_without_authoritative_global_analysis():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert "Exactly one authoritative source Global Analysis artifact required" in workflow
    assert "Source Global Analysis expired or empty; fail closed" in workflow
    assert "Source Global Analysis missing authenticated SHA-256 digest" in workflow
    assert workflow.index("Fail early if authoritative Global Analysis") < workflow.index("Authenticate source and download all candidate ZIPs")

def test_hardened_retains_authoritative_global_analysis_for_recovery():
    from pathlib import Path
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text()
    section = workflow.split("name: candidate-global-analysis-${{ github.run_id }}", 1)[1].split("\\n  bootstrap:", 1)[0]
    assert "retention-days: 30" in section

def test_replay_distinguishes_workflow_head_from_source_commit():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert "source_commit_sha:" in workflow
    assert 'manifest.get("source_commit_sha") != os.environ["SOURCE_COMMIT_SHA"]' in workflow
    assert 'manifest.get("global_analysis_fingerprint") != os.environ["GLOBAL_FINGERPRINT"]' in workflow
    assert "SOURCE_SHA: ${{ inputs.source_sha }}" in workflow or "SOURCE_SHA: ${{ github.event_name == 'push' && 'daab33fe6be2a81feab1e390c9039b71bed5d6b2' || inputs.source_sha }}" in workflow
    assert workflow.count("SOURCE_SHA: ${{ inputs.source_commit_sha }}") + workflow.count("SOURCE_SHA: ${{ github.event_name == 'push' && 'f565289c909261ae48bf228cb8eb781d135b1f46' || inputs.source_commit_sha }}") >= 3

def test_replay_authenticates_fingerprints_against_source_lifecycle_plan():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert "candidate-lifecycle-plan-${{ inputs.source_run_id }}" in workflow or "candidate-lifecycle-plan-${{ github.event_name == 'push' && '49222851037' || inputs.source_run_id }}" in workflow
    assert 'plan.get("source_commit_sha") != os.environ["SOURCE_COMMIT_SHA"]' in workflow
    assert 'plan.get("global_analysis_fingerprint") != os.environ["GLOBAL_FINGERPRINT"]' in workflow
    assert 'plan.get("legacy_analysis_fingerprint") != os.environ["ANALYSIS_FINGERPRINT"]' in workflow

def test_replay_preserves_full_nonpublishing_aggregate_evidence():
    from pathlib import Path
    workflow = Path(".github/workflows/nav-hardened-cross-run-aggregate-replay.yml").read_text()
    assert "cross-run-replay-aggregate-evidence-${{ github.run_id }}" in workflow
    assert "reports/datascrip/business_process/candidate_manifest.json" in workflow
    assert "reports/datascrip/business_process/candidates/" in workflow
    assert "retention-days: 30" in workflow
    assert workflow.index("Preserve complete nonpublishing aggregate replay evidence") < workflow.index("Record nonpublishing replay receipt")


def test_advanced_hardened_dispatch_head_needs_verified_global_source_proof():
    source = "d" * 40
    run = {"id": 42, "status": "completed", "event": "workflow_dispatch",
           "head_branch": "datascrip", "head_sha": "e" * 40,
           "inputs": None}
    jobs = [{"name": "prepare", "conclusion": "success"},
            {"name": "bootstrap", "conclusion": "success"},
            {"name": "worker(shard 0, 1 candidates)", "conclusion": "success"}]
    with pytest.raises(ValueError, match="source SHA"):
        validate_recovery_run_metadata(
            run, jobs, expected_run_id="42", expected_source_sha=source)
    validate_recovery_run_metadata(
        run, jobs, expected_run_id="42", expected_source_sha=source,
        verified_global_manifest={"source_commit_sha": source})
    with pytest.raises(ValueError, match="source SHA"):
        validate_recovery_run_metadata(
            run, jobs, expected_run_id="42", expected_source_sha=source,
            verified_global_manifest={"source_commit_sha": "f" * 40})

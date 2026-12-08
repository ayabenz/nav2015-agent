from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from scripts.workflows.inventory_utils import compute_analysis_fingerprint


def _run_merge(
    tmp_path: Path, *, expected_pending: int, create_report: bool = True, create_catalog: bool = True
) -> subprocess.CompletedProcess:
    repository = Path(__file__).resolve().parents[1]
    fingerprint = "b" * 64
    analysis_fingerprint = compute_analysis_fingerprint(fingerprint)
    source_sha = "c" * 40
    candidate_dir = tmp_path / "reports/datascrip/business_process"
    candidate_dir.mkdir(parents=True, exist_ok=True)
    state_path = candidate_dir / "candidate_manifest.json"
    state_path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": analysis_fingerprint,
                "source_sha": source_sha,
                "total_candidate_count": 1,
                "completed_candidate_count": 1,
                "remaining_candidate_count": 0,
                "candidates": {
                    "Page 1": {
                        "candidate_id": "Page 1",
                        "status": "completed",
                        "global_analysis_fingerprint": fingerprint,
                        "analysis_fingerprint": analysis_fingerprint,
                        "report": "candidates/Page_1.md",
                    }
                },
            }
        )
    )
    (candidate_dir / "candidates").mkdir(exist_ok=True)
    if create_report:
        (candidate_dir / "candidates/Page_1.md").write_text("Existing report\\n")
    if create_catalog:
        catalog_dir = tmp_path / "global-analysis"
        catalog_dir.mkdir(exist_ok=True)
        (catalog_dir / "candidate_catalog.json").write_text(
            json.dumps({"candidates": [{"object": "Page 1"}]})
        )

    env = os.environ.copy()
    env.update(
        {
            "EXPECTED_GLOBAL_FINGERPRINT": fingerprint,
            "ANALYSIS_FINGERPRINT": analysis_fingerprint,
            "EXPECTED_CANDIDATE_COUNT": "1",
            "EXPECTED_PENDING_COUNT": str(expected_pending),
            "SOURCE_SHA": source_sha,
            "GITHUB_RUN_ID": "123456",
        }
    )
    return subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/merge_candidate_results.py")],
        cwd=tmp_path,
        env=env,
        text=True,
        capture_output=True,
    )


def test_merge_candidate_results_accepts_zero_pending_and_preserves_checkpoint(tmp_path: Path):
    result = _run_merge(tmp_path, expected_pending=0)

    assert result.returncode == 0, result.stdout + result.stderr
    state = json.loads(
        (tmp_path / "reports/datascrip/business_process/candidate_manifest.json").read_text()
    )
    assert state["completed_candidate_count"] == 1
    assert state["remaining_candidate_count"] == 0
    assert state["last_run_newly_completed_count"] == 0
    assert state["candidates"]["Page 1"]["status"] == "completed"
    assert "zero-work run" in result.stdout


def test_merge_candidate_results_still_fails_if_pending_results_are_missing(tmp_path: Path):
    result = _run_merge(tmp_path, expected_pending=1)

    assert result.returncode != 0
    assert "despite EXPECTED_PENDING_COUNT=1" in result.stdout + result.stderr



def test_merge_candidate_results_refuses_zero_work_when_registry_report_is_missing(tmp_path: Path):
    result = _run_merge(tmp_path, expected_pending=0)
    report = tmp_path / "reports/datascrip/business_process/candidates/Page_1.md"
    report.unlink()

    # Re-run against the same durable checkpoint after its proof file disappears.
    result = _run_merge(tmp_path, expected_pending=0, create_report=False)
    assert result.returncode != 0
    assert "Candidate aggregation is incomplete" in result.stdout + result.stderr



def test_merge_candidate_results_requires_authoritative_global_catalog(tmp_path: Path):
    result = _run_merge(tmp_path, expected_pending=0, create_catalog=False)

    assert result.returncode != 0
    assert "Missing Global Analysis candidate_catalog.json" in result.stdout + result.stderr

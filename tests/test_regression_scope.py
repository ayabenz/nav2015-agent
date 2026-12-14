import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "workflows"))
from regression_scope import classify


def test_safe_documentation_and_reviewed_orchestration_skip_full():
    result = classify(["README.md", "scripts/workflows/knowledge_trigger.py",
                       "tests/test_knowledge_trigger.py"], event="push")
    assert result["full_required"] is False


def test_unclassified_or_semantic_changes_force_full():
    for path in ("src/nav_ai/analysis/source_discovery.py",
                 "scripts/workflows/regression_scope.py",
                 ".github/workflows/datascrip-candidate-inventory-hardened.yml",
                 "src/nav_ai/knowledge_snapshot.py"):
        assert classify([path], event="push")["full_required"] is True
        assert classify(["README.md", path], event="push")["full_required"] is True


def test_unknown_or_forced_runs_fail_closed():
    for event in ("schedule", "workflow_dispatch", "pull_request"):
        assert classify(["README.md"], event=event)["full_required"] is True
    assert classify([], event="push")["full_required"] is True
    assert classify(["README.md"], event="push", force_full=True)["full_required"] is True
    assert classify(["../README.md"], event="push")["full_required"] is True


def test_workflow_has_nightly_full_gate_and_no_nightly_cache_reuse():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/knowledge-lifecycle-validation.yml").read_text()
    assert "cron: '17 19 * * *'" in workflow
    assert "from regression_scope import classify" in workflow
    assert "os.environ['EVENT'] == 'push' and r.reusable(" in workflow
    assert "github.event_name == 'push'" in workflow


def test_hardened_manifest_iteration_is_focused_but_acceptance_forces_full():
    changed = ["scripts/workflows/validate_reusable_manifests.py",
               "tests/test_candidate_fingerprint_contract.py"]
    assert classify(changed, event="push")["full_required"] is False
    assert classify(changed + ["src/nav_ai/knowledge_snapshot.py"], event="push")["full_required"] is True
    assert classify(changed, event="workflow_dispatch")["full_required"] is True
    assert classify(changed, event="schedule")["full_required"] is True


def test_hardened_aggregate_downloader_iteration_is_focused():
    changed = ["scripts/workflows/download_current_run_candidate_zips.py",
               "tests/test_download_current_run_candidate_zips.py"]
    assert classify(changed, event="push")["full_required"] is False
    assert classify(changed + [".github/workflows/knowledge-lifecycle-validation.yml"], event="push")["full_required"] is True
    assert classify(changed, event="workflow_dispatch")["full_required"] is True


def test_discovery_comparator_iteration_skips_full_but_acceptance_does_not():
    changed = ["scripts/workflows/compare_hardened_discovery.py",
               "tests/test_compare_hardened_discovery.py"]
    assert classify(changed, event="push")["full_required"] is False
    assert classify(changed, event="workflow_dispatch")["full_required"] is True


def test_hardened_timing_only_changes_skip_full_regression_on_push():
    assert classify(
        ["scripts/workflows/summarize_hardened_timings.py",
         "tests/test_summarize_hardened_timings.py"],
        event="push",
    )["full_required"] is False


def test_hardened_workflow_changes_still_require_full_regression():
    assert classify(
        [".github/workflows/datascrip-candidate-inventory-hardened.yml"],
        event="push",
    )["full_required"] is True

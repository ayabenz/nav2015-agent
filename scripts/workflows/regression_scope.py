"""Fail-closed impact classification for lifecycle CI.

Only explicitly reviewed, non-semantic changes may skip full regression.
Unknown files, deleted files and forced acceptance runs require full regression.
"""
from __future__ import annotations

SAFE_FILES = frozenset({
    "README.md", "MASTER_PLAN.md", "EXECUTION_PLAN.md",
    "EXECUTION_STATE.json", "EXECUTION_STATUS.md", "EXECUTION_LOG.md",
    "scripts/workflows/knowledge_trigger.py",
    "scripts/workflows/plan_knowledge_run.py",
    "scripts/workflows/discover_knowledge_runs.py",
    "tests/test_knowledge_trigger.py",
    "tests/test_knowledge_workflow_discovery.py",
    "tests/test_regression_scope.py",
    # Hardened discovery optimization iteration: focused provenance/fingerprint
    # tests always run; fresh full regression remains mandatory for acceptance.
    "scripts/workflows/validate_reusable_manifests.py",
    "tests/test_candidate_fingerprint_contract.py",
    "scripts/workflows/download_current_run_candidate_zips.py",
    "tests/test_download_current_run_candidate_zips.py",
    "scripts/workflows/compare_hardened_discovery.py",
    "tests/test_compare_hardened_discovery.py",
    # Observability-only job timing report does not alter Hardened outputs.
    "scripts/workflows/summarize_hardened_timings.py",
    "tests/test_summarize_hardened_timings.py",
})
SAFE_TEST_PREFIXES = (
    "tests/test_knowledge_",
)

def classify(changed: list[str], *, event: str, force_full: bool = False) -> dict:
    if force_full or event in {"schedule", "workflow_dispatch"}:
        return {"full_required": True, "reason": "scheduled_or_acceptance_full"}
    if event != "push" or not changed:
        return {"full_required": True, "reason": "unknown_change_or_event"}
    if any(not isinstance(p, str) or not p or p.startswith("/") or ".." in p.split("/") for p in changed):
        return {"full_required": True, "reason": "invalid_changed_path"}
    if all(p in SAFE_FILES or (p.startswith(SAFE_TEST_PREFIXES) and p.endswith(".py")) for p in changed):
        return {"full_required": False, "reason": "reviewed_low_risk_change"}
    return {"full_required": True, "reason": "high_risk_or_unclassified"}

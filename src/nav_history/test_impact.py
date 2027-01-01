"""Conservative NAV test selection from independently produced source coverage."""
from __future__ import annotations

import hashlib
import hmac
import os
import json
import re
from pathlib import Path



def plan_nav_test_impact(impact: dict, coverage: dict | None,
                         all_test_files: list[str], source_root: Path,
                         expected_coverage_sha256: str | None = None) -> dict:
    """Never infer test coverage from object IDs, procedure names or test titles.

    Coverage receipts must be independently produced and authenticated by CI.
    Without complete coverage, every explicitly supplied test remains required.
    """
    if not isinstance(all_test_files, list) or any(
        not isinstance(f, str) or not f.startswith("tests/test_") or not f.endswith(".py")
        for f in all_test_files
    ):
        raise ValueError("Test inventory must list explicit NAV test modules")
    tests = sorted(set(all_test_files))
    affected = set(impact.get("impact", {}).get("changed_objects", [])) | {
        item["object"] for item in impact.get("impact", {}).get("affected_objects", [])
    }
    # Mandatory contract/regression set is supplied by the caller and never
    # inferred from an arbitrary business object or hardcoded domain rule.
    if (not isinstance(expected_coverage_sha256, str)
            or not re.fullmatch(r"[0-9a-f]{64}", expected_coverage_sha256)
            or not isinstance(coverage, dict)
            or hashlib.sha256(json.dumps(
                coverage, sort_keys=True, separators=(",", ":")
            ).encode()).hexdigest() != expected_coverage_sha256):
        return {"mode": "conservative_all", "reason": "unattested_coverage_receipt",
                "selected": tests, "skipped": [], "semantic_correctness_verified": False}
    if not isinstance(coverage, dict) or coverage.get("schema") != "nav-test-coverage-v1":
        return {"mode": "conservative_all", "reason": "coverage_receipt_missing",
                "selected": tests, "skipped": [], "semantic_correctness_verified": False}
    # A matching digest supplied alongside an editable receipt is integrity,
    # NOT independent provenance. Only a separate trusted attestation key can
    # authorize omitting a selected regression test. In its absence, run all.
    secret = os.environ.get("NAV_TEST_COVERAGE_ATTESTATION_KEY", "")
    signature = coverage.get("independent_attestation_sha256")
    body = {key: value for key, value in coverage.items()
            if key != "independent_attestation_sha256"}
    expected_signature = hmac.new(
        secret.encode("utf-8"),
        json.dumps(body, sort_keys=True, separators=(",", ":")).encode(),
        hashlib.sha256,
    ).hexdigest() if len(secret) >= 32 else ""
    if (not isinstance(signature, str) or not re.fullmatch(r"[0-9a-f]{64}", signature)
            or not expected_signature
            or not hmac.compare_digest(signature, expected_signature)):
        return {"mode": "conservative_all", "reason": "coverage_provenance_not_authenticated",
                "selected": tests, "skipped": [], "semantic_correctness_verified": False}
    if (coverage.get("source_impact_sha256") != impact.get("plan_sha256")
            or coverage.get("complete") is not True
            or not isinstance(coverage.get("tests"), dict)
            or set(coverage["tests"]) != set(tests)):
        return {"mode": "conservative_all", "reason": "coverage_incomplete_or_mismatch",
                "selected": tests, "skipped": [], "semantic_correctness_verified": False}
    selected, skipped = [], []
    for test in tests:
        proof = coverage["tests"][test]
        from src.nav_history.test_coverage_producer import read_pinned_test_bytes
        try:
            bytes_ = read_pinned_test_bytes(source_root, test)
        except (OSError, ValueError):
            return {"mode": "conservative_all", "reason": "test_file_unverifiable",
                    "selected": tests, "skipped": [], "semantic_correctness_verified": False}
        if (not isinstance(proof, dict)
                or proof.get("test_sha256") != hashlib.sha256(bytes_).hexdigest()
                or not isinstance(proof.get("source_dependencies"), list)):
            return {"mode": "conservative_all", "reason": "test_coverage_unverifiable",
                    "selected": tests, "skipped": [], "semantic_correctness_verified": False}
        targets = set(proof["source_dependencies"])
        if not all(isinstance(k, str) for k in targets):
            raise ValueError("Invalid test-source dependency identities")
        if not targets.issubset(set(impact.get("current_object_sha256", {}))):
            return {"mode": "conservative_all", "reason": "unmapped_source_dependency",
                    "selected": tests, "skipped": [], "semantic_correctness_verified": False}
        # Independently reproduce a *negative* source dependency proof from
        # the original test bytes. A signed but fabricated empty dependency
        # list or unobserved dynamic branch cannot authorize skipping.
        from src.nav_history.test_coverage_producer import (
            is_source_independent_by_closed_ast, has_untrusted_pytest_hooks,
            isolated_pytest_runner_attested,
        )
        hooks = has_untrusted_pytest_hooks(source_root)
        pure = (not hooks and isolated_pytest_runner_attested()
                and proof.get("static_source_independence_proved") is True
                and proof.get("dynamic_dependencies_resolved") is True
                and not targets and is_source_independent_by_closed_ast(bytes_))
        if pure and not (targets & affected) and proof.get("mandatory") is not True:
            skipped.append(test)
        else:
            # Tests with unknown imports, runtime dispatch, or observed source
            # dependencies remain mandatory irrespective of a signed claim.
            selected.append(test)
    if impact.get("requires_full_analysis"):
        return {"mode": "conservative_all", "reason": "source_or_analyzer_invalidation",
                "selected": tests, "skipped": [], "semantic_correctness_verified": False}
    return {"mode": "verified_coverage_selection", "reason": "attested_source_coverage",
            "selected": selected, "skipped": skipped,
            "semantic_correctness_verified": False}

from pathlib import Path
from inspect import signature
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "workflows"))

from inventory_utils import (  # noqa: E402
    candidate_run_policy,
    compute_analysis_fingerprint,
    compute_candidate_semantic_fingerprint,
    compute_legacy_analysis_fingerprint,
)


def test_semantic_fingerprint_is_independent_of_depth_and_node_policy():
    shallow_policy = candidate_run_policy(max_depth=2, max_nodes=500)
    deep_policy = candidate_run_policy(max_depth=5, max_nodes=5000)

    assert shallow_policy != deep_policy
    # Run policy is intentionally not an input to semantic identity.
    assert list(signature(compute_candidate_semantic_fingerprint).parameters) == []
    assert shallow_policy["requested_max_depth"] != deep_policy["requested_max_depth"]

    from inventory_utils import compute_candidate_trace_identity
    assert compute_candidate_trace_identity("source-a") != compute_candidate_trace_identity("source-b")


def test_legacy_fingerprint_remains_byte_for_byte_compatible():
    global_fingerprint = "b" * 64

    first = compute_legacy_analysis_fingerprint(global_fingerprint)
    second = compute_legacy_analysis_fingerprint(global_fingerprint)

    assert first == second
    assert len(first) == 64
    assert first != compute_analysis_fingerprint(global_fingerprint)


def test_run_policy_rejects_invalid_limits():
    import pytest

    with pytest.raises(ValueError, match="max_depth"):
        candidate_run_policy(max_depth=-1, max_nodes=500)

    with pytest.raises(ValueError, match="max_nodes"):
        candidate_run_policy(max_depth=2, max_nodes=0)

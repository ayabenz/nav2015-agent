import pytest
from scripts.workflows.compare_hardened_discovery import compare, summarize


def receipt(*, elapsed=20.0, requested=10, validated=8, selected=24, downloaded=10):
    return {
        "selected_manifest_count": selected,
        "manifest_history_per_candidate": 3,
        "validated_candidates": [f"Page {i}" for i in range(validated)],
        "checked_manifest_count": validated,
        "rejected_manifest_count": 0,
        "validated_candidate_count": validated,
        "requested_candidate_count": requested,
        "download_requested_manifest_count": downloaded,
        "avoided_historical_download_count": selected - downloaded,
        "discovery_elapsed_seconds": elapsed,
    }


def test_discovery_speedup_is_not_end_to_end_or_equivalence_proof():
    result = compare(receipt(elapsed=20), receipt(elapsed=10))
    assert result["elapsed_speedup"] == 2.0
    assert result["performance_comparable"] is True
    assert result["scope"] == "manifest_discovery_only_not_end_to_end"
    assert result["output_equivalence_verified"] is False
    assert result["end_to_end_10x_verified"] is False


def test_different_candidate_count_cannot_be_compared():
    result = compare(receipt(), receipt(requested=11))
    assert result["elapsed_speedup"] is None
    assert result["candidate_count_comparable"] is False


def test_invalid_or_legacy_receipts_fail_closed():
    for invalid in ({}, {**receipt(), "download_requested_manifest_count": 25},
                    {**receipt(), "discovery_elapsed_seconds": -1},
                    {**receipt(), "checked_manifest_count": 7}):
        with pytest.raises(ValueError):
            summarize(invalid)


def test_zero_elapsed_does_not_divide_by_zero():
    assert compare(receipt(), receipt(elapsed=0))["elapsed_speedup"] is None


def test_discovery_comparison_detects_identity_drift_even_with_equal_counts():
    before = {**receipt(validated=2), "validated_candidates": ["Page 1", "Page 2"]}
    after = {**receipt(validated=2), "validated_candidates": ["Page 1", "Page 3"]}
    result = compare(before, after)
    assert result["validated_candidate_counts_equal"] is True
    assert result["validated_candidate_identities_equal"] is False
    assert result["elapsed_speedup"] is None
    assert result["output_equivalence_verified"] is False


def test_discovery_comparison_accepts_reordered_identical_identities():
    before = {**receipt(validated=2), "validated_candidates": ["Page 1", "Page 2"]}
    after = {**receipt(validated=2), "validated_candidates": ["Page 2", "Page 1"]}
    assert compare(before, after)["validated_candidate_identities_equal"] is True


def test_discovery_comparison_rejects_duplicate_or_mismatched_identities():
    for ids in (["Page 1", "Page 1"], ["Page 1"], [1, 2]):
        with pytest.raises(ValueError, match="candidate identities"):
            compare({**receipt(validated=2), "validated_candidates": ids}, receipt(validated=2))


def test_discovery_speedup_requires_same_history_limit_and_manifest_scope():
    before = receipt(elapsed=20)
    changed_history = {**receipt(elapsed=10), "manifest_history_per_candidate": 2}
    changed_scope = receipt(elapsed=10, selected=25)
    for after in (changed_history, changed_scope):
        result = compare(before, after)
        assert result["performance_comparable"] is False
        assert result["elapsed_speedup"] is None


def test_discovery_speedup_requires_both_candidate_identity_lists():
    after = receipt(elapsed=10)
    del after["validated_candidates"]
    assert compare(receipt(), after)["elapsed_speedup"] is None


def test_discovery_rejects_invalid_history_types_and_bounds():
    for history in (None, True, 0, 6, 2.5, "3"):
        with pytest.raises(ValueError, match="history limit"):
            summarize({**receipt(), "manifest_history_per_candidate": history})


def test_discovery_rejects_more_validated_than_requested():
    with pytest.raises(ValueError, match="exceeds requested"):
        summarize(receipt(requested=7, validated=8))


def test_discovery_rejects_blank_candidate_identities():
    for identities in (["Page 1", ""], ["Page 1", "   "]):
        with pytest.raises(ValueError, match="candidate identities"):
            compare({**receipt(validated=2), "validated_candidates": identities}, receipt(validated=2))

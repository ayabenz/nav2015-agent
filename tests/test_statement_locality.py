"""Contract tests: local proximity is helpful but not causal proof."""
from nav_ai.statement_locality import statement_locality


def _row(line, kind, *terms):
    return {"line": line, "kind": kind, "matched_query_terms": list(terms)}


def test_unrelated_far_statements_do_not_create_local_condition_effect():
    rows = [_row(10, "condition", "invoice"),
            _row(90, "effect", "amount")]
    result = statement_locality(rows)
    assert result["score"] == 4
    assert not result["condition_effect_near"]
    assert not result["causal_answer_verified"]


def test_adjacent_condition_effect_only_increases_retrieval_score():
    far = statement_locality([
        _row(10, "condition", "charge"), _row(80, "effect", "amount")])
    near = statement_locality([
        _row(10, "condition", "charge"), _row(11, "effect", "amount")])
    assert near["score"] > far["score"]
    assert near["line_start"] == 10 and near["line_end"] == 11
    assert near["condition_effect_near"]
    assert not near["cfg_path_verified"]
    assert not near["data_flow_verified"]


def test_repeated_single_term_cannot_fabricate_multiterm_evidence():
    repeated = statement_locality([_row(i, "effect", "posting")
                                   for i in range(10, 15)])
    assert repeated["score"] == 4
    assert repeated["matched_terms"] == ["posting"]


def test_reject_invalid_window_budget():
    import pytest
    with pytest.raises(ValueError):
        statement_locality([], span=0)

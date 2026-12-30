"""P1: source-bound multi-hop VAR candidates; not proof of runtime execution."""
from nav_ai.analysis.interprocedural import _compose_bounded_transitive_var_candidates


def _edge(caller, callee, *, formal="Header", actual="Document",
          effects=None, valid=True, typed=True):
    return {
        "graph_caller": caller, "graph_callee": callee,
        "call_sites": [{
            "argument_count_valid": valid,
            "arguments": [{
                "parameter": formal, "argument": actual,
                "by_reference": True, "formal_type": "Record 81",
                "type_match": typed,
            }],
        }],
        "source_bound_var_effects": {
            "status": "static_candidates",
            "mapped_effects": {1: list(effects or [])},
        },
    }


def test_three_hop_var_record_lineage_is_candidate_not_final_value():
    first = _edge("A", "B", formal="Header", actual="Main")
    middle = _edge("B", "C", formal="Journal", actual="Header")
    last = _edge("C", "D", effects=[{
        "target": 'Journal."Posting Date"', "expression": "PostingDate",
        "callee_line": 17, "callee_source_file": "last.txt",
    }], formal="Inner", actual="Journal")
    # C->D writes C.Journal; B->C maps C.Journal to B.Header;
    # A->B maps B.Header to A.Main.
    report = _compose_bounded_transitive_var_candidates([first, middle, last])
    assert report["analysis"] == "bounded_source_bound_transitive_var_candidates"
    assert report["causal_claim_verified"] is False
    assert report["runtime_evaluated"] is False
    final = first["possible_transitive_var_effects"]
    assert len(final) == 1
    assert final[0]["target"] == 'Main."Posting Date"'
    assert final[0]["expression"] == "PostingDate"
    assert final[0]["source_file"] == "last.txt"
    assert final[0]["path"] == ["A", "B", "C", "D"]
    assert final[0]["status"] == "Possible"
    assert final[0]["final_value_verified"] is False


def test_mismatched_type_and_bad_arity_block_transitive_propagation():
    for kwargs in ({"typed": False}, {"valid": False}):
        parent = _edge("A", "B", formal="Header", actual="Main", **kwargs)
        child = _edge("B", "C", effects=[{
            "target": "Header.Status", "expression": "Released",
        }])
        out = _compose_bounded_transitive_var_candidates([parent, child])
        assert parent["possible_transitive_var_effects"] == []
        assert out["coverage_gaps"]


def test_cycle_is_bounded_and_not_reported_as_verified():
    first = _edge("A", "B")
    second = _edge("B", "A")
    out = _compose_bounded_transitive_var_candidates([first, second])
    assert "transitive_cycle" in out["coverage_gaps"]
    assert out["effect_count"] == 0


def test_depth_budget_and_missing_direct_effect_are_explicit():
    first = _edge("A", "B")
    second = _edge("B", "C", effects=[{"target": "Header.Status", "expression": "Released"}])
    third = _edge("C", "D")
    out = _compose_bounded_transitive_var_candidates([first, second, third], max_hops=1)
    assert first["possible_transitive_var_effects"] == []
    assert "transitive_depth_budget" in out["coverage_gaps"]


def test_non_static_child_is_not_silently_treated_as_evidence():
    first = _edge("A", "B")
    second = _edge("B", "C")
    second["source_bound_var_effects"]["status"] = "budget_exhausted"
    out = _compose_bounded_transitive_var_candidates([first, second])
    assert "callee_effects_budget_exhausted" in out["coverage_gaps"]
    assert first["possible_transitive_var_effects"] == []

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


def test_callsite_cfg_guards_preserve_if_and_loop_without_claiming_execution():
    from nav_ai.analysis.interprocedural import _annotate_callsite_cfg_guards
    body = """PROCEDURE Apply@1(VAR Header@2 : Record 81);
BEGIN
  IF AllowPosting THEN BEGIN
    WHILE HasMore DO
      Engine.Execute(Header);
  END;
END;"""
    lines = body.splitlines()
    line = next(i for i, value in enumerate(lines, 1)
                if "Engine.Execute" in value)
    sites = [{"line": line}]
    _annotate_callsite_cfg_guards({"raw": body, "line_start": 1}, sites)
    site = sites[0]
    assert site["caller_cfg_guard_status"] == "static_guard_paths"
    assert site["caller_execution_verified"] is False
    paths = site["caller_cfg_guards"]
    assert len(paths) == 1
    assert paths[0][0]["if"] == "AllowPosting"
    assert paths[0][0]["outcome"] is True
    assert paths[0][1]["loop"] == "while_do"
    assert paths[0][1]["iteration_count_verified"] is False


def test_callsite_missing_cfg_does_not_invent_guard_path():
    from nav_ai.analysis.interprocedural import _annotate_callsite_cfg_guards
    sites = [{"line": 40}]
    _annotate_callsite_cfg_guards(
        {"raw": "PROCEDURE Broken();", "line_start": 39}, sites)
    assert sites[0]["caller_cfg_guards"] == []
    assert sites[0]["caller_cfg_guard_status"] == "unresolved_no_BEGIN"


def test_p2_transitive_scalar_var_remains_possible_not_runtime_value():
    first = _edge("A", "B", formal="Count", actual="Total")
    first["call_sites"][0]["arguments"][0]["formal_type"] = "Integer"
    second = _edge("B", "C", effects=[{
        "target": "Count", "expression": "Count + 1",
        "callee_line": 13, "callee_source_file": "nested.txt",
    }])
    report = _compose_bounded_transitive_var_candidates([first, second])
    assert first["possible_transitive_var_effects"][0]["target"] == "Total"
    assert first["possible_transitive_var_effects"][0]["status"] == "Possible"
    assert first["possible_transitive_var_effects"][0]["final_value_verified"] is False
    assert report["causal_claim_verified"] is False


def test_p2_scalar_var_must_not_inherit_a_record_field():
    first = _edge("A", "B", formal="Count", actual="Total")
    first["call_sites"][0]["arguments"][0]["formal_type"] = "Integer"
    second = _edge("B", "C", effects=[{
        "target": "Count.Status", "expression": "Released",
    }])
    report = _compose_bounded_transitive_var_candidates([first, second])
    assert first["possible_transitive_var_effects"] == []
    assert "unresolved_transitive_var_alias" in report["coverage_gaps"]


def test_p6_var_paths_keep_distinct_callsite_guards_without_inventing_reachability():
    parent = _edge("A", "B", formal="Header", actual="First")
    first = parent["call_sites"][0]
    first["line"] = 9
    first["source_file"] = "A.txt"
    first["caller_cfg_guards"] = [[{"if": "Allowed", "outcome": True}]]
    first["caller_cfg_guard_status"] = "static_guard_paths"
    second = {
        **first, "line": 20,
        "arguments": [{**first["arguments"][0], "argument": "Second"}],
        "caller_cfg_guards": [[{"if": "Allowed", "outcome": False}]],
    }
    parent["call_sites"].append(second)
    child = _edge("B", "C", effects=[{
        "target": "Header.Status", "expression": "Release",
        "callee_source_file": "C.txt", "callee_line": 4,
    }])
    _compose_bounded_transitive_var_candidates([parent, child])
    results = parent["possible_transitive_var_effects"]
    assert {(r["caller_callsite_line"], r["target"]) for r in results} == {
        (9, "First.Status"), (20, "Second.Status")}
    assert all(r["joint_path_feasibility_verified"] is False for r in results)
    assert results[0]["caller_guard_paths"] != results[1]["caller_guard_paths"]


def test_p6_three_hop_guard_lineage_keeps_both_known_caller_scopes():
    first = _edge("A", "B", formal="Outer", actual="Top")
    middle = _edge("B", "C", formal="Inner", actual="Outer")
    last = _edge("C", "D", effects=[{
        "target": "Inner.Status", "expression": "Modified",
        "callee_source_file": "D.txt", "callee_line": 18,
    }])
    first["call_sites"][0].update({
        "line": 10, "caller_cfg_guards": [[{"if": "Ready", "outcome": True}]],
        "caller_cfg_guard_status": "static_guard_paths",
    })
    middle["call_sites"][0].update({
        "line": 20, "caller_cfg_guards": [[{"if": "Selected", "outcome": False}]],
        "caller_cfg_guard_status": "static_guard_paths",
    })
    _compose_bounded_transitive_var_candidates([first, middle, last])
    lineage = first["possible_transitive_var_effects"][0]["guard_lineage"]
    assert len(lineage) == 2
    assert [hop["line"] for hop in lineage] == [10, 20]
    assert lineage[0]["paths"][0][0]["if"] == "Ready"
    assert lineage[1]["paths"][0][0]["if"] == "Selected"
    assert first["possible_transitive_var_effects"][0]["joint_path_feasibility_verified"] is False

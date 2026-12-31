"""One-shot P3-P5 unseen retrieval/CFG holdout, independent fixtures.

These are synthetic source contracts; they do not prove NAV semantic answer
accuracy. Once CI opens this set it becomes regression, not fresh holdout.
"""
from nav_ai.answer_quality_source_discovery import query_variants, merge_ranked_sources
from nav_ai.answer_quality_cfg_reasoning import analyze_static_cfg
from nav_ai.answer_quality_evidence_fusion import fuse_evidence


def test_unseen_entity_reformulation_preserves_multiword_identity():
    queries = [
        ("Why does the Freight Allocation Ledger fail?", "Freight Allocation Ledger"),
        ("Kenapa validasi Purchase Refund Matrix berhenti?", "Purchase Refund Matrix"),
        ("Apa dampak pada 'Trade Cost Matrix'?", None),
        ('Jelaskan "Budget Reconciliation Policy" saat posting', "Budget Reconciliation Policy"),
    ]
    for question, expected in queries:
        variants = query_variants(question, max_variants=2)
        assert len(variants) <= 2
        if expected is not None:
            assert expected in variants


def test_unseen_hybrid_candidate_merging_does_not_duplicate_identity():
    first = {"candidates": [{"target": "Codeunit 91331", "symbol": "ApprovalMatrix",
                              "line_start": 71, "rank_score": 2.0}]}
    extra = {"candidates": [{"target": "Codeunit 91331", "symbol": "ApprovalMatrix",
                              "line_start": 71, "rank_score": 4.0},
                             {"target": "Page 90231", "symbol": "Payment Control",
                              "line_start": 1, "rank_score": 1.0}]}
    out = merge_ranked_sources(first, [extra])
    assert len(out["candidates"]) == 2
    assert out["candidates"][0]["rank_score"] == 4.0
    assert out["full_search_coverage_verified"] is False


def test_unseen_cfg_branch_effect_and_assignment_retains_guard():
    envelope = {"result": {"target": "Codeunit 99101.AdjustBalance",
        "evidence": {"source_file": "codeunit/Codeunit99101.txt"},
        "control_flow": {"runtime_evaluated": False, "nodes": [
            {"type": "if", "condition": "CreditLimit < OpenAmount",
             "true_branch": {"type": "block", "children": [
                 {"type": "statement", "line_start": 201,
                  "source": "ERROR(Text007);"},
                 {"type": "statement", "line_start": 202,
                  "source": "Balance := OpenAmount - CreditLimit;"}]},
             "false_branch": {"type": "statement", "line_start": 204,
                              "source": "Balance := OpenAmount;"}}]},
        "assignment_flow_analysis": {"final_path_count": 2}}}
    out = analyze_static_cfg(envelope, expected_target="Codeunit99101.AdjustBalance")
    assert len(out["events"]) == 3
    true_effects = [x for x in out["events"] if x["path_predicates"][0]["required_branch"]]
    assert {x["operation"] for x in true_effects} == {"ERROR", "ASSIGN"}
    assert all(x["path_predicates"][0]["condition"] == "CreditLimit < OpenAmount"
               for x in out["events"])
    assert out["transitive_VAR_verified"] is False
    hybrid = fuse_evidence(ranked={"candidates":[]}, source_reads=[],
                           dependency={"blocked":[]}, cfg=[out])
    assert len(hybrid["cfg_effects"]) == 3
    assert not hybrid["semantic_answer_verified"]

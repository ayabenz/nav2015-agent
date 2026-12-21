"""Focused reusable P0-P2 contracts (not semantic NAV source acceptance)."""
from __future__ import annotations

import pytest

from nav_ai.answer_quality_planner import (
    make_plan, replan_from_evidence, understand_question,
)
from nav_ai.answer_quality_evaluation import evaluate, validate_cases


@pytest.mark.parametrize("question,expected", [
    ("Mengapa validasi transaksi dapat ditolak?", {"reverse_reasoning", "conditional"}),
    ("Bandingkan dampak perubahan nilai terhadap proses hilir", {"comparison", "impact"}),
    ("Tunjukkan semua entitas yang memenuhi kondisi ini", {"enumeration", "entity_discovery", "conditional"}),
    ("Dari mana asal nilai sebelum dilakukan assignment?", {"data_lineage"}),
    ("Bagaimana jika suatu record diubah?", {"forward_reasoning"}),
    ("Codeunit 70210", {"object_or_source"}),
])
def test_compositional_intent_on_novel_paraphrases(question, expected):
    result = understand_question(question)
    assert expected.issubset(set(result["intents"]))
    assert result["semantic_answer_verified"] is False
    assert result["proof_requirements"]


def test_unknown_wording_does_not_silently_claim_process():
    result = understand_question("operasi tertentu")
    assert result["primary_intent"] == "entity_discovery"
    assert "business_process" not in result["intents"]


def test_plan_is_dynamic_and_never_confuses_retrieved_with_verified():
    plan = make_plan("Mengapa kondisi ini menolak perubahan nilai?")
    assert plan["unmet_requirements"]
    original = plan["requirements"]
    partial = replan_from_evidence(plan, {
        original[0]: "verified", original[1]: "retrieved",
    })
    assert original[0] not in partial["unmet_requirements"]
    assert original[1] in partial["unmet_requirements"]
    assert partial["understanding"] == plan["understanding"]
    assert partial["complete"] is False
    completed = replan_from_evidence(plan, {k: "verified" for k in original})
    assert completed["complete"] is True
    assert completed["tasks"] == []


def test_reader_budget_does_not_invent_provenance():
    plan = make_plan("Codeunit 90401", max_source_reads=0)
    assert "get_object_source" not in plan["tasks"]
    assert not plan["semantic_answer_verified"]


def test_sealed_holdout_rejects_wrong_digest_and_duplicates():
    cases = [
        {"case_id": "a", "question": "Pertanyaan alpha", "split": "development",
         "expected_intents": ["entity_discovery"], "expected_claims": [],
         "expected_abstain": True},
        {"case_id": "b", "question": "Pertanyaan beta", "split": "holdout",
         "expected_intents": ["impact"], "expected_claims": ["independently-verified-fact"],
         "expected_abstain": False},
    ]
    digest = validate_cases(cases)
    with pytest.raises(ValueError):
        evaluate(cases, [], split="holdout", source_sha="commit", gold_sha256="wrong")
    result = evaluate(cases, [], split="holdout", source_sha="commit", gold_sha256=digest)
    assert result["semantic_accuracy"] == 0
    assert result["accepted"] is False
    with pytest.raises(ValueError):
        validate_cases(cases + [{**cases[0], "case_id": "c", "split": "regression"}])


def test_citations_cannot_substitute_for_semantic_claims():
    cases = [{"case_id": "n", "question": "Pertanyaan lain", "split": "regression",
              "expected_intents": ["impact"], "expected_claims": ["fact-1"],
              "expected_abstain": False}]
    observed = [{"case_id": "n", "intents": ["impact"], "verified_claim_ids": [],
                 "asserted_claim_ids": ["fact-1"], "abstained": False,
                 "citations": ["a/b.txt:1-2", "a/b.txt:3-4"]}]
    result = evaluate(cases, observed, split="regression", source_sha="commit")
    assert result["intent_accuracy"] == 1
    assert result["semantic_accuracy"] == 0
    assert result["unsupported_claim_count"] == 1


def test_orchestrator_uses_dynamic_discovery_for_unseen_question(monkeypatch):
    """Test actual orchestrator dispatch, not merely a planner task list."""
    from nav_ai import agent_contract, business_process_orchestrator
    from nav_ai import bpr_native_evidence

    calls = []

    def fake_call(tool, args):
        calls.append((tool, args))
        return {"status": "unresolved", "result": {}}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(
        business_process_orchestrator, "retrieve_business_evidence",
        lambda *args, **kwargs: {"status": "unresolved", "evidence": [],
                                "ambiguous": False, "related_paths": []},
    )
    monkeypatch.setattr(
        bpr_native_evidence, "correlate",
        lambda *args, **kwargs: {"status": "unavailable", "runtime_verified": False},
    )
    result = business_process_orchestrator.orchestrate_business_process(
        "Temukan seluruh entitas yang memenuhi kondisi tertentu",
        inspect_source=True, max_steps=2, max_source_reads=1,
    )
    executed = {tool for tool, _ in calls}
    assert {"search_symbols", "search_object_source"}.issubset(executed)
    assert result["reasoning_plan"]["complete"] is False
    assert result["answer_ready"] is False
    assert result["planner_tool_results"]["search_symbols"]["semantic_verified"] is False

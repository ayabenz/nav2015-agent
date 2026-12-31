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
    assert "read_nav_object_cal_source" not in plan["tasks"]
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
    assert "search_nav_source_symbols" in executed
    assert "search_nav_object_source_previews" not in executed
    # The source-search contract requires an actual canonical target; a
    # free-form question cannot be passed as its query parameter.
    assert result["reasoning_plan"]["complete"] is False
    assert result["answer_ready"] is False
    assert result["planner_tool_results"]["search_nav_source_symbols"]["semantic_verified"] is False


def test_source_ranking_prefers_queried_identity_without_claim_promotion():
    from nav_ai.answer_quality_source_discovery import rank_source_candidates
    question = "Mengapa penghapusan Invoice Queue Profile gagal?"
    payload = {
        "search_nav_source_symbols": {
            "status": "answered",
            "result": {"evidence": [
                {"kind": "object", "object_type": "Table", "object_id": 45678,
                 "name": "Invoice Queue Profile", "object_name": "Invoice Queue Profile",
                 "source_file": "table/Table45678.txt",
                 "source_sha256": "a" * 64, "line": 1},
                {"kind": "object", "object_type": "Report", "object_id": 12345,
                 "name": "Invoice", "object_name": "Invoice",
                 "source_file": "report/Report12345.txt",
                 "source_sha256": "b" * 64, "line": 1},
            ]},
        },
    }
    output = rank_source_candidates(question, payload)
    assert output["status"] == "candidates_found"
    assert output["candidates"][0]["target"] == "Table 45678"
    assert output["candidates"][0]["source_sha256"] == "a" * 64
    assert output["verified_claims"] == 0
    assert not output["semantic_answer_verified"]


def test_source_ranking_rejects_unspecified_object_identity():
    from nav_ai.answer_quality_source_discovery import rank_source_candidates
    result = rank_source_candidates("Why is the posting disabled?", {
        "search_nav_source_symbols": {"result": {"evidence": [
            {"kind": "variable", "name": "Posting", "source_file": "a.txt"},
        ]}}
    })
    assert result["candidates"] == []
    assert result["status"] == "unresolved"


def test_orchestrator_reads_ranked_source_candidate_for_unseen_entity(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []

    def fake_call(tool, args):
        calls.append((tool, args))
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [
                {"kind": "object", "object_type": "Table", "object_id": 45678,
                 "name": "Invoice Queue Profile", "object_name": "Invoice Queue Profile",
                 "line": 51, "object_line_start": 1,
                 "source_file": "table/Table45678.txt",
                 "source_sha256": "a" * 64},
            ]}}
        if tool == "read_nav_object_cal_source":
            return {"status": "success", "result": {"source": "static source",
                    "line_start": args["start_line"]}}
        return {"status": "unresolved", "result": {}}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(
        business_process_orchestrator, "retrieve_business_evidence",
        lambda *args, **kwargs: {"status": "unresolved", "evidence": [],
                                "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *args, **kwargs: {"status": "unavailable"})
    result = business_process_orchestrator.orchestrate_business_process(
        "Mengapa penghapusan Invoice Queue Profile gagal?",
        max_steps=2, max_source_reads=1)
    assert ("read_nav_object_cal_source", {"company": "datascrip",
             "target": "Table 45678", "data_dir": "data",
             "start_line": 47, "max_chars": 4000}) in calls
    assert result["ranked_source_candidates"]["candidates"][0]["target"] == "Table 45678"
    assert result["candidate_source_reads"][0]["semantic_claim_verified"] is False
    assert result["answer_ready"] is False


def test_self_certified_claims_cannot_pass_independent_semantic_acceptance():
    cases = [{"case_id": "novel", "question": "Pertanyaan baru tentang sebab",
              "split": "regression", "expected_intents": ["reverse_reasoning"],
              "expected_claims": ["external-fact"], "expected_abstain": False}]
    observations = [{"case_id": "novel", "intents": ["reverse_reasoning"],
                     "verified_claim_ids": ["external-fact"],
                     "asserted_claim_ids": ["external-fact"], "abstained": False}]
    report = evaluate(cases, observations, split="regression", source_sha="source-commit")
    assert report["semantic_accuracy"] == 1
    assert report["self_reported_semantic_proxy_only"] is True
    assert report["independent_semantic_accuracy"] is None
    assert report["independent_review_status"] == "not_provided"
    assert report["accepted"] is False


def test_independent_review_requires_pinned_answer_and_source_provenance():
    import hashlib
    import json
    cases = [{"case_id": "new", "question": "Uji sumber lain",
              "split": "regression", "expected_intents": ["conditional"],
              "expected_claims": ["fact"], "expected_abstain": False, "answer_generator_id": "test-generator"}]
    answer = [{"case_id": "new", "intents": ["conditional"],
               "asserted_claim_ids": ["fact"], "verified_claim_ids": ["fact"],
               "abstained": False}]
    digest = hashlib.sha256(json.dumps(answer[0], sort_keys=True,
                                     ensure_ascii=False).encode("utf-8")).hexdigest()
    reviews = [{"case_id": "new", "observation_sha256": digest,
                "reviewer_id": "test-independent-reviewer",
                "review_method": "independent_original_source_review",
                "verified_claim_ids": ["fact"], "abstention_correct": True,
                "semantic_alignment_verified": True,
                "source_proofs": [{"claim_id": "fact", "source_file": "archive!/table/Table3.txt", "source_sha256": "a" * 64,
                                   "source_citation": "archive!/table/Table3.txt:1-4",
                                   "status": "independently_reviewed"}]}]
    review_hash = hashlib.sha256(json.dumps(
        reviews, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    with pytest.raises(ValueError):
        evaluate(cases, answer, split="regression", source_sha="commit",
                 independent_reviews=reviews, review_sha256="bad")
    checked = evaluate(cases, answer, split="regression", source_sha="commit",
                       independent_reviews=reviews, review_sha256=review_hash)
    assert checked["independent_semantic_accuracy"] == 1.0
    assert checked["independent_review_status"] == "attested_not_runtime_verified"
    bad = [{**reviews[0], "observation_sha256": "b" * 64}]
    bad_hash = hashlib.sha256(json.dumps(
        bad, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    with pytest.raises(ValueError):
        evaluate(cases, answer, split="regression", source_sha="commit",
                 independent_reviews=bad, review_sha256=bad_hash)


def test_dependency_binding_uses_observed_symbol_identity_only():
    from nav_ai.answer_quality_dependency_executor import bind_dependency_tasks
    plan = {"tasks": ["find_nav_direct_callers", "analyze_nav_procedure_conditions", "find_nav_table_references"],
            "understanding": {"explicit_objects": []}}
    ranked = {"candidates": [
        {"target": "Table 80123", "symbol": "ValidateHeader",
         "symbol_kind": "procedure", "source_file": "table/Table80123.txt",
         "source_sha256": "1" * 64}
    ]}
    bound = bind_dependency_tasks(plan, ranked, max_tasks=3)
    assert [(t["tool"], t["target"]) for t in bound["tasks"]] == [
        ("find_nav_direct_callers", "Table 80123"),
        ("analyze_nav_procedure_conditions", "Table 80123.ValidateHeader"),
        ("find_nav_table_references", "Table 80123"),
    ]
    assert all(t["semantic_verified"] is False for t in bound["tasks"])
    assert bound["blocked"] == []


def test_dependency_binding_abstains_without_procedure_identity():
    from nav_ai.answer_quality_dependency_executor import bind_dependency_tasks
    plan = {"tasks": ["analyze_nav_procedure_conditions", "find_nav_direct_callers", "find_nav_table_references"],
            "understanding": {"explicit_objects": []}}
    ranked = {"candidates": [
        {"target": "Codeunit 87000", "symbol": "Audit Engine",
         "symbol_kind": "object"}
    ]}
    bound = bind_dependency_tasks(plan, ranked, max_tasks=2)
    assert [(t["tool"], t["target"]) for t in bound["tasks"]] == [
        ("find_nav_direct_callers", "Codeunit 87000")]
    assert {b["tool"] for b in bound["blocked"]} == {
        "analyze_nav_procedure_conditions", "find_nav_table_references"}


def test_dependency_binding_invalid_budget_and_source_identifiers():
    from nav_ai.answer_quality_dependency_executor import (
        bind_dependency_tasks, summarize_dependency_results)
    plan = {"tasks": ["find_nav_direct_callers"], "understanding": {"explicit_objects": []}}
    ranked = {"candidates": [{"target": "DROP TABLE", "symbol_kind": "procedure"}]}
    assert bind_dependency_tasks(plan, ranked)["tasks"] == []
    with pytest.raises(ValueError):
        bind_dependency_tasks(plan, ranked, max_tasks=-1)
    grounded = bind_dependency_tasks(
        plan, {"candidates": [{"target": "Page 90320", "symbol_kind": "object",
                               "source_sha256": "f" * 64}]})
    output = summarize_dependency_results(grounded, [
        {"result": {"status": "success", "result": {"edges": [1, 2]}}}])
    assert output["executed"][0]["semantic_verified"] is False
    assert output["executed"][0]["source_identity"] == "f" * 64


def test_orchestrator_executes_bound_caller_without_inferring_claim(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []
    def fake_call(tool, args):
        calls.append((tool, args))
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [
                {"kind": "object", "object_type": "Table", "object_id": 87001,
                 "name": "Document Verification Matrix",
                 "object_name": "Document Verification Matrix",
                 "source_sha256": "e" * 64, "source_file": "table/Table87001.txt",
                 "line": 1}]}}
        return {"status": "unresolved", "result": {}}
    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved", "evidence": [],
                        "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    result = business_process_orchestrator.orchestrate_business_process(
        "Kenapa Document Verification Matrix gagal?", max_steps=4,
        max_source_reads=1)
    assert ("find_nav_direct_callers", {"company": "datascrip", "target": "Table 87001",
                             "data_dir": "data"}) in calls
    assert result["dependency_task_execution"]["executed"][0]["semantic_verified"] is False
    assert result["answer_ready"] is False


def test_absolute_source_line_without_object_origin_does_not_get_misused():
    from nav_ai.answer_quality_source_discovery import rank_source_candidates
    result = rank_source_candidates("Why does Return Audit Profile fail?", {
        "search_nav_source_symbols": {"result": {"evidence": [
            {"kind": "field", "object_type": "Table", "object_id": 90321,
             "object_name": "Return Audit Profile",
             "name": "Audit Reason", "line": 1264}]}}})
    assert result["candidates"][0]["object_line_start"] is None


def test_call_frontier_discovers_procedure_from_independent_indexed_edge():
    from nav_ai.answer_quality_dependency_executor import expand_indexed_procedure_frontier
    payload = {"status": "answered", "result": {
        "status": "answered", "target": "Table 87412",
        "evidence": [
            {"node": "Table 87412.ValidateKey", "kind": "CALL", "count": 2},
            {"node": "Table 87412.TestRemove", "kind": "CALL", "count": 1},
            {"node": "unresolved", "kind": "CALL", "count": 9}]}}
    result = expand_indexed_procedure_frontier("Table 87412", payload,
                                               max_procedures=1)
    assert result["status"] == "resolved_candidates"
    assert result["procedures"][0]["target"] == "Table 87412.ValidateKey"
    assert result["procedures"][0]["execution_verified"] is False
    assert result["semantic_verified"] is False
    assert expand_indexed_procedure_frontier(
        "Table 87412", payload, max_procedures=0)["procedures"] == []
    assert expand_indexed_procedure_frontier(
        "Table 87413", payload)["status"] == "unresolved"
    assert expand_indexed_procedure_frontier(
        "Table 87412", {"status": "error"})["procedures"] == []


def test_orchestrator_adapts_from_object_to_procedure_conditions(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []

    def fake_call(tool, args):
        calls.append((tool, args))
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [
                {"kind": "object", "object_type": "Table", "object_id": 81234,
                 "name": "Batch Approval Matrix",
                 "object_name": "Batch Approval Matrix", "line": 1}]}}
        if tool == "find_nav_direct_callees":
            return {"status": "answered", "result": {
                "status": "answered", "target": args["target"],
                "evidence": [{"node": "Table 81234.ValidateOwner",
                              "kind": "CALL", "count": 1}]}}
        return {"status": "unresolved", "result": {}}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved", "evidence": [],
                        "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    result = business_process_orchestrator.orchestrate_business_process(
        "Mengapa Batch Approval Matrix menolak perubahan?",
        max_steps=5, max_source_reads=1)
    assert ("find_nav_direct_callees", {"company": "datascrip",
            "target": "Table 81234", "data_dir": "data"}) in calls
    assert ("analyze_nav_procedure_conditions", {"company": "datascrip",
            "target": "Table 81234.ValidateOwner", "data_dir": "data"}) in calls
    assert result["reasoning_frontier"]["semantic_verified"] is False
    assert result["answer_gate"]["ready"] is False


def test_low_budget_does_not_expand_unbounded_call_graph(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []
    def fake_call(tool, args):
        calls.append(tool)
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [
                {"kind": "object", "object_type": "Table", "object_id": 81234,
                 "name": "Batch Approval Matrix", "object_name": "Batch Approval Matrix"}]}}
        return {"status": "unresolved", "result": {}}
    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved", "evidence": [],
                        "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    result = business_process_orchestrator.orchestrate_business_process(
        "Mengapa Batch Approval Matrix menolak perubahan?",
        max_steps=1, max_source_reads=0)
    assert "find_nav_direct_callees" not in calls
    assert result["answer_ready"] is False


@pytest.mark.parametrize("question", [
    "Apa dampak perubahan persetujuan transaksi terhadap proses hilir?",
    "Bagaimana jika lokasi pengiriman diubah sebelum proses dijalankan?",
    "Dari mana asal nilai yang tersimpan setelah kalkulasi selesai?",
])
def test_all_forward_impact_and_lineage_obligations_include_cfg_proof(question):
    result = make_plan(question)
    assert "path_conditions" in result["requirements"]
    assert "analyze_nav_procedure_conditions" in result["tasks"]
    assert result["complete"] is False


def test_same_model_cannot_self_attest_as_independent_reviewer():
    import hashlib
    import json
    cases = [{
        "case_id": "identity", "question": "Can the model review its own claim?",
        "split": "regression", "expected_intents": ["conditional"],
        "expected_claims": ["fact"], "expected_abstain": False,
        "answer_generator_id": "same-model"}]
    observed = [{"case_id": "identity", "intents": ["conditional"],
                 "asserted_claim_ids": ["fact"], "verified_claim_ids": ["fact"],
                 "abstained": False}]
    digest = hashlib.sha256(json.dumps(
        observed[0], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    reviews = [{
        "case_id": "identity", "observation_sha256": digest,
        "reviewer_id": "same-model",
        "review_method": "independent_original_source_review",
        "verified_claim_ids": ["fact"], "abstention_correct": True,
        "semantic_alignment_verified": True,
        "source_proofs": [{"claim_id": "fact", "source_file": "source.txt",
            "source_sha256": "a" * 64, "source_citation": "source.txt:1-1",
            "status": "independently_reviewed"}]}]
    review_sha = hashlib.sha256(json.dumps(
        reviews, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    result = evaluate(cases, observed, split="regression", source_sha="commit",
        independent_reviews=reviews, review_sha256=review_sha)
    assert result["independent_semantic_accuracy"] == 0
    assert "independent_reviewer_identity_missing_or_not_distinct" in result["acceptance_blockers"]

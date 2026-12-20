"""Domain-independent source-claim synthesis must stay partial and cited."""
from nav_ai import graph_answer_synthesis


def test_conditional_error_source_is_explained_with_both_original_citations(monkeypatch):
    monkeypatch.setattr(graph_answer_synthesis, "matched_concepts",
                        lambda q, text: {"grounded": True, "coverage": 1.0})
    rules = [{
        "kind": "error", "caller_procedure": "VerifyAllocation",
        "statement": "ERROR('Insufficient allocation');",
        "source_citation": "datascrip.zip!/codeunit/Codeunit981.txt:19",
        "source_sha256": "a" * 64,
        "condition_chain": [
            {"condition": "Allocation < Quantity", "line": 18,
             "citation": "datascrip.zip!/codeunit/Codeunit981.txt:18"}
        ],
    }]
    result = graph_answer_synthesis.synthesize_graph_observations(
        "Mengapa VerifyAllocation error?", question_type="reverse_cause",
        guarded_effects=rules, transitive_var_paths=[])
    assert result["status"] == "partial_static_observations"
    assert "Allocation < Quantity" in result["text"]
    assert len(result["observations"]) == 1
    observation = result["observations"][0]
    assert observation["citations"] == [
        "datascrip.zip!/codeunit/Codeunit981.txt:18",
        "datascrip.zip!/codeunit/Codeunit981.txt:19"]
    assert not observation["claim_semantically_verified"]
    assert not observation["execution_proven"]


def test_transitive_var_source_explanation_keeps_each_hop(monkeypatch):
    monkeypatch.setattr(graph_answer_synthesis, "matched_concepts",
                        lambda q, text: {"grounded": True, "coverage": .8})
    chain = [
        {"caller_path": "codeunit/Codeunit970.txt", "caller_procedure": "Start",
         "callee_path": "codeunit/Codeunit971.txt", "callee_procedure": "Process",
         "actual": "Order", "formal": "Entry",
         "call_citation": "datascrip.zip!/codeunit/Codeunit970.txt:7",
         "declaration_citation": "datascrip.zip!/codeunit/Codeunit971.txt:2"},
        {"caller_path": "codeunit/Codeunit971.txt", "caller_procedure": "Process",
         "callee_path": "codeunit/Codeunit972.txt", "callee_procedure": "Adjust",
         "actual": "Entry", "formal": "Current",
         "call_citation": "datascrip.zip!/codeunit/Codeunit971.txt:6",
         "declaration_citation": "datascrip.zip!/codeunit/Codeunit972.txt:2"},
    ]
    result = graph_answer_synthesis.synthesize_graph_observations(
        "Apa dampak perubahan Order melalui Adjust?",
        question_type="forward_effect", guarded_effects=[],
        transitive_var_paths=[{
            "call_chain": chain, "root_actual": "Order", "hop_count": 2,
            "terminal_write_citations": [
                "datascrip.zip!/codeunit/Codeunit972.txt:5"],
            "terminal_write_details": [{
                "operation": "field_assignment", "target_field": "Amount"}],
        }])
    observation = result["observations"][0]
    assert observation["observation_type"] == "possible_transitive_VAR_effect"
    assert "Amount" in observation["text"]
    assert len(observation["citations"]) == 5
    assert not result["complete_answer"]
    assert not observation["execution_proven"]


def test_no_unverified_or_unrelated_claim_leaks_into_synthesis(monkeypatch):
    monkeypatch.setattr(graph_answer_synthesis, "matched_concepts",
                        lambda q, text: {"grounded": False, "coverage": 0.0})
    result = graph_answer_synthesis.synthesize_graph_observations(
        "Unrelated asset request", question_type="reverse_cause",
        guarded_effects=[{
            "kind": "error", "caller_procedure": "Other",
            "condition_chain": [{"condition": "X", "citation": "x"}],
            "source_citation": "y", "source_sha256": "a" * 64,
            "statement": "ERROR('No');",
        }], transitive_var_paths=[])
    assert result["observations"] == []
    assert result["text"] == ""
    assert result["status"] == "no_relevant_graph_observation"

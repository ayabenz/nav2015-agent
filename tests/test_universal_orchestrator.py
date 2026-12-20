"""General source-first orchestration contract; no BPR or known-domain shortcuts."""
from nav_ai import universal_orchestrator


def _source(domain: str):
    path = f"codeunit/Codeunit{len(domain) + 900}.txt"
    cite = f"datascrip.zip!/{path}:12"
    return {
        "status": "success",
        "source_sha256": "a" * 64,
        "evidence": [{"verified": True, "path": path, "line": 12,
                      "context": [{"line": 12, "statement": f"{domain}.TESTFIELD(Status);"}]}],
        "cross_object_navigation": {"edges": [{
            "kind": "typed_member_access", "target_object": "Table44",
            "source_path": path, "source_line": 12, "citation": cite,
            "runtime_verified": False, "call_path_verified": False,
        }]},
        "related_source_evidence": {"status": "no_matching_related_source", "evidence": []},
        "evidence_relevance": {"rules": [{"citations": [cite], "kind": "validation_or_error"}]},
        "grounded_answer_draft": {
            "intro": "Source menunjukkan validasi.",
            "claims": [{"citations": [cite], "claim": "Source memeriksa status."}]},
        "question_reasoning": {"plan": {"question_type": "explanation"}},
        "quality": {"semantic_correctness": "not_measured"},
    }


def test_arbitrary_domain_source_and_graph_without_bpr(monkeypatch):
    queries = ["How is vendor approval checked?",
               "Kapan validasi project allocation dilakukan?",
               "Why is an assembly document rejected?"]
    calls = []
    def fake_source(query, **options):
        calls.append((query, options))
        assert options["include_bpr"] is False
        return _source(query.split()[0])
    monkeypatch.setattr(universal_orchestrator, "retrieve_universal_evidence", fake_source)
    for query in queries:
        result = universal_orchestrator.orchestrate_unseen_question(query)
        assert result["source_first"] is True
        assert result["bpr_dependency"] is False
        assert result["source_graph"]["edges"]
        assert result["answer"]["claim_count"] == 1
        assert result["answer"]["claims"][0]["citations"]
        assert result["answer_ready"] is False
        assert result["quality"]["semantic_answer_accuracy"] == "not_measured"
    assert [query for query, _ in calls] == queries


def test_unrelated_citation_cannot_become_business_answer(monkeypatch):
    def fake_source(query, **options):
        result = _source("Procurement")
        result["grounded_answer_draft"]["claims"] = [
            {"claim": "Unrelated source", "citations": ["datascrip.zip!/table/Table1.txt:1"]}
        ]
        return result
    monkeypatch.setattr(universal_orchestrator, "retrieve_universal_evidence", fake_source)
    result = universal_orchestrator.orchestrate_unseen_question("Why is the invoice rejected?")
    assert result["answer"]["claim_count"] == 0
    assert result["answer_ready"] is False


def test_missing_original_source_fails_closed(monkeypatch):
    monkeypatch.setattr(universal_orchestrator, "retrieve_universal_evidence",
                        lambda *a, **kw: {"status": "unavailable", "evidence": []})
    result = universal_orchestrator.orchestrate_unseen_question("Unknown transaction state")
    assert result["status"] == "unavailable"
    assert result["source_graph"]["edges"] == []
    assert result["answer"]["claims"] == []
    assert result["answer_gate"]["status"] == "insufficient_evidence"


def test_claim_citations_survive_bounded_projection_with_many_source_lines(monkeypatch):
    def fake_source(query, **options):
        result = _source("Ledger")
        path = result["evidence"][0]["path"]
        result["evidence"][0]["context"] = [
            {"line": i, "statement": "Doc.TESTFIELD(Status);"}
            for i in range(1, 201)
        ]
        required = f"datascrip.zip!/{path}:200"
        result["grounded_answer_draft"]["claims"] = [
            {"claim": "Citation far into source context", "citations": [required]}
        ]
        result["evidence_relevance"]["rules"] = [
            {"citations": [required], "kind": "validation_or_error"}
        ]
        return result
    monkeypatch.setattr(universal_orchestrator, "retrieve_universal_evidence", fake_source)
    result = universal_orchestrator.orchestrate_unseen_question(
        "Why does an unknown document fail validation?")
    cited = set(result["original_source"]["citations"])
    assert len(cited) <= 120
    assert result["answer"]["claim_count"] == 1
    assert all(ref in cited for ref in result["answer"]["claims"][0]["citations"])


def test_transitive_var_source_lineage_is_exposed_without_runtime_claim(monkeypatch):
    from nav_ai import source_graph_walk
    monkeypatch.setattr(universal_orchestrator, "retrieve_universal_evidence",
                        lambda query, **kwargs: _source("Accounting"))
    synthetic_lineage = {
        "hop_count": 2,
        "root_actual": "SourceLedger",
        "terminal_write_citations": ["datascrip.zip!/codeunit/Codeunit992.txt:14"],
        "terminal_write_details": [{
            "operation": "field_assignment",
            "target_field": "Status",
            "value_expression": "NewStatus",
            "runtime_verified": False,
        }],
        "branch_feasibility_verified": False,
        "runtime_verified": False,
    }
    monkeypatch.setattr(source_graph_walk, "walk_original_source_graph",
                        lambda *args, **kwargs: {
                            "status": "static_traversal_finished",
                            "edges": [], "visited_objects": ["codeunit/Codeunit991.txt"],
                            "VAR_transitive_possible_path_count": 1,
                            "VAR_transitive_lineage": {"transitive_paths": [synthetic_lineage]},
                        })
    response = universal_orchestrator.orchestrate_unseen_question(
        "What fields can change through an indirect accounting call?")
    graph = response["source_graph"]
    assert graph["possible_transitive_VAR_paths"] == 1
    assert graph["transitive_VAR_source_lineage"][0]["hop_count"] == 2
    assert not graph["transitive_VAR_runtime_verified"]
    assert response["answer_gate"]["complete_answer_ready"] is False


def test_graph_observations_reserve_all_citations_and_drop_budget_overflow(monkeypatch):
    from nav_ai import source_graph_walk, graph_answer_synthesis
    monkeypatch.setattr(universal_orchestrator, "retrieve_universal_evidence",
                        lambda query, **kwargs: _source("Manufacturing"))
    graph_ref = "datascrip.zip!/codeunit/Codeunit990.txt:27"
    monkeypatch.setattr(source_graph_walk, "walk_original_source_graph",
                        lambda *args, **kwargs: {"status": "static_traversal_finished",
                                                 "edges": [], "visited_objects": []})
    def fake_synthesis(*args, **kwargs):
        return {"observations": [
            {"text": "Supported graph observation", "citations": [graph_ref]},
            {"text": "Cannot fit projection", "citations": [
                f"datascrip.zip!/table/Table900.txt:{i}" for i in range(1, 121)]},
        ], "text": "stale graph text"}
    monkeypatch.setattr(graph_answer_synthesis, "synthesize_graph_observations",
                        fake_synthesis)
    result = universal_orchestrator.orchestrate_unseen_question("Unknown quality gate")
    visible = set(result["original_source"]["citations"])
    observations = result["answer"]["graph_source_observations"]
    assert len(visible) <= 120
    assert len(observations) == 1
    assert observations[0]["citations"] == [graph_ref]
    assert graph_ref in visible
    assert "Cannot fit projection" not in result["answer"]["text"]
    assert all(set(item["citations"]) <= visible for item in observations)

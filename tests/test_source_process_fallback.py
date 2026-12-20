"""Canonical BPR miss must recover answerable original source automatically."""
from nav_ai import source_process_fallback
from nav_ai import business_process_orchestrator as orchestrator


def test_missing_canonical_process_recovers_original_stocktake_time(monkeypatch):
    question = "kapan pengecekan stocktake dilakukan?"
    monkeypatch.setattr(orchestrator, "retrieve_business_evidence",
                        lambda *args, **kw: {"status": "unresolved", "evidence": []})
    # The canonical source ZIP index is tested separately. This isolated test
    # verifies orchestration and answer extraction, not keyword hardcoding.
    captured = []
    def fake_source(q, **kwargs):
        captured.append(q)
        return {
            "status": "success", "source_sha256": "a" * 64,
            "evidence": [{
                "verified": True, "path": "codeunit/Codeunit999.txt",
                "line": 8, "procedure": "ValidateSchedule",
                "source_sha256": "b" * 64,
                "context": [
                    {"line": 8, "statement": "Period.SETFILTER(\"Start Date\", '<=%1', CURRENTDATETIME);"},
                    {"line": 9, "statement": "Period.SETFILTER(\"End Date\", '>=%1', CURRENTDATETIME);"},
                ],
            }],
            "grounded_answer_draft": {"claims": []},
            "evidence_relevance": {"rules": []},
            "cross_object_navigation": {"edges": []},
        }
    monkeypatch.setattr(source_process_fallback, "retrieve_universal_evidence", fake_source)
    result = orchestrator.orchestrate_business_process(question, data_dir="data")
    assert captured == [question]
    assert result["status"] == "partial_source_evidence"
    assert result["source_answer"]["text"]
    assert "CURRENTDATETIME" in result["source_answer"]["text"]
    assert len(result["source_answer"]["conditional_time_evidence"]) == 2
    assert all("Codeunit999.txt" in c for c in result["source_answer"]["citations"])
    assert result["answer_gate"]["complete_answer_ready"] is False
    assert result["trace_executed"] is False
    assert result["fallback"]["used"] is True


def test_no_source_does_not_fabricate_and_respects_opt_out(monkeypatch):
    monkeypatch.setattr(orchestrator, "retrieve_business_evidence",
                        lambda *a, **kw: {"status": "unresolved", "evidence": []})
    monkeypatch.setattr(source_process_fallback, "retrieve_universal_evidence",
                        lambda *a, **kw: {"status": "no_evidence", "evidence": []})
    result = orchestrator.orchestrate_business_process(
        "kapan suatu proses dicek?", inspect_source=True, data_dir="missing")
    assert result["status"] == "unresolved"
    assert result["answer_ready"] is False
    assert result["steps"] == []
    assert orchestrator.orchestrate_business_process(
        "kapan suatu proses dicek?", inspect_source=False)["status"] == "unresolved"


def test_generic_time_rules_use_original_fields_without_object_shortcuts(monkeypatch):
    monkeypatch.setattr(source_process_fallback, "retrieve_universal_evidence",
                        lambda *a, **kw: {
                            "status": "success", "source_sha256": "a" * 64,
                            "evidence": [{
                                "verified": True, "path": "table/Table999.txt",
                                "line": 100, "procedure": "ValidateContract",
                                "source_sha256": "d" * 64,
                                "context": [
                                    {"line": 100, "statement": "Agreement.SETFILTER(\"Start Date\", '<=%1', CURRENTDATETIME);"},
                                    {"line": 101, "statement": "Agreement.SETFILTER(\"End Date\", '>=%1', CURRENTDATETIME);"},
                                ],
                            }],
                            "grounded_answer_draft": {"claims": []},
                            "evidence_relevance": {"rules": []},
                        })
    reply = source_process_fallback.recover_question_from_source(
        "Kapan validasi kontrak dilakukan?", data_dir="data", results_dir="none")
    assert reply["status"] == "partial_source_evidence"
    assert len(reply["source_answer"]["conditional_time_evidence"]) == 2
    assert reply["source_answer"]["citations"] == [
        "datascrip.zip!/table/Table999.txt:100",
        "datascrip.zip!/table/Table999.txt:101",
    ]
    assert reply["answer_ready"] is False

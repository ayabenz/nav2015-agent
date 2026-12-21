"""Single-call question investigation and generation-bound source pagination."""
from nav_ai import source_evidence_brief as brief


def _evidence(path, proc, score, sha="a"*64):
    return {
        "verified": True, "path": path, "procedure": proc,
        "source_sha256": sha, "source_citation": f"datascrip.zip!/{path}:15",
        "relevance": score, "procedure_context_complete": True,
        "context": [
            {"line": 12, "statement": f"PROCEDURE {proc}()"},
            {"line": 13, "statement": "  Item.SETRANGE(Status,Status::Open);"},
            {"line": 14, "statement": "  IF Item.Quantity > 0 THEN"},
            {"line": 15, "statement": '  Item.SETFILTER("Location Code",\'<>A&<>B\');'},
            {"line": 16, "statement": "  EXIT(Item.FINDFIRST);"},
        ],
    }


def test_one_call_preserves_filter_and_return_under_tight_budget(monkeypatch):
    calls = []
    def fake(query, **kwargs):
        calls.append(kwargs)
        return {"status": "success", "source_sha256": "f"*64,
                "evidence": [
                    _evidence("codeunit/Codeunit78943.txt", "SomethingAbstract", 25),
                    _evidence("codeunit/Codeunit88342.txt", "OtherUnknown", 19),
                ]}
    monkeypatch.setattr(brief, "retrieve_universal_evidence", fake)
    result = brief.inspect_nav_question("Which inventory rule applies?", limit=1,
                                        evidence_per_procedure=2)
    assert result["status"] == "success"
    assert len(calls) == 1
    assert calls[0]["include_bpr"] is False
    assert result["returned"] == 1
    assert result["next_offset"] == 1
    facts = result["procedures"][0]["source_statements"]
    assert {f["kind"] for f in facts} == {"filter", "range"}
    more = brief.inspect_nav_question("Which inventory rule applies?", limit=1,
                                      evidence_per_procedure=4, offset=1,
                                      expected_source_sha256="f"*64)
    assert more["procedures"][0]["procedure"] == "OtherUnknown"
    assert {f["kind"] for f in more["procedures"][0]["source_statements"]} >= {"filter", "exit"}
    assert more["next_offset"] is None
    assert more["complete_answer_ready"] is False


def test_generation_change_fails_closed(monkeypatch):
    monkeypatch.setattr(brief, "retrieve_universal_evidence", lambda *a, **kw: {
        "status": "success", "source_sha256": "b"*64, "evidence": [],
    })
    result = brief.inspect_nav_question("custom approval", expected_source_sha256="a"*64)
    assert result["status"] == "stale_source_generation"
    assert not result["procedures"]
    assert brief.inspect_nav_question("custom approval", evidence_per_procedure=25)["status"] == "invalid_request"


def test_no_evidence_does_not_claim_business_answer(monkeypatch):
    monkeypatch.setattr(brief, "retrieve_universal_evidence", lambda *a, **kw: {
        "status": "no_evidence", "evidence": [],
    })
    assert brief.inspect_nav_question("unknown future business behavior")["status"] == "no_evidence"

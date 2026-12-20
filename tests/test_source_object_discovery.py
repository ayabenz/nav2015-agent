"""Discovery is compact, source-verified, independent of object names."""
from nav_ai import source_object_discovery


def test_discover_unseen_custom_objects_without_predefined_ids(monkeypatch):
    seen = []
    def fake_retrieve(query, **kwargs):
        seen.append(kwargs)
        return {
            "status": "success", "source_sha256": "a" * 64,
            "evidence": [
                {"verified": True, "path": "codeunit/Codeunit71234.txt",
                 "source_sha256": "b" * 64, "source_citation":
                 "datascrip.zip!/codeunit/Codeunit71234.txt:91",
                 "line": 91, "procedure": "ComputeSpecialCharge",
                 "statement": "Document.SpecialCharge := Value;", "relevance": 33},
                {"verified": True, "path": "codeunit/Codeunit71234.txt",
                 "source_sha256": "b" * 64, "source_citation":
                 "datascrip.zip!/codeunit/Codeunit71234.txt:93",
                 "line": 93, "procedure": "ComputeSpecialCharge",
                 "statement": "Document.MODIFY;", "relevance": 27},
                {"verified": True, "path": "table/Table92345.txt",
                 "source_sha256": "c" * 64, "source_citation":
                 "datascrip.zip!/table/Table92345.txt:12",
                 "line": 12, "statement": "SpecialCharge", "relevance": 20},
                {"verified": False, "path": "codeunit/Codeunit90000.txt",
                 "statement": "Unverified hit", "relevance": 100},
            ],
        }
    monkeypatch.setattr(source_object_discovery, "retrieve_universal_evidence",
                        fake_retrieve)
    result = source_object_discovery.discover_source_objects(
        "Where is special charge updated?", limit=2)
    assert result["status"] == "success"
    assert result["source_first"] and not result["bpr_dependency"]
    assert len(result["objects"]) == 2
    assert result["objects"][0]["path"] == "codeunit/Codeunit71234.txt"
    assert result["objects"][0]["source_member_sha256"] == "b" * 64
    assert len(result["objects"][0]["evidence"]) == 2
    assert result["objects"][1]["path"] == "table/Table92345.txt"
    assert "Codeunit90000" not in str(result)
    assert seen[0]["include_bpr"] is False
    assert len(str(result)) < 4000


def test_discovery_handles_unavailable_source_and_invalid_budget(monkeypatch):
    monkeypatch.setattr(source_object_discovery, "retrieve_universal_evidence",
                        lambda *args, **kw: {"status": "unavailable", "evidence": []})
    assert source_object_discovery.discover_source_objects("unknown")["objects"] == []
    assert source_object_discovery.discover_source_objects("unknown", limit=0)["status"] == "invalid_limit"

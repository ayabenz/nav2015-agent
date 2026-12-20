"""Generic indexed reverse references with original C/AL source witnesses."""
from nav_ai import entity_relation_discovery as er


def test_unrelated_custom_object_discovered_via_table_relationship(monkeypatch):
    queries = []
    def fake_call_tool(name, args):
        queries.append((name, args))
        if name == "get_table_usage":
            return {"status": "answered", "result": {"evidence": [
                {"src": "Codeunit 71234.CheckComplexState", "src_origin": "CUSTOM", "usage": "READ"},
                {"src": "Codeunit 71234.CheckComplexState", "src_origin": "CUSTOM", "usage": "VAR"},
                {"src": "Codeunit 31.Run", "src_origin": "STANDARD_UNCHANGED", "usage": "READ"},
                {"src": "Codeunit 79999.ValidateShipment", "src_origin": "CHANGED", "usage": "READ"},
            ]}}
        assert name == "get_procedure_source"
        identity = args["target"]
        return {"status": "success", "result": {
            "source": "\n".join([
                "33: PROCEDURE CheckComplexState();",
                "34: VAR",
                "35:   ArbitraryVar@8 : Record 712;",
                "36: BEGIN",
                "37:   ArbitraryVar.SETFILTER(Code,Context);",
                "38:   IF ArbitraryVar.SomeFlag THEN",
                "39:     EXIT(TRUE);",
                "40: END;",
            ]),
            "source_file": "datascrip.zip!/codeunit/Codeunit71234.txt",
            "source_sha256": "a" * 64,
            "source_citation": "datascrip.zip!/codeunit/Codeunit71234.txt:33-40",
            "truncated": False,
        }}
    monkeypatch.setattr(er, "call_tool", fake_call_tool)
    result = er.discover_entity_relations("Table712", query="unrelated downstream",
                                          limit=2)
    assert result["status"] == "success"
    assert result["table"] == "Table 712"
    assert result["total_candidates"] == 3
    assert result["candidates"][0]["identity"] == "Codeunit 71234.CheckComplexState"
    witness = result["candidates"][0]["source_witness"]
    assert witness["status"] == "source_span_verified"
    assert any("SomeFlag" in x["statement"] for x in witness["statements"])
    assert all("datascrip.zip!/" in x["citation"] for x in witness["statements"])
    assert result["next_offset"] == 2
    more = er.discover_entity_relations("Table 712", offset=2, limit=2, with_source=False)
    assert more["returned"] == 1 and more["next_offset"] is None
    assert queries[0][1]["target"] == "Table 712"
    assert result["complete_relation_coverage"] is False


def test_no_query_overlap_does_not_remove_custom_related_object(monkeypatch):
    monkeypatch.setattr(er, "call_tool", lambda *_: {
        "status": "answered", "result": {"evidence": [
            {"src": "Codeunit 88888.AbstractRoutine", "src_origin": "CUSTOM", "usage": "READ"}
        ]},
    })
    result = er.discover_entity_relations("Table 999", query="finance receivables",
                                          with_source=False)
    assert result["candidates"][0]["identity"] == "Codeunit 88888.AbstractRoutine"


def test_bad_identity_and_source_unavailable_do_not_invent_claims(monkeypatch):
    assert er.discover_entity_relations("WMS")["status"] == "invalid_table_identity"
    assert er.discover_entity_relations("Table 12", offset=-1)["status"] == "invalid_request"
    def fake_call(name, args):
        if name == "get_table_usage":
            return {"result": {"evidence": [
                {"src": "Codeunit 70000.Process", "src_origin": "CUSTOM", "usage": "READ"}
            ]}}
        return {"status": "error", "result": None}
    monkeypatch.setattr(er, "call_tool", fake_call)
    result = er.discover_entity_relations("Table12")
    assert result["candidates"][0]["source_witness"]["status"] == "source_unavailable"
    assert result["candidates"][0]["indexed_relation_only"] is True


def test_original_source_index_recovery_without_graph_or_specific_keywords(tmp_path, monkeypatch):
    from zipfile import ZipFile
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    path = "codeunit/Codeunit76767.txt"
    raw = (
        "OBJECT Codeunit 76767 Arbitrary Component\n"
        "CODE\n"
        "  PROCEDURE UnrelatedRoutine()\n"
        "  VAR\n"
        "    SampleRec@12 : Record 712;\n"
        "  BEGIN\n"
        "    SampleRec.SETRANGE(Code,KeyValue);\n"
        "    IF SampleRec.SomeField THEN\n"
        "      EXIT(TRUE);\n"
        "  END;\n"
    )
    with ZipFile(archive, "w") as archive_file:
        archive_file.writestr(path, raw)
    monkeypatch.setattr(er, "call_tool", lambda *a, **kw: {
        "status": "error", "result": None,
    })
    found = er.discover_entity_relations(
        "Table712", data_dir=str(tmp_path),
        query="completely unrelated functional behavior",
    )
    assert found["status"] == "success"
    assert found["candidates"]
    assert found["candidates"][0]["identity"].startswith("Codeunit 76767")
    witness = found["candidates"][0]["source_witness"]
    assert witness["status"] == "source_span_verified"
    assert witness["source_citation"].endswith(":5")
    assert len(witness["source_sha256"]) == 64
    assert "Record 712" in witness["statements"][0]["statement"]

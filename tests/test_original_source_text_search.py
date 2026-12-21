"""Original-source string search finds unindexed identifiers in unrelated objects."""
from zipfile import ZipFile

from nav_ai.original_source_text_search import search_original_source


def test_exact_identifier_search_without_symbol_index(tmp_path):
    archive = tmp_path / "source.zip"
    with ZipFile(archive, "w") as source:
        source.writestr("codeunit/Codeunit99112.txt",
                        "OBJECT Codeunit 99112 Neutral\nPROCEDURE A()\n"
                        "  IF RecordFlag THEN CALL(UnindexedProcedure);\n")
        source.writestr("table/Table88888.txt",
                        "OBJECT Table 88888 Neutral\nUnindexedProcedure()\n")
    result = search_original_source("UnindexedProcedure", str(archive))
    assert result["status"] == "success"
    assert {x["path"] for x in result["matches"]} == {
        "codeunit/Codeunit99112.txt", "table/Table88888.txt"
    }
    assert all(len(x["source_member_sha256"]) == 64
               and x["source_citation"].endswith(":3") or
               x["source_citation"].endswith(":2")
               for x in result["matches"])
    assert result["runtime_verified"] is False


def test_literal_search_rejects_empty_requests(tmp_path):
    assert search_original_source("", "missing.zip")["status"] == "invalid_term"
    assert search_original_source("Any", "missing.zip")["status"] == "unavailable"

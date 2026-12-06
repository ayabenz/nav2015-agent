import sqlite3
import zipfile

from nav_ai.analysis.codeunit_audit import audit_codeunit_9180, render_codeunit_9180_markdown


def _write_archive(path, procedures):
    source = """OBJECT Codeunit 9180 Generic Chart Management
  CODE
"""
    for name in procedures:
        source += f"  PROCEDURE {name}@1();\n  BEGIN\n  END;\n"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("AllObjects.txt", source)


def test_audits_codeunit_9180_against_original_and_graph(tmp_path):
    datascrip = tmp_path / "datascrip.zip"
    original = tmp_path / "original.zip"
    graph_db = tmp_path / "depgraph.db"
    _write_archive(datascrip, ["ChartCustomization", "CheckSourceTypeID"])
    _write_archive(original, ["ChartCustomization", "CheckSourceTypeID", "LegacyMethod"])

    with sqlite3.connect(graph_db) as connection:
        connection.execute(
            "CREATE TABLE procedures("
            "node TEXT PRIMARY KEY, object_node TEXT, name TEXT, "
            "line INT, is_local INT, origin TEXT)"
        )
        connection.executemany(
            "INSERT INTO procedures VALUES(?,?,?,?,?,?)",
            [
                ("Codeunit 9180.ChartCustomization", "Codeunit 9180",
                 "ChartCustomization", 10, 0, "STANDARD"),
                ("Codeunit 9180.CheckSourceTypeID", "Codeunit 9180",
                 "CheckSourceTypeID", 20, 0, "STANDARD"),
                ("Codeunit 9180.GraphOnly", "Codeunit 9180",
                 "GraphOnly", 30, 0, "STANDARD"),
            ],
        )

    result = audit_codeunit_9180(datascrip, original, graph_db)
    assert result["datascrip_source"]["found"] is True
    assert result["original_source"]["found"] is True
    assert result["datascrip_source"]["procedure_count"] == 2
    assert result["comparison"]["datascrip_vs_original"]["original_only"] == ["legacymethod"]
    assert result["comparison"]["datascrip_vs_graph"]["source_not_indexed"] == []
    assert result["comparison"]["datascrip_vs_graph"]["graph_not_in_source"] == ["graphonly"]
    assert result["graph_matches_source"] is False
    assert result["runtime_invoked"] is False

    markdown = render_codeunit_9180_markdown(result)
    assert "GraphOnly" in markdown
    assert "runtime invocation" in markdown

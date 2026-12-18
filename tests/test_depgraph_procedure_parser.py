"""Regression tests for NAV procedure extraction across indentation styles."""

from nav_ai.analysis import semantic_diff
from nav_ai.analysis.depgraph import split_procs


OBJECT = '''OBJECT Codeunit 9180 "Procedure Parser Fixture"
{
  CODE
  {
    PROCEDURE Alpha()
    BEGIN
    END;

        PROCEDURE Beta()
        BEGIN
        END;

    LOCAL PROCEDURE Gamma()
    BEGIN
    END;

        PROCEDURE "Quoted Procedure"()
        BEGIN
        END;
  }
}
'''


def test_semantic_diff_procedure_parser_accepts_variable_indentation():
    parsed = semantic_diff.procedures(OBJECT)
    assert set(parsed) == {"Alpha", "Beta", "Gamma", "Quoted Procedure"}


def test_dependency_graph_procedure_parser_accepts_variable_indentation():
    parsed = split_procs(OBJECT)
    assert set(parsed) == {"Alpha", "Beta", "Gamma", "Quoted Procedure"}

STRING_LITERAL_OBJECT = '''OBJECT Codeunit 9181 "Brace String Fixture"
{
  CODE
  {
    PROCEDURE First()
    BEGIN
      Message('literal } brace { and // text');
    END;

    PROCEDURE Second()
    BEGIN
      Message('second procedure');
    END;

    PROCEDURE @5(ploc@1000 : Text[30])
    BEGIN
      Message(ploc@1000);
    END;
  }
}
'''


def test_procedure_parsers_ignore_braces_inside_cal_string_literals():
    expected = {"First", "Second", "@5"}
    assert set(semantic_diff.procedures(STRING_LITERAL_OBJECT)) == expected
    assert set(split_procs(STRING_LITERAL_OBJECT)) == expected


def test_source_scanner_indexes_precise_mutations_without_losing_write():
    from nav_ai.analysis.depgraph import Index, scan
    block = '''OBJECT Codeunit 9182 "Mutation Fixture"
{
  CODE
  {
    VAR
      SalesHeader@1 : Record 36;
    PROCEDURE X1()
    BEGIN
      SalesHeader.INSERT;
      SalesHeader.MODIFY;
      SalesHeader.DELETE;
      Message('SalesHeader.RENAME is a string');
      // SalesHeader.DELETEALL is a comment
    END;
  }
}
'''
    objects = {("Codeunit", 9182): block,
               ("Table", 36): "OBJECT Table 36 Sales Header\n{\n}\n"}
    _, usage = scan(("Codeunit", 9182), block, Index(objects))
    ops = {operation for (scope, table, operation), count in usage.items()
           if table == "Table 36" and count}
    assert {"INSERT", "MODIFY", "DELETE", "WRITE"} <= ops
    assert "RENAME" not in ops
    assert "DELETEALL" not in ops


def test_validate_is_explicit_behavior_not_implicit_write():
    from nav_ai.analysis.depgraph import Index, scan
    block = '''OBJECT Codeunit 9183 "Validate Fixture"
{
  CODE
  {
    VAR
      SalesHeader@1 : Record 36;
    PROCEDURE X2()
    BEGIN
      SalesHeader.VALIDATE("Document Type");
    END;
  }
}
'''
    objects = {("Codeunit", 9183): block,
               ("Table", 36): "OBJECT Table 36 Sales Header\n{\n}\n"}
    _, usage = scan(("Codeunit", 9183), block, Index(objects))
    ops = {op for (_, table, op), count in usage.items()
           if table == "Table 36" and count}
    assert "VALIDATE" in ops
    assert "WRITE" not in ops


def test_incremental_symbol_index_reuses_unchanged_objects(tmp_path):
    import sqlite3
    from nav_ai.analysis.search import update_index_incremental
    source = tmp_path / "source"
    source.mkdir()
    first = source / "Codeunit9184.txt"
    second = source / "Codeunit9185.txt"
    template = """OBJECT Codeunit {id} {name}
{{
  OBJECT-PROPERTIES
  {{
  }}
  PROPERTIES
  {{
  }}
  CODE
  {{
  }}
}}
"""
    first.write_text(template.format(id=9184, name="First"))
    second.write_text(template.format(id=9185, name="Second"))
    db_path = tmp_path / "search.db"
    changed, removed, errors = update_index_incremental([source], db_path)
    assert (changed, removed, errors) == (2, 0, [])
    with sqlite3.connect(db_path) as db:
        db.execute("UPDATE symbols SET detail='keep-marker' WHERE object_id=9184")
        db.commit()
    changed, removed, errors = update_index_incremental([source], db_path)
    assert (changed, removed, errors) == (0, 0, [])
    second.write_text(template.format(id=9185, name="Renamed"))
    changed, removed, errors = update_index_incremental([source], db_path)
    assert (changed, removed, errors) == (1, 0, [])
    with sqlite3.connect(db_path) as db:
        assert db.execute("SELECT detail FROM symbols WHERE object_id=9184").fetchone()[0] == "keep-marker"
        assert db.execute("SELECT object_name FROM symbols WHERE object_id=9185").fetchone()[0] == "Renamed"
    second.unlink()
    changed, removed, errors = update_index_incremental([source], db_path)
    assert (changed, removed, errors) == (0, 1, [])


def test_incremental_search_cli_and_legacy_stale_cleanup(tmp_path, monkeypatch):
    import sqlite3
    from nav_ai.analysis import search as nav_search
    source = tmp_path / "input"
    source.mkdir()
    obj = source / "Codeunit9186.txt"
    obj.write_text("OBJECT Codeunit 9186 Active\n{\n  CODE\n  {\n  }\n}\n")
    monkeypatch.chdir(tmp_path)
    assert nav_search.main(["index", "--company", "fixture", "--incremental", str(source)]) == 0
    db_path = tmp_path / "data/search/fixture/search.db"
    with sqlite3.connect(db_path) as db:
        assert db.execute("SELECT COUNT(*) FROM symbols WHERE object_id=9186").fetchone()[0] == 1
        db.execute("INSERT INTO symbols VALUES(?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Stale", 9187, "Codeunit", 9187, "Stale", "", "old.txt", 1, 1))
        db.commit()
    assert nav_search.main(["index", "--company", "fixture", "--incremental", str(source)]) == 0
    with sqlite3.connect(db_path) as db:
        assert db.execute("SELECT COUNT(*) FROM symbols WHERE object_id=9187").fetchone()[0] == 0


def test_incremental_index_preserves_xmlport_and_menusuite_across_runs(tmp_path):
    import sqlite3
    from nav_ai.analysis.search import update_index_incremental
    source = tmp_path / "source"
    source.mkdir()
    (source / "XMLport50000.txt").write_text("OBJECT XMLport 50000 CustomExport\n{\n}\n")
    (source / "MenuSuite1010.txt").write_text("OBJECT MenuSuite 1010 Navigation\n{\n}\n")
    db_path = tmp_path / "symbols.db"
    assert update_index_incremental([source], db_path)[:2] == (2, 0)
    assert update_index_incremental([source], db_path)[:2] == (0, 0)
    with sqlite3.connect(db_path) as db:
        keys = db.execute("SELECT object_type,object_id FROM symbols WHERE kind='object' ORDER BY object_type").fetchall()
        assert keys == [("Menusuite", 1010), ("Xmlport", 50000)]


def test_dependency_graph_parallel_scan_and_exact_cache_match_cold_sequential(tmp_path):
    """Same canonical graph across ordered fork workers, cache hits, and changed sources."""
    from nav_ai.analysis.depgraph import analyze
    company = {
        ("Codeunit", 9187): """OBJECT Codeunit 9187 WorkerA
{
  CODE
  {
    VAR
      Next@1 : Codeunit 9188;
    PROCEDURE Execute()
    BEGIN
      Next.Execute;
    END;
  }
}
""",
        ("Codeunit", 9188): """OBJECT Codeunit 9188 WorkerB
{
  CODE
  {
    PROCEDURE Execute()
    BEGIN
      MESSAGE('unchanged');
    END;
  }
}
""",
    }
    baseline = {k: v for k, v in company.items()}
    fields = ("objects", "procs", "edges", "usage", "c2s")
    reference = analyze(baseline, company, set(), set(), set(), workers=1)
    cold = analyze(baseline, company, set(), set(), set(),
                   workers=2, cache_dir=tmp_path / "scans")
    assert {k: reference[k] for k in fields} == {k: cold[k] for k in fields}
    cached_files = list((tmp_path / "scans").rglob("*.json"))
    assert len(cached_files) == 2
    warm = analyze(baseline, company, set(), set(), set(),
                   workers=2, cache_dir=tmp_path / "scans")
    assert {k: reference[k] for k in fields} == {k: warm[k] for k in fields}
    changed = dict(company)
    changed[("Codeunit", 9188)] = changed[("Codeunit", 9188)].replace(
        "MESSAGE('unchanged');", "Execute;")
    fresh = analyze(baseline, changed, {("Codeunit", 9188)}, set(), set(), workers=1)
    recomputed = analyze(baseline, changed, {("Codeunit", 9188)}, set(), set(),
                         workers=2, cache_dir=tmp_path / "scans")
    assert {k: fresh[k] for k in fields} == {k: recomputed[k] for k in fields}
    assert len(list((tmp_path / "scans").rglob("*.json"))) > len(cached_files)

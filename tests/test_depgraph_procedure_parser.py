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

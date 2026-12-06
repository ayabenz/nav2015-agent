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

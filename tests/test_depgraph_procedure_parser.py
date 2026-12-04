"""Regression tests for NAV procedure extraction across indentation styles."""

from nav_ai import semantic_diff
from nav_ai.depgraph import split_procs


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

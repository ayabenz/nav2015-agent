import sqlite3

from nav_ai.recursive_dispatch import build_dispatch_overlay


def test_dispatch_overlay_only_reaches_onrun_calls(tmp_path):
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    (root / "Codeunit81.txt").write_text("""OBJECT Codeunit 81 Target
{
  PROPERTIES
  {
    OnRun=BEGIN
      Execute;
    END;
  }
  CODE
  {
    PROCEDURE Execute@1();
    BEGIN
    END;
    PROCEDURE Unused@2();
    BEGIN
    END;
  }
}
""")
    with sqlite3.connect(":memory:") as graph:
        graph.executescript("""
        CREATE TABLE objects(node TEXT, type TEXT, name TEXT);
        CREATE TABLE procedures(node TEXT, object_node TEXT, name TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO objects VALUES ('Codeunit 80','Codeunit','Caller'),
                                   ('Codeunit 81','Codeunit','Target');
        INSERT INTO procedures VALUES ('Codeunit 80.Start','Codeunit 80','Start'),
            ('Codeunit 81.Execute','Codeunit 81','Execute'),
            ('Codeunit 81.Unused','Codeunit 81','Unused');
        INSERT INTO edges VALUES ('Codeunit 80.Start','Codeunit 81','CALL');
        """)
        (adjacency, procedures), evidence, unresolved = build_dispatch_overlay(graph, "demo", tmp_path)
    assert adjacency["Codeunit 80.Start"] == ["Codeunit 81", "Codeunit 81.Execute"]
    assert "Codeunit 81.Unused" in procedures
    assert len(evidence) == 1
    assert evidence[0]["line_start"] == 5
    assert evidence[0]["line_end"] == 7
    assert len(evidence[0]["source_sha256"]) == 64
    assert evidence[0]["runtime_executed"] is False
    assert not unresolved


def test_recursive_checkpoint_identity_excludes_budgets():
    from nav_ai.recursive_dispatch import recursive_checkpoint_identity as identity
    baseline = identity("source", "candidate", "graph", {"max_depth": 2, "max_nodes": 500, "resolve_object_dispatch": True})
    assert baseline == identity("source", "candidate", "graph", {"max_depth": 5, "max_nodes": 1000, "resolve_object_dispatch": True})
    assert baseline != identity("changed", "candidate", "graph", {"resolve_object_dispatch": True})
    assert baseline != identity("source", "candidate", "changed", {"resolve_object_dispatch": True})
    assert baseline != identity("source", "candidate", "graph", {"resolve_object_dispatch": False})


def test_explicit_run_targets_excludes_dynamic_and_comments():
    from nav_ai.recursive_dispatch import explicit_run_targets
    with sqlite3.connect(":memory:") as graph:
        graph.execute("CREATE TABLE objects(node TEXT)")
        graph.execute("INSERT INTO objects VALUES ('Codeunit 81')")
        body = "BEGIN\n// CODEUNIT.RUN(81);\nMESSAGE('CODEUNIT.RUN(81)');\nCODEUNIT.RUN(Id);\nCODEUNIT.RUN(81 + Id);\nCODEUNIT.RUN(81, Rec);\nEND;"
        result = explicit_run_targets(body, graph)
    assert len(result) == 1
    assert result[0]["target"] == "Codeunit 81"
    assert result[0]["line"] == 6

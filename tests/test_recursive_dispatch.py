import sqlite3
import pytest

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


def test_explicit_dispatch_index_preserves_nested_hops(tmp_path):
    from nav_ai.recursive_dispatch import build_explicit_dispatch_index, LazyDispatchIndex
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    (root / "Codeunit80.txt").write_text("OBJECT Codeunit 80 Caller\n{\n  CODE\n  {\n    PROCEDURE Start@1();\n    BEGIN\n      CODEUNIT.RUN(81);\n    END;\n  }\n}\n")
    (root / "Codeunit81.txt").write_text("OBJECT Codeunit 81 Target\n{\n  PROPERTIES\n  {\n    OnRun=BEGIN\n      CODEUNIT.RUN(82);\n    END;\n  }\n}\n")
    (root / "Codeunit82.txt").write_text("OBJECT Codeunit 82 Nested\n{\n  PROPERTIES\n  {\n    OnRun=BEGIN\n      CODEUNIT.RUN(81);\n      Execute;\n    END;\n  }\n  CODE\n  {\n    PROCEDURE Execute@1();\n    BEGIN\n    END;\n  }\n}\n")
    with sqlite3.connect(":memory:") as graph:
        graph.executescript("""
        CREATE TABLE objects(node TEXT, type TEXT, name TEXT);
        CREATE TABLE procedures(node TEXT, object_node TEXT, name TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO objects VALUES ('Codeunit 80','Codeunit','Caller'),
            ('Codeunit 81','Codeunit','Target'), ('Codeunit 82','Codeunit','Nested');
        INSERT INTO procedures VALUES ('Codeunit 80.Start','Codeunit 80','Start'),
            ('Codeunit 82.Execute','Codeunit 82','Execute');
        """)
        lazy = LazyDispatchIndex(graph, "demo", tmp_path)
        assert not lazy.sources
        assert lazy.neighbors("Codeunit 80.Start") == ["Codeunit 81.@OnRun"]
        assert set(lazy.sources) == {"Codeunit 80", "Codeunit 81"}
        assert lazy.neighbors("Codeunit 81.@OnRun") == ["Codeunit 82.@OnRun"]
        assert set(lazy.sources) == {"Codeunit 80", "Codeunit 81", "Codeunit 82"}
        assert set(lazy.neighbors("Codeunit 82.@OnRun")) == {"Codeunit 81.@OnRun", "Codeunit 82.Execute"}
        count = len(lazy.evidence)
        lazy.neighbors("Codeunit 81.@OnRun")
        assert len(lazy.evidence) == count == 4
        assert not lazy.unresolved
        (adjacency, nodes), evidence, unresolved = build_explicit_dispatch_index(graph, "demo", tmp_path)
    assert adjacency["Codeunit 80.Start"] == ["Codeunit 81.@OnRun"]
    assert adjacency["Codeunit 81.@OnRun"] == ["Codeunit 82.@OnRun"]
    assert set(adjacency["Codeunit 82.@OnRun"]) == {"Codeunit 81.@OnRun", "Codeunit 82.Execute"}
    assert "Codeunit 81.@OnRun" in nodes
    assert len(evidence) == 4
    assert not unresolved


def test_traversal_adapter_excludes_synthetic_effect_edges():
    from nav_ai.recursive_dispatch import _TraversalAdjacency, _TraversalNodes
    class Provider:
        procedures = {"Codeunit 80.Start", "Codeunit 81.Execute"}
        objects = {"Codeunit 81"}
        def neighbors(self, node):
            return {"Codeunit 80.Start": ["Codeunit 81.@OnRun", "Codeunit 81.Execute"],
                    "Codeunit 81.@OnRun": ["Codeunit 81.Execute"]}[node]
    provider = Provider()
    nodes = _TraversalNodes(provider)
    adjacency = _TraversalAdjacency(provider)
    assert "Codeunit 81.@OnRun" in nodes
    assert "Codeunit 99.@OnRun" not in nodes
    assert adjacency.get("Codeunit 80.Start") == ["Codeunit 81.@OnRun", "Codeunit 81.Execute"]
    assert adjacency.get("Codeunit 81.@OnRun") == ["Codeunit 81.Execute"]
    assert list(adjacency.items()) == [("Codeunit 80.Start", ["Codeunit 81.Execute"])]


def test_recursive_trace_resumes_real_engine(tmp_path):
    from nav_ai.recursive_dispatch import trace_recursive, trace_recursive_persistent
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    (root / "Codeunit80.txt").write_text("OBJECT Codeunit 80 Caller\n{\n  CODE\n  {\n    PROCEDURE Start@1();\n    BEGIN\n      CODEUNIT.RUN(81);\n    END;\n  }\n}\n")
    (root / "Codeunit81.txt").write_text("OBJECT Codeunit 81 Target\n{\n  PROPERTIES\n  {\n    OnRun=BEGIN\n      Execute;\n    END;\n  }\n  CODE\n  {\n    PROCEDURE Execute@1();\n    BEGIN\n    END;\n  }\n}\n")
    with sqlite3.connect(":memory:") as graph:
        graph.row_factory = sqlite3.Row
        graph.executescript("""
        CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(node TEXT PRIMARY KEY, object_node TEXT, name TEXT, line INTEGER, is_local INTEGER, origin TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        CREATE TABLE table_usage(src TEXT, table_node TEXT, table_name TEXT, usage TEXT, count INTEGER, new_vs_original INTEGER, src_object TEXT);
        INSERT INTO objects VALUES ('Codeunit 80','Codeunit',80,'Caller'), ('Codeunit 81','Codeunit',81,'Target');
        INSERT INTO procedures VALUES ('Codeunit 80.Start','Codeunit 80','Start',5,0,'CUSTOM'),
            ('Codeunit 81.Execute','Codeunit 81','Execute',11,0,'CUSTOM');
        """)
        def run(depth, nodes, checkpoint=None):
            return trace_recursive(graph, "Codeunit 80.Start", [str(root)], "demo", tmp_path,
                max_depth=depth, max_nodes=nodes, checkpoint=checkpoint, checkpoint_identity="fixture-v1")
        first = run(1, 2)
        resumed = run(3, 3, first["traversal_checkpoint"])
        cold = run(3, 3)
        graph.execute("INSERT INTO objects VALUES ('Codeunit 82','Codeunit',82,'TriggerOnly')")
        (root / "Codeunit82.txt").write_text("OBJECT Codeunit 82 TriggerOnly\n{\n  PROPERTIES\n  {\n    OnRun=BEGIN\n      CODEUNIT.RUN(81);\n    END;\n  }\n}\n")
        graph.execute("INSERT INTO objects VALUES (\'Codeunit 83\',\'Codeunit\',83,\'NoRun\')")
        (root / "Codeunit83.txt").write_text("OBJECT Codeunit 83 NoRun\\n{\\n}\\n")
        trigger_trace = trace_recursive(graph, "Codeunit 82", [str(root)], "demo", tmp_path, max_depth=4, max_nodes=10)
        assert "Codeunit 81.Execute" in trigger_trace["traversal_checkpoint"]["depth_by_node"]
        from nav_ai.recursive_dispatch import LazyDispatchIndex
        provider = LazyDispatchIndex(graph, "demo", tmp_path)
        assert provider.onrun("Codeunit 81")
        assert "Codeunit 83.@OnRun" not in provider.neighbors("Codeunit 80.Start")
        assert "Codeunit 83.@OnRun" not in provider.neighbors("Codeunit 82.@OnRun")
        assert "Codeunit 83.@OnRun" not in provider.neighbors("Codeunit 82.@OnRun")

        object_trace = trace_recursive(graph, "Codeunit 81", [str(root)], "demo", tmp_path, max_depth=2, max_nodes=10)
        assert "Codeunit 81.@OnRun" in object_trace["traversal_checkpoint"]["depth_by_node"]
        assert any(e["kind"] == "root_entrypoint" for e in object_trace["dispatch_evidence"])
        def persistent(depth, nodes):
            return trace_recursive_persistent(graph, "Codeunit 80.Start", [str(root)], "demo", tmp_path,
                checkpoint_dir=tmp_path / "checkpoints", source_fingerprint="source",
                candidate_fingerprint="candidate", graph_digest="graph", max_depth=depth, max_nodes=nodes)
        assert not persistent(1, 2)["recursive_checkpoint_reused"]
        persisted = persistent(3, 3)
        assert persisted["recursive_checkpoint_reused"]
        assert persisted["traversal_checkpoint"]["depth_by_node"] == cold["traversal_checkpoint"]["depth_by_node"]
        assert persisted["dispatch_evidence"] == cold["dispatch_evidence"]
        same = persistent(3, 3)
        assert same["recursive_checkpoint_reused"]
        assert same["recursive_traversal_zero_work"]
        assert same["recursive_newly_expanded_nodes"] == 0
        smaller = persistent(0, 1)
        assert not smaller["recursive_checkpoint_reused"]
        assert smaller["traversal_checkpoint"]["visited_count"] == 1
        assert smaller["recursive_budget_provenance"]["partial_reason"] == "depth_budget"
        assert persistent(3, 3)["recursive_checkpoint_reused"]
        limited = trace_recursive(graph, "Codeunit 81", [str(root)], "demo", tmp_path,
            max_depth=2, max_nodes=1, checkpoint_identity="root-budget")
        assert limited["traversal_checkpoint"]["visited_count"] == 1
        assert limited["traversal_checkpoint"]["omitted_root_count"] > 0
        assert limited["traversal_checkpoint"]["partial_reason"] == "node_budget"
        expanded = trace_recursive(graph, "Codeunit 81", [str(root)], "demo", tmp_path,
            max_depth=2, max_nodes=10, checkpoint=limited["traversal_checkpoint"],
            checkpoint_identity="root-budget")
        assert expanded["traversal_checkpoint"]["depth_by_node"] == object_trace["traversal_checkpoint"]["depth_by_node"]
        changed_source = trace_recursive_persistent(
            graph, "Codeunit 80.Start", [str(root)], "demo", tmp_path,
            checkpoint_dir=tmp_path / "checkpoints", source_fingerprint="changed-source",
            candidate_fingerprint="candidate", graph_digest="graph", max_depth=3, max_nodes=3)
        assert not changed_source["recursive_checkpoint_reused"]
        assert changed_source["traversal_checkpoint"]["depth_by_node"] == cold["traversal_checkpoint"]["depth_by_node"]
    assert first["traversal_checkpoint"]["depth_by_node"] == {"Codeunit 80.Start": 0, "Codeunit 81.@OnRun": 1}
    expected = {"Codeunit 80.Start": 0, "Codeunit 81.@OnRun": 1, "Codeunit 81.Execute": 2}
    assert resumed["traversal_checkpoint"]["depth_by_node"] == cold["traversal_checkpoint"]["depth_by_node"] == expected
    assert resumed["dispatch_evidence"] == cold["dispatch_evidence"]
    assert not resumed["call_edges"]


def test_persistent_recursive_checkpoint_integrity(tmp_path):
    import json
    import pytest
    from nav_ai.recursive_dispatch import load_recursive_checkpoint, save_recursive_checkpoint
    checkpoint = {"schema_version": 1, "identity": "abc", "start": "Codeunit 80",
        "frontier": ["Codeunit 81.@OnRun"], "depth_by_node": {"Codeunit 80": 0, "Codeunit 81.@OnRun": 1},
        "parent_by_node": {"Codeunit 81.@OnRun": "Codeunit 80"}, "expanded_nodes": ["Codeunit 80"],
        "visited_count": 2, "requested_max_depth": 1, "node_budget": 2, "completed_depth": 0}
    assert load_recursive_checkpoint(tmp_path, "abc", "Codeunit 80") is None
    path = save_recursive_checkpoint(tmp_path, "abc", "Codeunit 80", checkpoint)
    assert load_recursive_checkpoint(tmp_path, "abc", "codeunit 80") == checkpoint
    assert load_recursive_checkpoint(tmp_path, "changed", "Codeunit 80") is None
    envelope = json.loads(path.read_text())
    envelope["checkpoint"]["frontier"] = []
    path.write_text(json.dumps(envelope))
    with pytest.raises(ValueError, match="integrity mismatch"):
        load_recursive_checkpoint(tmp_path, "abc", "Codeunit 80")


def test_persistent_wrapper_preserves_larger_checkpoint(tmp_path, monkeypatch):
    import nav_ai.recursive_dispatch as dispatch
    calls = []
    def fake_trace(graph, start, roots, company, data_dir, **kwargs):
        calls.append(kwargs["checkpoint"])
        return {"traversal_checkpoint": {"schema_version": 1, "identity": kwargs["checkpoint_identity"],
            "start": start, "depth_by_node": {start: 0}, "parent_by_node": {},
            "expanded_nodes": [], "frontier": [start], "visited_count": 1, "completed_depth": -1,
            "requested_max_depth": kwargs["max_depth"], "node_budget": kwargs["max_nodes"]}}
    monkeypatch.setattr(dispatch, "trace_recursive", fake_trace)
    def run(depth, nodes, reuse=True):
        return dispatch.trace_recursive_persistent(None, "Codeunit 80", [], "demo", tmp_path,
            checkpoint_dir=tmp_path, source_fingerprint="source", candidate_fingerprint="candidate",
            graph_digest="graph", max_depth=depth, max_nodes=nodes, reuse_checkpoint=reuse)
    first = run(2, 10)
    second = run(5, 20)
    assert first["recursive_checkpoint_identity"] == second["recursive_checkpoint_identity"]
    assert second["recursive_checkpoint_reused"]
    assert calls[1]["requested_max_depth"] == 2
    run(1, 5, False)
    run(6, 30)
    assert calls[-1]["requested_max_depth"] == 5
    assert calls[-1]["node_budget"] == 20


def test_persistent_concurrent_requests_are_serialized(tmp_path, monkeypatch):
    import threading
    from concurrent.futures import ThreadPoolExecutor
    import nav_ai.recursive_dispatch as dispatch
    entered = threading.Event()
    release = threading.Event()
    second_started = threading.Event()
    calls = []
    def fake_trace(graph, start, roots, company, data_dir, **kwargs):
        calls.append(kwargs["checkpoint"])
        if len(calls) == 1:
            entered.set()
            assert release.wait(5)
        return {"traversal_checkpoint": {"schema_version": 1, "identity": kwargs["checkpoint_identity"],
            "start": start, "depth_by_node": {start: 0}, "parent_by_node": {},
            "expanded_nodes": [], "frontier": [start], "visited_count": 1, "completed_depth": -1,
            "requested_max_depth": kwargs["max_depth"], "node_budget": kwargs["max_nodes"]}}
    monkeypatch.setattr(dispatch, "trace_recursive", fake_trace)
    def run(depth):
        if depth == 5:
            second_started.set()
        return dispatch.trace_recursive_persistent(None, "Codeunit 80", [], "demo", tmp_path,
            checkpoint_dir=tmp_path, source_fingerprint="source", candidate_fingerprint="candidate",
            graph_digest="graph", max_depth=depth, max_nodes=20)
    with ThreadPoolExecutor(max_workers=2) as pool:
        first = pool.submit(run, 2)
        try:
            assert entered.wait(5)
            second = pool.submit(run, 5)
            assert second_started.wait(5)
            assert not second.done()
        finally:
            release.set()
        first.result(timeout=5)
        assert second.result(timeout=5)["recursive_checkpoint_reused"]
    assert calls[0] is None
    assert calls[1]["requested_max_depth"] == 2


def test_lazy_dispatch_requires_unique_onrun_and_reports_dynamic(tmp_path):
    from nav_ai.recursive_dispatch import LazyDispatchIndex
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    (root / "Codeunit80.txt").write_text(
        "OBJECT Codeunit 80 Caller\n{\n  CODE\n {\n PROCEDURE Start@1();\n BEGIN\n"
        " CODEUNIT.RUN(81);\n CODEUNIT.RUN(82);\n CODEUNIT.RUN(Id);\n END;\n }\n}\n"
    )
    (root / "Codeunit81.txt").write_text("OBJECT Codeunit 81 NoRun\n{\n}\n")
    (root / "Codeunit82.txt").write_text(
        "OBJECT Codeunit 82 HasRun\n{\n  PROPERTIES\n {\n OnRun=BEGIN\n MESSAGE('ready');\n END;\n }\n}\n"
    )
    with sqlite3.connect(":memory:") as graph:
        graph.executescript("""
        CREATE TABLE objects(node TEXT);
        CREATE TABLE procedures(node TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO objects VALUES ('Codeunit 80'),('Codeunit 81'),('Codeunit 82');
        INSERT INTO procedures VALUES ('Codeunit 80.Start');
        """)
        provider = LazyDispatchIndex(graph, "demo", tmp_path)
        assert provider.neighbors("Codeunit 80.Start") == ["Codeunit 82.@OnRun"]
        assert any(item.get("dst") == "Codeunit 81" for item in provider.unresolved)
        assert any(item.get("reason") == "dynamic Codeunit.RUN" for item in provider.unresolved)
        assert len(provider.evidence) == 1


def test_procedure_local_typed_codeunit_run_and_ambiguous_binding(tmp_path):
    from nav_ai.recursive_dispatch import LazyDispatchIndex
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    (root / "Codeunit80.txt").write_text(
        "OBJECT Codeunit 80 Caller\n{\n  CODE\n {\n PROCEDURE Start@1();\n VAR\n"
        " LocalRunner@2 : Codeunit 81;\n BEGIN\n LocalRunner.RUN;\n END;\n }\n}\n"
    )
    (root / "Codeunit81.txt").write_text(
        "OBJECT Codeunit 81 Target\n{\n  PROPERTIES\n {\n OnRun=BEGIN\n MESSAGE('ready');\n END;\n }\n}\n"
    )
    with sqlite3.connect(":memory:") as graph:
        graph.executescript("""
        CREATE TABLE objects(node TEXT);
        CREATE TABLE procedures(node TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO objects VALUES ('Codeunit 80'),('Codeunit 81');
        INSERT INTO procedures VALUES ('Codeunit 80.Start');
        """)
        provider = LazyDispatchIndex(graph, "demo", tmp_path)
        assert provider.neighbors("Codeunit 80.Start") == ["Codeunit 81.@OnRun"], (provider.unresolved, provider.source("Codeunit 80")["parsed"]["procedures"])
        assert provider.evidence[0]["kind"] == "scoped_codeunit_variable_run"
        # A parameter with the same name must not be silently interpreted
        # as the local declaration.
        procedure = {
            "raw": "PROCEDURE Start@1(LocalRunner : Codeunit 82);\nVAR\n"
                   " LocalRunner@2 : Codeunit 81;\nBEGIN\n LocalRunner.RUN;\nEND;",
            "line_start": 5,
        }
        source = provider.source("Codeunit 80")
        assert provider.scoped_codeunit_runs("Codeunit 80", procedure, source) == []



def test_scoped_codeunit_run_rejects_ambiguous_local_bindings(tmp_path):
    from nav_ai.recursive_dispatch import LazyDispatchIndex
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    (root / "Codeunit80.txt").write_text(
        "OBJECT Codeunit 80 Caller\n{\n  CODE\n  {\n"
        "    PROCEDURE Start@1();\n    VAR\n"
        "      Runner@2 : Codeunit 81;\n"
        "      Runner@3 : Codeunit 82;\n"
        "    BEGIN\n      Runner.RUN;\n    END;\n  }\n}\n"
    )
    with sqlite3.connect(":memory:") as graph:
        graph.executescript("""
        CREATE TABLE objects(node TEXT);
        CREATE TABLE procedures(node TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO objects VALUES ('Codeunit 80'),('Codeunit 81'),('Codeunit 82');
        INSERT INTO procedures VALUES ('Codeunit 80.Start');
        """)
        provider = LazyDispatchIndex(graph, "demo", tmp_path)
        assert provider.neighbors("Codeunit 80.Start") == []
        assert not provider.evidence
        assert any(item["reason"] == "unresolved variable RUN"
                   for item in provider.unresolved)
        source = provider.source("Codeunit 80")
        # A declaration outside a VAR block is not a provable local binding.
        unscoped = {"raw": "PROCEDURE Start@1();\\n"
                            " Runner@2 : Codeunit 81;\\n"
                            "BEGIN\\n Runner.RUN;\\nEND;",
                    "line_start": 5}
        assert provider.scoped_codeunit_runs("Codeunit 80", unscoped, source) == []


def test_typed_run_ignores_other_procedure_locals_but_rejects_global_shadow(tmp_path):
    from nav_ai.recursive_dispatch import LazyDispatchIndex
    root = tmp_path / "input" / "demo" / "codeunit"
    root.mkdir(parents=True)
    source_text = (
        "OBJECT Codeunit 80 Caller\n{\n  CODE\n  {\n"
        "    PROCEDURE Earlier@1();\n    VAR\n"
        "      Runner@2 : Codeunit 82;\n    BEGIN\n    END;\n"
        "    PROCEDURE Start@3();\n    VAR\n"
        "      Runner@4 : Codeunit 81;\n    BEGIN\n"
        "      Runner.RUN;\n    END;\n  }\n}\n"
    )
    (root / "Codeunit80.txt").write_text(source_text)
    (root / "Codeunit81.txt").write_text(
        "OBJECT Codeunit 81 Target\n{\n  PROPERTIES\n  {\n"
        "    OnRun=BEGIN\n      MESSAGE('ready');\n    END;\n  }\n}\n"
    )
    with sqlite3.connect(":memory:") as graph:
        graph.executescript("""
        CREATE TABLE objects(node TEXT);
        CREATE TABLE procedures(node TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO objects VALUES ('Codeunit 80'),('Codeunit 81'),('Codeunit 82');
        INSERT INTO procedures VALUES ('Codeunit 80.Earlier'),('Codeunit 80.Start');
        """)
        provider = LazyDispatchIndex(graph, "demo", tmp_path)
        assert provider.neighbors("Codeunit 80.Start") == ["Codeunit 81.@OnRun"]
        # A real global declaration of the same name must remain ambiguous.
        source = provider.source("Codeunit 80")
        source["object_text"] = source["object_text"].replace(
            "  CODE\n  {\n", "  CODE\n  {\n    Runner@5 : Codeunit 82;\n", 1
        )
        source["parsed"]["sections"]["CODE"]["line_start"] = 2
        proc = next(p for p in source["parsed"]["procedures"] if p["name"] == "Start")
        proc = {**proc, "line_start": proc["line_start"] + 1}
        assert provider.scoped_codeunit_runs("Codeunit 80", proc, source) == []


def test_recursive_checkpoint_rejects_valid_digest_but_invalid_dependency(tmp_path):
    import json
    import hashlib
    import pytest
    from nav_ai.recursive_dispatch import save_recursive_checkpoint, load_recursive_checkpoint
    checkpoint = {"schema_version": 1, "identity": "proof", "start": "Codeunit 80",
        "frontier": ["Codeunit 81.@OnRun"], "depth_by_node": {"Codeunit 80": 0, "Codeunit 81.@OnRun": 1},
        "parent_by_node": {"Codeunit 81.@OnRun": "Codeunit 80"}, "expanded_nodes": ["Codeunit 80"],
        "visited_count": 2, "requested_max_depth": 1, "node_budget": 3, "completed_depth": 0}
    path = save_recursive_checkpoint(tmp_path, "proof", "Codeunit 80", checkpoint)
    envelope = json.loads(path.read_text())
    envelope["checkpoint"]["parent_by_node"]["Codeunit 81.@OnRun"] = "missing"
    envelope["sha256"] = hashlib.sha256(json.dumps(envelope["checkpoint"], sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()
    path.write_text(json.dumps(envelope))
    with pytest.raises(ValueError, match="parent dependencies"):
        load_recursive_checkpoint(tmp_path, "proof", "Codeunit 80")



@pytest.mark.parametrize("target", ["Codeunit 80", "Codeunit 90"])
def test_real_datascrip_recursive_source_and_checkpoint(target, tmp_path):
    """Stage 8: exercise committed NAV source ZIP and graph, not synthetic fixtures."""
    from pathlib import Path
    from nav_ai.mcp_recursive import search_nav_object_source_previews, trace_nav_recursive_call_graph, inspect_nav_call_graph_checkpoint
    data_dir = Path(__file__).resolve().parents[1] / "data"
    source_zip = data_dir / "input" / "datascrip" / "datascrip.zip"
    graph = data_dir / "depgraph" / "datascrip" / "depgraph.db"
    if not source_zip.is_file() or not graph.is_file():
        pytest.skip("Committed Datascrip source ZIP or graph unavailable")
    source = search_nav_object_source_previews("datascrip", target, data_dir)
    assert source["total"] == 1
    match = source["matches"][0]
    assert len(match["source_sha256"]) == 64
    assert match["object_line_start"] <= match["object_line_end"]
    assert target.casefold() in match["preview"].casefold()
    # Preserve real production checkpoints by isolating this test's writable data.
    isolated = tmp_path / "data"
    (isolated / "input" / "datascrip").mkdir(parents=True)
    (isolated / "depgraph" / "datascrip").mkdir(parents=True)
    (isolated / "input" / "datascrip" / "datascrip.zip").symlink_to(source_zip)
    (isolated / "depgraph" / "datascrip" / "depgraph.db").symlink_to(graph)
    def run(depth, nodes):
        return trace_nav_recursive_call_graph("datascrip", target, isolated,
            max_depth=depth, max_nodes=nodes, include_source=True)
    with sqlite3.connect(graph) as conn:
        root_count = conn.execute("SELECT COUNT(*) FROM procedures WHERE object_node=? COLLATE NOCASE", (target,)).fetchone()[0]
    initial_budget = root_count + 50
    extended_budget = root_count + 100
    initial = run(1, initial_budget)
    assert initial["runtime_executed"] is False
    assert initial["visited_count"] >= 1
    assert initial["recursive_checkpoint_reused"] is False
    extended = run(2, extended_budget)
    assert extended["recursive_checkpoint_reused"] is True
    assert extended["recursive_checkpoint_identity"] == initial["recursive_checkpoint_identity"]
    assert extended["visited_count"] >= initial["visited_count"]
    assert extended["completed_depth"] >= initial["completed_depth"]
    repeated = run(2, extended_budget)
    assert repeated["recursive_checkpoint_reused"] is True
    assert repeated["recursive_traversal_zero_work"] is True
    assert repeated["recursive_newly_expanded_nodes"] == 0
    assert repeated["visited_count"] == extended["visited_count"]
    status = inspect_nav_call_graph_checkpoint("datascrip", target, isolated)
    assert status["available"] is True
    assert status["visited_count"] == extended["visited_count"]


def test_global_cycle_and_duplicate_edges_are_bounded(tmp_path):
    from nav_ai.analysis.source_discovery import trace_call_graph
    with sqlite3.connect(":memory:") as graph:
        graph.row_factory = sqlite3.Row
        graph.executescript("""
        CREATE TABLE objects(node TEXT, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(node TEXT, object_node TEXT, name TEXT, line INTEGER, is_local INTEGER, origin TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        CREATE TABLE table_usage(src TEXT, table_node TEXT, table_name TEXT, usage TEXT, count INTEGER, new_vs_original INTEGER, src_object TEXT);
        INSERT INTO objects VALUES ('Codeunit 80','Codeunit',80,'Cycle');
        INSERT INTO procedures VALUES ('Codeunit 80.A','Codeunit 80','A',1,0,'CUSTOM'),
          ('Codeunit 80.B','Codeunit 80','B',2,0,'CUSTOM');
        INSERT INTO edges VALUES ('Codeunit 80.A','Codeunit 80.B','CALL'),
          ('Codeunit 80.A','Codeunit 80.B','CALL'), ('Codeunit 80.B','Codeunit 80.A','CALL');
        """)
        result = trace_call_graph(graph, "Codeunit 80.A", [str(tmp_path)],
            max_depth=10, max_nodes=2, checkpoint_identity="cycle")
        checkpoint = result["traversal_checkpoint"]
        assert checkpoint["depth_by_node"] == {"Codeunit 80.A": 0, "Codeunit 80.B": 1}
        assert checkpoint["visited_count"] == 2
        assert not checkpoint["frontier"]
        assert not checkpoint["truncated"]
        assert checkpoint["parent_by_node"] == {"Codeunit 80.B": "Codeunit 80.A"}
        resumed = trace_call_graph(graph, "Codeunit 80.A", [str(tmp_path)],
            max_depth=10, max_nodes=2, checkpoint_identity="cycle", checkpoint=checkpoint)
        assert resumed["traversal_checkpoint"]["expanded_nodes"] == checkpoint["expanded_nodes"]


def test_json_native_checkpoint_cache_validation():
    from nav_ai.analysis.source_discovery import _json_cache_safe
    assert _json_cache_safe({"facts": [None, True, 1, 1.5, "text", {"path": []}]})
    for value in [(1, 2), {1: "value"}, {"bad": float("nan")}, {"bad": float("inf")}]:
        assert not _json_cache_safe(value)
    cyclic = []
    cyclic.append(cyclic)
    assert not _json_cache_safe(cyclic)


def test_call_overlap_sweep_preserves_qualified_and_bare_calls():
    from nav_ai.analysis.interprocedural import _calls
    calls = [(m.group("receiver"), m.group("procedure"), args)
             for m, args in _calls("A.DoWork(1); B.Reset; C.DoWork(2);")]
    assert calls == [("A", "DoWork", ["1"]), ("C", "DoWork", ["2"]), ("B", "Reset", [])]


def test_assignment_branch_state_isolation():
    from nav_ai.analysis.assignment_flow import analyze_assignment_flow
    nodes = [
        {"type": "statement", "source": "X := 1;", "line_start": 1},
        {"type": "if", "condition": "Flag",
         "true_branch": {"type": "statement", "source": "X := 2;", "line_start": 2},
         "false_branch": {"type": "statement", "source": "Y := 3;", "line_start": 3}},
        {"type": "if", "condition": "X = 1", "true_branch": [], "false_branch": []},
    ]
    analyze_assignment_flow(nodes)
    alternatives = nodes[-1]["assignment_context"]["alternatives"]
    assert [a["known_assignments"][0]["expression"] for a in alternatives] == ["2", "1"]


def test_exact_result_cache_parity_and_corruption(tmp_path, monkeypatch):
    import nav_ai.recursive_dispatch as dispatch
    calls = []
    def fake_trace(graph, start, roots, company, data_dir, **kwargs):
        calls.append(1)
        return {"evidence": [{"arguments": ["original"]}],
            "traversal_checkpoint": {"schema_version": 1, "identity": kwargs["checkpoint_identity"],
            "start": start, "depth_by_node": {start: 0}, "parent_by_node": {},
            "expanded_nodes": [], "frontier": [start], "visited_count": 1, "completed_depth": -1,
            "requested_max_depth": kwargs["max_depth"], "node_budget": kwargs["max_nodes"]}}
    monkeypatch.setattr(dispatch, "trace_recursive", fake_trace)
    def run():
        return dispatch.trace_recursive_persistent(None, "Codeunit 80", [], "demo", tmp_path,
            checkpoint_dir=tmp_path, source_fingerprint="source", candidate_fingerprint="candidate",
            graph_digest="graph", max_depth=2, max_nodes=10)
    first = run()
    first["evidence"][0]["arguments"].append("mutation")
    second = run()
    assert len(calls) == 1
    assert second["evidence"] == [{"arguments": ["original"]}]
    assert second["traversal_checkpoint"] == first["traversal_checkpoint"]
    assert second["recursive_traversal_zero_work"]
    cache = next(tmp_path.rglob("*.result.json"))
    cache.write_text("corrupted")
    third = run()
    assert len(calls) == 2
    assert third == second


def test_recursive_trace_accepts_synthetic_onrun_root_and_reaches_same_object_procedure(tmp_path):
    from nav_ai.mcp_recursive import trace_nav_recursive_call_graph
    from test_agent import _indexes
    data_dir = _indexes(tmp_path)
    source = data_dir / "input" / "demo" / "Codeunit_80.txt"
    source.write_text(
        "OBJECT Codeunit 80 Demo\\n{\\n PROPERTIES\\n {\\n"
        "  OnRun=BEGIN\\n    PostItemJnlLine();\\n  END;\\n }\\n"
        " CODE\\n {\\n PROCEDURE PostItemJnlLine();\\n BEGIN\\n END;\\n }\\n}\\n",
        encoding="utf-8")
    result = trace_nav_recursive_call_graph(
        "demo", "Codeunit80.@OnRun", data_dir,
        max_depth=2, max_nodes=10, reuse_checkpoint=False)
    assert result["target"] == "Codeunit 80.@OnRun"
    assert result["visited_count"] >= 2
    assert any(edge["src"] == "Codeunit 80.@OnRun"
               and edge["dst"] == "Codeunit 80.PostItemJnlLine"
               for edge in result["call_edges"])
    assert result["runtime_executed"] is False


def test_page_action_to_report_run_traces_action_codeunit_and_report_triggers(tmp_path):
    import sqlite3
    from nav_ai.mcp_recursive import trace_nav_recursive_call_graph
    from test_agent import _indexes
    data_dir = _indexes(tmp_path)
    graph_path = data_dir / "depgraph" / "demo" / "depgraph.db"
    with sqlite3.connect(graph_path) as db:
        db.execute("INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
                   ("Page 42", "Page", 42, "Demo Page", "CUSTOM", 1, 1, 0, 0, 0))
        db.execute("INSERT INTO objects VALUES(?,?,?,?,?,?,?,?,?,?)",
                   ("Report 50000", "Report", 50000, "Demo Report", "CUSTOM", 1, 1, 1, 0, 0))
        db.execute("INSERT INTO procedures VALUES(?,?,?,?,?,?)",
                   ("Report 50000.DoReport", "Report 50000", "DoReport", 20, 0, "CUSTOM"))
    input_dir = data_dir / "input" / "demo"
    (input_dir / "Codeunit_80.txt").write_text(
        "OBJECT Codeunit 80 Sales-Post\n{ PROPERTIES { OnRun=BEGIN PostItemJnlLine(); END; }\n"
        "CODE { PROCEDURE PostItemJnlLine(); BEGIN REPORT.RUN(50000); END; } }\n",
        encoding="utf-8")
    (input_dir / "Page_42.txt").write_text(
        "OBJECT Page 42 Demo Page\n{ ACTIONS { { 7 ; ;Action; Name=RunReport; "
        "OnAction=BEGIN CODEUNIT.RUN(80); END; } } }\n", encoding="utf-8")
    (input_dir / "Report_50000.txt").write_text(
        "OBJECT Report 50000 Demo Report\n{ CODE { OnPreReport() BEGIN DoReport(); END; "
        "PROCEDURE DoReport(); BEGIN END; } }\n", encoding="utf-8")
    result = trace_nav_recursive_call_graph(
        "demo", "Page42.@Action:7", data_dir,
        max_depth=5, max_nodes=30, reuse_checkpoint=False)
    edges = {(edge["src"], edge["dst"]) for edge in result["call_edges"]}
    assert ("Page 42.@Action:7", "Codeunit 80.@OnRun") in edges
    assert ("Codeunit 80.@OnRun", "Codeunit 80.PostItemJnlLine") in edges
    assert ("Codeunit 80.PostItemJnlLine", "Report 50000.@OnPreReport") in edges
    assert ("Report 50000.@OnPreReport", "Report 50000.DoReport") in edges
    assert result["runtime_executed"] is False


def test_explicit_run_targets_resolves_page_report_and_xmlport_targets(tmp_path):
    import sqlite3
    from nav_ai.recursive_dispatch import explicit_run_targets
    graph_path = tmp_path / "depgraph.db"
    with sqlite3.connect(graph_path) as db:
        db.executescript("""
            CREATE TABLE objects(node TEXT PRIMARY KEY,type TEXT,id INT,name TEXT,
                origin TEXT,in_original INT,semantic_change INT,procedures INT,out_edges INT,in_edges INT);
            INSERT INTO objects VALUES
                ('Codeunit 80','Codeunit',80,'Sales-Post','CUSTOM',1,0,0,0,0),
                ('Page 42','Page',42,'Demo Page','CUSTOM',1,0,0,0,0),
                ('Report 50000','Report',50000,'Demo Report','CUSTOM',1,0,0,0,0),
                ('XMLport 50001','XMLport',50001,'Demo XMLport','CUSTOM',1,0,0,0,0);
        """)
        result = explicit_run_targets(
            "CODEUNIT.RUN(80); PAGE.RUN(42); REPORT.RUN(50000); XMLPORT.RUN(50001);", db)
    assert {row["target"] for row in result} == {
        "Codeunit 80", "Page 42", "Report 50000", "XMLport 50001"}

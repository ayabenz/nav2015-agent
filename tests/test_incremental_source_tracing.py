import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts" / "workflows"))

from inventory_utils import build_candidate_dependency_snapshot
from nav_ai.analysis.source_discovery import (
    affected_candidates_for_source_changes,
    affected_trace_roots,
    build_reverse_call_dependencies,
    trace_call_graph,
)


def _graph():
    graph = sqlite3.connect(":memory:")
    graph.row_factory = sqlite3.Row
    graph.executescript(
        """
        CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT);
        CREATE TABLE procedures(
            node TEXT PRIMARY KEY, object_node TEXT, name TEXT,
            line INTEGER, is_local INTEGER, origin TEXT
        );
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        CREATE TABLE table_usage(
            src TEXT, table_node TEXT, table_name TEXT, usage TEXT,
            count INTEGER, new_vs_original INTEGER, src_object TEXT
        );
        """
    )
    objects = [
        ("Codeunit 1", "Codeunit", 1, "Root"),
        ("Codeunit 2", "Codeunit", 2, "Middle"),
        ("Codeunit 3", "Codeunit", 3, "Leaf"),
    ]
    procedures = [
        ("Codeunit 1.Main", "Codeunit 1", "Main", 1, 0, "source"),
        ("Codeunit 2.Run", "Codeunit 2", "Run", 1, 0, "source"),
        ("Codeunit 3.Execute", "Codeunit 3", "Execute", 1, 0, "source"),
    ]
    graph.executemany("INSERT INTO objects VALUES(?,?,?,?)", objects)
    graph.executemany("INSERT INTO procedures VALUES(?,?,?,?,?,?)", procedures)
    graph.executemany(
        "INSERT INTO edges VALUES(?,?,?)",
        [
            ("Codeunit 1.Main", "Codeunit 2.Run", "CALL"),
            ("Codeunit 2.Run", "Codeunit 3.Execute", "CALL"),
        ],
    )
    return graph


def test_reverse_dependency_finds_only_transitive_callers():
    graph = _graph()

    reverse = build_reverse_call_dependencies(graph)
    affected = affected_trace_roots(graph, {"Codeunit 3"}, reverse)

    assert affected == ["Codeunit 1", "Codeunit 2", "Codeunit 3"]


def test_call_graph_checkpoint_resumes_from_depth_boundary(tmp_path):
    graph = _graph()
    source_root = tmp_path / "source"
    source_root.mkdir()

    first = trace_call_graph(
        graph,
        "Codeunit 1",
        [str(source_root)],
        max_depth=1,
        max_nodes=20,
        checkpoint_identity="semantic-source-v1",
    )
    checkpoint = first["traversal_checkpoint"]

    assert checkpoint["completed_depth"] == 0
    assert "Codeunit 2.Run" in checkpoint["frontier"]

    resumed = trace_call_graph(
        graph,
        "Codeunit 1",
        [str(source_root)],
        max_depth=2,
        max_nodes=20,
        checkpoint=checkpoint,
        checkpoint_identity="semantic-source-v1",
    )

    assert resumed["resumed_from_depth"] == 0
    assert resumed["completed_depth"] == 1
    assert "Codeunit 3.Execute" in resumed["traversal_checkpoint"]["depth_by_node"]


def test_checkpoint_identity_mismatch_is_rejected(tmp_path):
    graph = _graph()
    source_root = tmp_path / "source"
    source_root.mkdir()
    first = trace_call_graph(
        graph, "Codeunit 1", [str(source_root)],
        max_depth=1, checkpoint_identity="identity-a",
    )

    import pytest

    with pytest.raises(ValueError, match="identity mismatch"):
        trace_call_graph(
            graph, "Codeunit 1", [str(source_root)],
            max_depth=2, checkpoint=first["traversal_checkpoint"],
            checkpoint_identity="identity-b",
        )


def test_changed_source_file_maps_to_transitive_candidate_roots():
    graph = _graph()
    symbols = sqlite3.connect(":memory:")
    symbols.execute(
        "CREATE TABLE symbols(object_type TEXT, object_id INTEGER, source_file TEXT)"
    )
    symbols.execute(
        "INSERT INTO symbols VALUES(?,?,?)",
        ("Codeunit", 3, "src\\leaf.txt"),
    )

    affected = affected_candidates_for_source_changes(
        graph, symbols, {"src/leaf.txt"}
    )

    assert affected == ["Codeunit 1", "Codeunit 2", "Codeunit 3"]



def test_candidate_workflow_discovers_and_publishes_on_dispatch_branch():
    from pathlib import Path

    workflow = Path(
        ".github/workflows/datascrip-candidate-inventory-hardened.yml"
    ).read_text(encoding="utf-8")

    assert 'branch: context.ref.replace(/^refs\\/heads\\//, "")' in workflow
    assert 'target_branch="$GITHUB_REF_NAME"' in workflow
    assert 'git push origin "HEAD:refs/heads/$target_branch"' in workflow
    assert "git push origin HEAD:refs/heads/datascrip" not in workflow
    # Tracing regression is independently tested upstream; Hardened itself must
    # retain authenticated fingerprint-gated discovery and branch-safe publication.
    assert "Discover successful Global Analysis run matching the exact current fingerprint" in workflow
    assert "Verify Extended Validation provenance of reused Global Analysis" in workflow
    assert 'run.head_branch !== context.ref.replace(/^refs\\/heads\\//, "")' in workflow



def test_candidate_dependency_snapshot_is_deterministic_and_complete():
    trace = {
        "procedures": [
            {
                "object_node": "Codeunit 2",
                "source": {"status": "resolved", "source_label": "SRC\\Middle.txt"},
            },
            {
                "object_node": "Codeunit 1",
                "source": {"status": "resolved", "source_label": "SRC\\Root.txt"},
            },
            {
                "object_node": "Codeunit 2",
                "source": {"status": "resolved", "source_label": "SRC\\Middle.txt"},
            },
        ],
        "call_edges": [
            {"src": "Codeunit 1.Main", "dst": "Codeunit 2.Run"},
            {"src": "Codeunit 1.Main", "dst": "Codeunit 2.Run"},
        ],
        "truncated": False,
        "traversal_checkpoint": {"frontier": []},
        "table_dependency_coverage_complete": True,
        "unresolved_call_targets": [],
        "object_dispatch_targets": [],
    }

    snapshot = build_candidate_dependency_snapshot(trace, "Codeunit 1")

    assert snapshot["schema_version"] == 2
    assert snapshot["candidate_id"] == "Codeunit 1"
    assert snapshot["objects"] == ["Codeunit 1", "Codeunit 2"]
    assert snapshot["call_edges"] == [
        {"src": "Codeunit 1.Main", "dst": "Codeunit 2.Run"}
    ]
    assert snapshot["source_labels"] == {
        "Codeunit 1": ["SRC/Root.txt"],
        "Codeunit 2": ["SRC/Middle.txt"],
    }
    assert snapshot["coverage"]["source_resolution_complete"] is True
    assert snapshot["coverage"]["static_call_graph_complete"] is True


def test_source_archive_diff_detects_added_deleted_and_modified_members():
    import io
    import zipfile
    from inventory_utils import source_archive_member_hashes, changed_source_labels

    def archive(files):
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as output:
            for name, value in files.items():
                output.writestr(name, value)
        return stream.getvalue()

    previous = source_archive_member_hashes(
        archive({"src/a.txt": "old", "src/b.txt": "same", "src/deleted.txt": "gone", "src\\windows.txt": "windows"})
    )
    current = source_archive_member_hashes(
        archive({"src/a.txt": "new", "src/b.txt": "same", "src/added.txt": "new", "src\\windows.txt": "windows"})
    )

    assert "src/windows.txt" in previous
    assert changed_source_labels(previous, current) == {
        "src/a.txt", "src/deleted.txt", "src/added.txt"
    }


def test_candidate_source_impact_is_selective_and_fails_closed():
    from inventory_utils import assess_candidate_source_impact

    snapshot = {
        "schema_version": 2,
        "candidate_id": "Codeunit 1",
        "objects": ["Codeunit 1", "Codeunit 2"],
        "call_edges": [],
        "source_labels": {
            "Codeunit 1": ["src/root.txt"],
            "Codeunit 2": ["src/leaf.txt"],
        },
        "coverage": {
            "schema_version": 3,
            "frontier_count": 0,
            "source_resolution_complete": True,
            "static_call_graph_complete": True,
        },
    }

    unaffected = assess_candidate_source_impact(snapshot, {"src/unrelated.txt"})
    assert unaffected["reusable"] is True
    assert unaffected["reason"] == "source_dependencies_unchanged"

    affected = assess_candidate_source_impact(snapshot, {"src/leaf.txt"})
    assert affected["reusable"] is False
    assert affected["impacted_labels"] == ["src/leaf.txt"]

    basename_snapshot = dict(
        snapshot,
        source_labels={
            "Codeunit 1": ["Root.txt"],
            "Codeunit 2": ["Leaf.TXT"],
        },
    )
    basename_affected = assess_candidate_source_impact(
        basename_snapshot, {"src/leaf.txt"}
    )
    assert basename_affected["reusable"] is False
    assert basename_affected["impacted_labels"] == ["leaf.txt"]

    incomplete_coverage = dict(
        snapshot,
        coverage={
            "schema_version": 3,
            "frontier_count": 0,
            "source_resolution_complete": True,
            "static_call_graph_complete": False,
        },
    )
    assert assess_candidate_source_impact(
        incomplete_coverage, {"src/unrelated.txt"}
    ) == {
        "reusable": False,
        "reason": "incomplete_dependency_coverage",
    }

    incomplete = dict(snapshot, source_labels={"Codeunit 1": ["src/root.txt"]})
    assert assess_candidate_source_impact(incomplete, {"src/unrelated.txt"}) == {
        "reusable": False,
        "reason": "incomplete_source_mapping",
    }


def test_worker_honors_requested_depth_and_records_source_revision():
    worker = Path("scripts/run_candidate_inventory_shard.py").read_text(encoding="utf-8")

    assert '"--max-depth",\n        str(requested_max_depth)' in worker
    assert '"--max-nodes",\n        str(requested_max_nodes)' in worker
    assert '"source_commit_sha": os.environ["SOURCE_COMMIT_SHA"]' in worker
    assert '"semantic_fingerprint_contract_version": 2' in worker
    assert '"completed_depth": candidate_trace.get("completed_depth")' in worker
    assert '"trace_truncated": candidate_trace.get("truncated")' in worker
    assert '"checkpoint_schema_version": (' in worker
    assert '"checkpoint_file": (' in worker

    workflow = Path(
        ".github/workflows/datascrip-candidate-inventory-hardened.yml"
    ).read_text(encoding="utf-8")
    assert "SOURCE_COMMIT_SHA: ${{ needs.prepare.outputs.source_sha }}" in workflow


def test_cross_revision_proof_accepts_only_unaffected_complete_snapshots(monkeypatch):
    import pytest
    import validate_reusable_manifests as validator

    previous_sha = "1" * 40
    current_sha = "2" * 40
    previous_hashes = {"src/root.al": "root", "src/unrelated.al": "old"}
    snapshot = {
        "schema_version": 2,
        "candidate_id": "Codeunit 1",
        "objects": ["Codeunit 1"],
        "call_edges": [],
        "source_labels": {"Codeunit 1": ["src/root.al"]},
        "coverage": {
            "schema_version": 3,
            "frontier_count": 0,
            "source_resolution_complete": True,
            "static_call_graph_complete": True,
        },
    }
    manifest = {
        "source_commit_sha": previous_sha,
        "global_analysis_fingerprint": "a" * 64,
        "analysis_fingerprint": "b" * 64,
        "semantic_fingerprint": "semantic-v2",
        "semantic_fingerprint_contract_version": 2,
        "dependency_snapshot": snapshot,
    }
    monkeypatch.setattr(
        validator,
        "_source_hashes_for_commit",
        lambda commit, cache: previous_hashes,
    )

    proof = validator._cross_revision_proof(
        manifest,
        "Codeunit 1",
        current_sha,
        {"src/root.al": "root", "src/unrelated.al": "new"},
        {},
        "semantic-v2",
    )
    assert proof["proof"] == "unchanged_candidate_source_dependencies"
    assert proof["changed_source_labels"] == ["src/unrelated.al"]
    assert proof["previous_source_commit_sha"] == previous_sha

    with pytest.raises(ValueError, match="source dependencies changed"):
        validator._cross_revision_proof(
            manifest,
            "Codeunit 1",
            current_sha,
            {"src/root.al": "changed", "src/unrelated.al": "new"},
            {},
            "semantic-v2",
        )

    with pytest.raises(ValueError, match="additions/deletions"):
        validator._cross_revision_proof(
            manifest,
            "Codeunit 1",
            current_sha,
            {
                "src/root.al": "root",
                "src/unrelated.al": "new",
                "src/new.al": "added",
            },
            {},
            "semantic-v2",
        )

    incomplete = dict(manifest)
    incomplete["dependency_snapshot"] = dict(
        snapshot, source_labels={}
    )
    with pytest.raises(ValueError, match="snapshot is incomplete"):
        validator._cross_revision_proof(
            incomplete,
            "Codeunit 1",
            current_sha,
            {"src/root.al": "root", "src/unrelated.al": "new"},
            {},
            "semantic-v2",
        )


def test_reusable_zip_selection_excludes_candidates_being_retraced():
    from download_reusable_zips import select_reusable_records

    records = {
        "Codeunit 1": {"result_artifact_id": 1},
        "Codeunit 2": {"result_artifact_id": 2},
        "Codeunit 3": {"result_artifact_id": 3},
    }
    aggregate_selection = select_reusable_records(
        records, pending_candidate_ids={"Codeunit 2"}
    )
    assert set(aggregate_selection) == {"Codeunit 1", "Codeunit 3"}

    worker_selection = select_reusable_records(
        records,
        shard_candidates=[
            {"candidate_id": "Codeunit 1", "resume_checkpoint": True},
            {"candidate_id": "Codeunit 2", "resume_checkpoint": False},
        ],
    )
    assert set(worker_selection) == {"Codeunit 1"}


def _source_revision_manifest():
    return {
        "semantic_fingerprint_contract_version": 2,
        "semantic_fingerprint": "e" * 64,
        "global_analysis_fingerprint": "c" * 64,
        "analysis_fingerprint": "d" * 64,
        "source_commit_sha": "a" * 40,
        "dependency_snapshot": {
            "schema_version": 2,
            "candidate_id": "Codeunit 1",
            "objects": ["Codeunit 1"],
            "call_edges": [],
            "source_labels": {"Codeunit 1": ["root.al"]},
            "coverage": {
                "schema_version": 3,
            "frontier_count": 0,
                "source_resolution_complete": True,
                "static_call_graph_complete": True,
            },
        },
    }


def test_cross_revision_proof_accepts_only_unchanged_candidate_dependencies(monkeypatch):
    import validate_reusable_manifests as validator

    previous = {"root.al": "1" * 64, "unrelated.al": "2" * 64}
    current = {"root.al": "1" * 64, "unrelated.al": "3" * 64}
    monkeypatch.setattr(
        validator, "_source_hashes_for_commit",
        lambda commit_sha, cache: previous,
    )
    proof = validator._cross_revision_proof(
        _source_revision_manifest(),
        "Codeunit 1",
        "b" * 40,
        current,
        {},
        "e" * 64,
    )
    assert proof["proof"] == "unchanged_candidate_source_dependencies"
    assert proof["changed_source_labels"] == ["unrelated.al"]
    assert proof["previous_source_commit_sha"] == "a" * 40
    assert proof["current_source_commit_sha"] == "b" * 40


def test_cross_revision_proof_rejects_changed_dependency_and_semantic_mismatch(monkeypatch):
    import pytest
    import validate_reusable_manifests as validator

    previous = {"root.al": "1" * 64}
    monkeypatch.setattr(
        validator, "_source_hashes_for_commit",
        lambda commit_sha, cache: previous,
    )
    manifest = _source_revision_manifest()
    with pytest.raises(ValueError, match="dependencies changed"):
        validator._cross_revision_proof(
            manifest, "Codeunit 1", "b" * 40,
            {"root.al": "9" * 64}, {}, "e" * 64,
        )

    with pytest.raises(ValueError, match="semantic fingerprint"):
        validator._cross_revision_proof(
            manifest, "Codeunit 1", "b" * 40,
            previous, {}, "f" * 64,
        )


def test_cross_revision_proof_rejects_source_member_additions_and_deletions(monkeypatch):
    import pytest
    import validate_reusable_manifests as validator

    previous = {"root.al": "1" * 64}
    monkeypatch.setattr(
        validator, "_source_hashes_for_commit",
        lambda commit_sha, cache: previous,
    )
    manifest = _source_revision_manifest()

    with pytest.raises(ValueError, match="additions/deletions"):
        validator._cross_revision_proof(
            manifest, "Codeunit 1", "b" * 40,
            {"root.al": "1" * 64, "new.al": "2" * 64}, {}, "e" * 64,
        )
    with pytest.raises(ValueError, match="additions/deletions"):
        validator._cross_revision_proof(
            manifest, "Codeunit 1", "b" * 40,
            {}, {}, "e" * 64,
        )


def test_cross_revision_proof_rejects_same_source_revision(monkeypatch):
    import pytest
    import validate_reusable_manifests as validator

    previous = {"root.al": "1" * 64}
    monkeypatch.setattr(
        validator, "_source_hashes_for_commit",
        lambda commit_sha, cache: previous,
    )
    with pytest.raises(ValueError, match="without a source revision change"):
        validator._cross_revision_proof(
            _source_revision_manifest(), "Codeunit 1", "a" * 40,
            previous, {}, "e" * 64,
        )


def test_depth_two_to_five_resume_matches_fresh_with_diagnostics(tmp_path):
    graph = _graph()
    for n in range(4, 7):
        obj = f"Codeunit {n}"
        proc = f"{obj}.Run"
        graph.execute("INSERT INTO objects VALUES(?,?,?,?)", (obj, "Codeunit", n, obj))
        graph.execute("INSERT INTO procedures VALUES(?,?,?,?,?,?)", (proc, obj, "Run", 1, 0, "source"))
        caller = "Codeunit 3.Execute" if n == 4 else f"Codeunit {n-1}.Run"
        graph.execute("INSERT INTO edges VALUES(?,?,?)", (caller, proc, "CALL"))
    graph.executemany("INSERT INTO edges VALUES(?,?,?)", [
        ("Codeunit 1.Main", "Codeunit 999.Missing", "CALL"),
        ("Codeunit 1.Main", "Codeunit 3", "CALL"),
    ])
    options = dict(max_nodes=500, checkpoint_identity="stable-semantic")
    first = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2, **options)
    resumed = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=5,
                               checkpoint=first["traversal_checkpoint"], **options)
    fresh = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=5, **options)
    for key in ("traversal_checkpoint", "call_edges", "procedures",
                "unresolved_call_targets", "object_dispatch_targets"):
        assert resumed[key] == fresh[key], key
    assert resumed["resumed_from_depth"] == first["completed_depth"]
    assert "Codeunit 6.Run" in resumed["traversal_checkpoint"]["depth_by_node"]
    assert resumed["unresolved_call_targets"]
    assert resumed["object_dispatch_targets"]


def test_node_budget_resume_matches_fresh(tmp_path):
    graph = _graph()
    options = dict(max_depth=5, checkpoint_identity="stable-semantic")
    first = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_nodes=4, **options)
    assert first["truncated"]
    resumed = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_nodes=20,
                               checkpoint=first["traversal_checkpoint"], **options)
    fresh = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_nodes=20, **options)
    assert resumed["traversal_checkpoint"] == fresh["traversal_checkpoint"]
    assert resumed["call_edges"] == fresh["call_edges"]
    assert not resumed["truncated"]


def test_condition_cache_reuses_unchanged_analysis_after_json_roundtrip(tmp_path, monkeypatch):
    import json
    from nav_ai.analysis import source_discovery

    graph = _graph()
    for n, name in [(1, "Main"), (2, "Run"), (3, "Execute")]:
        (tmp_path / f"Codeunit{n}.txt").write_text(
            f"OBJECT Codeunit {n} Test\n{{\n  CODE\n  {{\n"
            f"    PROCEDURE {name}()\n    BEGIN\n      MESSAGE('ok');\n"
            "    END;\n  }\n}\n", encoding="utf-8"
        )
    options = dict(analyze_conditions=True, checkpoint_identity="stable", max_nodes=500)
    first = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=1, **options)
    checkpoint = json.loads(json.dumps(first["traversal_checkpoint"]))
    assert checkpoint["condition_cache"]["Codeunit 1.Main"]["result"]["status"] == "analyzed"
    calls = []
    original = source_discovery.analyze_control_flow

    def counted(*args, **kwargs):
        calls.append(args[4])
        return original(*args, **kwargs)

    monkeypatch.setattr(source_discovery, "analyze_control_flow", counted)
    resumed = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2,
                               checkpoint=checkpoint, **options)
    assert "Main" not in calls
    assert "Execute" in calls
    fresh = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2, **options)
    assert resumed["procedures"] == fresh["procedures"]
    assert resumed["business_flow"] == fresh["business_flow"]
    assert resumed["process_summary"] == fresh["process_summary"]


def test_local_interprocedural_cache_reuses_binding_and_seed(tmp_path, monkeypatch):
    import json
    from nav_ai.analysis import trace_interprocedural

    graph = _graph()
    for n, name in [(1, "Main"), (2, "Run"), (3, "Execute")]:
        (tmp_path / f"Codeunit{n}.txt").write_text(
            f"OBJECT Codeunit {n} Test\n{{\n  CODE\n  {{\n"
            f"    PROCEDURE {name}()\n    BEGIN\n      MESSAGE('ok');\n"
            "    END;\n  }\n}\n", encoding="utf-8"
        )
    options = dict(analyze_conditions=True, checkpoint_identity="stable", max_nodes=500)
    first = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=1, **options)
    checkpoint = json.loads(json.dumps(first["traversal_checkpoint"]))
    assert checkpoint["local_analysis_cache"]
    calls = []
    original = trace_interprocedural.analyze_direct_call_bindings

    def counted(*args, **kwargs):
        calls.append(args[2])
        return original(*args, **kwargs)

    monkeypatch.setattr(trace_interprocedural, "analyze_direct_call_bindings", counted)
    resumed = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2,
                               checkpoint=checkpoint, **options)
    assert "Run" not in calls
    assert "Execute" in calls
    fresh = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2, **options)
    assert resumed["procedures"] == fresh["procedures"]
    assert resumed["business_flow"] == fresh["business_flow"]
    assert resumed["traversal_checkpoint"] == fresh["traversal_checkpoint"]


def test_source_parse_cache_invalidates_changed_content(tmp_path):
    import json

    graph = _graph()
    for n, name in [(1, "Main"), (2, "Run"), (3, "Execute")]:
        (tmp_path / f"Codeunit{n}.txt").write_text(
            f"OBJECT Codeunit {n} Test\n{{\n  CODE\n  {{\n"
            f"    PROCEDURE {name}()\n    BEGIN\n      MESSAGE('old');\n"
            "    END;\n  }\n}\n", encoding="utf-8"
        )
    options = dict(analyze_conditions=True, checkpoint_identity="stable", max_nodes=500)
    first = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=1, **options)
    checkpoint = json.loads(json.dumps(first["traversal_checkpoint"]))
    source = tmp_path / "Codeunit1.txt"
    source.write_text(source.read_text(encoding="utf-8").replace("MESSAGE('old')", "MESSAGE('new')"), encoding="utf-8")
    resumed = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2,
                               checkpoint=checkpoint, **options)
    fresh = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)], max_depth=2, **options)
    assert resumed["procedures"] == fresh["procedures"]
    assert resumed["business_flow"] == fresh["business_flow"]
    assert resumed["traversal_checkpoint"] == fresh["traversal_checkpoint"]


def test_cached_local_effects_recompose_when_deeper_edge_added():
    import json
    from copy import deepcopy
    from nav_ai.analysis.trace_interprocedural import analyze_trace_call_edges
    from nav_ai.analysis.trace_filters import analyze_trace_filter_edges
    from runpy import run_path
    from pathlib import Path
    fixture = run_path(str(Path(__file__).with_name('test_trace_interprocedural.py')))
    A_SOURCE, B_SOURCE, C_SOURCE, _source = (fixture[k] for k in ('A_SOURCE', 'B_SOURCE', 'C_SOURCE', '_source'))

    deep = C_SOURCE.replace("Header.Status := Header.Status::Released;",
                            "BEGIN\n        Header.Status := Header.Status::Released;\n"
                            "        Header.SETRANGE(\"No.\", '1000');\n      END;")
    catalog = {
        ("codeunit", 50010): [_source(A_SOURCE, "a.txt", "Run")],
        ("codeunit", 50011): [_source(B_SOURCE, "b.txt", "Mutate")],
        ("codeunit", 50012): [_source(deep, "c.txt", "Apply")],
    }
    edges = [
        {"src": "Codeunit 50010.Run", "dst": "Codeunit 50011.Mutate"},
        {"src": "Codeunit 50011.Mutate", "dst": "Codeunit 50012.Apply"},
    ]
    for analyzer, effect_key in [
        (analyze_trace_call_edges, "caller_state_effect_map"),
        (analyze_trace_filter_edges, "caller_filter_effect_map"),
    ]:
        cache = {}
        hits = []
        def memoize(kind, inputs, compute):
            key = json.dumps([kind, inputs], default=str)
            if key in cache:
                hits.append(kind)
            else:
                cache[key] = deepcopy(compute())
            return deepcopy(cache[key])

        shallow = analyzer(edges[:1], catalog, memoize=memoize)
        cache = json.loads(json.dumps(cache))
        resumed = analyzer(edges, catalog, memoize=memoize)
        fresh = analyzer(edges, catalog)
        assert hits
        assert not shallow["edges"][0].get(effect_key)
        assert resumed["edges"][0].get(effect_key)
        assert resumed == fresh


def test_depth_frontier_blocks_cross_revision_reuse(tmp_path):
    from inventory_utils import assess_candidate_source_impact
    trace = trace_call_graph(_graph(), "Codeunit 1", [str(tmp_path)],
                             max_depth=1, checkpoint_identity="stable")
    assert trace["truncated"] is False
    assert trace["traversal_checkpoint"]["frontier"]
    snapshot = build_candidate_dependency_snapshot(trace, "Codeunit 1")
    assert snapshot["coverage"]["static_call_graph_complete"] is False
    assert snapshot["coverage"]["frontier_count"] > 0
    assert not assess_candidate_source_impact(snapshot, {"unrelated.txt"})["reusable"]


def test_table_metadata_dependency_invalidates_candidate():
    from inventory_utils import assess_candidate_source_impact
    trace = {
        "procedures": [{"object_node": "Codeunit 1", "source": {
            "status": "resolved", "source_label": "Codeunit1.txt"}}],
        "table_dependencies": [{"object_node": "Table 36", "source": {
            "status": "resolved", "source_label": "Table36.txt"}}],
        "table_dependency_coverage_complete": True,
        "truncated": False,
        "traversal_checkpoint": {"frontier": []},
        "unresolved_call_targets": [],
        "object_dispatch_targets": [],
    }
    snapshot = build_candidate_dependency_snapshot(trace, "Codeunit 1")
    assert not assess_candidate_source_impact(snapshot, {"table/Table36.txt"})["reusable"]
    assert assess_candidate_source_impact(snapshot, {"table/Table37.txt"})["reusable"]
    trace["table_dependency_coverage_complete"] = False
    assert not assess_candidate_source_impact(
        build_candidate_dependency_snapshot(trace, "Codeunit 1"), {"unrelated.txt"}
    )["reusable"]


def test_graph_table_usage_requires_metadata_even_without_record_declaration(tmp_path):
    graph = _graph()
    graph.execute("INSERT INTO table_usage VALUES(?,?,?,?,?,?,?)",
                  ("Codeunit 1.Main", "Table 36", "Sales Header", "read", 1, 0, "Codeunit 1"))
    trace = trace_call_graph(graph, "Codeunit 1", [str(tmp_path)],
                             max_depth=5, analyze_conditions=True,
                             checkpoint_identity="stable")
    assert any(item["table_id"] == 36 and item["status"] == "missing"
               for item in trace["table_source_status"])
    assert trace["table_dependency_coverage_complete"] is False


def test_json_cache_safety_rejects_lossy_types():
    from nav_ai.analysis.source_discovery import _json_cache_safe
    assert _json_cache_safe({"line": 1, "effects": [{"target": "Header.Status"}]})
    assert not _json_cache_safe({1: ["effect"]})
    assert not _json_cache_safe({"path": ("a", "b")})
    assert not _json_cache_safe({"value": float("nan")})
    assert not _json_cache_safe({"value": {"a", "b"}})


def test_depth_extension_resolves_objects_missing_from_global_catalog(tmp_path):
    import json
    from nav_ai.analysis.source_discovery import build_source_catalog
    graph = _graph()
    for n, name in [(1, "Main"), (2, "Run"), (3, "Execute")]:
        (tmp_path / f"Codeunit{n}.txt").write_text(
            f"OBJECT Codeunit {n} Test\n{{\n  CODE\n  {{\n"
            f"    PROCEDURE {name}()\n    BEGIN\n      MESSAGE('test');\n"
            "    END;\n  }\n}\n", encoding="utf-8")
    roots = [str(tmp_path)]
    catalog = build_source_catalog(roots, {("Codeunit", 1), ("Codeunit", 2)}, None)
    options = dict(analyze_conditions=True, checkpoint_identity="stable", max_nodes=500)
    first = trace_call_graph(graph, "Codeunit 1", roots, max_depth=1,
                             source_catalog=catalog, **options)
    resumed = trace_call_graph(graph, "Codeunit 1", roots, max_depth=2,
                               source_catalog=catalog,
                               checkpoint=json.loads(json.dumps(first["traversal_checkpoint"])),
                               **options)
    fresh = trace_call_graph(graph, "Codeunit 1", roots, max_depth=2, **options)
    assert all(p["source"]["status"] == "resolved" for p in resumed["procedures"])
    assert resumed["procedures"] == fresh["procedures"]
    assert ("codeunit", 3) not in catalog


def test_inventory_artifact_preserves_dependency_evidence(tmp_path):
    import hashlib
    import json
    import zipfile
    from nav_ai.analysis.business_inventory import generate_business_process_inventory
    from inventory_utils import assess_candidate_source_impact

    graph = _graph()
    source = tmp_path / "source"
    source.mkdir()
    for n, name in [(1, "Main"), (2, "Run"), (3, "Execute")]:
        (source / f"Codeunit{n}.txt").write_text(
            f"OBJECT Codeunit {n} Test\n{{\n  CODE\n  {{\n"
            f"    PROCEDURE {name}()\n    BEGIN\n      MESSAGE('test');\n"
            "    END;\n  }\n}\n", encoding="utf-8")
    global_dir = tmp_path / "global"
    global_dir.mkdir()
    artifacts = {name: {} for name in (
        "entrypoints.json", "entrypoint_bodies.json", "entrypoint_call_mapping.json",
        "extended_entrypoints.json", "invocation_graph.json", "invocation_coverage.json",
        "object_entrypoint_coverage.json", "entrypoint_traces.json")}
    artifacts["candidate_catalog.json"] = {"candidates": [{
        "object": "Codeunit 1", "origin": "source", "score": 1,
        "reachable_procedure_count": 2,
        "reachable_procedures": [{"node": "Codeunit 1.Main"}, {"node": "Codeunit 2.Run"}],
    }]}
    artifacts["call_graph_index.json"] = {
        "call_adjacency": {"Codeunit 1.Main": ["Codeunit 2.Run"],
                           "Codeunit 2.Run": ["Codeunit 3.Execute"]},
        "known_procedure_nodes": ["Codeunit 1.Main", "Codeunit 2.Run", "Codeunit 3.Execute"],
    }
    checksums = {}
    for name, payload in artifacts.items():
        path = global_dir / name
        path.write_text(json.dumps(payload), encoding="utf-8")
        checksums[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    (global_dir / "manifest.json").write_text(json.dumps({
        "complete": True, "global_analysis_fingerprint": "test-global",
        "files": checksums}), encoding="utf-8")
    output = tmp_path / "inventory"
    options = dict(include_global_analysis=False, global_analysis_dir=global_dir,
                   checkpoint_dir=output / "checkpoints", checkpoint_identity="stable")
    generate_business_process_inventory(graph, None, [str(source)], output,
                                        max_depth=1, **options)
    first = json.loads((output / "process_inventory.json").read_text())
    assert not build_candidate_dependency_snapshot(first["traces"]["Codeunit 1"],
                                                    "Codeunit 1")["coverage"]["static_call_graph_complete"]
    generate_business_process_inventory(graph, None, [str(source)], output,
                                        max_depth=5, **options)
    archive_path = tmp_path / "candidate.zip"
    with zipfile.ZipFile(archive_path, "w") as archive:
        for path in output.rglob("*"):
            if path.is_file():
                archive.write(path, path.relative_to(output).as_posix())
    with zipfile.ZipFile(archive_path) as archive:
        inventory = json.loads(archive.read("process_inventory.json"))
        progress = json.loads(archive.read("candidate_progress.json"))
    trace = inventory["traces"]["Codeunit 1"]
    assert trace["resumed_from_depth"] == 0
    assert trace == progress["traces"]["Codeunit 1"]
    snapshot = build_candidate_dependency_snapshot(trace, "Codeunit 1")
    assert snapshot["objects"] == ["Codeunit 1", "Codeunit 2", "Codeunit 3"]
    assert snapshot["coverage"]["static_call_graph_complete"]
    assert snapshot["coverage"]["source_resolution_complete"]
    assert not assess_candidate_source_impact(snapshot, {"Codeunit3.txt"})["reusable"]
    assert assess_candidate_source_impact(snapshot, {"Codeunit99.txt"})["reusable"]


def test_merger_rejects_mismatched_inventory_progress(tmp_path):
    import json
    import zipfile
    import pytest
    from merge_candidate_results import _process_zip
    candidate = "Codeunit 1"
    inventory = {"global_analysis_fingerprint": "global",
                 "mapping": {"candidates": [{"object": candidate}]},
                 "traces": {candidate: {"status": "generated", "completed_depth": 5}}}
    progress = {"global_analysis_fingerprint": "global", "batch_complete": True,
                "completed_count": 1,
                "traces": {candidate: {"status": "generated", "completed_depth": 2}}}
    metadata = {"candidate_id": candidate, "candidate_index": 0,
                "global_analysis_fingerprint": "global", "analysis_fingerprint": "analysis",
                "fingerprint_contract_version": 3}
    path = tmp_path / "candidate.zip"
    with zipfile.ZipFile(path, "w") as archive:
        for name, payload in [("process_inventory.json", inventory),
                              ("candidate_progress.json", progress),
                              ("candidate_metadata.json", metadata)]:
            archive.writestr(name, json.dumps(payload))
    with pytest.raises(SystemExit, match="inventory/progress trace mismatch"):
        _process_zip(path, tmp_path, {}, "global", "analysis", "source", "run", {})


def test_merger_cross_revision_proof_binds_zip_and_snapshot(tmp_path, monkeypatch):
    import hashlib
    import json
    import zipfile
    import pytest
    import merge_candidate_results as merger
    monkeypatch.setattr(merger, "compute_candidate_semantic_fingerprint", lambda: "semantic")
    candidate = "Codeunit 1"
    trace = {"status": "generated", "completed_depth": 5, "truncated": False,
             "procedures": [{"object_node": candidate, "source": {
                 "status": "resolved", "source_label": "Codeunit1.txt"}}],
             "table_dependency_coverage_complete": True,
             "traversal_checkpoint": {"frontier": []}}
    snapshot = build_candidate_dependency_snapshot(trace, candidate)
    inventory = {"global_analysis_fingerprint": "old-global",
                 "mapping": {"candidates": [{"object": candidate}]},
                 "traces": {candidate: trace}}
    progress = {"global_analysis_fingerprint": "old-global", "batch_complete": True,
                "completed_count": 1, "traces": {candidate: trace}}
    metadata = {"candidate_id": candidate, "candidate_index": 0,
                "global_analysis_fingerprint": "old-global", "analysis_fingerprint": "old-analysis",
                "source_commit_sha": "old-source", "semantic_fingerprint": "semantic",
                "semantic_fingerprint_contract_version": 2, "fingerprint_contract_version": 3}
    path = tmp_path / "candidate.zip"
    with zipfile.ZipFile(path, "w") as archive:
        for name, payload in [("process_inventory.json", inventory),
                              ("candidate_progress.json", progress),
                              ("candidate_metadata.json", metadata)]:
            archive.writestr(name, json.dumps(payload))
        archive.writestr("objects/" + merger.slug(candidate) + ".md", "report")
    proof = {"schema_version": 1, "candidate_id": candidate,
             "current_source_commit_sha": "new-source", "previous_source_commit_sha": "old-source",
             "previous_global_analysis_fingerprint": "old-global", "semantic_fingerprint": "semantic",
             "dependency_snapshot_sha256": hashlib.sha256(json.dumps(
                 snapshot, sort_keys=True, separators=(",", ":")).encode()).hexdigest()}
    record = {"source_compatibility_proof": proof, "dependency_snapshot": snapshot,
              "global_analysis_fingerprint": "old-global", "source_commit_sha": "old-source",
              "legacy_analysis_fingerprint": "old-analysis",
              "zip_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    records = {}
    args = (path, tmp_path, records, "new-global", "new-analysis", "new-source", "run", {candidate: record})
    assert merger._process_zip(*args) == candidate
    assert records[candidate]["source_sha"] == "new-source"
    record["zip_sha256"] = "0" * 64
    with pytest.raises(SystemExit, match="Invalid cross-revision compatibility proof"):
        merger._process_zip(*args)
    record["zip_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    record["dependency_snapshot"] = {**snapshot, "objects": ["Codeunit 99"]}
    with pytest.raises(SystemExit, match="Invalid cross-revision compatibility proof"):
        merger._process_zip(*args)


def test_planner_targeted_id_and_registry_only_depth_extension(tmp_path, monkeypatch):
    import hashlib
    import json
    import plan_candidate_matrix as planner
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(planner, "compute_legacy_analysis_fingerprint", lambda _: "analysis")
    monkeypatch.setattr(planner, "compute_candidate_semantic_fingerprint", lambda: "semantic")
    root = tmp_path / "global-analysis"
    root.mkdir()
    files = {}
    for name in ("candidate_catalog.json", "call_graph_index.json", "entrypoints.json",
                 "entrypoint_bodies.json", "entrypoint_call_mapping.json",
                 "extended_entrypoints.json", "invocation_graph.json", "invocation_coverage.json",
                 "object_entrypoint_coverage.json", "entrypoint_traces.json"):
        payload = {"candidates": [{"object": "Codeunit 90"}, {"object": "Codeunit 91"}]} if name == "candidate_catalog.json" else {}
        path = root / name
        path.write_text(json.dumps(payload))
        files[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    (root / "manifest.json").write_text(json.dumps({"schema_version": 3, "complete": True,
        "global_analysis_fingerprint": "global", "source_commit_sha": "a" * 40, "files": files}))
    base = tmp_path / "reports/datascrip/business_process"
    (base / "candidates").mkdir(parents=True)
    (base / "candidates" / (planner.slug("Codeunit 90") + ".md")).write_text("old report")
    (base / "candidate_manifest.json").write_text(json.dumps({
        "global_analysis_fingerprint": "global", "candidates": {"Codeunit 90": {
            "status": "completed", "global_analysis_fingerprint": "global",
            "analysis_fingerprint": "analysis", "completed_depth": 2}}}))
    output = tmp_path / "outputs"
    for key, value in {"EXPECTED_GLOBAL_FINGERPRINT": "global", "SKIP_COMPLETED_CANDIDATE": "true",
                       "REQUESTED_CANDIDATE_IDS": "Codeunit 90", "CANDIDATE_MAX_DEPTH": "5",
                       "CANDIDATE_MAX_NODES": "500", "MAX_CANDIDATE_PER_SHARD": "1",
                       "GITHUB_OUTPUT": str(output)}.items():
        monkeypatch.setenv(key, value)
    planner.main()
    values = dict(line.split("=", 1) for line in output.read_text().splitlines())
    assert json.loads(values["pending_candidate_ids"]) == ["Codeunit 90"]
    assert json.loads(values["matrix"])["include"][0]["candidates"][0]["resume_checkpoint"] is False
    (tmp_path / "validated_candidate_artifact_ids.json").write_text(json.dumps(["Codeunit 90"]))
    (tmp_path / "validated_candidate_artifacts.json").write_text(json.dumps({"Codeunit 90": {
        "candidate_id": "Codeunit 90", "manifest_artifact_id": 101,
        "result_artifact_id": 102, "zip_sha256": "a" * 64,
        "source_commit_sha": "a" * 40,
        "run_policy": {"requested_max_depth": 2, "max_nodes": 500},
        "checkpoint_schema_version": 1, "checkpoint_file": "checkpoints/" + planner.slug("Codeunit 90") + ".json",
        "semantic_fingerprint": "semantic", "completed_depth": 1, "visited_node_count": 10}}))
    output.unlink()
    planner.main()
    values = dict(line.split("=", 1) for line in output.read_text().splitlines())
    assert json.loads(values["matrix"])["include"][0]["candidates"][0]["resume_checkpoint"] is True


def test_worker_command_passes_checkpoint_arguments():
    import ast
    worker = ROOT / "scripts" / "run_candidate_inventory_shard.py"
    tree = ast.parse(worker.read_text(encoding="utf-8"))
    command = next(node.value for node in ast.walk(tree)
                   if isinstance(node, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == "command" for t in node.targets)
                   and isinstance(node.value, ast.List))
    args = command.elts
    for flag, expected in [
        ("--checkpoint-dir", "str(output_dir / 'checkpoints')"),
        ("--checkpoint-identity", "semantic_fingerprint"),
        ("--max-depth", "str(requested_max_depth)"),
        ("--max-nodes", "str(requested_max_nodes)"),
    ]:
        index = next(i for i, arg in enumerate(args)
                     if isinstance(arg, ast.Constant) and arg.value == flag)
        assert ast.unparse(args[index + 1]) == expected


def test_balanced_candidate_groups_fill_parallel_workers():
    from plan_candidate_matrix import balanced_candidate_groups

    for count, cap, expected in (
        (0, 25, []), (5, 25, [1] * 5), (6, 25, [1] * 6),
        (12, 6, [2] * 6), (13, 25, [3, 2, 2, 2, 2, 2]),
        (25, 25, [5, 4, 4, 4, 4, 4]),
        (785, 25, [25] * 17 + [24] * 15),
        (12, 1, [1] * 12),
    ):
        pending = list(range(count))
        groups = balanced_candidate_groups(pending, cap, parallel_workers=6)
        assert [len(group) for group in groups] == expected
        assert [item for group in groups for item in group] == pending
        assert all(len(group) <= cap for group in groups)


def test_manifest_selection_preserves_object_id_spaces():
    from validate_reusable_manifests import parse_requested_candidate_ids

    assert parse_requested_candidate_ids("Page 50165, Page 133;Report 50136\nXMLport 50098") == {
        "Page 50165", "Page 133", "Report 50136", "XMLport 50098"
    }
    assert parse_requested_candidate_ids("") is None


def test_structural_result_reuse_does_not_advertise_stale_checkpoint():
    import pytest
    from validate_reusable_manifests import validated_checkpoint_metadata

    path = "checkpoints/Page_668.json"
    manifest = {"checkpoint_file": path, "checkpoint_schema_version": 1,
                "completed_depth": None, "visited_node_count": None,
                "trace_truncated": False}
    assert validated_checkpoint_metadata(manifest, "Page 668", {path}) == (None, None)
    with pytest.raises(ValueError):
        validated_checkpoint_metadata(manifest, "Page 668", set())
    with pytest.raises(ValueError):
        validated_checkpoint_metadata(dict(manifest, visited_node_count=5), "Page 668", {path})
    assert validated_checkpoint_metadata(
        dict(manifest, completed_depth=-1, visited_node_count=5),
        "Page 668", {path}) == (path, 1)

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from nav_ai.analysis.incremental import build_incremental_impact_plan


def _manifest(path: Path, *, parser_version: str = "p1", schema_version: str = "2.0", added=(), changed=(), removed=()):
    path.write_text(json.dumps({
        "parser_version": parser_version,
        "schema_version": schema_version,
        "summary": {
            "added_objects": list(added),
            "changed_objects": list(changed),
            "removed_objects": list(removed),
        },
    }), encoding="utf-8")


def _db(path: Path, objects: list[str], edges: list[tuple[str, str]]):
    with sqlite3.connect(path) as db:
        db.executescript("""
            CREATE TABLE objects(node TEXT PRIMARY KEY);
            CREATE TABLE edges(src_object TEXT, dst_object TEXT);
        """)
        db.executemany("INSERT INTO objects VALUES(?)", [(node,) for node in objects])
        db.executemany("INSERT INTO edges VALUES(?, ?)", edges)


def test_incremental_plan_uses_old_and_new_reverse_dependency_closure(tmp_path):
    current_manifest = tmp_path / "current.json"
    previous_manifest = tmp_path / "previous.json"
    current_db = tmp_path / "current.db"
    previous_db = tmp_path / "previous.db"
    _manifest(current_manifest, changed=["Codeunit:10"], added=["Table:99"])
    _manifest(previous_manifest)
    _db(previous_db, ["Codeunit 10", "Codeunit 20", "Codeunit 30"], [
        ("Codeunit 20", "Codeunit 10"),
        ("Codeunit 30", "Codeunit 20"),
    ])
    _db(current_db, ["Codeunit 10", "Codeunit 20", "Codeunit 40", "Table 99"], [
        ("Codeunit 40", "Codeunit 10"),
        ("Codeunit 20", "Table 99"),
    ])

    plan = build_incremental_impact_plan(
        current_manifest, previous_manifest, current_db, previous_db
    )

    assert plan["mode"] == "incremental"
    assert plan["requires_full_analysis"] is False
    assert plan["delta"] == {
        "added": ["Table 99"], "changed": ["Codeunit 10"], "removed": []
    }
    assert set(plan["affected_current_objects"]) == {
        "Codeunit 10", "Codeunit 20", "Codeunit 40", "Table 99"
    }
    assert "Codeunit 30" in {item["object"] for item in plan["affected_objects"]}
    assert "Codeunit 30" not in plan["affected_current_objects"]
    distances = {item["object"]: item["distance"] for item in plan["affected_objects"]}
    assert distances["Codeunit 30"] == 2
    assert distances["Codeunit 40"] == 1


def test_incremental_plan_falls_back_to_full_without_previous_state(tmp_path):
    current_manifest = tmp_path / "current.json"
    _manifest(current_manifest, added=["Codeunit:1"])
    current_db = tmp_path / "current.db"
    _db(current_db, ["Codeunit 1"], [])

    plan = build_incremental_impact_plan(
        current_manifest, tmp_path / "missing.json", current_db, tmp_path / "missing.db"
    )

    assert plan["mode"] == "full_invalidation"
    assert plan["requires_full_analysis"] is True
    assert plan["reason"] == "previous_manifest_or_dependency_database_missing"


def test_incremental_plan_invalidates_all_when_parser_version_changes(tmp_path):
    current_manifest = tmp_path / "current.json"
    previous_manifest = tmp_path / "previous.json"
    _manifest(current_manifest, parser_version="p2", changed=["Codeunit:1"])
    _manifest(previous_manifest, parser_version="p1")
    current_db = tmp_path / "current.db"
    previous_db = tmp_path / "previous.db"
    _db(current_db, ["Codeunit 1"], [])
    _db(previous_db, ["Codeunit 1"], [])

    plan = build_incremental_impact_plan(
        current_manifest, previous_manifest, current_db, previous_db
    )

    assert plan["mode"] == "full_invalidation"
    assert plan["requires_full_analysis"] is True
    assert plan["reason"] == "parser_version_changed"


def test_incremental_plan_invalidates_when_manifest_schema_changes(tmp_path):
    current_manifest = tmp_path / "current.json"
    previous_manifest = tmp_path / "previous.json"
    _manifest(current_manifest, schema_version="3.0")
    _manifest(previous_manifest, schema_version="2.0")
    current_db = tmp_path / "current.db"
    previous_db = tmp_path / "previous.db"
    _db(current_db, ["Codeunit 1"], [])
    _db(previous_db, ["Codeunit 1"], [])

    plan = build_incremental_impact_plan(
        current_manifest, previous_manifest, current_db, previous_db
    )

    assert plan["mode"] == "full_invalidation"
    assert plan["reason"] == "manifest_schema_changed"


def test_incremental_plan_invalidates_when_previous_graph_schema_is_incompatible(tmp_path):
    current_manifest = tmp_path / "current.json"
    previous_manifest = tmp_path / "previous.json"
    _manifest(current_manifest, changed=["Codeunit:1"])
    _manifest(previous_manifest)
    current_db = tmp_path / "current.db"
    previous_db = tmp_path / "previous.db"
    _db(current_db, ["Codeunit 1"], [])
    with sqlite3.connect(previous_db) as db:
        db.execute("CREATE TABLE legacy_edges(source TEXT, target TEXT)")

    plan = build_incremental_impact_plan(
        current_manifest, previous_manifest, current_db, previous_db
    )

    assert plan["mode"] == "full_invalidation"
    assert plan["reason"] == "previous_dependency_schema_incompatible"


def test_incremental_plan_matches_dependency_nodes_case_insensitively(tmp_path):
    current_manifest = tmp_path / "current.json"
    previous_manifest = tmp_path / "previous.json"
    _manifest(current_manifest, changed=["Codeunit:10"])
    _manifest(previous_manifest)
    current_db = tmp_path / "current.db"
    previous_db = tmp_path / "previous.db"
    _db(previous_db, ["codeunit 10", "Codeunit 20"], [
        ("Codeunit 20", "codeunit 10"),
    ])
    _db(current_db, ["Codeunit 10", "Codeunit 20"], [
        ("Codeunit 20", "Codeunit 10"),
    ])

    plan = build_incremental_impact_plan(
        current_manifest, previous_manifest, current_db, previous_db
    )

    assert set(plan["affected_current_objects"]) == {"Codeunit 10", "Codeunit 20"}


def test_candidate_mapping_uses_current_and_previous_catalog_dependencies():
    from nav_ai.analysis.incremental import map_affected_candidates

    plan = {
        "requires_full_analysis": False,
        "delta": {
            "added": [],
            "changed": ["Codeunit 20", "Table 5"],
            "removed": ["Codeunit 30"],
        },
    }
    current = {
        "candidates": [
            {
                "object": "Codeunit 10",
                "reachable_procedures": [{"node": "Codeunit 20.DoWork"}],
                "table_ids": ["Table 5"],
                "unresolved_call_targets": [{"src": "Codeunit 10", "dst": "Codeunit 30"}],
                "truncated": False,
            },
            {
                "object": "Codeunit 40",
                "reachable_procedures": [],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": True,
            },
            {
                "object": "Codeunit 50",
                "reachable_procedures": [],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": False,
            },
        ]
    }
    previous = {
        "candidates": [
            {
                "object": "Codeunit 10",
                "reachable_procedures": [{"node": "Codeunit 30.OldCall"}],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": False,
            },
            {
                "object": "Codeunit 40",
                "reachable_procedures": [],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": False,
            },
            {
                "object": "Codeunit 50",
                "reachable_procedures": [],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": False,
            },
        ]
    }

    mapped = map_affected_candidates(plan, current, previous)

    assert set(mapped["affected_candidate_ids"]) == {"Codeunit 10", "Codeunit 40"}
    assert mapped["unaffected_candidate_ids"] == ["Codeunit 50"]
    reasons = {item["candidate_id"]: set(item["reasons"]) for item in mapped["affected_candidates"]}
    assert reasons["Codeunit 10"] == {
        "reachable_procedure_changed",
        "reachable_table_changed",
        "unresolved_call_target_changed",
    }
    assert reasons["Codeunit 40"] == {"candidate_reachability_truncated"}
    assert mapped["requires_full_candidate_analysis"] is False


def test_candidate_mapping_requires_previous_catalog_for_changed_or_removed_objects():
    from nav_ai.analysis.incremental import map_affected_candidates

    plan = {
        "requires_full_analysis": False,
        "delta": {"added": [], "changed": ["Codeunit 20"], "removed": []},
    }
    current = {"candidates": [{"object": "Codeunit 10"}, {"object": "Codeunit 20"}]}

    mapped = map_affected_candidates(plan, current)

    assert set(mapped["affected_candidate_ids"]) == {"Codeunit 10", "Codeunit 20"}
    assert mapped["requires_full_candidate_analysis"] is True
    assert all(
        item["reasons"] == ["previous_candidate_catalog_missing"]
        for item in mapped["affected_candidates"]
    )


def test_candidate_mapping_uses_current_catalog_for_added_objects():
    from nav_ai.analysis.incremental import map_affected_candidates

    plan = {
        "requires_full_analysis": False,
        "delta": {"added": ["Codeunit 20"], "changed": [], "removed": []},
    }
    current = {
        "candidates": [
            {
                "object": "Codeunit 10",
                "reachable_procedures": [{"node": "Codeunit 20.NewEntry"}],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": False,
            },
            {
                "object": "Codeunit 30",
                "reachable_procedures": [],
                "table_ids": [],
                "unresolved_call_targets": [],
                "truncated": False,
            },
        ]
    }

    mapped = map_affected_candidates(plan, current)

    assert mapped["affected_candidate_ids"] == ["Codeunit 10"]
    assert mapped["unaffected_candidate_ids"] == ["Codeunit 30"]

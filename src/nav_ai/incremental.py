from __future__ import annotations

import argparse
import json
import sqlite3
from collections import deque
from pathlib import Path
from typing import Any


def _object_ids(values: list[str]) -> set[str]:
    return {str(value).strip().replace(":", " ", 1) for value in values if str(value).strip()}


def _node_key(value: str) -> str:
    parts = str(value).strip().split(None, 1)
    return f"{parts[0].casefold()} {parts[1]}" if len(parts) == 2 else str(value).strip().casefold()


def _object_nodes(db_path: Path) -> dict[str, str]:
    with sqlite3.connect(db_path) as db:
        tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if "objects" not in tables:
            raise ValueError(f"Dependency database has no objects table: {db_path}")
        return {_node_key(row[0]): str(row[0]) for row in db.execute("SELECT node FROM objects")}


def _reverse_dependencies(db_path: Path) -> dict[str, set[str]]:
    reverse: dict[str, set[str]] = {}
    with sqlite3.connect(db_path) as db:
        tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if "edges" not in tables:
            raise ValueError(f"Dependency database has no edges table: {db_path}")
        columns = {row[1] for row in db.execute("PRAGMA table_info(edges)")}
        if not {"src_object", "dst_object"}.issubset(columns):
            raise ValueError(f"Dependency database edges table has an incompatible schema: {db_path}")
        for source, target in db.execute(
            "SELECT DISTINCT src_object, dst_object FROM edges "
            "WHERE src_object IS NOT NULL AND dst_object IS NOT NULL"
        ):
            source, target = _node_key(source), _node_key(target)
            if source and target and source != target:
                reverse.setdefault(target, set()).add(source)
    return reverse


def _closure(roots: set[str], reverse: dict[str, set[str]]) -> dict[str, int]:
    distances = {root: 0 for root in roots}
    queue = deque(sorted(roots))
    while queue:
        target = queue.popleft()
        next_distance = distances[target] + 1
        for dependent in sorted(reverse.get(target, ())):
            if dependent not in distances:
                distances[dependent] = next_distance
                queue.append(dependent)
    return distances


def build_incremental_impact_plan(
    current_manifest_path: Path,
    previous_manifest_path: Path,
    current_db_path: Path,
    previous_db_path: Path,
) -> dict[str, Any]:
    current_manifest = json.loads(current_manifest_path.read_text(encoding="utf-8"))
    previous_manifest_exists = previous_manifest_path.is_file()
    previous_db_exists = previous_db_path.is_file() and previous_db_path.stat().st_size > 0
    current_db_exists = current_db_path.is_file() and current_db_path.stat().st_size > 0

    if not current_db_exists:
        raise FileNotFoundError(f"Current dependency database is missing: {current_db_path}")

    summary = current_manifest.get("summary", {})
    added = _object_ids(summary.get("added_objects", []))
    changed = _object_ids(summary.get("changed_objects", []))
    removed = _object_ids(summary.get("removed_objects", []))
    parser_version = current_manifest.get("parser_version")
    manifest_schema = current_manifest.get("schema_version")

    if not previous_manifest_exists or not previous_db_exists:
        return {
            "schema_version": 1,
            "mode": "full_invalidation",
            "reason": "previous_manifest_or_dependency_database_missing",
            "parser_version": parser_version,
            "delta": {"added": sorted(added), "changed": sorted(changed), "removed": sorted(removed)},
            "affected_objects": [],
            "affected_current_objects": [],
            "affected_count": None,
            "requires_full_analysis": True,
        }

    previous_manifest = json.loads(previous_manifest_path.read_text(encoding="utf-8"))
    if previous_manifest.get("schema_version") != manifest_schema:
        return {
            "schema_version": 1,
            "mode": "full_invalidation",
            "reason": "manifest_schema_changed",
            "parser_version": parser_version,
            "delta": {"added": sorted(added), "changed": sorted(changed), "removed": sorted(removed)},
            "affected_objects": [],
            "affected_current_objects": [],
            "affected_count": None,
            "requires_full_analysis": True,
        }
    if previous_manifest.get("parser_version") != parser_version:
        return {
            "schema_version": 1,
            "mode": "full_invalidation",
            "reason": "parser_version_changed",
            "parser_version": parser_version,
            "delta": {"added": sorted(added), "changed": sorted(changed), "removed": sorted(removed)},
            "affected_objects": [],
            "affected_current_objects": [],
            "affected_count": None,
            "requires_full_analysis": True,
        }

    try:
        old_reverse = _reverse_dependencies(previous_db_path)
    except (ValueError, sqlite3.DatabaseError):
        return {
            "schema_version": 1,
            "mode": "full_invalidation",
            "reason": "previous_dependency_schema_incompatible",
            "parser_version": parser_version,
            "delta": {"added": sorted(added), "changed": sorted(changed), "removed": sorted(removed)},
            "affected_objects": [],
            "affected_current_objects": [],
            "affected_count": None,
            "requires_full_analysis": True,
        }
    new_reverse = _reverse_dependencies(current_db_path)
    roots = {_node_key(value) for value in added | changed | removed}
    distances = _closure(roots, old_reverse)
    for node, distance in _closure(roots, new_reverse).items():
        distances[node] = min(distance, distances.get(node, distance))

    previous_objects = _object_nodes(previous_db_path)
    current_objects = _object_nodes(current_db_path)

    affected = sorted(distances, key=lambda node: (distances[node], node))
    affected_current = [current_objects[node] for node in affected if node in current_objects]
    return {
        "schema_version": 1,
        "mode": "incremental",
        "reason": "object_delta_and_old_new_dependency_closure",
        "parser_version": parser_version,
        "delta": {"added": sorted(added), "changed": sorted(changed), "removed": sorted(removed)},
        "affected_objects": [
            {
                "object": current_objects.get(node) or previous_objects.get(node) or node,
                "distance": distances[node],
                "present_in_current_graph": node in current_objects,
            }
            for node in affected
        ],
        "affected_current_objects": affected_current,
        "affected_count": len(affected_current),
        "current_object_count": len(current_objects),
        "requires_full_analysis": False,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a conservative object-level incremental invalidation plan.")
    parser.add_argument("--current-manifest", type=Path, required=True)
    parser.add_argument("--previous-manifest", type=Path, required=True)
    parser.add_argument("--current-db", type=Path, required=True)
    parser.add_argument("--previous-db", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)

    plan = build_incremental_impact_plan(
        args.current_manifest, args.previous_manifest, args.current_db, args.previous_db
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "mode": plan["mode"],
        "reason": plan["reason"],
        "affected_count": plan["affected_count"],
        "requires_full_analysis": plan["requires_full_analysis"],
        "output": str(args.output),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

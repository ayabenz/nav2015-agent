"""Validate full-source procedure declarations against the dependency graph index."""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from nav_ai.analysis.parser import parse_nav_text, parse_zip


def normalize_procedure_name(value: str) -> str:
    value = value.strip()
    quoted = re.match(r'^"((?:[^"]|"")*)"', value)
    if quoted:
        value = quoted.group(1).replace('""', '"')
    else:
        value = value.split("(", 1)[0].strip()
    return value.strip().strip('"').replace('""', '"').casefold()


def normalize_object_node(value: str) -> str:
    return " ".join(value.split()).casefold()


def compare_procedure_maps(
    source: dict[str, set[str]], graph: dict[str, set[str]]
) -> dict[str, object]:
    source = {
        normalize_object_node(object_node): {
            normalize_procedure_name(name) for name in names
        }
        for object_node, names in source.items()
    }
    graph = {
        normalize_object_node(object_node): {
            normalize_procedure_name(name) for name in names
        }
        for object_node, names in graph.items()
    }
    source_objects = set(source)
    graph_objects = set(graph)
    missing_objects = sorted(source_objects - graph_objects)
    extra_objects = sorted(graph_objects - source_objects)
    missing: dict[str, list[str]] = {}
    extra: dict[str, list[str]] = {}
    for object_node in sorted(source_objects | graph_objects):
        source_names = source.get(object_node, set())
        graph_names = graph.get(object_node, set())
        absent = sorted(source_names - graph_names)
        unexpected = sorted(graph_names - source_names)
        if absent:
            missing[object_node] = absent
        if unexpected:
            extra[object_node] = unexpected
    source_count = sum(len(names) for names in source.values())
    graph_count = sum(len(names) for names in graph.values())
    return {
        "source_object_count": len(source_objects),
        "graph_object_count": len(graph_objects),
        "missing_objects": missing_objects,
        "extra_objects": extra_objects,
        "source_procedure_count": source_count,
        "graph_procedure_count": graph_count,
        "missing_procedure_count": sum(len(names) for names in missing.values()),
        "extra_procedure_count": sum(len(names) for names in extra.values()),
        "missing_procedure_examples": dict(list(missing.items())[:20]),
        "extra_procedure_examples": dict(list(extra.items())[:20]),
        "passed": not missing_objects and not extra_objects and not missing and not extra,
    }


def load_source_procedures(source_zip: Path) -> dict[str, set[str]]:
    result: dict[str, set[str]] = {}
    if source_zip.is_dir():
        source_records = (
            parse_nav_text(path.read_text(encoding="utf-8-sig", errors="replace"), str(path))
            for path in sorted(source_zip.rglob("*.txt"))
        )
    else:
        source_records = iter(parse_zip(source_zip))
    for record in source_records:
        obj = record["object"]
        object_node = normalize_object_node(f'{obj["type"]} {obj["id"]}')
        if object_node in result:
            raise ValueError(f"Duplicate object in source snapshot: {object_node}")
        result[object_node] = {
            normalize_procedure_name(procedure["name"])
            for procedure in record.get("procedures", [])
        }
    return result


def load_graph_procedures(graph_db: Path) -> dict[str, set[str]]:
    result: dict[str, set[str]] = defaultdict(set)
    with sqlite3.connect(graph_db) as db:
        object_nodes = {normalize_object_node(row[0]) for row in db.execute("SELECT node FROM objects")}
        for object_node, name in db.execute(
            "SELECT object_node, name FROM procedures"
        ):
            result[normalize_object_node(object_node)].add(normalize_procedure_name(name))
    for object_node in object_nodes:
        result.setdefault(object_node, set())
    return dict(result)


def validate(source_zip: Path, graph_db: Path) -> dict[str, object]:
    source = load_source_procedures(source_zip)
    graph = load_graph_procedures(graph_db)
    return compare_procedure_maps(source, graph)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-zip", type=Path, required=True, help="Source ZIP or directory of per-object TXT files")
    parser.add_argument("--graph-db", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    result = validate(args.source_zip, args.graph_db)
    rendered = json.dumps(result, indent=2, sort_keys=True)
    print(rendered)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

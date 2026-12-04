"""Experimental single-read validator for NAV extended entry-point evidence.

Loads Datascrip TXT members once, then reuses the in-memory source snapshot for
object inventory, procedure-index parity, metadata catalogs, and extended
entry-point extraction. This is intentionally under scripts/tests so it does
not alter the production analyzer fingerprint or trigger Incremental Analysis.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import re
import sqlite3
import time
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from nav_ai.entrypoint_extended import (
    build_entrypoint_source_catalog,
    discover_extended_entrypoints,
)
from nav_ai.parser import OBJECT_RE, parse_nav_text, split_objects

# Importing this reader is the one and only read of the Datascrip ZIP.
from nav_ai.entrypoint_intelligence import _source_files

from scripts.validate_extended_entrypoints import build_validation_summary, write_report


def _norm_proc(value: str) -> str:
    value = value.strip()
    quoted = re.match(r'^"((?:[^"]|"")*)"', value)
    if quoted:
        value = quoted.group(1).replace('""', '"')
    else:
        value = value.split("(", 1)[0].strip()
    return value.strip().strip('"').replace('""', '"').casefold()


def _norm_node(value: str) -> str:
    return " ".join(value.split()).casefold()


def _snapshot(source: Path) -> tuple[list[tuple[str, str, str]], list[dict[str, Any]], dict[str, set[str]], dict[str, int]]:
    started = time.perf_counter()
    items = list(_source_files(str(source)))
    read_seconds = time.perf_counter() - started
    objects: list[dict[str, Any]] = []
    procedures: dict[str, set[str]] = {}
    markers = {"event_subscriber_attributes": 0, "event_publisher_attributes": 0}
    for display, _label, text in items:
        markers["event_subscriber_attributes"] += len(re.findall(r"\bEventSubscriber\s*\(", text, re.I))
        markers["event_publisher_attributes"] += len(re.findall(r"\[(?:IntegrationEvent|BusinessEvent|InternalEvent)\s*\(", text, re.I))
        for match, block in split_objects(text):
            header = OBJECT_RE.match(match.group(0).strip())
            if not header:
                continue
            node = f"{header.group(1).title()} {int(header.group(2))}"
            objects.append({
                "node": node,
                "name": header.group(3).strip(),
                "source": display,
                "body_chars": len(block),
            })
            if _norm_node(node) in procedures:
                raise ValueError(f"Duplicate object in source archive: {node}")
            parsed = parse_nav_text(block, display)
            procedures[_norm_node(node)] = {
                _norm_proc(item["name"]) for item in parsed.get("procedures", [])
            }
    if not objects:
        raise ValueError("No NAV objects were parsed from the source archive")
    print(json.dumps({
        "stage": "source_snapshot_loaded",
        "txt_member_count": len(items),
        "object_count": len(objects),
        "procedure_object_count": len(procedures),
        "source_read_seconds": round(read_seconds, 3),
        "source_reads": 1,
    }), flush=True)
    return items, objects, procedures, markers



WORKER_COUNT = 6
EXTENDED_KEYS = (
    "typed_variable_calls", "dynamic_run_targets", "event_subscribers",
    "event_publishers", "job_queue_evidence", "table_field_triggers",
)


def _split_object_items(items):
    result, seen = [], set()
    for display, label, text in items:
        for match, block in split_objects(text):
            header = OBJECT_RE.match(match.group(0).strip())
            if not header:
                continue
            typ = header.group(1).title().replace("Xmlport", "XMLport")
            oid = int(header.group(2))
            node = _norm_node(f"{typ} {oid}")
            if node in seen:
                raise ValueError(f"Duplicate NAV object while partitioning: {node}")
            seen.add(node)
            offset = text.count("\\n", 0, match.start())
            result.append((f"{display}::LINE_OFFSET::{offset}", f"{label}::{typ} {oid}", block))
    return result


def _restore_line_offsets(value):
    if isinstance(value, list):
        for child in value:
            _restore_line_offsets(child)
    elif isinstance(value, dict):
        source = value.get("source")
        if isinstance(source, str) and "::LINE_OFFSET::" in source:
            base, raw = source.rsplit("::LINE_OFFSET::", 1)
            try:
                offset = int(raw)
            except ValueError:
                offset = 0
            value["source"] = base
            for key in ("line", "line_start", "line_end"):
                if isinstance(value.get(key), int):
                    value[key] += offset
            for child in value.values():
                _restore_line_offsets(child)
            return
        for child in value.values():
            _restore_line_offsets(child)


def _extended_worker(worker_id, shard, graph_path, table_catalog, query_catalog):
    connection = sqlite3.connect(f"file:{Path(graph_path).resolve()}?mode=ro", uri=True)
    try:
        result = discover_extended_entrypoints(
            source_items=shard, graph=connection,
            shared_table_catalog=table_catalog,
            shared_query_catalog=query_catalog,
        )
        return worker_id, len(shard), result
    finally:
        connection.close()


def _parallel_extended_extract(items, graph_path, table_catalog, query_catalog):
    objects = _split_object_items(items)
    if len(objects) < WORKER_COUNT:
        raise ValueError(f"Need at least six NAV objects for six-worker execution; found {len(objects)}")
    shards = [[] for _ in range(WORKER_COUNT)]
    shard_bytes = [0] * WORKER_COUNT
    for item in sorted(objects, key=lambda row: len(row[2].encode("utf-8")), reverse=True):
        target = min(range(WORKER_COUNT), key=lambda index: shard_bytes[index])
        shards[target].append(item)
        shard_bytes[target] += len(item[2].encode("utf-8"))
    for shard in shards:
        shard.sort(key=lambda row: row[0].casefold())
    counts = [len(shard) for shard in shards]
    if any(not shard for shard in shards) or sum(counts) != len(objects):
        raise RuntimeError(f"Invalid six-worker partition: {counts}")
    print(json.dumps({"stage": "six_worker_dispatch", "worker_count": WORKER_COUNT,
        "object_count": len(objects), "worker_object_counts": counts,
        "worker_payload_bytes": shard_bytes}), flush=True)

    started = time.perf_counter()
    completed = {}
    with ProcessPoolExecutor(max_workers=WORKER_COUNT) as pool:
        futures = {
            pool.submit(_extended_worker, index + 1, shard, str(graph_path),
                        table_catalog, query_catalog): index + 1
            for index, shard in enumerate(shards)
        }
        for future in as_completed(futures):
            worker_id, object_count, result = future.result()
            completed[worker_id] = result
            print(json.dumps({"stage": "worker_completed", "worker_id": worker_id,
                "objects": object_count, "completed_workers": len(completed),
                "worker_count": WORKER_COUNT}), flush=True)

    merged = {key: [] for key in EXTENDED_KEYS}
    semantics = None
    for worker_id in sorted(completed):
        result = completed[worker_id]
        semantics = semantics or result.get("semantics")
        for key in EXTENDED_KEYS:
            merged[key].extend(result.get(key, []))
    for key in EXTENDED_KEYS:
        for row in merged[key]:
            _restore_line_offsets(row)
        merged[key].sort(key=lambda row: json.dumps(row, ensure_ascii=False, sort_keys=True))

    # Subscribers and publishers can be split across workers; relink after aggregation.
    connection = sqlite3.connect(f"file:{Path(graph_path).resolve()}?mode=ro", uri=True)
    try:
        for subscriber in merged["event_subscribers"]:
            target_id = subscriber.get("event_object_id")
            target_type = str(subscriber.get("event_object_type", ""))
            target_name = subscriber.get("event_object_name")
            if target_id is None and target_name:
                rows = connection.execute(
                    "SELECT id FROM objects WHERE type=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                    (target_type, target_name),
                ).fetchall()
                if len(rows) == 1:
                    target_id = int(rows[0][0])
            matches = [publisher for publisher in merged["event_publishers"]
                if publisher["publisher_object_type"].casefold() == target_type.casefold()
                and publisher["publisher_object_id"] == target_id
                and publisher["event_name"].casefold() == str(subscriber["event_name"]).casefold()]
            subscriber["publisher_matches"] = matches
            subscriber["publisher_declaration_found"] = bool(matches)
            subscriber["publisher_invocation_proven"] = False
    finally:
        connection.close()

    merged["counts"] = {key: len(merged[key]) for key in EXTENDED_KEYS}
    merged["semantics"] = semantics or {}
    metrics = {"worker_count": WORKER_COUNT, "object_count": len(objects),
        "worker_object_counts": counts, "worker_payload_bytes": shard_bytes,
        "worker_processing_seconds": round(time.perf_counter() - started, 3),
        "all_workers_completed": len(completed) == WORKER_COUNT,
        "merge_order": "worker_id_then_stable_json_sort"}
    print(json.dumps({"stage": "six_worker_merge_completed", **metrics}), flush=True)
    return merged, metrics


def _graph_procedures(connection: sqlite3.Connection) -> dict[str, set[str]]:
    result: dict[str, set[str]] = defaultdict(set)
    object_nodes = {
        _norm_node(row[0])
        for row in connection.execute("SELECT node FROM objects")
    }
    for node, name in connection.execute("SELECT object_node, name FROM procedures"):
        result[_norm_node(node)].add(_norm_proc(name))
    for node in object_nodes:
        result.setdefault(node, set())
    return dict(result)


def _procedure_parity(source: dict[str, set[str]], graph: dict[str, set[str]]) -> dict[str, Any]:
    source_nodes, graph_nodes = set(source), set(graph)
    missing_objects = sorted(source_nodes - graph_nodes)
    extra_objects = sorted(graph_nodes - source_nodes)
    missing: dict[str, list[str]] = {}
    extra: dict[str, list[str]] = {}
    for node in sorted(source_nodes | graph_nodes):
        absent = sorted(source.get(node, set()) - graph.get(node, set()))
        unexpected = sorted(graph.get(node, set()) - source.get(node, set()))
        if absent:
            missing[node] = absent
        if unexpected:
            extra[node] = unexpected
    return {
        "source_object_count": len(source_nodes),
        "graph_object_count": len(graph_nodes),
        "source_procedure_count": sum(map(len, source.values())),
        "graph_procedure_count": sum(map(len, graph.values())),
        "missing_objects": missing_objects,
        "extra_objects": extra_objects,
        "missing_procedure_count": sum(map(len, missing.values())),
        "extra_procedure_count": sum(map(len, extra.values())),
        "missing_procedure_examples": dict(list(missing.items())[:20]),
        "extra_procedure_examples": dict(list(extra.items())[:20]),
        "passed": not missing_objects and not extra_objects and not missing and not extra,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--graph-db", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if not args.source.is_file() or not args.graph_db.is_file():
        parser.error("Source ZIP and dependency graph database must both exist")

    total_started = time.perf_counter()
    items, source_objects, source_procedures, source_markers = _snapshot(args.source)
    connection = sqlite3.connect(f"file:{args.graph_db.resolve()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        graph_objects = {str(row[0]) for row in connection.execute("SELECT node FROM objects")}
        graph_procedures = _graph_procedures(connection)
        catalog_started = time.perf_counter()
        table_catalog, query_catalog = build_entrypoint_source_catalog(items)
        catalog_seconds = time.perf_counter() - catalog_started
        extract_started = time.perf_counter()
        extracted, parallel_metrics = _parallel_extended_extract(
            items, args.graph_db, table_catalog, query_catalog
        )
        extract_seconds = time.perf_counter() - extract_started
    finally:
        connection.close()

    summary = build_validation_summary(source_objects, graph_objects, extracted, source_markers)
    summary["source_file_count"] = len(items)
    summary["source_archive"] = args.source.name
    summary["dependency_graph"] = args.graph_db.name
    summary["feature_counts_reported_by_extractor"] = extracted.get("counts", {})
    write_report(args.output_dir, summary, extracted)

    parity = _procedure_parity(source_procedures, graph_procedures)
    parity_path = args.output_dir / "procedure_index_validation.json"
    parity_path.write_text(json.dumps(parity, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    checksums = args.output_dir / "SHA256SUMS.txt"
    with checksums.open("a", encoding="utf-8") as stream:
        stream.write(f"{hashlib.sha256(parity_path.read_bytes()).hexdigest()}  {parity_path.name}\n")

    metrics = {
        "mode": "single_read_six_worker_experiment",
        "parallel_execution": parallel_metrics,
        "source_reads": 1,
        "txt_member_count": len(items),
        "source_object_count": len(source_objects),
        "procedure_parity_passed": parity["passed"],
        "procedure_missing_count": parity["missing_procedure_count"],
        "procedure_extra_count": parity["extra_procedure_count"],
        "table_catalog_count": len(table_catalog),
        "query_catalog_count": len(query_catalog),
        "extended_entrypoint_counts": extracted.get("counts", {}),
        "timings_seconds": {
            "total": round(time.perf_counter() - total_started, 3),
            "catalog": round(catalog_seconds, 3),
            "extended_extraction": round(extract_seconds, 3),
            "six_worker_processing": parallel_metrics["worker_processing_seconds"],
        },
    }
    (args.output_dir / "single_read_experiment_metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(metrics, ensure_ascii=False), flush=True)
    return 0 if parity["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

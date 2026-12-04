from __future__ import annotations

import argparse
import json
import os
import sqlite3
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nav_ai.entrypoint_bodies import discover_entrypoint_bodies
from nav_ai.entrypoint_extended import (
    build_entrypoint_source_catalog,
    discover_extended_entrypoints,
)
from nav_ai.entrypoint_intelligence import _source_files, discover_source_entrypoints
from nav_ai.parser import OBJECT_RE, split_objects

WORKER_COUNT = 6


def _open_graph(path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def _log_event(event: str, stage: str, **details: Any) -> None:
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "event": event,
        "stage": stage,
        "pid": os.getpid(),
        **details,
    }
    print("[benchmark] " + json.dumps(record, ensure_ascii=False, sort_keys=True), flush=True)


def _run_worker(
    worker_id: int,
    source_items: list[tuple[str, str, str]],
    graph_path: str,
    table_catalog: dict[int, dict[str, Any]],
    query_catalog: dict[int, set[str]],
) -> dict[str, Any]:
    started = time.perf_counter()
    stop = threading.Event()
    current_stage = {"name": "initializing"}

    def heartbeat() -> None:
        while not stop.wait(15):
            _log_event("worker_heartbeat", f"worker_{worker_id}", current_stage=current_stage["name"], elapsed_seconds=round(time.perf_counter() - started, 1), objects_assigned=len(source_items))

    _log_event("worker_started", f"worker_{worker_id}", objects=len(source_items))
    monitor = threading.Thread(target=heartbeat, daemon=True)
    monitor.start()
    try:
        graph = _open_graph(graph_path)
        try:
            current_stage["name"] = "discover_source_entrypoints"
            _log_event("worker_stage_started", current_stage["name"], worker_id=worker_id, objects=len(source_items))
            source = discover_source_entrypoints(source_items=source_items)
            _log_event("worker_stage_completed", current_stage["name"], worker_id=worker_id, entries=source.get("entrypoint_count", 0))
            current_stage["name"] = "discover_entrypoint_bodies"
            _log_event("worker_stage_started", current_stage["name"], worker_id=worker_id, objects=len(source_items))
            bodies = discover_entrypoint_bodies(source_items=source_items)
            _log_event("worker_stage_completed", current_stage["name"], worker_id=worker_id, entries=bodies.get("entry_body_count", 0))
            current_stage["name"] = "discover_extended_entrypoints"
            _log_event("worker_stage_started", current_stage["name"], worker_id=worker_id, objects=len(source_items))
            extended = discover_extended_entrypoints(
                graph=graph,
                source_items=source_items,
                shared_table_catalog=table_catalog,
                shared_query_catalog=query_catalog,
            )
        finally:
            graph.close()
        _log_event("worker_stage_completed", current_stage["name"], worker_id=worker_id, counts={key: len(value) for key, value in extended.items() if isinstance(value, list)})
        _log_event("worker_completed", f"worker_{worker_id}", objects=len(source_items), elapsed_seconds=round(time.perf_counter() - started, 3))
        return {"source_entrypoints": source, "entrypoint_bodies": bodies, "extended_entrypoints": extended}
    except BaseException as exc:
        _log_event("worker_failed", f"worker_{worker_id}", error_type=type(exc).__name__, error=str(exc), elapsed_seconds=round(time.perf_counter() - started, 3))
        raise
    finally:
        stop.set()
        monitor.join(timeout=31)


def _shift_nested_lines(value: Any, offset: int) -> None:
    if isinstance(value, list):
        for child in value:
            _shift_nested_lines(child, offset)
    elif isinstance(value, dict):
        for key in ("line", "line_start", "line_end"):
            if isinstance(value.get(key), int):
                value[key] += offset
        for child in value.values():
            _shift_nested_lines(child, offset)


def _restore_original_member_lines(value: Any) -> None:
    if isinstance(value, list):
        for child in value:
            _restore_original_member_lines(child)
    elif isinstance(value, dict):
        source = value.get("source")
        if isinstance(source, str) and "::LINE_OFFSET::" in source:
            base, raw_offset = source.rsplit("::LINE_OFFSET::", 1)
            try:
                offset = int(raw_offset)
            except ValueError:
                offset = 0
            value["source"] = base
            _shift_nested_lines(value, offset)
            return
        for child in value.values():
            _restore_original_member_lines(child)

def _merge(worker_results: list[dict[str, Any]], graph_path_for_merge: str) -> dict[str, dict[str, Any]]:
    for result in worker_results:
        _restore_original_member_lines(result)
    source_entries = [item for result in worker_results for item in result["source_entrypoints"]["entries"]]
    source_entries.sort(key=lambda item: (
        item["object_type"], int(item["object"].rsplit(" ", 1)[1]),
        item["line"], item["entry_kind"], item.get("target", ""),
    ))
    kind_counts: dict[str, int] = {}
    for item in source_entries:
        kind_counts[item["entry_kind"]] = kind_counts.get(item["entry_kind"], 0) + 1

    body_entries = [item for result in worker_results for item in result["entrypoint_bodies"]["entries"]]
    body_entries.sort(key=lambda item: (item["object"], item["line_start"], item["entry_id"]))

    extended_keys = (
        "typed_variable_calls", "dynamic_run_targets", "event_subscribers",
        "event_publishers", "job_queue_evidence", "table_field_triggers",
    )
    extended = {
        key: [item for result in worker_results for item in result["extended_entrypoints"][key]]
        for key in extended_keys
    }
    # Subscriber-to-publisher matching must be performed after all six shards
    # are merged, otherwise declarations in different shards would not link.
    graph = _open_graph(graph_path_for_merge)
    try:
        for subscriber in extended["event_subscribers"]:
            target_id = subscriber.get("event_object_id")
            target_type = str(subscriber.get("event_object_type", ""))
            event_name = str(subscriber.get("event_name", ""))
            target_name = subscriber.get("event_object_name")
            if target_id is None and target_name:
                rows = graph.execute(
                    "SELECT id FROM objects WHERE type=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                    (target_type, target_name),
                ).fetchall()
                if len(rows) == 1:
                    target_id = int(rows[0][0])
            subscriber["publisher_matches"] = [
                publisher for publisher in extended["event_publishers"]
                if publisher["publisher_object_type"].casefold() == target_type.casefold()
                and publisher["publisher_object_id"] == target_id
                and publisher["event_name"].casefold() == event_name.casefold()
            ]
            subscriber["publisher_declaration_found"] = bool(subscriber["publisher_matches"])
            subscriber["publisher_invocation_proven"] = False
    finally:
        graph.close()

    for key in extended_keys:
        extended[key].sort(key=lambda item: json.dumps(item, ensure_ascii=False, sort_keys=True))


    source_result = {
        "entrypoint_count": len(source_entries),
        "counts_by_kind": dict(sorted(kind_counts.items())),
        "entries": source_entries,
        "semantics": worker_results[0]["source_entrypoints"]["semantics"],
    }
    body_result = {
        "entry_body_count": len(body_entries),
        "entries": body_entries,
        "semantics": worker_results[0]["entrypoint_bodies"]["semantics"],
    }
    extended["counts"] = {
        "typed_variable_calls": len(extended["typed_variable_calls"]),
        "dynamic_run_targets": len(extended["dynamic_run_targets"]),
        "event_subscribers": len(extended["event_subscribers"]),
        "event_publishers": len(extended["event_publishers"]),
        "job_queue_evidence": len(extended["job_queue_evidence"]),
        "table_field_triggers": len(extended["table_field_triggers"]),
    }
    extended["semantics"] = worker_results[0]["extended_entrypoints"]["semantics"]
    return {
        "source_entrypoints": source_result,
        "entrypoint_bodies": body_result,
        "extended_entrypoints": extended,
    }


def _counts(results: dict[str, dict[str, Any]]) -> dict[str, int]:
    entrypoints = results["source_entrypoints"]
    bodies = results["entrypoint_bodies"]
    extended = results["extended_entrypoints"]
    return {
        "source_entrypoints": int(entrypoints.get("entrypoint_count", 0)),
        "entrypoint_bodies": int(bodies.get("entry_body_count", 0)),
        "typed_variable_calls": len(extended.get("typed_variable_calls", [])),
        "dynamic_run_targets": len(extended.get("dynamic_run_targets", [])),
        "event_subscribers": len(extended.get("event_subscribers", [])),
        "event_publishers": len(extended.get("event_publishers", [])),
        "job_queue_evidence": len(extended.get("job_queue_evidence", [])),
        "table_field_triggers": len(extended.get("table_field_triggers", [])),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read the NAV source archive once, split combined TXT members into NAV objects, then distribute objects to six workers."
    )
    parser.add_argument("--source-root", action="append", required=True)
    parser.add_argument("--graph-db", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    graph_path = str(Path(args.graph_db).resolve())
    if not Path(graph_path).is_file():
        raise SystemExit(f"Dependency graph not found: {graph_path}")
    source_roots = [str(Path(root).resolve()) for root in args.source_root]
    for root in source_roots:
        if not Path(root).exists():
            raise SystemExit(f"Source root not found: {root}")

    overall_started = time.perf_counter()
    main_stage = {"name": "source_archive_read"}
    heartbeat_stop = threading.Event()

    def main_heartbeat() -> None:
        while not heartbeat_stop.wait(15):
            _log_event("benchmark_heartbeat", main_stage["name"], elapsed_seconds=round(time.perf_counter() - overall_started, 1))

    heartbeat_thread = threading.Thread(target=main_heartbeat, daemon=True)
    heartbeat_thread.start()
    _log_event("benchmark_started", "source_archive_read", worker_count=WORKER_COUNT)
    read_started = time.perf_counter()
    archive_items = []
    for root in source_roots:
        _log_event("source_root_read_started", "source_archive_read", source_root=root)
        for item in _source_files(root):
            archive_items.append(item)
            _log_event("source_txt_member_read_completed", "source_archive_read", member=item[1], member_index=len(archive_items))
    if not archive_items:
        raise SystemExit("No NAV TXT source files were found in the source archive.")
    # Split combined TXT members into independent NAV OBJECT blocks in memory.
    source_items: list[tuple[str, str, str]] = []
    main_stage["name"] = "split_nav_objects"
    _log_event("object_split_started", main_stage["name"], txt_members=len(archive_items))
    for member_index, (display_path, source_label, member_text) in enumerate(archive_items, 1):
        member_object_count = 0
        for match, object_text in split_objects(member_text):
            header = OBJECT_RE.match(match.group(0).strip())
            if not header:
                continue
            object_type = header.group(1).title().replace("Xmlport", "XMLport")
            object_id = int(header.group(2))
            original_line_offset = member_text.count("\n", 0, match.start())
            identity = f"{display_path}::{object_type} {object_id}::LINE_OFFSET::{original_line_offset}"
            label = f"{source_label}::{object_type} {object_id}"
            source_items.append((identity, label, object_text))
            member_object_count += 1
            if len(source_items) % 250 == 0:
                _log_event("object_split_progress", main_stage["name"], objects_split=len(source_items), current_member=source_label)
        _log_event("source_txt_member_split_completed", main_stage["name"], member=source_label, objects=member_object_count, member_index=member_index)
    if not source_items:
        raise SystemExit("No NAV OBJECT blocks were found in the TXT source archive.")
    read_seconds = time.perf_counter() - read_started
    _log_event("source_archive_read_completed", "source_archive_read",
               txt_members=len(archive_items), nav_objects=len(source_items),
               elapsed_seconds=round(read_seconds, 3))

    catalog_started = time.perf_counter()
    main_stage["name"] = "global_metadata_catalog"
    _log_event("global_metadata_catalog_started", main_stage["name"], objects=len(source_items))
    table_catalog, query_catalog = build_entrypoint_source_catalog(source_items)
    catalog_seconds = time.perf_counter() - catalog_started
    _log_event("global_metadata_catalog_completed", "global_metadata_catalog", tables=len(table_catalog), queries=len(query_catalog), elapsed_seconds=round(catalog_seconds, 3))

    main_stage["name"] = "partition_objects"
    _log_event("object_partition_started", main_stage["name"], objects=len(source_items), worker_count=WORKER_COUNT)
    shards: list[list[tuple[str, str, str]]] = [[] for _ in range(WORKER_COUNT)]
    shard_bytes = [0] * WORKER_COUNT
    # Greedy largest-first assignment balances workers by source payload size,
    # not merely by file count (NAV object exports vary substantially in size).
    for item in sorted(source_items, key=lambda value: len(value[2].encode("utf-8")), reverse=True):
        target = min(range(WORKER_COUNT), key=lambda index: shard_bytes[index])
        shards[target].append(item)
        shard_bytes[target] += len(item[2].encode("utf-8"))
    for shard in shards:
        shard.sort(key=lambda value: value[0].casefold())
    if len(source_items) < WORKER_COUNT or any(not shard for shard in shards):
        raise SystemExit(
            f"Object partition did not populate all {WORKER_COUNT} workers: "
            f"{[len(shard) for shard in shards]}"
        )
    assigned = sum(len(shard) for shard in shards)
    if assigned != len(source_items):
        raise SystemExit(f"Object partition mismatch: assigned={assigned}, source={len(source_items)}")
    _log_event("six_worker_dispatch_started", "parallel_source_processing", worker_count=WORKER_COUNT, objects=len(source_items), shard_object_counts=[len(shard) for shard in shards], shard_bytes=shard_bytes)

    main_stage["name"] = "six_worker_processing"
    parallel_started = time.perf_counter()
    worker_results: list[dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=WORKER_COUNT) as executor:
        futures = {
            executor.submit(_run_worker, index + 1, shard, graph_path, table_catalog, query_catalog): index
            for index, shard in enumerate(shards)
        }
        for future in as_completed(futures):
            worker_results.append(future.result())
    parallel_seconds = time.perf_counter() - parallel_started
    _log_event("six_worker_processing_completed", "parallel_source_processing", elapsed_seconds=round(parallel_seconds, 3))

    main_stage["name"] = "merge_worker_results"
    _log_event("merge_started", main_stage["name"], worker_results=len(worker_results))
    results = _merge(worker_results, graph_path)
    _log_event("merge_completed", main_stage["name"], counts=_counts(results))
    total_seconds = time.perf_counter() - overall_started
    report = {
        "schema_version": 2,
        "experiment": "single_archive_read_six_worker_object_sharded_analysis",
        "source_roots": source_roots,
        "graph_db": graph_path,
        "worker_count": WORKER_COUNT,
        "source_txt_members_read": len(archive_items),
        "source_objects_split": len(source_items),
        "source_text_bytes": sum(len(item[2].encode("utf-8")) for item in source_items),
        "worker_shard_object_counts": [len(shard) for shard in shards],
        "worker_shard_bytes": shard_bytes,
        "execution": {
            "archive_read_seconds": round(read_seconds, 3),
            "global_metadata_catalog_seconds": round(catalog_seconds, 3),
            "six_worker_processing_seconds": round(parallel_seconds, 3),
            "total_wall_seconds": round(total_seconds, 3),
        },
        "counts": _counts(results),
        "runtime_evaluated": False,
        "scope": {
            "archive_read_once": True,
            "source_objects_assigned_to_exactly_one_worker": True,
            "source_txt_members_read_once": True,
            "split_strategy": "NAV_OBJECT_HEADER",
            "workers": 6,
            "serial_reference_executed": False,
            "cross_shard_subscriber_publisher_links_reconciled": True,
            "production_workflow_modified": False,
            "production_artifacts_written": False,
        },
    }
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "parallel_benchmark.json"
    output_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
    print(f"Benchmark report: {output_path}", flush=True)
    heartbeat_stop.set()
    heartbeat_thread.join(timeout=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

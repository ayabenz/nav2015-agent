"""Single-read, six-worker Global Analysis source-entrypoint extraction.

The helper owns only the source-scan stages that are safe to shard. Company-wide
mapping, invocation graph construction, coverage, and artifact serialization
remain in business_inventory.py so the production artifact contract is unchanged.
"""
from __future__ import annotations

import orjson
import os
import sqlite3
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from typing import Any

from .entrypoint_bodies import discover_entrypoint_bodies
from .entrypoint_extended import build_entrypoint_source_catalog, discover_extended_entrypoints
from .entrypoint_intelligence import _source_files, discover_source_entrypoints
from .parser import OBJECT_RE, split_objects

WORKER_COUNT = int(os.environ.get("NAV_GLOBAL_WORKER_COUNT", "6"))
if not 1 <= WORKER_COUNT <= 32:
    raise ValueError("NAV_GLOBAL_WORKER_COUNT must be between 1 and 32")


def _log(event: str, stage: str, **details: Any) -> None:
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "event": event,
        "stage": stage,
        "pid": os.getpid(),
        **details,
    }
    print("[global-analysis-parallel] " + orjson.dumps(record, option=orjson.OPT_SORT_KEYS).decode('utf-8'), flush=True)


def _open_graph(path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def _worker(
    worker_id: int,
    source_items: list[tuple[str, str, str]],
    graph_path: str,
    table_catalog: dict[int, dict[str, Any]],
    query_catalog: dict[int, set[str]],
) -> dict[str, Any]:
    started = time.perf_counter()
    current_stage = {"name": "initializing"}
    stop = threading.Event()

    def heartbeat() -> None:
        while not stop.wait(15):
            _log("worker_heartbeat", f"worker_{worker_id}",
                 current_stage=current_stage["name"],
                 elapsed_seconds=round(time.perf_counter() - started, 1),
                 objects_assigned=len(source_items))

    _log("worker_started", f"worker_{worker_id}", objects=len(source_items))
    monitor = threading.Thread(target=heartbeat, daemon=True)
    monitor.start()
    try:
        graph = _open_graph(graph_path)
        try:
            current_stage["name"] = "discover_source_entrypoints"
            _log("worker_stage_started", current_stage["name"], worker_id=worker_id)
            source = discover_source_entrypoints(source_items=source_items)
            _log("worker_stage_completed", current_stage["name"], worker_id=worker_id,
                 entries=source.get("entrypoint_count", 0))

            current_stage["name"] = "discover_entrypoint_bodies"
            _log("worker_stage_started", current_stage["name"], worker_id=worker_id)
            bodies = discover_entrypoint_bodies(source_items=source_items)
            _log("worker_stage_completed", current_stage["name"], worker_id=worker_id,
                 entries=bodies.get("entry_body_count", 0))

            current_stage["name"] = "discover_extended_entrypoints"
            _log("worker_stage_started", current_stage["name"], worker_id=worker_id)
            if os.environ.get("NAV_GLOBAL_CPROFILE") == "1" and worker_id == WORKER_COUNT:
                # Testing-only CPU sampling on the critical-path worker.
                # No profile is enabled by default, and outputs are untouched.
                import cProfile
                import io
                import pstats
                profiler = cProfile.Profile()
                extended = profiler.runcall(
                    discover_extended_entrypoints,
                    graph=graph,
                    source_items=source_items,
                    shared_table_catalog=table_catalog,
                    shared_query_catalog=query_catalog,
                    source_items_are_objects=True,
                )
                stream = io.StringIO()
                pstats.Stats(profiler, stream=stream).strip_dirs().sort_stats(
                    "cumulative"
                ).print_stats(55)
                print("[global-analysis-cprofile] worker=" + str(worker_id)
                      + " extended-entrypoints cumulative CPU hotspots\n"
                      + stream.getvalue(), flush=True)
            else:
                extended = discover_extended_entrypoints(
                    graph=graph,
                    source_items=source_items,
                    shared_table_catalog=table_catalog,
                    shared_query_catalog=query_catalog,
                )
            _log("worker_stage_completed", current_stage["name"], worker_id=worker_id,
                 counts={key: len(value) for key, value in extended.items() if isinstance(value, list)})
        finally:
            graph.close()
        _log("worker_completed", f"worker_{worker_id}", objects=len(source_items),
             elapsed_seconds=round(time.perf_counter() - started, 3))
        return {
            "source_entrypoints": source,
            "entrypoint_bodies": bodies,
            "extended_entrypoints": extended,
        }
    except BaseException as exc:
        _log("worker_failed", f"worker_{worker_id}", error_type=type(exc).__name__,
             error=str(exc), elapsed_seconds=round(time.perf_counter() - started, 3))
        raise
    finally:
        stop.set()
        monitor.join(timeout=2)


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


def _restore_member_lines(value: Any) -> None:
    if isinstance(value, list):
        for child in value:
            _restore_member_lines(child)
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
            _restore_member_lines(child)


def _merge(results: list[dict[str, Any]], graph_path: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    for result in results:
        _restore_member_lines(result)

    source_entries = [
        item for result in results for item in result["source_entrypoints"]["entries"]
    ]
    source_entries.sort(key=lambda item: (
        item["object_type"], int(item["object"].rsplit(" ", 1)[1]),
        item["line"], item["entry_kind"], item.get("target", ""),
    ))
    kind_counts: dict[str, int] = {}
    for item in source_entries:
        kind_counts[item["entry_kind"]] = kind_counts.get(item["entry_kind"], 0) + 1

    body_entries = [
        item for result in results for item in result["entrypoint_bodies"]["entries"]
    ]
    body_entries.sort(key=lambda item: (item["object"], item["line_start"], item["entry_id"]))

    keys = (
        "typed_variable_calls", "dynamic_run_targets", "event_subscribers",
        "event_publishers", "job_queue_evidence", "table_field_triggers",
    )
    extended = {
        key: [item for result in results for item in result["extended_entrypoints"][key]]
        for key in keys
    }

    # Relink subscribers after merging so declarations in different shards match.
    graph = _open_graph(graph_path)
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
            matches = [
                publisher for publisher in extended["event_publishers"]
                if publisher["publisher_object_type"].casefold() == target_type.casefold()
                and publisher["publisher_object_id"] == target_id
                and publisher["event_name"].casefold() == event_name.casefold()
            ]
            subscriber["publisher_matches"] = matches
            subscriber["publisher_declaration_found"] = bool(matches)
            subscriber["publisher_invocation_proven"] = False
    finally:
        graph.close()

    for key in keys:
        extended[key].sort(key=lambda item: orjson.dumps(item, option=orjson.OPT_SORT_KEYS).decode('utf-8'))

    source_result = {
        "entrypoint_count": len(source_entries),
        "counts_by_kind": dict(sorted(kind_counts.items())),
        "entries": source_entries,
        "semantics": results[0]["source_entrypoints"]["semantics"],
    }
    body_result = {
        "entry_body_count": len(body_entries),
        "entries": body_entries,
        "semantics": results[0]["entrypoint_bodies"]["semantics"],
    }
    extended["counts"] = {key: len(extended[key]) for key in keys}
    extended["semantics"] = results[0]["extended_entrypoints"]["semantics"]
    return source_result, body_result, extended


def build_parallel_entrypoint_evidence(
    graph,
    source_roots: list[str],
    *,
    progress,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Read source roots once, split NAV objects, and analyze with exactly {WORKER_COUNT} workers."""
    if not source_roots:
        raise ValueError("At least one source root is required")
    graph_path = str(graph.execute("PRAGMA database_list").fetchone()[2])
    if not graph_path:
        raise ValueError("Parallel Global Analysis requires a file-backed dependency graph")

    started = time.perf_counter()
    stage = {"name": "source_archive_read"}
    stop = threading.Event()

    def heartbeat() -> None:
        while not stop.wait(15):
            _log("main_heartbeat", stage["name"],
                 elapsed_seconds=round(time.perf_counter() - started, 1))

    monitor = threading.Thread(target=heartbeat, daemon=True)
    monitor.start()
    try:
        _log("parallel_global_analysis_started", stage["name"], worker_count=WORKER_COUNT)
        read_started = time.perf_counter()
        archive_items: list[tuple[str, str, str]] = []
        for root in source_roots:
            _log("source_root_read_started", stage["name"], source_root=root)
            for item in _source_files(root):
                archive_items.append(item)
                # The canonical per-object layout contains thousands of TXT
                # files. Avoid a blocking stdout flush for every member;
                # preserve periodic progress diagnostics without altering data.
                if len(archive_items) % 250 == 0:
                    _log("source_txt_read_progress", stage["name"],
                         member=item[1], members_read=len(archive_items))
        if not archive_items:
            raise ValueError("No NAV TXT source files were found in the source roots")

        stage["name"] = "split_nav_objects"
        source_items: list[tuple[str, str, str]] = []
        _log("object_split_started", stage["name"], txt_members=len(archive_items))
        for member_index, (display_path, source_label, member_text) in enumerate(archive_items, 1):
            member_count = 0
            for match, object_text in split_objects(member_text):
                header = OBJECT_RE.match(match.group(0).strip())
                if not header:
                    continue
                object_type = header.group(1).title().replace("Xmlport", "XMLport")
                object_id = int(header.group(2))
                line_offset = member_text.count("\n", 0, match.start())
                identity = f"{display_path}::{object_type} {object_id}::LINE_OFFSET::{line_offset}"
                label = f"{source_label}::{object_type} {object_id}"
                source_items.append((identity, label, object_text))
                member_count += 1
                if len(source_items) % 250 == 0:
                    _log("object_split_progress", stage["name"],
                         objects_split=len(source_items), current_member=source_label)
            if member_index % 250 == 0:
                _log("source_txt_split_progress", stage["name"],
                     last_member=source_label, members_split=member_index,
                     objects_split=len(source_items))
        if not source_items:
            raise ValueError("No NAV OBJECT blocks were found in the TXT source roots")
        read_seconds = time.perf_counter() - read_started
        _log("source_archive_read_completed", "source_archive_read",
             txt_members=len(archive_items), nav_objects=len(source_items),
             elapsed_seconds=round(read_seconds, 3))
        progress(f"source archive read once: {len(archive_items)} TXT members, {len(source_items)} NAV objects")

        stage["name"] = "global_metadata_catalog"
        catalog_started = time.perf_counter()
        _log("global_metadata_catalog_started", stage["name"], objects=len(source_items))
        table_catalog, query_catalog = build_entrypoint_source_catalog(source_items)
        catalog_seconds = time.perf_counter() - catalog_started
        _log("global_metadata_catalog_completed", stage["name"],
             tables=len(table_catalog), queries=len(query_catalog),
             elapsed_seconds=round(catalog_seconds, 3))
        progress(f"shared metadata catalog ready: {len(table_catalog)} Tables, {len(query_catalog)} Queries")

        stage["name"] = "partition_objects"
        shards: list[list[tuple[str, str, str]]] = [[] for _ in range(WORKER_COUNT)]
        shard_bytes = [0] * WORKER_COUNT
        sized_items = [(len(item[2].encode("utf-8")), item) for item in source_items]
        for size, item in sorted(sized_items, key=lambda value: value[0], reverse=True):
            target = min(range(WORKER_COUNT), key=lambda index: shard_bytes[index])
            shards[target].append(item)
            shard_bytes[target] += size
        for shard in shards:
            shard.sort(key=lambda value: value[0].casefold())
        counts = [len(shard) for shard in shards]
        if len(source_items) < WORKER_COUNT or any(not shard for shard in shards):
            raise ValueError(f"Object partition did not populate all configured workers: {counts}")
        if sum(counts) != len(source_items):
            raise ValueError(f"Object partition mismatch: assigned={sum(counts)}, source={len(source_items)}")
        _log("six_worker_dispatch_started", "parallel_source_processing",
             worker_count=WORKER_COUNT, objects=len(source_items),
             shard_object_counts=counts, shard_bytes=shard_bytes)
        progress(f"dispatching {WORKER_COUNT} workers; object counts={counts}; shard bytes={shard_bytes}")

        stage["name"] = "six_worker_processing"
        parallel_started = time.perf_counter()
        worker_results: list[dict[str, Any]] = []
        with ProcessPoolExecutor(max_workers=WORKER_COUNT) as executor:
            futures = [
                executor.submit(_worker, index + 1, shard, graph_path, table_catalog, query_catalog)
                for index, shard in enumerate(shards)
            ]
            for future in as_completed(futures):
                worker_results.append(future.result())
        parallel_seconds = time.perf_counter() - parallel_started
        _log("six_worker_processing_completed", stage["name"],
             elapsed_seconds=round(parallel_seconds, 3))
        progress(f"{WORKER_COUNT} workers completed in {parallel_seconds:.1f}s")

        stage["name"] = "merge_worker_results"
        _log("merge_started", stage["name"], worker_results=len(worker_results))
        entrypoints, bodies, extended = _merge(worker_results, graph_path)
        _log("merge_completed", stage["name"],
             entrypoints=entrypoints["entrypoint_count"],
             entrypoint_bodies=bodies["entry_body_count"],
             field_triggers=len(extended["table_field_triggers"]))
        execution = {
            "worker_count": WORKER_COUNT,
            "source_txt_members_read": len(archive_items),
            "source_objects_split": len(source_items),
            "source_text_bytes": sum(size for size, _ in sized_items),
            "worker_shard_object_counts": counts,
            "worker_shard_bytes": shard_bytes,
            "archive_read_seconds": round(read_seconds, 3),
            "global_metadata_catalog_seconds": round(catalog_seconds, 3),
            "six_worker_processing_seconds": round(parallel_seconds, 3),
            "total_source_scan_seconds": round(time.perf_counter() - started, 3),
            "archive_read_once": True,
        }
        progress(f"parallel source analysis complete: {entrypoints['entrypoint_count']} entrypoints, {bodies['entry_body_count']} bodies, {len(extended['table_field_triggers'])} field triggers")
        return entrypoints, bodies, extended, execution
    finally:
        stop.set()
        monitor.join(timeout=2)

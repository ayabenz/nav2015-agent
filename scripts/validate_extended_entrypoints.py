"""Production six-worker validator for NAV extended entry-point evidence.

Loads the verified source-object cache once, then reuses the in-memory source
snapshot for inventory, procedure parity, metadata catalogs, and extraction.
"""
from __future__ import annotations

import argparse
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
import hashlib
import json
import os
import re
import sqlite3
import time
import sys
import threading
from datetime import datetime, timezone
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from nav_ai.analysis.entrypoint_extended import (
    build_entrypoint_source_catalog,
    discover_extended_entrypoints,
)
from nav_ai.analysis.parser import OBJECT_RE, parse_nav_text, split_objects

# Importing this reader is the one and only read of the Datascrip ZIP.
from nav_ai.analysis.entrypoint_intelligence import _source_files

from scripts.extended_entrypoint_validation_report import (
    build_validation_summary,
    decide_inventory_dispatch,
    write_report,
)


RUN_STARTED = time.perf_counter()
HEARTBEAT_SECONDS = 30
WORKER_CHUNK_SIZE = 25
_CACHE_OBJECT_LINE_OFFSETS: dict[str, int] = {}


def _log(event: str, **fields: Any) -> None:
    payload = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "elapsed_seconds": round(time.perf_counter() - RUN_STARTED, 1),
        "event": event,
        **fields,
    }
    print(json.dumps(payload, ensure_ascii=False, default=str), flush=True)


class _Heartbeat:
    def __init__(self, phase: str, interval: int = HEARTBEAT_SECONDS):
        self.phase = phase
        self.interval = interval
        self.stop_event = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)

    def _run(self):
        while not self.stop_event.wait(self.interval):
            _log("HEARTBEAT", phase=self.phase, status="still_running")

    def __enter__(self):
        _log("PHASE_START", phase=self.phase)
        self.thread.start()
        return self

    def __exit__(self, *_):
        self.stop_event.set()
        self.thread.join(timeout=1)
        _log("PHASE_COMPLETE", phase=self.phase)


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


def _snapshot(source: Path, object_cache: Path | None = None, snapshot_cache: Path | None = None) -> tuple[list[tuple[str, str, str]], list[dict[str, Any]], dict[str, set[str]], dict[str, int], dict[str, Any]]:
    started = time.perf_counter()
    items = []
    source_bytes = 0
    cache_metadata: dict[str, Any] = {}
    source_digest = hashlib.sha256()
    if object_cache:
        manifest = json.loads((object_cache / "manifest.json").read_text(encoding="utf-8"))
        cache_metadata = manifest
        _log("SOURCE_CACHE_READ_START", cache_dir=str(object_cache), object_count=manifest.get("object_count"), source_sha256=manifest.get("source_sha256"))
        with _Heartbeat("source_object_cache_read"):
            for index, record in enumerate(manifest["objects"], start=1):
                display = str(record["source_member"])
                label = display
                text = (object_cache / record["path"]).read_text(encoding="utf-8")
                node = _norm_node(f"{record['type']} {int(record['id'])}")
                _CACHE_OBJECT_LINE_OFFSETS[node] = max(0, int(record.get("source_line", 1)) - 1)
                items.append((display, label, text))
                source_digest.update(display.encode("utf-8"))
                source_digest.update(text.encode("utf-8"))
                source_bytes += len(text.encode("utf-8"))
                if index == 1 or index % 500 == 0 or index == len(manifest["objects"]):
                    _log("SOURCE_OBJECT_CACHE_PROGRESS", objects_read=index, total_objects=len(manifest["objects"]), decoded_source_mb=round(source_bytes / 1048576, 2), latest_object=node)
        _log("SOURCE_OBJECT_CACHE_READ_COMPLETE", object_count=len(items), cache_bytes=source_bytes, elapsed_seconds=round(time.perf_counter() - started, 3))
    else:
        _log("SOURCE_READ_START", source=str(source), read_pass=1, strategy="single_pass_zip_member_read")
        with _Heartbeat("source_zip_read"):
            for display, label, text in _source_files(str(source)):
                items.append((display, label, text))
                source_bytes += len(text.encode("utf-8"))
                if len(items) == 1 or len(items) % 25 == 0:
                    _log("SOURCE_MEMBER_PROGRESS", members_read=len(items), decoded_source_mb=round(source_bytes / 1048576, 2), latest_member=display)
    read_seconds = time.perf_counter() - started
    snapshot_file = None
    if object_cache and snapshot_cache:
        # Snapshot semantics depend on this validator and potentially imported
        # analysis modules, not only parser.py. Invalidate conservatively on
        # any relevant Python implementation change.
        implementation_digest = hashlib.sha256()
        implementation_files = [Path(__file__), *sorted((REPO_ROOT / "src/nav_ai/analysis").rglob("*.py"))]
        for implementation_file in implementation_files:
            relative = implementation_file.resolve().relative_to(REPO_ROOT.resolve()).as_posix()
            implementation_digest.update(relative.encode("utf-8"))
            implementation_digest.update(bytes([0]))
            implementation_digest.update(hashlib.sha256(implementation_file.read_bytes()).digest())
        key = hashlib.sha256((source_digest.hexdigest() + implementation_digest.hexdigest()).encode("ascii")).hexdigest()
        snapshot_file = snapshot_cache / ("source-snapshot-" + key + ".json")
        if snapshot_file.is_file():
            try:
                cached = json.loads(snapshot_file.read_text(encoding="utf-8"))
                data = cached["data"]
                actual = hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
                if cached.get("schema") == 1 and cached.get("sha256") == actual and len(data["objects"]) == len(items):
                    _log("SOURCE_SNAPSHOT_CACHE_HIT", objects=len(items))
                    return items, data["objects"], {k: set(v) for k,v in data["procedures"].items()}, data["markers"], data["metadata"]
            except (OSError, ValueError, KeyError, TypeError):
                _log("SOURCE_SNAPSHOT_CACHE_INVALID")
        _log("SOURCE_SNAPSHOT_CACHE_MISS", objects=len(items))
    objects: list[dict[str, Any]] = []
    procedures: dict[str, set[str]] = {}
    markers = {"event_subscriber_attributes": 0, "event_publisher_attributes": 0}
    parsed_object_count = 0
    _log("SOURCE_PARSE_START", txt_member_count=len(items), decoded_source_mb=round(source_bytes / 1048576, 2))
    for display, _label, text in items:
        markers["event_subscriber_attributes"] += len(re.findall(r"\bEventSubscriber\s*\(", text, re.I))
        markers["event_publisher_attributes"] += len(re.findall(r"\[(?:IntegrationEvent|BusinessEvent|InternalEvent)\s*\(", text, re.I))
        parsed_items = [(OBJECT_RE.match(text), text)] if object_cache else split_objects(text)
        for match, block in parsed_items:
            if match is None:
                continue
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
            parsed_object_count += 1
            if parsed_object_count == 1 or parsed_object_count % 100 == 0:
                _log("SOURCE_OBJECT_PROGRESS", parsed_objects=parsed_object_count, txt_members=len(items))
    if not objects:
        raise ValueError("No NAV objects were parsed from the source archive")
    txt_member_count = int(cache_metadata.get("txt_member_count", len(items))) if object_cache else len(items)
    _log("SOURCE_SNAPSHOT_COMPLETE",
        txt_member_count=txt_member_count, decoded_source_mb=round(source_bytes / 1048576, 2), object_count=len(objects),
        procedure_object_count=len(procedures),
        source_read_seconds=round(read_seconds, 3), source_archive_reads=0 if object_cache else 1,
        source_cache_used=bool(object_cache))
    metadata = {"txt_member_count": txt_member_count, "source_cache_used": bool(object_cache), "source_sha256": cache_metadata.get("source_sha256") if object_cache else hashlib.sha256(source.read_bytes()).hexdigest()}
    if snapshot_file is not None:
        data = {"objects": objects, "procedures": {k: sorted(v) for k,v in procedures.items()}, "markers": markers, "metadata": metadata}
        digest = hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
        snapshot_file.parent.mkdir(parents=True, exist_ok=True)
        temp = snapshot_file.with_suffix(".tmp")
        temp.write_text(json.dumps({"schema": 1, "sha256": digest, "data": data}, ensure_ascii=False), encoding="utf-8")
        os.replace(temp, snapshot_file)
        _log("SOURCE_SNAPSHOT_CACHE_SAVED", objects=len(objects))
    return items, objects, procedures, markers, metadata



WORKER_COUNT = int(os.environ.get('NAV_EXTENDED_WORKERS', '6'))
if not 1 <= WORKER_COUNT <= 32:
    raise ValueError('NAV_EXTENDED_WORKERS must be between 1 and 32')
EXTENDED_KEYS = (
    "typed_variable_calls", "dynamic_run_targets", "event_subscribers",
    "event_publishers", "job_queue_evidence", "table_field_triggers",
)


def _split_object_items(items):
    result, seen = [], set()
    for display, label, text in items:
        parsed_items = [(OBJECT_RE.match(text), text)] if _CACHE_OBJECT_LINE_OFFSETS else split_objects(text)
        for match, block in parsed_items:
            if match is None:
                continue
            header = OBJECT_RE.match(match.group(0).strip())
            if not header:
                continue
            typ = header.group(1).title().replace("Xmlport", "XMLport")
            oid = int(header.group(2))
            node = _norm_node(f"{typ} {oid}")
            if node in seen:
                raise ValueError(f"Duplicate NAV object while partitioning: {node}")
            seen.add(node)
            offset = _CACHE_OBJECT_LINE_OFFSETS.get(node, text.count("\n", 0, match.start()))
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


def _extract_with_individual_cache(shard, connection, table_catalog,
                                   query_catalog, unit_cache_dir, shared_hash):
    """Opt-in content-addressed unit extraction under exact shared context.

    The shared hash covers the complete graph and both catalogs; unknown
    dependencies therefore invalidate all unit caches, never just the changed
    object. Defaults remain the existing chunk-based path until parity passes.
    """
    root = Path(unit_cache_dir)
    root.mkdir(parents=True, exist_ok=True)
    aggregate = {key: [] for key in EXTENDED_KEYS}
    semantics = None
    counts = {"hit": 0, "miss": 0}
    for item in shard:
        digest = hashlib.sha256()
        digest.update(shared_hash.encode("ascii"))
        for part in item:
            data = str(part).encode("utf-8", "surrogateescape")
            digest.update(len(data).to_bytes(8, "big"))
            digest.update(data)
        target = root / (digest.hexdigest() + ".json")
        unit = None
        if target.is_file():
            try:
                outer = json.loads(target.read_text(encoding="utf-8"))
                data = outer["data"]
                actual = hashlib.sha256(json.dumps(
                    data, sort_keys=True, ensure_ascii=False
                ).encode("utf-8")).hexdigest()
                if (outer.get("schema") == 1
                        and outer.get("context_sha256") == shared_hash
                        and outer.get("input_sha256") == digest.hexdigest()
                        and outer.get("sha256") == actual
                        and data.get("counts") ==
                        {key: len(data.get(key, [])) for key in EXTENDED_KEYS}):
                    unit = data
                    counts["hit"] += 1
            except (OSError, KeyError, TypeError, ValueError):
                unit = None
        if unit is None:
            unit = discover_extended_entrypoints(
                source_items=[item], graph=connection,
                shared_table_catalog=table_catalog,
                shared_query_catalog=query_catalog,
                source_items_are_objects=True,
            )
            unit["counts"] = {key: len(unit.get(key, [])) for key in EXTENDED_KEYS}
            payload = json.dumps(unit, sort_keys=True, ensure_ascii=False).encode("utf-8")
            manifest = {
                "schema": 1,
                "context_sha256": shared_hash,
                "input_sha256": digest.hexdigest(),
                "sha256": hashlib.sha256(payload).hexdigest(),
                "data": unit,
            }
            temporary = target.with_name(target.name + f".{os.getpid()}.tmp")
            temporary.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True),
                                 encoding="utf-8")
            os.replace(temporary, target)
            counts["miss"] += 1
        semantics = semantics or unit.get("semantics")
        for key in EXTENDED_KEYS:
            aggregate[key].extend(unit.get(key, []))
    aggregate["counts"] = {key: len(aggregate[key]) for key in EXTENDED_KEYS}
    aggregate["semantics"] = semantics or {}
    _log("EXTENDED_UNIT_CACHE_SUMMARY", objects=len(shard), **counts)
    return aggregate


def _extended_worker(worker_id, shard, graph_path, table_catalog, query_catalog, cache_path=None, unit_cache_dir=None, shared_hash=None):
    if cache_path is not None and unit_cache_dir is None:
        cached = Path(cache_path)
        if cached.is_file():
            try:
                payload = cached.read_bytes()
                result = json.loads(payload)
                if (result.get("schema") == 1
                        and result.get("sha256") == hashlib.sha256(
                            json.dumps(result["data"], ensure_ascii=False, sort_keys=True).encode("utf-8")
                        ).hexdigest()
                        and result["data"].get("counts") == {
                            key: len(result["data"].get(key, [])) for key in EXTENDED_KEYS
                        }):
                    _log("EXTRACTION_CACHE_HIT", worker_id=worker_id, objects=len(shard))
                    return worker_id, len(shard), result["data"]
            except (OSError, ValueError, KeyError, TypeError):
                _log("EXTRACTION_CACHE_INVALID", worker_id=worker_id)
    if cache_path is not None:
        _log("EXTRACTION_CACHE_MISS", worker_id=worker_id, cache_file=Path(cache_path).name,
             cache_directory_exists=Path(cache_path).parent.is_dir(),
             cached_files=len(list(Path(cache_path).parent.glob("*.json"))),
             require_hit=os.environ.get("NAV_REQUIRE_EXTRACTION_CACHE_HIT") == "1")
        if os.environ.get("NAV_REQUIRE_EXTRACTION_CACHE_HIT") == "1" and unit_cache_dir is None:
            raise RuntimeError(f"Warm extraction cache miss for worker {worker_id}: {Path(cache_path).name}")
    worker_started = time.perf_counter()
    connection = sqlite3.connect(f"file:{Path(graph_path).resolve()}?mode=ro", uri=True)
    aggregate = {key: [] for key in EXTENDED_KEYS}
    semantics = None
    chunks = [shard[index:index + WORKER_CHUNK_SIZE]
              for index in range(0, len(shard), WORKER_CHUNK_SIZE)]
    _log("WORKER_START", worker_id=worker_id, assigned_objects=len(shard),
         chunk_count=len(chunks), chunk_size=WORKER_CHUNK_SIZE)
    try:
        if unit_cache_dir and shared_hash:
            result = _extract_with_individual_cache(
                shard, connection, table_catalog, query_catalog,
                unit_cache_dir, shared_hash,
            )
            semantics = result.get("semantics")
            for key in EXTENDED_KEYS:
                aggregate[key].extend(result.get(key, []))
        else:
            for chunk_number, chunk in enumerate(chunks, start=1):
                chunk_started = time.perf_counter()
                _log("WORKER_CHUNK_START", worker_id=worker_id,
                     chunk=chunk_number, total_chunks=len(chunks),
                     objects_in_chunk=len(chunk),
                     objects_completed=(chunk_number - 1) * WORKER_CHUNK_SIZE)
                result = discover_extended_entrypoints(
                    source_items=chunk, graph=connection,
                    shared_table_catalog=table_catalog,
                    shared_query_catalog=query_catalog,
                    source_items_are_objects=True,
                )
                semantics = semantics or result.get("semantics")
                for key in EXTENDED_KEYS:
                    aggregate[key].extend(result.get(key, []))
                _log("WORKER_CHUNK_COMPLETE", worker_id=worker_id,
                     chunk=chunk_number, total_chunks=len(chunks),
                     objects_completed=min(chunk_number * WORKER_CHUNK_SIZE, len(shard)),
                     assigned_objects=len(shard),
                     chunk_seconds=round(time.perf_counter() - chunk_started, 2),
                     evidence_counts={key: len(aggregate[key]) for key in EXTENDED_KEYS})
        aggregate["counts"] = {key: len(aggregate[key]) for key in EXTENDED_KEYS}
        aggregate["semantics"] = semantics or {}
        _log("WORKER_COMPLETE", worker_id=worker_id, objects=len(shard),
             elapsed_seconds=round(time.perf_counter() - worker_started, 2),
             evidence_counts=aggregate["counts"])
        if cache_path is not None:
            target = Path(cache_path)
            target.parent.mkdir(parents=True, exist_ok=True)
            data_bytes = json.dumps(aggregate, ensure_ascii=False, sort_keys=True).encode("utf-8")
            payload = json.dumps({"schema": 1, "sha256": hashlib.sha256(data_bytes).hexdigest(),
                                  "data": aggregate}, ensure_ascii=False, sort_keys=True).encode("utf-8")
            temporary = target.with_name(target.name + f".{os.getpid()}.tmp")
            temporary.write_bytes(payload)
            os.replace(temporary, target)
        return worker_id, len(shard), aggregate
    except Exception as exc:
        _log("WORKER_FAILED", worker_id=worker_id, error=repr(exc))
        raise
    finally:
        connection.close()


def _canonical_cache_value(value):
    """Stable encoding of catalogs containing sets across Python hash seeds."""
    if isinstance(value, dict):
        return {str(key): _canonical_cache_value(item) for key, item in value.items()}
    if isinstance(value, (set, frozenset)):
        return sorted((_canonical_cache_value(item) for item in value),
                      key=lambda item: json.dumps(item, ensure_ascii=False, sort_keys=True))
    if isinstance(value, (list, tuple)):
        return [_canonical_cache_value(item) for item in value]
    return value


def _parallel_extended_extract(items, graph_path, table_catalog, query_catalog, extraction_cache=None):
    objects = _split_object_items(items)
    if len(objects) < WORKER_COUNT:
        raise ValueError(f"Need at least as many NAV objects as configured workers; found {len(objects)}")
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
        raise RuntimeError(f"Invalid extended-worker partition: {counts}")
    _log("PARTITION_COMPLETE", total_objects=len(objects), worker_count=WORKER_COUNT,
         worker_object_counts=counts, worker_payload_bytes=shard_bytes,
         largest_shard_bytes=max(shard_bytes), smallest_shard_bytes=min(shard_bytes))
    _log("WORKER_DISPATCH", worker_count=WORKER_COUNT,
         object_count=len(objects), worker_object_counts=counts,
         worker_payload_bytes=shard_bytes, chunk_size=WORKER_CHUNK_SIZE)
    cache_paths = [None] * WORKER_COUNT
    shared = None
    unit_cache_root = None
    if extraction_cache is not None:
        # Conservative key: graph bytes, source shard bytes, both shared catalogs,
        # and every Python source file in the analysis package. No stale reuse.
        graph_hash = hashlib.sha256(Path(graph_path).read_bytes()).hexdigest()
        analyzer = hashlib.sha256()
        analyzer.update(Path(__file__).read_bytes())
        for source_file in sorted((REPO_ROOT / "src/nav_ai/analysis").glob("*.py")):
            analyzer.update(source_file.name.encode("utf-8"))
            analyzer.update(source_file.read_bytes())
        shared = hashlib.sha256(json.dumps(
            [graph_hash, analyzer.hexdigest(), _canonical_cache_value(table_catalog),
             _canonical_cache_value(query_catalog)],
            sort_keys=True, ensure_ascii=False
        ).encode("utf-8")).hexdigest()
        if os.environ.get("NAV_EXTENDED_UNIT_CACHE") == "1":
            unit_cache_root = str(Path(extraction_cache) / "units-v1")
        for index, shard in enumerate(shards):
            digest = hashlib.sha256(shared.encode("ascii"))
            for item in shard:
                for part in item:
                    digest.update(str(part).encode("utf-8"))
                    digest.update(b"\\0")
            cache_paths[index] = str(Path(extraction_cache) / (digest.hexdigest() + ".json"))
    if extraction_cache is not None:
        existing = sorted(Path(extraction_cache).glob("*.json"))
        _log("EXTRACTION_CACHE_DIAGNOSTICS", cache_dir=str(extraction_cache),
             available_files=len(existing), expected_files=[Path(p).name for p in cache_paths],
             found_files=[Path(p).name for p in cache_paths if Path(p).is_file()],
             sample_available=[p.name for p in existing[:6]])
        if os.environ.get("NAV_REQUIRE_EXTRACTION_CACHE_HIT") == "1" and unit_cache_root is None:
            missing = [Path(p).name for p in cache_paths if not Path(p).is_file()]
            if missing:
                raise RuntimeError(f"Warm extraction cache preflight failed: {len(missing)} missing shards; no extraction started")
    started = time.perf_counter()
    completed = {}
    pending = set()
    _log("PHASE_START", phase="six_worker_extraction")
    # Warm path avoids launching six processes and serializing all source shards.
    # Cache integrity is still verified by the same worker function.
    if extraction_cache is not None and unit_cache_root is None and all(Path(path).is_file() for path in cache_paths):
        _log("EXTRACTION_CACHE_FAST_PATH", worker_count=WORKER_COUNT)
        for index, shard in enumerate(shards):
            worker_id, object_count, result = _extended_worker(
                index + 1, shard, str(graph_path), table_catalog, query_catalog, cache_paths[index],
                unit_cache_root, shared
            )
            completed[worker_id] = result
            _log("WORKER_AGGREGATE_PROGRESS", worker_id=worker_id,
                 objects=object_count, completed_workers=len(completed),
                 worker_count=WORKER_COUNT)
    else:
        with ProcessPoolExecutor(max_workers=WORKER_COUNT) as pool:
            futures = {
                pool.submit(_extended_worker, index + 1, shard, str(graph_path),
                            table_catalog, query_catalog, cache_paths[index],
                            unit_cache_root, shared): index + 1
                for index, shard in enumerate(shards)
            }
            pending = set(futures)
            while pending:
                done, pending = wait(pending, timeout=HEARTBEAT_SECONDS,
                                     return_when=FIRST_COMPLETED)
                if not done:
                    _log("WORKER_HEARTBEAT", completed_workers=len(completed),
                         pending_workers=sorted(futures[item] for item in pending),
                         worker_count=WORKER_COUNT, status="workers_still_processing")
                    continue
                for future in done:
                    worker_id = futures[future]
                    try:
                        worker_id, object_count, result = future.result()
                    except Exception as exc:
                        _log("WORKER_FUTURE_FAILED", worker_id=worker_id, error=repr(exc))
                        raise
                    completed[worker_id] = result
                    _log("WORKER_AGGREGATE_PROGRESS", worker_id=worker_id,
                         objects=object_count, completed_workers=len(completed),
                         worker_count=WORKER_COUNT)
    _log("PHASE_COMPLETE", phase="six_worker_extraction")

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
        # Index publishers once: preserve their existing stable sort order and
        # duplicate entries while avoiding a full scan for every subscriber.
        publisher_index = defaultdict(list)
        for publisher in merged["event_publishers"]:
            publisher_index[(
                publisher["publisher_object_type"].casefold(),
                publisher["publisher_object_id"],
                publisher["event_name"].casefold(),
            )].append(publisher)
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
            matches = list(publisher_index.get((
                target_type.casefold(), target_id,
                str(subscriber["event_name"]).casefold(),
            ), ()))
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
    _log("SIX_WORKER_MERGE_COMPLETE", **metrics)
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
    parser.add_argument("--source-object-cache", type=Path)
    parser.add_argument("--extraction-cache", type=Path, help="Verified content-addressed extraction cache; cold runs still extract all objects")
    args = parser.parse_args()
    if not args.source.is_file() or not args.graph_db.is_file():
        parser.error("Source ZIP and dependency graph database must both exist")
    if args.source_object_cache and not (args.source_object_cache / "manifest.json").is_file():
        parser.error("Source object cache must contain manifest.json")

    total_started = time.perf_counter()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    _log("RUN_START", source=str(args.source), graph_db=str(args.graph_db),
         output_dir=str(args.output_dir), worker_count=WORKER_COUNT,
         heartbeat_seconds=HEARTBEAT_SECONDS, worker_chunk_size=WORKER_CHUNK_SIZE)
    items, source_objects, source_procedures, source_markers, snapshot_metadata = _snapshot(args.source, args.source_object_cache, args.extraction_cache)
    with _Heartbeat("dependency_graph_read_and_procedure_index"):
        connection = sqlite3.connect(f"file:{args.graph_db.resolve()}?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        try:
            graph_objects = {str(row[0]) for row in connection.execute("SELECT node FROM objects")}
            graph_procedures = _graph_procedures(connection)
            _log("GRAPH_INDEX_LOADED", graph_object_count=len(graph_objects),
                 graph_procedure_count=sum(len(v) for v in graph_procedures.values()),
                 graph_db_bytes=args.graph_db.stat().st_size)
        finally:
            connection.close()
    with _Heartbeat("shared_table_query_catalog_build"):
        catalog_started = time.perf_counter()
        _log("CATALOG_BUILD_START", source_items=len(items))
        table_catalog, query_catalog = build_entrypoint_source_catalog(items)
        catalog_seconds = time.perf_counter() - catalog_started
        _log("CATALOG_BUILD_COMPLETE", table_catalog_count=len(table_catalog),
             query_catalog_count=len(query_catalog), elapsed_seconds=round(catalog_seconds, 3))
    _log("PHASE_START", phase="six_worker_extended_entrypoint_extraction")
    extract_started = time.perf_counter()
    extracted, parallel_metrics = _parallel_extended_extract(
        items, args.graph_db, table_catalog, query_catalog, args.extraction_cache
    )
    extract_seconds = time.perf_counter() - extract_started
    _log("PHASE_COMPLETE", phase="six_worker_extended_entrypoint_extraction",
         elapsed_seconds=round(extract_seconds, 2))

    with _Heartbeat("validation_report_generation"):
        summary = build_validation_summary(source_objects, graph_objects, extracted, source_markers)
        summary["source_file_count"] = snapshot_metadata["txt_member_count"]
        summary["source_object_cache_used"] = snapshot_metadata["source_cache_used"]
        summary["source_sha256"] = snapshot_metadata["source_sha256"]
        summary["source_archive"] = args.source.name
        summary["dependency_graph"] = args.graph_db.name
        summary["feature_counts_reported_by_extractor"] = extracted.get("counts", {})
        write_report(args.output_dir, summary, extracted)
        _log("VALIDATION_REPORT_WRITTEN", output_dir=str(args.output_dir),
             summary_keys=sorted(summary), evidence_counts=extracted.get("counts", {}))

    with _Heartbeat("procedure_index_parity"):
        parity = _procedure_parity(source_procedures, graph_procedures)
        parity_path = args.output_dir / "procedure_index_validation.json"
        parity_path.write_text(json.dumps(parity, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    checksums = args.output_dir / "SHA256SUMS.txt"
    with checksums.open("a", encoding="utf-8") as stream:
        stream.write(f"{hashlib.sha256(parity_path.read_bytes()).hexdigest()}  {parity_path.name}\n")

    _log("PROCEDURE_PARITY_RESULT", passed=parity["passed"],
         source_objects=parity["source_object_count"], graph_objects=parity["graph_object_count"],
         missing_procedures=parity["missing_procedure_count"],
         extra_procedures=parity["extra_procedure_count"])
    metrics = {
        "mode": "single_read_six_worker_production",
        "parallel_execution": parallel_metrics,
        "source_archive_reads": 0 if snapshot_metadata["source_cache_used"] else 1,
        "source_object_cache_used": snapshot_metadata["source_cache_used"],
        "source_sha256": snapshot_metadata["source_sha256"],
        "txt_member_count": snapshot_metadata["txt_member_count"],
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
    (args.output_dir / "extended_entrypoint_validation_metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    _log("EVIDENCE_FILES_COMPLETE", files=[{"path": str(p), "bytes": p.stat().st_size}
         for p in sorted(args.output_dir.iterdir()) if p.is_file()])
    _log("RUN_COMPLETE", exit_code=0 if parity["passed"] else 1,
         total_seconds=metrics["timings_seconds"]["total"],
         source_archive_reads=0 if snapshot_metadata["source_cache_used"] else 1, source_cache_used=snapshot_metadata["source_cache_used"], workers_completed=parallel_metrics["all_workers_completed"],
         procedure_parity_passed=parity["passed"],
         extended_entrypoint_counts=metrics["extended_entrypoint_counts"])
    print(json.dumps(metrics, ensure_ascii=False), flush=True)
    return 0 if parity["passed"] else 1


if __name__ == "__main__":
    try:
        exit_code = main()
    except Exception as exc:
        _log("RUN_FAILED", error_type=type(exc).__name__, error=str(exc))
        raise
    raise SystemExit(exit_code)

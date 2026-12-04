from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import threading
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nav_ai.entrypoint_bodies import discover_entrypoint_bodies
from nav_ai.entrypoint_extended import discover_extended_entrypoints
from nav_ai.entrypoint_intelligence import discover_source_entrypoints


def _open_graph(path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def _log_event(event: str, stage: str, **details: Any) -> None:
    """Emit one machine-readable event; flush immediately for live Actions logs."""
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "event": event,
        "stage": stage,
        "pid": os.getpid(),
        **details,
    }
    print("[benchmark] " + json.dumps(record, ensure_ascii=False, sort_keys=True), flush=True)


def _execute_task(
    task_name: str, source_roots: list[str], graph_path: str
) -> dict[str, Any]:
    if task_name == "source_entrypoints":
        return discover_source_entrypoints(source_roots)
    if task_name == "entrypoint_bodies":
        return discover_entrypoint_bodies(source_roots)
    if task_name == "extended_entrypoints":
        graph = _open_graph(graph_path)
        try:
            return discover_extended_entrypoints(source_roots, graph)
        finally:
            graph.close()
    raise ValueError(f"Unknown benchmark task: {task_name}")


def _run_logged_task(
    task_name: str, source_roots: list[str], graph_path: str, heartbeat_seconds: int = 30
) -> dict[str, Any]:
    started = time.perf_counter()
    stop_heartbeat = threading.Event()

    def heartbeat() -> None:
        while not stop_heartbeat.wait(heartbeat_seconds):
            elapsed = round(time.perf_counter() - started, 1)
            _log_event("stage_heartbeat", task_name, elapsed_seconds=elapsed)

    _log_event("stage_started", task_name)
    monitor = threading.Thread(target=heartbeat, name=f"heartbeat-{task_name}", daemon=True)
    monitor.start()
    try:
        result = _execute_task(task_name, source_roots, graph_path)
    except BaseException as exc:
        _log_event(
            "stage_failed",
            task_name,
            elapsed_seconds=round(time.perf_counter() - started, 3),
            error_type=type(exc).__name__,
            error=str(exc),
        )
        raise
    finally:
        stop_heartbeat.set()
        monitor.join(timeout=heartbeat_seconds + 1)
    _log_event(
        "stage_completed",
        task_name,
        elapsed_seconds=round(time.perf_counter() - started, 3),
    )
    return result


def _digest(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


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
        "job_queue_evidence": len(extended.get("job_queue", [])),
        "table_field_triggers": len(extended.get("table_field_triggers", [])),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Benchmark serial versus process-parallel independent Global Analysis source scans."
    )
    parser.add_argument("--source-root", action="append", required=True)
    parser.add_argument("--graph-db", required=True)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    if args.workers < 2 or args.workers > 8:
        raise SystemExit("--workers must be between 2 and 8")
    graph_path = str(Path(args.graph_db).resolve())
    if not Path(graph_path).is_file():
        raise SystemExit(f"Dependency graph not found: {graph_path}")
    for root in args.source_root:
        if not Path(root).exists():
            raise SystemExit(f"Source root not found: {root}")

    source_roots = [str(Path(root).resolve()) for root in args.source_root]

    task_names = (
        "source_entrypoints",
        "entrypoint_bodies",
        "extended_entrypoints",
    )
    _log_event(
        "benchmark_started",
        "serial_reference",
        workers=args.workers,
        task_count=len(task_names),
        heartbeat_seconds=30,
    )
    serial_results: dict[str, dict[str, Any]] = {}
    serial_stage_seconds: dict[str, float] = {}
    serial_started = time.perf_counter()
    for name in task_names:
        started = time.perf_counter()
        serial_results[name] = _run_logged_task(name, source_roots, graph_path)
        serial_stage_seconds[name] = round(time.perf_counter() - started, 3)
    serial_wall_seconds = time.perf_counter() - serial_started
    _log_event(
        "serial_reference_completed",
        "serial_reference",
        elapsed_seconds=round(serial_wall_seconds, 3),
    )

    _log_event(
        "parallel_execution_started",
        "parallel_workers",
        workers=args.workers,
        task_count=len(task_names),
    )
    parallel_started = time.perf_counter()
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            name: executor.submit(_run_logged_task, name, source_roots, graph_path)
            for name in task_names
        }
        parallel_results = {}
        for name, future in futures.items():
            parallel_results[name] = future.result()
    parallel_wall_seconds = time.perf_counter() - parallel_started
    _log_event(
        "parallel_execution_completed",
        "parallel_workers",
        elapsed_seconds=round(parallel_wall_seconds, 3),
    )

    serial_hashes = {name: _digest(value) for name, value in serial_results.items()}
    parallel_hashes = {name: _digest(value) for name, value in parallel_results.items()}
    equivalent = serial_hashes == parallel_hashes
    _log_event("output_equivalence_checked", "validation", identical=equivalent)
    if not equivalent:
        mismatches = [
            name for name in serial_hashes
            if serial_hashes[name] != parallel_hashes.get(name)
        ]
        raise SystemExit(
            "Parallel scan output differs from serial reference: " + ", ".join(mismatches)
        )

    speedup = serial_wall_seconds / parallel_wall_seconds if parallel_wall_seconds > 0 else None
    report = {
        "schema_version": 1,
        "experiment": "global_analysis_independent_source_scans",
        "source_roots": source_roots,
        "graph_db": graph_path,
        "worker_count": args.workers,
        "execution": {
            "serial_wall_seconds": round(serial_wall_seconds, 3),
            "serial_stage_seconds": serial_stage_seconds,
            "parallel_wall_seconds": round(parallel_wall_seconds, 3),
            "speedup_ratio": round(speedup, 3) if speedup is not None else None,
            "time_saved_seconds": round(serial_wall_seconds - parallel_wall_seconds, 3),
        },
        "output_equivalence": {
            "identical": equivalent,
            "serial_sha256": serial_hashes,
            "parallel_sha256": parallel_hashes,
        },
        "counts": _counts(parallel_results),
        "runtime_evaluated": False,
        "scope": {
            "parallelized": [
                "source entry-point discovery",
                "individual entry-point body extraction",
                "extended entry-point discovery including field-trigger mapping",
            ],
            "not_parallelized": [
                "candidate catalog construction",
                "final invocation graph aggregation",
                "object coverage aggregation",
                "candidate tracing",
            ],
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

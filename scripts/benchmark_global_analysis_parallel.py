from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

from nav_ai.entrypoint_bodies import discover_entrypoint_bodies
from nav_ai.entrypoint_extended import discover_extended_entrypoints
from nav_ai.entrypoint_intelligence import discover_source_entrypoints


def _open_graph(path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def _run_source_entrypoints(source_roots: list[str]) -> dict[str, Any]:
    return discover_source_entrypoints(source_roots)


def _run_entrypoint_bodies(source_roots: list[str]) -> dict[str, Any]:
    return discover_entrypoint_bodies(source_roots)


def _run_extended_entrypoints(source_roots: list[str], graph_path: str) -> dict[str, Any]:
    graph = _open_graph(graph_path)
    try:
        return discover_extended_entrypoints(source_roots, graph)
    finally:
        graph.close()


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

    serial_results: dict[str, dict[str, Any]] = {}
    serial_stage_seconds: dict[str, float] = {}
    serial_started = time.perf_counter()
    for name, operation in (
        ("source_entrypoints", lambda: _run_source_entrypoints(source_roots)),
        ("entrypoint_bodies", lambda: _run_entrypoint_bodies(source_roots)),
        ("extended_entrypoints", lambda: _run_extended_entrypoints(source_roots, graph_path)),
    ):
        started = time.perf_counter()
        serial_results[name] = operation()
        serial_stage_seconds[name] = round(time.perf_counter() - started, 3)
        print(f"[serial] {name}: {serial_stage_seconds[name]:.3f}s", flush=True)
    serial_wall_seconds = time.perf_counter() - serial_started

    parallel_started = time.perf_counter()
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            "source_entrypoints": executor.submit(_run_source_entrypoints, source_roots),
            "entrypoint_bodies": executor.submit(_run_entrypoint_bodies, source_roots),
            "extended_entrypoints": executor.submit(
                _run_extended_entrypoints, source_roots, graph_path
            ),
        }
        parallel_results = {name: future.result() for name, future in futures.items()}
    parallel_wall_seconds = time.perf_counter() - parallel_started

    serial_hashes = {name: _digest(value) for name, value in serial_results.items()}
    parallel_hashes = {name: _digest(value) for name, value in parallel_results.items()}
    equivalent = serial_hashes == parallel_hashes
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

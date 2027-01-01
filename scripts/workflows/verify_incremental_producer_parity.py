"""Manual-only old-vs-unit NAV producer parity on the same original source/graph.

Never activates a knowledge generation, updates upstream workflow checkpoints,
or uses any paid model. A failure is a real semantic mismatch, not a green
cache-count heuristic. Original source and graph are byte-pinned.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import time
from pathlib import Path
from unittest.mock import patch

from nav_ai.analysis.entrypoint_extended import build_entrypoint_source_catalog
from nav_ai.analysis.global_analysis_parallel import build_parallel_entrypoint_evidence
from scripts import validate_extended_entrypoints as extended


def _sha(path: Path) -> str:
    checksum = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def _canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")).encode("utf-8")


def _compare(reference, incremental, stage: str, mode: str):
    if _canonical(reference) != _canonical(incremental):
        # Avoid exposing confidential original-source evidence in public CI logs.
        raise ValueError(f"{stage} {mode}: original source evidence differs from "
                         "legacy; output hashes do not match")
    return hashlib.sha256(_canonical(reference)).hexdigest()


def _extended(source: Path, graph: Path, cache: Path):
    items, source_objects, procedures, markers, metadata = extended._snapshot(
        source, None, None,
    )
    catalog, queries = build_entrypoint_source_catalog(items)
    def run(mode):
        with patch.dict(os.environ, {"NAV_EXTENDED_UNIT_CACHE": "1" if mode else "0"}):
            started = time.monotonic()
            result, metrics = extended._parallel_extended_extract(
                items, graph, catalog, queries,
                cache / ("unit" if mode else "legacy"),
            )
            return result, round(time.monotonic() - started, 3), metrics
    reference, baseline_seconds, baseline = run(False)
    incremental, cold_seconds, cold = run(True)
    checksum = _compare(reference, incremental, "extended", "cold")
    warmed, warm_seconds, warm = run(True)
    _compare(reference, warmed, "extended", "warm")
    return {
        "source_objects": len(source_objects),
        "source_members": metadata["txt_member_count"],
        "reference_sha256": checksum,
        "reference_seconds": baseline_seconds,
        "unit_cold_seconds": cold_seconds,
        "unit_warm_seconds": warm_seconds,
        "evidence_counts": reference["counts"],
        "equivalence": "exact_canonical_json",
        "cache_identity": "source+graph+catalog+analyzer",
    }


def _global(source: Path, graph_path: Path, cache: Path):
    def run(mode):
        with patch.dict(os.environ, {
            "NAV_GLOBAL_UNIT_CACHE": "1" if mode else "0",
            "NAV_GLOBAL_UNIT_CACHE_DIR": str(cache / "global-unit"),
        }):
            started = time.monotonic()
            with sqlite3.connect(graph_path) as graph:
                graph.row_factory = sqlite3.Row
                result = build_parallel_entrypoint_evidence(
                    graph, [str(source)], progress=lambda _: None,
                )
            return result[:3], result[3], round(time.monotonic() - started, 3)
    reference, original_metrics, reference_seconds = run(False)
    incremental, cold_metrics, cold_seconds = run(True)
    checksum = _compare(reference, incremental, "global", "cold")
    warmed, warm_metrics, warm_seconds = run(True)
    _compare(reference, warmed, "global", "warm")
    return {
        "source_objects": original_metrics["source_objects_split"],
        "reference_sha256": checksum,
        "reference_seconds": reference_seconds,
        "unit_cold_seconds": cold_seconds,
        "unit_warm_seconds": warm_seconds,
        "entrypoint_count": reference[0]["entrypoint_count"],
        "entrypoint_body_count": reference[1]["entry_body_count"],
        "extended_counts": reference[2]["counts"],
        "equivalence": "exact_canonical_json",
        "cache_identity": "source+graph+catalog+analyzer",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("extended", "global"), required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--graph-manifest", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    if not all(p.is_file() for p in
               (args.source, args.graph, args.graph_manifest)):
        raise ValueError("Missing original NAV ZIP, dependency graph or immutable manifest")
    manifest = json.loads(args.graph_manifest.read_text())
    source_digest, graph_digest = _sha(args.source), _sha(args.graph)
    if (manifest.get("source_zip_sha256") != source_digest
            or manifest.get("graph_sha256") != graph_digest):
        raise ValueError("Source/graph SHA mismatch; refuse unverifiable producer parity")
    if manifest.get("schema_version") != 1:
        raise ValueError("Unrecognized graph provenance")
    args.cache_dir.mkdir(parents=True, exist_ok=True)
    result = (_extended(args.source, args.graph, args.cache_dir)
              if args.stage == "extended"
              else _global(args.source, args.graph, args.cache_dir))
    report = {"schema": "nav-original-source-producer-parity-v1",
              "stage": args.stage, "source_sha256": source_digest,
              "graph_sha256": graph_digest, "result": result,
              "semantic_parity": "verified_by_canonical_source_evidence_equality",
              "current_mcp_promoted": False}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
    print("NAV_ORIGINAL_SOURCE_PRODUCER_PARITY_VERIFIED",
          args.stage, result["source_objects"], result["reference_sha256"])


if __name__ == "__main__":
    main()

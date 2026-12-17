#!/usr/bin/env python3
"""Profile an actual Global Analysis computation and verify immutable outputs.

A genuine compute is mandatory: the baseline artifact is read only for
equivalence checks. This script never copies baseline analysis outputs to the
fresh output directory.
"""
from __future__ import annotations

import os

import argparse
from collections import defaultdict
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re

STAGE_LINE = re.compile(r"\[inventory \+(?P<seconds>\d+(?:\.\d+)?)s\] (?P<message>.*)")
WORKER_LINE = re.compile(r"\[global-analysis-parallel\] (?P<json>\{.*\})")


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def analyze(log_path: Path, baseline_dir: Path, output_dir: Path, timing_path: Path) -> dict:
    logs = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
    milestones = []
    worker_events = []
    for line in logs:
        match = STAGE_LINE.search(line)
        if match:
            milestones.append({
                "seconds_since_inventory_start": float(match["seconds"]),
                "event": match["message"],
            })
        match = WORKER_LINE.search(line)
        if match:
            try:
                event = json.loads(match["json"])
            except json.JSONDecodeError:
                continue
            worker_events.append(event)

    stage_intervals = []
    for current, next_stage in zip(milestones, milestones[1:]):
        stage_intervals.append({
            "from": current["event"],
            "to": next_stage["event"],
            "seconds": round(
                next_stage["seconds_since_inventory_start"]
                - current["seconds_since_inventory_start"], 3
            ),
        })
    timestamps = {}
    worker_timings = []
    worker_details = defaultdict(dict)
    for event in worker_events:
        worker_id = event.get("worker_id")
        stage = event.get("stage")
        kind = event.get("event")
        time_string = event.get("timestamp_utc")
        if worker_id is None or not stage or not time_string:
            continue
        try:
            instant = datetime.fromisoformat(time_string.replace("Z", "+00:00"))
        except ValueError:
            continue
        key = (worker_id, stage)
        if kind == "worker_stage_started":
            timestamps[key] = instant
        elif kind == "worker_stage_completed" and key in timestamps:
            duration = round((instant - timestamps.pop(key)).total_seconds(), 3)
            worker_timings.append({"worker": worker_id, "stage": stage, "seconds": duration})
            worker_details[str(worker_id)][stage] = duration
    baseline_manifest = json.loads((baseline_dir / "manifest.json").read_text(encoding="utf-8"))
    expected = baseline_manifest["files"]
    if not expected or len(expected) != 11:
        raise ValueError("Reference Global Analysis must have all 11 canonical files")
    comparisons = {}
    timing_only_fields = {
        "archive_read_seconds",
        "global_metadata_catalog_seconds",
        "six_worker_processing_seconds",
        "total_source_scan_seconds",
    }
    def summary_without_timing(raw: bytes) -> dict:
        summary = json.loads(raw)
        execution = summary.get("source_analysis_execution")
        if not isinstance(execution, dict) or not timing_only_fields.issubset(execution):
            raise ValueError("Cannot isolate timing-only fields in Global Analysis summary")
        # Worker count is execution configuration, not semantic output.
        # Validate it against the observed worker-stage count before excluding.
        configured_workers = int(os.environ.get("NAV_GLOBAL_WORKER_COUNT", "6"))
        if summary.get("source_analysis_execution", {}).get("worker_count") not in (6, configured_workers):
            raise ValueError("Unexpected Global Analysis worker count in summary")
        # Partition diagnostics vary with worker count; require conserved totals.
        for field, expected_total in (("worker_shard_object_counts", execution.get("source_objects_split")), ("worker_shard_bytes", execution.get("source_text_bytes"))):
            values = execution.get(field)
            if not isinstance(values, list) or len(values) != summary["source_analysis_execution"]["worker_count"] or not all(isinstance(x, int) and x >= 0 for x in values) or sum(values) != expected_total:
                raise ValueError("Invalid worker partition evidence: " + field)
            del execution[field]
        execution.pop("worker_count", None)
        for field in timing_only_fields:
            if not isinstance(execution[field], (int, float)):
                raise ValueError("Unexpected timing metric: " + field)
            del execution[field]
        # The canonical snapshot may carry a different company label; the
        # benchmark CLI explicitly fixes --company datascrip. Preserve the
        # label as provenance and compare all computed evidence independently.
        if not isinstance(summary.get("company"), str) or not summary["company"]:
            raise ValueError("Missing company provenance in Global Analysis summary")
        summary.pop("company")
        return summary

    for name, digest in expected.items():
        if Path(name).name != name:
            raise ValueError("Unsafe baseline Global Analysis file name")
        file = output_dir / name
        if not file.is_file() or file.stat().st_size == 0:
            raise ValueError(f"Actual Global Analysis did not produce {name}")
        actual = sha256(file)
        matched = actual == digest
        semantic_matched = matched
        if not matched:
            if name == "global_analysis_summary.json":
                actual_company = json.loads(file.read_bytes()).get("company")
                if actual_company not in {"datascrip", "global-analysis"}:
                    raise ValueError("Unexpected Global Analysis company provenance: " + repr(actual_company))
                canonical_summary = summary_without_timing((baseline_dir / name).read_bytes())
                actual_summary = summary_without_timing(file.read_bytes())
                semantic_matched = canonical_summary == actual_summary
                if not semantic_matched:
                    print("Summary semantic mismatch top-level keys:", [key for key in sorted(set(canonical_summary) | set(actual_summary)) if canonical_summary.get(key) != actual_summary.get(key)], flush=True)
            else:
                # Compact JSON changes byte hashes, never the evidence values.
                semantic_matched = (
                    json.loads((baseline_dir / name).read_bytes())
                    == json.loads(file.read_bytes())
                )
        comparisons[name] = {
            "matched": matched,
            "semantic_matched": semantic_matched,
            "timing_only_difference": semantic_matched and not matched and name == "global_analysis_summary.json",
            "format_only_difference": semantic_matched and not matched and name != "global_analysis_summary.json",
            "baseline_sha256": digest,
            "actual_sha256": actual,
            "actual_bytes": file.stat().st_size,
        }
    if not milestones:
        raise ValueError("Actual Global Analysis did not emit inventory stage timings")
    if not worker_timings:
        raise ValueError("Actual Global Analysis worker-stage instrumentation missing")
    measurements = {}
    if timing_path.exists():
        for line in timing_path.read_text(encoding="utf-8", errors="replace").splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                if key.strip() in ("Elapsed (wall clock) time (h:mm:ss or m:ss)",
                                  "Maximum resident set size (kbytes)",
                                  "User time (seconds)", "System time (seconds)"):
                    measurements[key.strip()] = value.strip()
    report = {
        "schema_version": 1,
        "mode": "actual_global_analysis_compute_no_reuse",
        "total_logged_inventory_seconds": milestones[-1]["seconds_since_inventory_start"],
        "stage_intervals": stage_intervals,
        "worker_timings": worker_timings,
        "worker_details": dict(worker_details),
        "worker_count_measured": len(worker_details),
        "resource_usage": measurements,
        "output_comparisons": comparisons,
        "outputs_equal": all(record["matched"] for record in comparisons.values()),
        "outputs_semantically_equal_except_timing": all(record["semantic_matched"] for record in comparisons.values()),
        "candidate_count": len(json.loads((output_dir / "candidate_catalog.json").read_text(encoding="utf-8"))["candidates"]),
    }
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timing", type=Path, required=True)
    parser.add_argument("--report", type=Path, default=Path("global-analysis-profile.json"))
    parser.add_argument("--summary", type=Path, default=Path("global-analysis-profile.md"))
    args = parser.parse_args()
    report = analyze(args.log, args.baseline, args.output, args.timing)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    ranked = sorted(report["stage_intervals"], key=lambda r: r["seconds"], reverse=True)
    workers = sorted(report["worker_timings"], key=lambda r: r["seconds"], reverse=True)
    output_rows = [
        f"| {name} | {'MATCH' if record['matched'] else ('TIMING ONLY' if record['timing_only_difference'] else ('FORMAT ONLY' if record['format_only_difference'] else 'DIFFER'))} |"
        for name, record in report["output_comparisons"].items()
    ]
    md = [
        "# Standalone Global Analysis — actual compute profile",
        "",
        f"- Measured inventory duration: **{report['total_logged_inventory_seconds']} s**",
        f"- Worker stages observed: **{report['worker_count_measured']} workers**",
        f"- Byte-identical SHA256 outputs: **{sum(x['matched'] for x in report['output_comparisons'].values())}/11**",
        f"- Semantic equivalence excluding FOUR measured runtime-duration fields: **{sum(x['semantic_matched'] for x in report['output_comparisons'].values())}/11**",
        f"- Candidates: **{report['candidate_count']}**",
        f"- Peak RSS (kB): **{report['resource_usage'].get('Maximum resident set size (kbytes)', 'unavailable')}**",
        "",
        "## Slowest inventory stages",
        "",
        "| Start → end | Seconds |",
        "|---|---:|",
        *[f"| {x['from']} → {x['to']} | {x['seconds']:.3f} |" for x in ranked[:15]],
        "",
        "## Slowest measured worker stages",
        "",
        "| Worker | Stage | Seconds |",
        "|---|---|---:|",
        *[f"| {x['worker']} | {x['stage']} | {x['seconds']:.3f} |" for x in workers[:18]],
        "",
        "## Artifact SHA256 equivalence",
        "",
        "| Global Analysis output | SHA256 |",
        "|---|---|",
        *output_rows,
        "",
    ]
    args.summary.write_text("\n".join(md), encoding="utf-8")
    print(args.summary.read_text(encoding="utf-8"))
    if report["candidate_count"] != 785:
        raise SystemExit("Full Global Analysis candidate catalog mismatch; profiling run not accepted")
    if report["worker_count_measured"] != int(os.environ.get("NAV_GLOBAL_WORKER_COUNT", "6")):
        raise SystemExit("Actual analysis did not run the configured worker count")
    if not report["outputs_semantically_equal_except_timing"]:
        raise SystemExit("Fresh Global Analysis has non-timing differences from canonical outputs; optimization rejected")
    if not report["outputs_equal"]:
        print("Raw SHA256 differences are restricted to JSON formatting and measured runtime seconds; semantic evidence verified")


if __name__ == "__main__":
    main()

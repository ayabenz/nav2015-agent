#!/usr/bin/env python3
"""Profile an actual Global Analysis computation and verify immutable outputs.

A genuine compute is mandatory: the baseline artifact is read only for
equivalence checks. This script never copies baseline analysis outputs to the
fresh output directory.
"""
from __future__ import annotations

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
    for name, digest in expected.items():
        if Path(name).name != name:
            raise ValueError("Unsafe baseline Global Analysis file name")
        file = output_dir / name
        if not file.is_file() or file.stat().st_size == 0:
            raise ValueError(f"Actual Global Analysis did not produce {name}")
        actual = sha256(file)
        comparisons[name] = {
            "matched": actual == digest,
            "baseline_sha256": digest,
            "actual_sha256": actual,
            "actual_bytes": file.stat().st_size,
        }
    if not milestones:
        raise ValueError("Actual Global Analysis did not emit inventory stage timings")
    if not worker_timings:
        raise ValueError("Actual six-worker Global Analysis stage instrumentation missing")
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
        f"| {name} | {'MATCH' if record['matched'] else 'DIFFER'} |"
        for name, record in report["output_comparisons"].items()
    ]
    md = [
        "# Standalone Global Analysis — actual compute profile",
        "",
        f"- Measured inventory duration: **{report['total_logged_inventory_seconds']} s**",
        f"- Six-worker stages observed: **{report['worker_count_measured']} workers**",
        f"- Canonical output SHA256 equivalence: **{sum(x['matched'] for x in report['output_comparisons'].values())}/11**",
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
    if report["worker_count_measured"] != 6:
        raise SystemExit("Actual analysis did not run all six worker stages")
    if not report["outputs_equal"]:
        raise SystemExit("Fresh Global Analysis differs from canonical SHA256; investigate before accepting optimization")


if __name__ == "__main__":
    main()

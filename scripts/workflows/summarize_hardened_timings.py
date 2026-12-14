#!/usr/bin/env python3
"""Summarize GitHub Actions Hardened run timings; measurement, not equivalence proof."""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path


def seconds(start: str, end: str) -> float:
    a = datetime.fromisoformat(start.replace("Z", "+00:00"))
    b = datetime.fromisoformat(end.replace("Z", "+00:00"))
    delta = (b - a).total_seconds()
    if a.utcoffset() is None or b.utcoffset() is None:
        raise ValueError("Job timestamps must contain a timezone")
    if delta < 0:
        raise ValueError("Negative job duration")
    return delta


def summarize(jobs: list[dict]) -> dict:
    if not jobs:
        raise ValueError("No jobs supplied")
    phases: dict[str, list[float]] = {}
    failures = []
    run_starts = []
    run_ends = []
    for job in jobs:
        if job.get("status") != "completed" or job.get("conclusion") != "success":
            failures.append(str(job.get("name", "unknown")))
            continue
        start, end = job.get("started_at"), job.get("completed_at")
        if not start or not end:
            raise ValueError("Completed job lacks timing")
        duration = seconds(start, end)
        run_starts.append(datetime.fromisoformat(start.replace("Z", "+00:00")))
        run_ends.append(datetime.fromisoformat(end.replace("Z", "+00:00")))
        name = str(job.get("name", ""))
        phase = "workers" if name.startswith("worker(") else name.split(" ")[0].lower()
        phases.setdefault(phase, []).append(duration)
    return {
        "schema_version": 1,
        "scope": "job_wall_time_only_not_end_to_end_or_output_equivalence",
        "all_jobs_successful": not failures,
        "observed_job_span_seconds": round((max(run_ends) - min(run_starts)).total_seconds(), 3) if not failures and run_starts else None,
        "job_span_is_not_workflow_elapsed": True,
        "unverified_jobs": failures,
        "phases": {k: {"count": len(v), "max_seconds": max(v),
                        "sum_runner_seconds": round(sum(v), 3)}
                   for k, v in sorted(phases.items())},
        "end_to_end_10x_verified": False,
        "output_equivalence_verified": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("jobs_json", type=Path, help="JSON object with jobs list, or a jobs list")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    raw = json.loads(args.jobs_json.read_text())
    result = summarize(raw["jobs"] if isinstance(raw, dict) else raw)
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()

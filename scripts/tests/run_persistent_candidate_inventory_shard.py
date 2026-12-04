#!/usr/bin/env python3
"""Run one persistent candidate-inventory batch in a single nav-intel process."""

import json
import os
import subprocess
import sys
import time
from pathlib import Path


def main() -> int:
    shard = int(os.environ["SHARD_INDEX"])
    offset = int(os.environ["SHARD_OFFSET"])
    limit = int(os.environ["SHARD_LIMIT"])
    candidate_ids = json.loads(os.environ["SHARD_CANDIDATE_IDS"])
    if len(candidate_ids) != limit or not candidate_ids:
        raise SystemExit(
            f"Invalid shard payload: limit={limit}, candidate_ids={len(candidate_ids)}"
        )

    output = Path("candidate-output") / f"shard-{shard:03d}"
    if output.exists():
        import shutil
        shutil.rmtree(output)
    output.mkdir(parents=True)

    command = [
        "nav-intel",
        "--company", "datascrip",
        "inventory",
        "--source-root", os.environ.get(
            "NAV_SOURCE_ROOT", "data/input/datascrip/datascrip.zip"
        ),
        "--offset", str(offset),
        "--limit", str(limit),
        "--max-depth", "2",
        "--max-nodes", "500",
        "--max-interprocedural-depth", "2",
        "--skip-global-analysis",
        "--global-analysis-dir", "global-analysis",
        "--expected-global-fingerprint", os.environ["GLOBAL_FINGERPRINT"],
        "--output-dir", str(output),
    ]

    safe_env = os.environ.copy()
    for name in (
        "ACTIONS_RUNTIME_TOKEN",
        "ACTIONS_RESULTS_URL",
        "ACTIONS_RUNTIME_URL",
    ):
        safe_env.pop(name, None)

    print(
        f"[persistent-worker shard={shard}] START offset={offset} limit={limit} "
        f"candidates={candidate_ids[0]}..{candidate_ids[-1]}",
        flush=True,
    )
    print(
        "[persistent-worker] One nav-intel process will load and reuse the "
        "Global Analysis context and source catalog for this entire batch.",
        flush=True,
    )
    started = time.monotonic()
    completed = subprocess.run(
        command,
        env=safe_env,
        check=False,
    )
    duration = round(time.monotonic() - started, 2)
    if completed.returncode:
        print(
            f"[persistent-worker shard={shard}] FAILED exit={completed.returncode} "
            f"duration_seconds={duration}",
            flush=True,
        )
        return completed.returncode

    progress_path = output / "candidate_progress.json"
    inventory_path = output / "process_inventory.json"
    markdown_path = output / "process_inventory.md"
    for path in (progress_path, inventory_path, markdown_path):
        if not path.is_file():
            raise SystemExit(f"Missing required output: {path}")

    progress = json.loads(progress_path.read_text(encoding="utf-8"))
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    actual_ids = [
        str(item.get("object"))
        for item in inventory.get("mapping", {}).get("candidates", [])
    ]
    if actual_ids != candidate_ids:
        raise SystemExit(
            "Candidate identity/order mismatch: "
            f"expected={candidate_ids}; actual={actual_ids}"
        )
    if progress.get("completed_count") != limit or progress.get("batch_complete") is not True:
        raise SystemExit(
            "Batch incomplete: "
            f"completed={progress.get('completed_count')}; expected={limit}; "
            f"batch_complete={progress.get('batch_complete')}"
        )

    report_dir = output / "objects"
    report_count = len(list(report_dir.glob("*.md"))) if report_dir.is_dir() else 0
    if report_count < limit:
        raise SystemExit(
            f"Expected at least {limit} candidate reports; found {report_count}"
        )

    # Keep the authoritative Global Analysis artifact as the sole copy of
    # company-wide evidence; do not repeat those large sections per shard.
    global_sections = (
        "entrypoints",
        "entrypoint_bodies",
        "entrypoint_call_mapping",
        "extended_entrypoints",
        "entrypoint_traces",
        "object_coverage",
        "invocation_graph",
        "invocation_coverage",
    )
    removed_sizes = {}
    for key in global_sections:
        value = inventory.pop(key, None)
        if value is not None:
            removed_sizes[key] = len(
                json.dumps(value, ensure_ascii=False).encode("utf-8")
            )
    inventory["debug_artifact"] = {
        "kind": "persistent_candidate_inventory_shard",
        "shard": shard,
        "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
        "omitted_global_sections": sorted(removed_sizes),
        "omitted_global_section_bytes": removed_sizes,
        "global_analysis_artifact_is_authoritative_for_omitted_sections": True,
        "candidate_trace_evidence_retained": True,
    }
    inventory_path.write_text(
        json.dumps(inventory, ensure_ascii=False, separators=(",", ":")) + "\\n",
        encoding="utf-8",
    )

    summary = {
        "experiment": "persistent_candidate_inventory_worker_v1",
        "shard": shard,
        "offset": offset,
        "limit": limit,
        "candidate_ids": candidate_ids,
        "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
        "duration_seconds": duration,
        "candidate_reports": report_count,
        "trace_success_count": inventory.get("trace_success_count"),
        "trace_failure_count": inventory.get("trace_failure_count"),
        "candidate_timings": inventory.get("candidate_timings", {}),
        "process_invocations": 1,
        "runtime_evaluated": False,
        "complete": True,
    }
    (output / "_persistent_worker_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"[persistent-worker shard={shard}] COMPLETE candidates={limit} "
        f"reports={report_count} duration_seconds={duration} "
        f"nav_intel_process_invocations=1",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

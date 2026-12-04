#!/usr/bin/env python3
"""Run a persistent shard coordinator with up to six concurrent candidate workers."""

import concurrent.futures
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._-") or "candidate"


def main() -> int:
    shard = int(os.environ["SHARD_INDEX"])
    offset = int(os.environ["SHARD_OFFSET"])
    limit = int(os.environ["SHARD_LIMIT"])
    candidate_ids = [str(value) for value in json.loads(os.environ["SHARD_CANDIDATE_IDS"])]
    if len(candidate_ids) != limit or not candidate_ids:
        raise SystemExit(
            f"Invalid shard payload: limit={limit}, candidate_ids={len(candidate_ids)}"
        )

    output = Path("candidate-output") / f"shard-{shard}"
    if output.exists():
        import shutil
        shutil.rmtree(output)
    candidates_root = output / "candidates"
    candidates_root.mkdir(parents=True, exist_ok=True)

    safe_env = os.environ.copy()
    for name in ("ACTIONS_RUNTIME_TOKEN", "ACTIONS_RESULTS_URL", "ACTIONS_RUNTIME_URL"):
        safe_env.pop(name, None)

    parallelism = min(6, len(candidate_ids))
    print(
        f"[persistent-worker shard={shard}] START candidates={limit} "
        f"parallelism={parallelism} range={candidate_ids[0]}..{candidate_ids[-1]}",
        flush=True,
    )
    print(
        "[persistent-worker] One coordinator reuses the shard plan and verified "
        "Global Analysis; up to six candidate inventory processes run concurrently.",
        flush=True,
    )

    print_lock = threading.Lock()
    started = time.monotonic()

    def run_candidate(position: int, candidate_id: str) -> dict:
        candidate_offset = offset + position - 1
        candidate_dir = candidates_root / f"{position:03d}-{slug(candidate_id)}"
        candidate_dir.mkdir(parents=True, exist_ok=True)
        command = [
            "nav-intel", "--company", "datascrip", "inventory",
            "--source-root", os.environ.get(
                "NAV_SOURCE_ROOT", "data/input/datascrip/datascrip.zip"
            ),
            "--offset", str(candidate_offset), "--limit", "1",
            "--max-depth", "2", "--max-nodes", "500",
            "--max-interprocedural-depth", "2",
            "--skip-global-analysis", "--global-analysis-dir", "global-analysis",
            "--expected-global-fingerprint", os.environ["GLOBAL_FINGERPRINT"],
            "--output-dir", str(candidate_dir),
        ]
        candidate_started = time.monotonic()
        prefix = f"[shard={shard} candidate={position}/{limit} {candidate_id}]"
        with print_lock:
            print(f"{prefix} START offset={candidate_offset}", flush=True)
        process = subprocess.Popen(
            command, env=safe_env, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, bufsize=1,
        )
        assert process.stdout is not None
        for line in process.stdout:
            with print_lock:
                print(f"{prefix} {line.rstrip()}", flush=True)
        return_code = process.wait()
        duration = round(time.monotonic() - candidate_started, 2)
        if return_code:
            return {
                "position": position, "candidate_id": candidate_id,
                "status": "failed", "exit_code": return_code,
                "duration_seconds": duration,
            }

        required = ("candidate_progress.json", "process_inventory.json", "process_inventory.md")
        missing = [name for name in required if not (candidate_dir / name).is_file()]
        if missing:
            return {
                "position": position, "candidate_id": candidate_id,
                "status": "failed", "error": f"missing outputs: {missing}",
                "duration_seconds": duration,
            }

        progress = json.loads((candidate_dir / "candidate_progress.json").read_text(encoding="utf-8"))
        inventory_path = candidate_dir / "process_inventory.json"
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
        actual = [
            str(item.get("object"))
            for item in inventory.get("mapping", {}).get("candidates", [])
        ]
        if actual != [candidate_id]:
            return {
                "position": position, "candidate_id": candidate_id,
                "status": "failed", "error": f"candidate identity mismatch: {actual}",
                "duration_seconds": duration,
            }
        if progress.get("completed_count") != 1 or progress.get("batch_complete") is not True:
            return {
                "position": position, "candidate_id": candidate_id,
                "status": "failed", "error": "candidate progress is incomplete",
                "duration_seconds": duration,
            }

        reports = list((candidate_dir / "objects").rglob("*.md")) if (candidate_dir / "objects").is_dir() else []
        if not reports:
            return {
                "position": position, "candidate_id": candidate_id,
                "status": "failed", "error": "no candidate object report found",
                "duration_seconds": duration,
            }

        global_sections = (
            "entrypoints", "entrypoint_bodies", "entrypoint_call_mapping",
            "extended_entrypoints", "entrypoint_traces", "object_coverage",
            "invocation_graph", "invocation_coverage",
        )
        removed = {}
        for key in global_sections:
            value = inventory.pop(key, None)
            if value is not None:
                removed[key] = len(json.dumps(value, ensure_ascii=False).encode("utf-8"))
        inventory["debug_artifact"] = {
            "kind": "persistent_candidate_inventory_candidate",
            "shard": shard,
            "candidate_id": candidate_id,
            "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
            "omitted_global_sections": sorted(removed),
            "omitted_global_section_bytes": removed,
            "global_analysis_artifact_is_authoritative_for_omitted_sections": True,
            "candidate_trace_evidence_retained": True,
        }
        inventory_path.write_text(
            json.dumps(inventory, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        result = {
            "position": position, "candidate_id": candidate_id,
            "status": "completed", "duration_seconds": duration,
            "report_count": len(reports),
            "trace_status": inventory.get("traces", {}).get(candidate_id, {}).get("status"),
        }
        with print_lock:
            print(
                f"{prefix} COMPLETE duration={duration}s reports={len(reports)}",
                flush=True,
            )
        return result

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=parallelism) as executor:
        futures = {
            executor.submit(run_candidate, position, candidate_id): (position, candidate_id)
            for position, candidate_id in enumerate(candidate_ids, 1)
        }
        for future in concurrent.futures.as_completed(futures):
            position, candidate_id = futures[future]
            try:
                result = future.result()
            except Exception as exc:
                result = {
                    "position": position,
                    "candidate_id": candidate_id,
                    "status": "failed",
                    "error": f"worker exception: {type(exc).__name__}: {exc}",
                }
                with print_lock:
                    print(
                        f"[shard={shard} candidate={position}/{limit} {candidate_id}] "
                        f"WORKER_EXCEPTION {type(exc).__name__}: {exc}",
                        flush=True,
                    )
            results.append(result)

    results.sort(key=lambda item: item["position"])
    failed = [item for item in results if item["status"] != "completed"]
    # Persist an outcome beside every candidate, including partial failures.
    # The workflow uploads the shard artifact even when this worker job fails.
    for item in results:
        candidate_dir = candidates_root / (
            f"{item['position']:03d}-{slug(item['candidate_id'])}"
        )
        candidate_dir.mkdir(parents=True, exist_ok=True)
        status_path = candidate_dir / "_candidate_status.json"
        status_path.write_text(
            json.dumps(item, ensure_ascii=False, indent=2) + "\\n",
            encoding="utf-8",
        )

    duration = round(time.monotonic() - started, 2)
    summary = {
        "experiment": "persistent_candidate_inventory_worker_v2",
        "shard": shard,
        "offset": offset,
        "limit": limit,
        "candidate_ids": candidate_ids,
        "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
        "duration_seconds": duration,
        "parallelism": parallelism,
        "candidate_results": results,
        "trace_success_count": sum(item.get("trace_status") == "generated" for item in results),
        "trace_failure_count": sum(item.get("trace_status") == "unavailable" for item in results),
        "process_invocations": limit,
        "complete": not failed,
    }
    (output / "_persistent_worker_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"[persistent-worker shard={shard}] "
        f"{len(results) - len(failed)}/{limit} candidates completed "
        f"duration_seconds={duration} parallelism={parallelism}",
        flush=True,
    )
    if failed:
        print(json.dumps(failed, ensure_ascii=False, indent=2), flush=True)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Run a persistent shard coordinator with up to ten concurrent candidate workers."""

import concurrent.futures
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path


def cached_candidate_is_valid(
    candidate_dir: Path, candidate_id: str, global_fingerprint: str
) -> tuple[bool, str]:
    status_path = candidate_dir / "_candidate_status.json"
    progress_path = candidate_dir / "candidate_progress.json"
    inventory_path = candidate_dir / "process_inventory.json"
    markdown_path = candidate_dir / "process_inventory.md"
    try:
        if not all(path.is_file() for path in (status_path, progress_path, inventory_path, markdown_path)):
            return False, "candidate cache is missing required output"
        status = json.loads(status_path.read_text(encoding="utf-8"))
        progress = json.loads(progress_path.read_text(encoding="utf-8"))
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
        actual = [
            str(item.get("object"))
            for item in inventory.get("mapping", {}).get("candidates", [])
        ]
        debug = inventory.get("debug_artifact", {})
        reports = list((candidate_dir / "objects").rglob("*.md")) if (candidate_dir / "objects").is_dir() else []
        if status.get("status") != "completed" or status.get("candidate_id") != candidate_id:
            return False, "candidate status is invalid"
        if progress.get("completed_count") != 1 or progress.get("batch_complete") is not True:
            return False, "candidate progress is incomplete"
        if actual != [candidate_id]:
            return False, "candidate inventory identity mismatch"
        if debug.get("global_analysis_fingerprint") != global_fingerprint:
            return False, "candidate Global Analysis fingerprint mismatch"
        if not reports:
            return False, "candidate has no object report"
    except (OSError, ValueError, TypeError, KeyError) as exc:
        return False, f"cache validation error: {type(exc).__name__}: {exc}"
    return True, "candidate outputs verified"


def candidate_cache_key(candidate_id: str) -> str:
    prefix = os.environ["CANDIDATE_CACHE_PREFIX"]
    digest = hashlib.sha256(candidate_id.encode("utf-8")).hexdigest()
    return f"{prefix}-{digest}"


def candidate_cache_operation(operation: str, candidate_dir: Path, key: str) -> str:
    cache_env = os.environ.copy()
    print(
        "[candidate-cache-diagnostic] "
        + json.dumps({
            "operation": operation,
            "key": key,
            "path": str(candidate_dir),
            "ref": cache_env.get("GITHUB_REF"),
            "run_id": cache_env.get("GITHUB_RUN_ID"),
            "cache_url_present": bool(cache_env.get("ACTIONS_CACHE_URL")),
            "runtime_token_present": bool(cache_env.get("ACTIONS_RUNTIME_TOKEN")),
        }, sort_keys=True),
        flush=True,
    )
    try:
        completed = subprocess.run(
            ["node", ".github/cache-client/cache.mjs", operation, str(candidate_dir), key],
            env=cache_env,
            text=True,
            capture_output=True,
            check=True,
        )
    except subprocess.CalledProcessError as exc:
        # Preserve the Node cache client's real failure details in the Actions log.
        # CalledProcessError otherwise hides captured stdout/stderr in the worker warning.
        for stream_name, stream_value in (("stdout", exc.stdout), ("stderr", exc.stderr)):
            if stream_value:
                for line in str(stream_value).splitlines():
                    print(
                        f"[candidate-cache-client {stream_name}] {line}",
                        flush=True,
                    )
        print(
            f"[candidate-cache-client] process_exit_code={exc.returncode}",
            flush=True,
        )
        raise
    if completed.stderr.strip():
        for line in completed.stderr.splitlines():
            print(f"[candidate-cache-client] {line}", flush=True)
    # Forward cache-client diagnostics while parsing only explicit result sentinels.
    sentinels = {"HIT", "MISS", "SAVED_VERIFIED", "EXISTS"}
    output_lines = [line.strip() for line in completed.stdout.splitlines() if line.strip()]
    results = [line for line in output_lines if line in sentinels]
    for line in output_lines:
        if line not in sentinels:
            print(f"[candidate-cache-client] {line}", flush=True)
    if not results:
        return "UNKNOWN"
    return results[-1]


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
    global_fingerprint = os.environ["GLOBAL_FINGERPRINT"]
    source_commit_sha = os.environ["SOURCE_COMMIT_SHA"]
    if output.exists():
        import shutil
        shutil.rmtree(output)
    candidates_root = output / "candidates"
    candidates_root.mkdir(parents=True, exist_ok=True)

    safe_env = os.environ.copy()
    for name in ("ACTIONS_RUNTIME_TOKEN", "ACTIONS_RESULTS_URL", "ACTIONS_RUNTIME_URL"):
        safe_env.pop(name, None)

    parallelism = min(10, len(candidate_ids))
    print(
        f"[persistent-worker shard={shard}] START candidates={limit} "
        f"parallelism={parallelism} range={candidate_ids[0]}..{candidate_ids[-1]}",
        flush=True,
    )
    print(
        "[persistent-worker] One coordinator reuses the shard plan and verified "
        "Global Analysis; up to ten candidate inventory processes run concurrently.",
        flush=True,
    )

    print_lock = threading.Lock()
    started = time.monotonic()

    def run_candidate(position: int, candidate_id: str) -> dict:
        candidate_offset = offset + position - 1
        candidate_dir = candidates_root / f"{position:03d}-{slug(candidate_id)}"
        prefix = f"[shard={shard} candidate={position}/{limit} {candidate_id}]"
        candidate_dir.mkdir(parents=True, exist_ok=True)
        cache_key = candidate_cache_key(candidate_id)
        try:
            cache_result = candidate_cache_operation("restore", candidate_dir, cache_key)
            if cache_result == "HIT":
                valid, reason = cached_candidate_is_valid(
                    candidate_dir, candidate_id, global_fingerprint
                )
                if valid:
                    cached_status = json.loads(
                        (candidate_dir / "_candidate_status.json").read_text(encoding="utf-8")
                    )
                    cached_status["cache_hit"] = True
                    with print_lock:
                        print(f"{prefix} CACHE_HIT verified; skipping inventory process", flush=True)
                    return cached_status
                with print_lock:
                    print(f"{prefix} CACHE_REJECTED reason={reason}; recomputing", flush=True)
            elif cache_result == "MISS":
                with print_lock:
                    print(f"{prefix} CACHE_MISS; executing inventory", flush=True)
            else:
                with print_lock:
                    print(f"{prefix} CACHE_UNKNOWN result={cache_result!r}; recomputing", flush=True)
        except (subprocess.CalledProcessError, OSError) as exc:
            with print_lock:
                print(f"{prefix} CACHE_RESTORE_WARNING {type(exc).__name__}: {exc}", flush=True)
        if candidate_dir.exists():
            import shutil
            shutil.rmtree(candidate_dir)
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
            "global_analysis_fingerprint": global_fingerprint,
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
        # Write and cache this candidate before returning to the shard coordinator.
        (candidate_dir / "_candidate_status.json").write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        try:
            cache_result = candidate_cache_operation("save", candidate_dir, cache_key)
            with print_lock:
                if cache_result == "SAVED_VERIFIED":
                    print(f"{prefix} CACHE_SAVED_AND_IMMEDIATE_RESTORE_VERIFIED", flush=True)
                else:
                    print(f"{prefix} CACHE_{cache_result}", flush=True)
        except (subprocess.CalledProcessError, OSError) as exc:
            with print_lock:
                print(
                    f"{prefix} CACHE_SAVE_WARNING {type(exc).__name__}: {exc}",
                    flush=True,
                )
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
            # Persist each candidate outcome immediately as its worker finishes.
            candidate_dir = candidates_root / f"{position:03d}-{slug(candidate_id)}"
            candidate_dir.mkdir(parents=True, exist_ok=True)
            (candidate_dir / "_candidate_status.json").write_text(
                json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    results.sort(key=lambda item: item["position"])
    failed = [item for item in results if item["status"] != "completed"]
    duration = round(time.monotonic() - started, 2)
    summary = {
        "experiment": "persistent_candidate_inventory_worker_v2",
        "shard": shard,
        "offset": offset,
        "limit": limit,
        "candidate_ids": candidate_ids,
        "global_analysis_fingerprint": global_fingerprint,
        "source_commit_sha": source_commit_sha,
        "duration_seconds": duration,
        "parallelism": parallelism,
        "candidate_results": results,
        "trace_success_count": sum(item.get("trace_status") == "generated" for item in results),
        "trace_failure_count": sum(item.get("trace_status") == "unavailable" for item in results),
        "process_invocations": sum(not item.get("cache_hit", False) for item in results),
        "complete": not failed,
    }
    (output / "_persistent_worker_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"[persistent-worker shard={shard}] "
        f"{len(results) - len(failed)}/{limit} candidates completed "
        f"cache_hits={sum(bool(item.get('cache_hit')) for item in results)} "
        f"duration_seconds={duration} parallelism={parallelism}",
        flush=True,
    )
    if failed:
        print(json.dumps(failed, ensure_ascii=False, indent=2), flush=True)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

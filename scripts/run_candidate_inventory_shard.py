#!/usr/bin/env python3
"""Shard worker for parallel NAV candidate tracing."""

import concurrent.futures
import datetime
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "workflows"))
from inventory_utils import (
    build_candidate_dependency_snapshot,
    candidate_run_policy,
    compute_candidate_semantic_fingerprint,
)

candidates = json.loads(os.environ["SHARD_CANDIDATES"])
total = int(os.environ["SHARD_CANDIDATE_COUNT"])

root = Path("candidate-output")
root.mkdir(parents=True, exist_ok=True)
logs_root = root / "_logs"
logs_root.mkdir(parents=True, exist_ok=True)
print_lock = threading.Lock()
file_lock = threading.Lock()
summary_metrics_lock = threading.Semaphore(2)  # bound large JSON parse memory per shard
mcp_projection_lock = threading.Semaphore(1)  # compress one large SQLite at a time per worker
shutdown_event = threading.Event()
active_process_lock = threading.Lock()
active_processes: set[subprocess.Popen[str]] = set()
active_debug_writers: dict[int, tuple[dict, threading.RLock, object]] = {}


def log(message: str) -> None:
    with print_lock:
        print(message, flush=True)


def terminate_active_processes(signum, frame) -> None:
    if shutdown_event.is_set():
        return
    shutdown_event.set()
    log(f"SHUTDOWN REQUESTED: signal={signum}; bounded_grace_seconds=8")
    with active_process_lock:
        processes = list(active_processes)
        debug_writers = list(active_debug_writers.values())

    for debug_state, debug_lock, write_debug_metadata in debug_writers:
        with debug_lock:
            debug_state["status"] = "cancelled"
            debug_state["phase"] = "terminating_after_signal"
            debug_state["termination_signal"] = signal.Signals(signum).name
            debug_state["finished_at_utc"] = datetime.datetime.now(
                datetime.timezone.utc
            ).isoformat()
        write_debug_metadata()
        metadata_path = Path(debug_state.get("metadata_path", ""))
        if metadata_path.is_file():
            metadata_slug = metadata_path.parent.parent.name
            shutil.copy2(
                metadata_path, logs_root / (metadata_slug + ".debug_metadata.json")
            )

    for process in processes:
        if process.poll() is None:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    deadline = time.monotonic() + 8
    for process in processes:
        try:
            process.wait(timeout=max(0.0, deadline - time.monotonic()))
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    raise SystemExit(128 + signum)


signal.signal(signal.SIGTERM, terminate_active_processes)
signal.signal(signal.SIGINT, terminate_active_processes)


def candidate_slug(candidate_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id).strip("._-") or "nav_process"


if not candidates or len(candidates) != total:
    raise SystemExit(
        f"Invalid shard payload: expected {total} candidates, received {len(candidates)}"
    )


def trace_one(position: int, item: dict) -> dict:
    index = int(item["index"])
    candidate_id = str(item["candidate_id"])
    slug = candidate_slug(candidate_id)
    candidate_dir = root / slug
    candidate_dir.mkdir(parents=True, exist_ok=True)
    output_dir = candidate_dir / "_work"
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)

    execution_config = {
        "max_parallel_workers": 6,
        "shard_candidate_count": total,
        "runner_os": os.environ.get("RUNNER_OS"),
    }
    execution_fingerprint = hashlib.sha256(
        json.dumps(execution_config, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    semantic_fingerprint = compute_candidate_semantic_fingerprint()
    if item.get("resume_checkpoint") is True:
        previous_zip = (
            Path("candidate-results/reused") / slug / f"{slug}.zip"
        )
        if not previous_zip.is_file():
            raise RuntimeError(
                f"validated checkpoint ZIP is missing for depth extension: {candidate_id}"
            )
        checkpoint_member = item.get("checkpoint_file") or f"checkpoints/{slug}.json"
        with zipfile.ZipFile(previous_zip) as previous_archive:
            native_member = f"checkpoints/{slug}.sqlite"
            if checkpoint_member not in previous_archive.namelist() and native_member in previous_archive.namelist():
                checkpoint_member = native_member
            if checkpoint_member not in previous_archive.namelist():
                raise RuntimeError(
                    f"checkpoint {checkpoint_member} is absent from reusable artifact"
                )
            if checkpoint_member.endswith(".sqlite"):
                import tempfile
                from native_candidate_sqlite import read_detail
                with tempfile.TemporaryDirectory() as tmp:
                    restored_path = Path(tmp) / "checkpoint.sqlite"
                    with previous_archive.open(checkpoint_member) as source, restored_path.open("wb") as target:
                        shutil.copyfileobj(source, target, 1024 * 1024)
                    restored_checkpoint = read_detail(restored_path)
            else:
                restored_checkpoint = json.loads(previous_archive.read(checkpoint_member))
        if (
            restored_checkpoint.get("schema_version") != 1
            or restored_checkpoint.get("identity") != semantic_fingerprint
            or restored_checkpoint.get("start") != candidate_id
        ):
            raise RuntimeError(
                f"checkpoint identity/start mismatch for {candidate_id}; refusing unsafe resume"
            )
        checkpoint_dir = output_dir / "checkpoints"
        checkpoint_dir.mkdir(parents=True, exist_ok=True)
        if os.environ.get("NAV_NATIVE_CANDIDATE_SQLITE") == "1":
            from native_candidate_sqlite import write_detail
            write_detail(checkpoint_dir / f"{slug}.sqlite", restored_checkpoint)
        else:
            (checkpoint_dir / f"{slug}.json").write_text(
                json.dumps(restored_checkpoint, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
    requested_max_depth = int(item.get("requested_max_depth", os.environ.get("CANDIDATE_MAX_DEPTH", "2")))
    requested_max_nodes = int(item.get("max_nodes", os.environ.get("CANDIDATE_MAX_NODES", "500")))
    if item.get("require_resume_checkpoint"):
        if (item.get("resume_checkpoint") is not True
                or requested_max_depth != 7 or requested_max_nodes != 2000
                or candidate_id not in {
                    "Codeunit 2", "Codeunit 12", "Codeunit 22",
                    "Codeunit 5704", "Codeunit 5705", "Page 403",
                    "Page 5753", "Page 50205", "Report 121",
                }):
            raise RuntimeError("Refusing non-resumable full retrace under ten-object checkpoint-only extension")
    run_policy = candidate_run_policy(max_depth=requested_max_depth, max_nodes=requested_max_nodes)
    metadata = {
        "candidate_id": candidate_id,
        "candidate_index": index,
        "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
        "source_commit_sha": os.environ["SOURCE_COMMIT_SHA"],
        "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"],
        "fingerprint_contract_version": 3,
        "execution_fingerprint": execution_fingerprint,
        "semantic_fingerprint": semantic_fingerprint,
        "semantic_fingerprint_contract_version": 2,
        "run_policy": run_policy,
    }
    (output_dir / "candidate_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    trace_started = time.monotonic()
    trace_log_path = logs_root / (slug + ".log")
    trace_log_path.write_text("", encoding="utf-8")
    debug_metadata_path = output_dir / "debug_metadata.json"
    debug_lock = threading.RLock()
    debug_state = {
        "metadata_path": str(debug_metadata_path),
        "candidate_id": candidate_id,
        "candidate_index": index,
        "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
        "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"],
        "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "finished_at_utc": None,
        "status": "starting",
        "phase": "wrapper_initialization",
        "elapsed_seconds": 0.0,
        "exit_code": None,
        "termination_signal": None,
        "last_output_at_utc": None,
        "process": {
            "pid": None,
            "process_group": None,
            "started_at_utc": None,
            "finished_at_utc": None,
            "return_code": None,
        },
        "phase_timings_seconds": {},
        "phase_events": [],
    }
    last_phase_tick = trace_started

    def elapsed() -> float:
        return time.monotonic() - trace_started

    def write_debug_metadata() -> None:
        try:
            with debug_lock:
                debug_state["elapsed_seconds"] = round(elapsed(), 2)
                temp = debug_metadata_path.with_suffix(".json.tmp")
                temp.write_text(
                    json.dumps(debug_state, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                temp.replace(debug_metadata_path)
        except Exception as metadata_error:
            log(
                f"[{position}/{total} {candidate_id}] "
                f"DEBUG METADATA WRITE WARNING: {metadata_error}"
            )

    write_debug_metadata()

    def persist_log(message: str) -> None:
        timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
        with file_lock:
            with trace_log_path.open("a", encoding="utf-8") as stream:
                stream.write(f"[{timestamp} +{elapsed():.1f}s] {message}\n")

    def stage(message: str) -> None:
        nonlocal last_phase_tick
        now = time.monotonic()
        timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%S")
        phase = message.split(":", 1)[0].strip().lower().replace(" ", "_")
        with debug_lock:
            previous_phase = debug_state.get("phase", "unknown")
            prev_total = debug_state["phase_timings_seconds"].get(previous_phase, 0.0)
            debug_state["phase_timings_seconds"][previous_phase] = round(
                prev_total + max(0.0, now - last_phase_tick), 3
            )
            debug_state["phase"] = phase
            debug_state["phase_events"].append(
                {
                    "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    "elapsed_seconds": round(now - trace_started, 2),
                    "phase": phase,
                    "message": message[:500],
                }
            )
            last_phase_tick = now
        write_debug_metadata()
        formatted = (
            f"[{position}/{total} {candidate_id}] "
            f"[{timestamp} +{elapsed():.1f}s] {message}"
        )
        persist_log(message)
        log(formatted)

    stage("START candidate tracing")
    command = [
        "nav-intel",
        "--company",
        "datascrip",
        "inventory",
        "--source-root",
        os.environ.get("NAV_SOURCE_ROOT", "data/input/datascrip/datascrip.zip"),
        "--offset",
        str(index),
        "--limit",
        "1",
        "--max-depth",
        str(requested_max_depth),
        "--max-nodes",
        str(requested_max_nodes),
        "--max-interprocedural-depth",
        "2",
        "--skip-global-analysis",
        "--global-analysis-dir",
        "global-analysis",
        "--expected-global-fingerprint",
        os.environ["GLOBAL_FINGERPRINT"],
        "--output-dir",
        str(output_dir),
        "--checkpoint-dir",
        str(output_dir / "checkpoints"),
        "--checkpoint-identity",
        semantic_fingerprint,
    ]
    if os.environ.get('NAV_PROFILE_CODEUNIT80') == '1':
        entrypoint = shutil.which(command[0])
        if not entrypoint:
            raise RuntimeError('nav-intel entrypoint not found')
        command = [sys.executable, '-m', 'cProfile', '-s', 'cumulative', entrypoint, *command[1:]]
    heartbeat_stop = threading.Event()
    heartbeat_thread = None
    try:
        command_env = os.environ.copy()
        # Do not expose the short-lived artifact credential to NAV subprocesses.
        for secret_name in (
            "ACTIONS_RUNTIME_TOKEN",
            "ACTIONS_RESULTS_URL",
            "ACTIONS_RUNTIME_URL",
        ):
            command_env.pop(secret_name, None)

        stage(
            f"TRACE COMMAND START: nav-intel inventory; offset={index} limit=1 "
            f"max_depth={requested_max_depth} max_nodes={requested_max_nodes} max_interprocedural_depth=2"
        )
        idle_timeout = int(os.environ.get("NAV_CANDIDATE_IDLE_TIMEOUT", "900"))
        hard_timeout = int(os.environ.get("NAV_CANDIDATE_TIMEOUT", "3600"))
        if idle_timeout <= 0 or hard_timeout <= 0:
            raise ValueError("candidate timeouts must be positive")
        with active_process_lock:
            if shutdown_event.is_set():
                raise RuntimeError("shutdown requested before candidate process start")
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=command_env,
                start_new_session=True,
            )
            active_processes.add(process)
            active_debug_writers[process.pid] = (
                debug_state,
                debug_lock,
                write_debug_metadata,
            )

        with debug_lock:
            if not shutdown_event.is_set():
                debug_state["status"] = "running"
            debug_state["process"].update(
                {
                    "pid": process.pid,
                    "process_group": process.pid,
                    "started_at_utc": datetime.datetime.now(
                        datetime.timezone.utc
                    ).isoformat(),
                }
            )
        write_debug_metadata()

        last_output = time.monotonic()
        process_started = last_output
        watchdog_reason = []

        def heartbeat() -> None:
            while not heartbeat_stop.wait(min(30, idle_timeout, hard_timeout)):
                now = time.monotonic()
                idle = now - last_output
                runtime = now - process_started
                if idle >= idle_timeout or runtime >= hard_timeout:
                    reason = f"candidate watchdog: idle={idle:.0f}s runtime={runtime:.0f}s"
                    watchdog_reason.append(reason)
                    try:
                        os.killpg(process.pid, signal.SIGTERM)
                    except ProcessLookupError:
                        return
                    time.sleep(8)
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    return
                log(f"[{position}/{total} {candidate_id}] HEARTBEAT: runtime={runtime:.0f}s idle={idle:.0f}s")

        heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
        heartbeat_thread.start()
        try:
            if process.stdout is not None:
                for line in process.stdout:
                    last_output = time.monotonic()
                    with debug_lock:
                        debug_state["last_output_at_utc"] = datetime.datetime.now(
                            datetime.timezone.utc
                        ).isoformat()
                    cleaned = re.sub(
                        r"(tracing candidate\s+)1/1(:)",
                        rf"\g<1>{position}/{total}\g<2>",
                        line,
                        count=1,
                        flags=re.IGNORECASE,
                    ).rstrip("\r\n")
                    timestamp = datetime.datetime.now(
                        datetime.timezone.utc
                    ).strftime("%H:%M:%S")
                    persist_log("NAV-INTEL: " + cleaned)
                    with print_lock:
                        print(
                            f"[{position}/{total} {candidate_id}] "
                            f"[{timestamp} +{elapsed():.1f}s] NAV-INTEL: {cleaned}",
                            flush=True,
                        )
            return_code = process.wait()
            tracing_seconds = round(time.monotonic() - process_started, 3)
            with debug_lock:
                debug_state["process"].update(
                    {
                        "finished_at_utc": datetime.datetime.now(
                            datetime.timezone.utc
                        ).isoformat(),
                        "return_code": return_code,
                    }
                )
                debug_state["exit_code"] = return_code
                if not shutdown_event.is_set():
                    debug_state["status"] = (
                        "process_succeeded" if return_code == 0 else "process_failed"
                    )
            write_debug_metadata()
        finally:
            heartbeat_stop.set()
            if heartbeat_thread:
                heartbeat_thread.join(timeout=10)
            if process.stdout is not None:
                process.stdout.close()
            with active_process_lock:
                active_processes.discard(process)
                active_debug_writers.pop(process.pid, None)

        if watchdog_reason:
            raise TimeoutError(watchdog_reason[0])
        if return_code != 0:
            stage(f"TRACE COMMAND FAILED: nav-intel exit_code={return_code}")
            raise subprocess.CalledProcessError(return_code, command)
        stage("TRACE COMMAND FINISHED successfully")
        stage("VALIDATION START: checking required inventory files")

        for name in (
            "candidate_progress.json",
            "process_inventory.json",
            "process_inventory.md",
        ):
            if not (output_dir / name).is_file():
                raise RuntimeError(f"missing {name}")

        data = json.loads(
            (output_dir / "process_inventory.json").read_text(encoding="utf-8")
        )
        found = data.get("mapping", {}).get("candidates", [])
        if len(found) != 1 or str(found[0].get("object")) != candidate_id:
            raise RuntimeError("candidate identity mismatch")
        progress = json.loads(
            (output_dir / "candidate_progress.json").read_text(encoding="utf-8")
        )
        if (
            progress.get("completed_count") != 1
            or progress.get("batch_complete") is not True
        ):
            raise RuntimeError("trace incomplete")

        object_report_dir = output_dir / "objects"
        object_reports = (
            [path for path in object_report_dir.rglob("*.md") if path.is_file()]
            if object_report_dir.is_dir()
            else []
        )
        trace = data.get("traces", {}).get(candidate_id, {})
        if trace != progress.get("traces", {}).get(candidate_id):
            raise RuntimeError("inventory/progress trace mismatch")
        if trace.get("analysis_kind") == "call_graph" and trace.get("status") == "generated":
            checkpoint_path = output_dir / "checkpoints" / f"{slug}.json"
            if checkpoint_path.with_suffix(".sqlite").is_file():
                checkpoint_path = checkpoint_path.with_suffix(".sqlite")
            if not checkpoint_path.is_file():
                raise RuntimeError("generated CALL trace missing checkpoint")
            if checkpoint_path.suffix == ".sqlite":
                from native_candidate_sqlite import read_detail
                saved_checkpoint = read_detail(checkpoint_path)
            else:
                saved_checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            if (saved_checkpoint.get("identity") != semantic_fingerprint
                    or saved_checkpoint.get("start") != candidate_id
                    or saved_checkpoint.get("requested_max_depth") != requested_max_depth
                    or saved_checkpoint.get("node_budget") != requested_max_nodes):
                raise RuntimeError("generated checkpoint identity or policy mismatch")
        if item.get("require_resume_checkpoint") and trace.get("analysis_kind") != "call_graph":
            raise RuntimeError("Checkpoint-only extension unexpectedly changed trace analysis kind")
        if item.get("resume_checkpoint") is True and trace.get("resumed_from_depth") is None:
            raise RuntimeError("scheduled checkpoint resume did not occur")
        trace_failure = data.get("trace_failures", {}).get(candidate_id, {})
        trace_error = (
            str(trace.get("error") or trace_failure.get("error") or "")
            .replace("\\r", " ")
            .replace("\n", " ")
            .strip()
        )
        stage(
            f"TRACE RESULT: candidate={candidate_id} "
            f"status={trace.get('status', 'unknown')} "
            f"analysis_kind={trace.get('analysis_kind', 'unknown')} "
            f"error={trace_error or 'none'}"
        )
        if not object_reports and trace.get("status") == "unavailable":
            object_report_dir.mkdir(parents=True, exist_ok=True)
            candidate = found[0]
            failure = data.get("trace_failures", {}).get(candidate_id, {})
            reason = (
                str(
                    trace.get("error")
                    or failure.get("error")
                    or (
                        "The immutable source revision did not provide "
                        "a detailed trace error."
                    )
                )
                .replace("\r", " ")
                .replace("\n", " ")
                .strip()
            )
            report_name = slug + ".md"
            report_path = object_report_dir / report_name
            report_path.write_text(
                "\n".join(
                    [
                        f"# NAV Candidate Evidence Unavailable: {candidate_id}",
                        "",
                        "> This candidate is retained for auditability. "
                        "No business process or runtime behavior is inferred.",
                        "",
                        "## Candidate",
                        "",
                        f"- Object: {candidate_id}",
                        f"- Name: {candidate.get('name') or 'unknown'}",
                        f"- Origin: {candidate.get('origin') or 'unknown'}",
                        f"- Indexed procedures: {candidate.get('procedure_count', 0)}",
                        "- Reachable procedures: "
                        f"{candidate.get('reachable_procedure_count', 0)}",
                        "- Trace status: unavailable",
                        "",
                        "## Reason",
                        "",
                        reason,
                        "",
                        "## Interpretation",
                        "",
                        "- No usable object-level trace report was produced by the "
                        "source revision used for this run.",
                        "- This is an analysis gap, not proof that the object is unused.",
                        "- Review source exports, entry-point metadata, and indexing "
                        "coverage before drawing business-process conclusions.",
                        "",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            (object_report_dir / (slug + ".json")).write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "analysis_kind": "unavailable",
                        "status": "unavailable",
                        "candidate": candidate,
                        "reason": reason,
                        "trace": trace,
                        "trace_failure": failure,
                        "semantics": {
                            "runtime_invoked": False,
                            "runtime_executed": False,
                            "business_process_inferred": False,
                        },
                    },
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            object_reports = [report_path]
            stage(
                "VALIDATION: synthesized explicit unavailable-evidence report for "
                + candidate_id
            )

        if not object_reports:
            raise RuntimeError(
                "missing object report for a non-unavailable trace; "
                "expected at least one objects/*.md"
            )
        stage(
            f"VALIDATION: required files present; object reports={len(object_reports)}; "
            f"trace_status={trace.get('status', 'unknown')}"
        )
        stage("VALIDATION COMPLETE: candidate identity and progress confirmed")

        stage("OUTPUT COMPACTION START: removing duplicated Global Analysis sections")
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
        compact = dict(data)
        removed_sizes = {}
        for key in global_sections:
            value = compact.pop(key, None)
            if value is not None:
                removed_sizes[key] = len(
                    json.dumps(value, ensure_ascii=False).encode("utf-8")
                )
        compact["debug_artifact"] = {
            "kind": "candidate_inventory",
            "candidate_id": candidate_id,
            "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
            "omitted_global_sections": sorted(removed_sizes),
            "omitted_global_section_bytes": removed_sizes,
            "global_analysis_artifact_is_authoritative_for_omitted_sections": True,
            "candidate_trace_evidence_retained": True,
        }
        inventory_path = output_dir / "process_inventory.json"
        inventory_path.write_text(
            json.dumps(compact, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        stage(
            f"OUTPUT COMPACTION COMPLETE: removed_sections={len(removed_sizes)}; "
            f"removed_bytes={sum(removed_sizes.values())}; "
            f"remaining_bytes={inventory_path.stat().st_size}"
        )

        with debug_lock:
            if not shutdown_event.is_set():
                debug_state["status"] = "completed"
                debug_state["phase"] = "output_validated"
                debug_state["finished_at_utc"] = datetime.datetime.now(
                    datetime.timezone.utc
                ).isoformat()
            debug_state["elapsed_seconds"] = round(elapsed(), 2)
        write_debug_metadata()

        candidate_trace = data.get("traces", {}).get(candidate_id, {})
        if candidate_trace.get("analysis_kind") != "call_graph":
            for suffix in (".json", ".sqlite"):
                (output_dir / "checkpoints" / (slug + suffix)).unlink(missing_ok=True)
        if os.environ.get("NAV_NATIVE_CANDIDATE_SQLITE", "1") == "1":
            # Convert only if the analyzer did not already produce native SQLite.
            # Stream JSON one member at a time; preserve original JSON in the
            # immutable candidate ZIP for existing checksum/recovery consumers.
            from native_candidate_sqlite import write_detail_from_json
            object_json = output_dir / "objects" / (slug + ".json")
            object_sqlite = object_json.with_suffix(".sqlite")
            if object_json.is_file() and not object_sqlite.is_file():
                stage("NATIVE OBJECT SQLITE START: bounded-memory streaming conversion")
                write_detail_from_json(object_sqlite, object_json)
                stage(f"NATIVE OBJECT SQLITE COMPLETE: bytes={object_sqlite.stat().st_size}")
            if candidate_trace.get("analysis_kind") == "call_graph" and not object_sqlite.is_file():
                raise RuntimeError("Native SQLite is mandatory for call-graph candidate")
            checkpoint_json = output_dir / "checkpoints" / (slug + ".json")
            checkpoint_sqlite = checkpoint_json.with_suffix(".sqlite")
            if checkpoint_json.is_file() and not checkpoint_sqlite.is_file():
                stage("NATIVE CHECKPOINT SQLITE START: bounded-memory streaming conversion")
                write_detail_from_json(checkpoint_sqlite, checkpoint_json)
                stage(f"NATIVE CHECKPOINT SQLITE COMPLETE: bytes={checkpoint_sqlite.stat().st_size}")
        # Metrics are derived from the exact output that will be packaged.
        # Running under a bounded semaphore avoids concurrent large detail parses.
        from build_candidate_inventory_summary import calculate_worker_summary_metrics
        with summary_metrics_lock:
            summary_metrics = calculate_worker_summary_metrics(
                candidate_id, candidate_trace, output_dir / "objects" / (slug + ".json")
            )
        stage("SUMMARY METRICS COMPLETE: values available in SHA-bound worker receipt")
        stage("PACKAGING START: creating candidate ZIP")
        zip_path = candidate_dir / f"{slug}.zip"
        if zip_path.exists():
            zip_path.unlink()
        with zipfile.ZipFile(
            zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
        ) as archive:
            for file_path in sorted(output_dir.rglob("*")):
                if file_path.is_file():
                    archive.write(file_path, file_path.relative_to(output_dir).as_posix())
        if not zipfile.is_zipfile(zip_path):
            raise RuntimeError("failed to create valid ZIP")
        with zipfile.ZipFile(zip_path) as candidate_archive:
            packaged_names = candidate_archive.namelist()
            if not any(
                name.startswith("objects/") and name.endswith(".md")
                for name in packaged_names
            ):
                raise RuntimeError("candidate ZIP is missing its object report")

        stage(f"PACKAGING COMPLETE: ZIP created; bytes={zip_path.stat().st_size}")
        native_internal_enabled = os.environ.get("NAV_NATIVE_CANDIDATE_SQLITE", "1") == "1"
        if native_internal_enabled:
            internal_dir = candidate_dir / "native-internal"
            internal_path = internal_dir / (slug + ".sqlite")
            stage("INTERNAL NATIVE SQLITE START: immutable full-fidelity candidate reference")
            command_internal = [
                sys.executable, "scripts/workflows/project_worker_candidate_internal.py",
                "--source-dir", str(output_dir),
                "--candidate", candidate_id,
                "--destination", str(internal_path),
            ]
            if candidate_trace.get("analysis_kind") != "call_graph":
                command_internal.append("--allow-json-for-non-graph")
            internal_result = subprocess.run(
                command_internal, check=False, text=True,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=900,
            )
            for projection_line in internal_result.stdout.splitlines():
                log(f"[{position}/{total} {candidate_id}] {projection_line}")
            if internal_result.returncode:
                raise RuntimeError(f"Internal native SQLite projection failed with code {internal_result.returncode}")
            internal_receipt = json.loads(
                internal_path.with_suffix(".receipt.json").read_text(encoding="utf-8")
            )
            stage(f"INTERNAL NATIVE SQLITE COMPLETE: bytes={internal_receipt['sqlite_bytes']} "
                  f"sha256={internal_receipt['sqlite_sha256']}")
        native_mcp_enabled = os.environ.get("NAV_WORKER_MCP_PROJECTION") == "1"
        if native_mcp_enabled:
            # Project MCP-only evidence from the already produced worker object.
            # Keep it outside output_dir: original candidate ZIP remains immutable.
            native_mcp_dir = candidate_dir / "native-mcp"
            native_mcp_path = native_mcp_dir / (slug + ".sqlite")
            stage("MCP PROJECTION START: worker-local lossless SQLite v2")
            with mcp_projection_lock:
                projection = subprocess.run(
                    [
                        sys.executable,
                        "scripts/workflows/project_worker_candidate_mcp.py",
                        "--source-dir", str(output_dir),
                        "--candidate", candidate_id,
                        "--destination", str(native_mcp_path),
                    ],
                    check=False, text=True, stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT, timeout=900,
                )
            for projection_line in projection.stdout.splitlines():
                log(f"[{position}/{total} {candidate_id}] {projection_line}")
            if projection.returncode != 0:
                raise RuntimeError(f"MCP projection failed with code {projection.returncode}")
            native_mcp_receipt = json.loads(
                native_mcp_path.with_suffix(".receipt.json").read_text(encoding="utf-8")
            )
            stage(f"MCP PROJECTION COMPLETE: bytes={native_mcp_receipt['detail_bytes']} "
                  f"sha256={native_mcp_receipt['detail_sha256']}")

        artifact_name = f"candidate-result-{slug}"
        manifest_name = f"candidate-manifest-{slug}"
        uploaded_size = zip_path.stat().st_size
        zip_sha256 = hashlib.sha256(zip_path.read_bytes()).hexdigest()
        required_files = [
            "candidate_metadata.json",
            "candidate_progress.json",
            "process_inventory.json",
            "process_inventory.md",
        ]
        checkpoint_root = output_dir / "checkpoints"
        checkpoint_files = (
            sorted(
                path.relative_to(output_dir).as_posix()
                for path in checkpoint_root.rglob("*")
                if path.suffix in (".json", ".sqlite")
                if path.is_file()
            )
            if checkpoint_root.is_dir() else []
        )
        required_files.extend(checkpoint_files)
        if debug_metadata_path.is_file():
            required_files.append("debug_metadata.json")

        stage(f"UPLOAD START: {artifact_name}")
        zip_upload = subprocess.run(
            [
                "node",
                "upload_candidate_artifact.mjs",
                artifact_name,
                str(zip_path.resolve()),
            ],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=os.environ.copy(),
            timeout=600,
        )
        for upload_line in zip_upload.stdout.splitlines():
            log(f"[{position}/{total} {candidate_id}] {upload_line}")
        if zip_upload.returncode != 0:
            raise RuntimeError(
                f"ZIP artifact upload failed with code {zip_upload.returncode}"
            )
        uploaded_record = next(
            (
                json.loads(line.split("ARTIFACT_UPLOADED", 1)[1].strip())
                for line in zip_upload.stdout.splitlines()
                if "ARTIFACT_UPLOADED" in line
            ),
            None,
        )
        if not uploaded_record or not uploaded_record.get("id"):
            raise RuntimeError("ZIP upload succeeded but did not return an artifact ID")
        stage(
            f"UPLOAD COMPLETE: {artifact_name} "
            f"artifact_id={uploaded_record.get('id')} "
            f"bytes={uploaded_size} sha256={zip_sha256}"
        )

        if native_internal_enabled:
            internal_artifact_name = f"nav-internal-candidate-references-{slug}"
            stage(f"INTERNAL UPLOAD START: {internal_artifact_name}")
            internal_upload = subprocess.run(
                ["node", "upload_candidate_artifact.mjs",
                 internal_artifact_name, str(internal_path.resolve())],
                check=False, text=True, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, env=os.environ.copy(), timeout=600,
            )
            for upload_line in internal_upload.stdout.splitlines():
                log(f"[{position}/{total} {candidate_id}] {upload_line}")
            if internal_upload.returncode:
                raise RuntimeError(f"Internal native SQLite upload failed with code {internal_upload.returncode}")
            internal_uploaded = next((
                json.loads(line.split("ARTIFACT_UPLOADED", 1)[1].strip())
                for line in internal_upload.stdout.splitlines()
                if "ARTIFACT_UPLOADED" in line
            ), None)
            if not internal_uploaded or not internal_uploaded.get("id"):
                raise RuntimeError("Internal native SQLite upload returned no artifact ID")
            stage(f"INTERNAL UPLOAD COMPLETE: {internal_artifact_name} artifact_id={internal_uploaded['id']}")

        if native_mcp_enabled:
            # Publish per-candidate MCP evidence independently from internal ZIP.
            # The aggregate must verify this digest against its own manifest before promotion.
            mcp_artifact_name = f"nav-mcp-candidate-evidence-{slug}"
            stage(f"MCP UPLOAD START: {mcp_artifact_name}")
            mcp_upload = subprocess.run(
                ["node", "upload_candidate_artifact.mjs",
                 mcp_artifact_name, str(native_mcp_path.resolve())],
                check=False, text=True, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, env=os.environ.copy(), timeout=600,
            )
            for upload_line in mcp_upload.stdout.splitlines():
                log(f"[{position}/{total} {candidate_id}] {upload_line}")
            if mcp_upload.returncode != 0:
                raise RuntimeError(f"MCP evidence upload failed with code {mcp_upload.returncode}")
            mcp_uploaded = next((
                json.loads(line.split("ARTIFACT_UPLOADED", 1)[1].strip())
                for line in mcp_upload.stdout.splitlines()
                if "ARTIFACT_UPLOADED" in line
            ), None)
            if not mcp_uploaded or not mcp_uploaded.get("id"):
                raise RuntimeError("MCP evidence upload returned no artifact ID")
            stage(f"MCP UPLOAD COMPLETE: {mcp_artifact_name} artifact_id={mcp_uploaded['id']}")

        stage(f"MANIFEST BUILD START: {manifest_name}")
        checkpoint_path = output_dir / "checkpoints" / (slug + ".json")
        if checkpoint_path.with_suffix(".sqlite").is_file():
            checkpoint_path = checkpoint_path.with_suffix(".sqlite")
        if checkpoint_path.suffix == ".sqlite":
            from native_candidate_sqlite import read_detail
            checkpoint_summary = read_detail(checkpoint_path)
        else:
            checkpoint_summary = json.loads(checkpoint_path.read_text(encoding="utf-8")) if checkpoint_path.is_file() else None
        candidate_trace = data.get("traces", {}).get(candidate_id, {})
        dependency_snapshot = build_candidate_dependency_snapshot(candidate_trace, candidate_id)
        manifest = {
            "schema_version": 1,
            "status": "completed",
            "candidate_id": candidate_id,
            "candidate_index": index,
            "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
            "source_commit_sha": os.environ["SOURCE_COMMIT_SHA"],
            "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"],
            "fingerprint_contract_version": 2,
            "execution_fingerprint": execution_fingerprint,
            "semantic_fingerprint": semantic_fingerprint,
            "semantic_fingerprint_contract_version": 2,
            "dependency_snapshot": dependency_snapshot,
            "run_policy": run_policy,
            "completed_depth": candidate_trace.get("completed_depth"),
            "trace_truncated": candidate_trace.get("truncated"),
            "checkpoint_schema_version": (
                checkpoint_summary.get("schema_version")
                if isinstance(checkpoint_summary, dict) else None
            ),
            "checkpoint_file": (
                checkpoint_path.relative_to(output_dir).as_posix() if checkpoint_summary is not None else None
            ),
            "visited_node_count": candidate_trace.get("visited_node_count"),
            "zip_artifact_name": artifact_name,
            "zip_artifact_id": int(uploaded_record["id"]),
            "zip_file_name": zip_path.name,
            "zip_size_bytes": uploaded_size,
            "zip_sha256": zip_sha256,
            "required_files": required_files,
            "object_reports": sorted(
                path.relative_to(output_dir).as_posix() for path in object_reports
            ),
            "completed_count": 1,
            "batch_complete": True,
        }
        if native_internal_enabled:
            manifest.update({
                "internal_projection_version": 1,
                "internal_artifact_name": internal_artifact_name,
                "internal_artifact_id": int(internal_uploaded["id"]),
                "internal_sqlite_sha256": internal_receipt["sqlite_sha256"],
                "internal_sqlite_bytes": internal_receipt["sqlite_bytes"],
                "internal_source_kind": internal_receipt["source_kind"],
                "internal_sqlite_schema_version": internal_receipt["sqlite_schema_version"],
            })
        if native_mcp_enabled:
            manifest.update({
                "mcp_analysis_kind": candidate_trace.get("analysis_kind"),
                "mcp_trace_status": candidate_trace.get("status"),
                "mcp_has_structural_extra": (
                (output_dir / "objects" / (slug + ".sqlite")).is_file()
                and (output_dir / "objects" / (slug + ".json")).is_file()
                ),
                "mcp_projection_version": 2,
                "mcp_evidence_artifact_name": mcp_artifact_name,
                "mcp_evidence_artifact_id": int(mcp_uploaded["id"]),
                "mcp_evidence_sha256": native_mcp_receipt["detail_sha256"],
                "mcp_evidence_bytes": native_mcp_receipt["detail_bytes"],
            })
        manifest_path = candidate_dir / "candidate-manifest.json"
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        stage(
            f"MANIFEST BUILD COMPLETE: {manifest_path.name} "
            f"bytes={manifest_path.stat().st_size}"
        )

        stage(f"MANIFEST UPLOAD START: {manifest_name}")
        manifest_upload = subprocess.run(
            [
                "node",
                "upload_candidate_artifact.mjs",
                manifest_name,
                str(manifest_path.resolve()),
            ],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=os.environ.copy(),
            timeout=600,
        )
        for upload_line in manifest_upload.stdout.splitlines():
            log(f"[{position}/{total} {candidate_id}] {upload_line}")
        if manifest_upload.returncode != 0:
            raise RuntimeError(
                f"manifest artifact upload failed with code {manifest_upload.returncode}"
            )
        uploaded_manifest = next((
            json.loads(line.split("ARTIFACT_UPLOADED", 1)[1].strip())
            for line in manifest_upload.stdout.splitlines()
            if "ARTIFACT_UPLOADED" in line
        ), None)
        if not uploaded_manifest or not uploaded_manifest.get("id"):
            raise RuntimeError("Manifest artifact upload returned no artifact ID")
        stage(f"MANIFEST UPLOAD COMPLETE: {manifest_name}")

        stage("CLEANUP START: removing temporary files")
        shutil.rmtree(output_dir)
        if native_mcp_enabled:
            shutil.rmtree(native_mcp_dir, ignore_errors=True)
        if native_internal_enabled:
            shutil.rmtree(internal_dir, ignore_errors=True)
        zip_path.unlink(missing_ok=True)
        try:
            candidate_dir.rmdir()
        except OSError:
            pass
        stage("CLEANUP COMPLETE")
        log(
            f"[{position}/{total}] COMPLETED {candidate_id}; "
            f"uploaded {artifact_name} ({uploaded_size} bytes) and {manifest_name}; "
            "local files cleaned"
        )
        return {
            "candidate_id": candidate_id,
            "status": "completed",
            "artifact_name": artifact_name,
            # Small immutable reuse proof; Aggregate consumes per-shard summaries,
            # never the full dependency_snapshot or candidate manifest bodies.
            "summary_metrics": summary_metrics,
            "tracing_seconds": tracing_seconds,
            "manifest_index_entry": {
                "candidate_id": candidate_id,
                "manifest_artifact_id": int(uploaded_manifest["id"]),
                "manifest_artifact_name": manifest_name,
                "result_artifact_id": int(uploaded_record["id"]),
                "result_artifact_name": artifact_name,
                "zip_size_bytes": uploaded_size,
                "zip_sha256": zip_sha256,
                "legacy_analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"],
                "semantic_fingerprint": semantic_fingerprint,
                "legacy_completed_only": False,
                "source_commit_sha": os.environ["SOURCE_COMMIT_SHA"],
                "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
                "source_compatibility_proof": None,
                "completed_depth": manifest["completed_depth"],
                "trace_truncated": manifest["trace_truncated"],
                "checkpoint_schema_version": manifest["checkpoint_schema_version"],
                "checkpoint_file": manifest["checkpoint_file"],
                "visited_node_count": manifest["visited_node_count"],
                "run_policy": run_policy,
                "dependency_snapshot": None,
                **({
                    "internal_projection_version": 1,
                    "internal_artifact_name": internal_artifact_name,
                    "internal_artifact_id": int(internal_uploaded["id"]),
                    "internal_sqlite_sha256": internal_receipt["sqlite_sha256"],
                    "internal_sqlite_bytes": internal_receipt["sqlite_bytes"],
                    "internal_source_kind": internal_receipt["source_kind"],
                } if native_internal_enabled else {}),
                **({
                    "mcp_projection_version": 2,
                    "mcp_evidence_artifact_name": mcp_artifact_name,
                    "mcp_evidence_artifact_id": int(mcp_uploaded["id"]),
                    "mcp_evidence_sha256": native_mcp_receipt["detail_sha256"],
                    "mcp_evidence_bytes": native_mcp_receipt["detail_bytes"],
                } if native_mcp_enabled else {}),
            },
        }
    except Exception as exc:
        heartbeat_stop.set()
        if heartbeat_thread:
            heartbeat_thread.join(timeout=2)
        with debug_lock:
            if not shutdown_event.is_set():
                debug_state["status"] = "failed"
                debug_state["phase"] = "failed"
                debug_state["finished_at_utc"] = datetime.datetime.now(
                    datetime.timezone.utc
                ).isoformat()
            debug_state["error"] = f"{type(exc).__name__}: {exc}"
            debug_state["exit_code"] = debug_state.get("exit_code")
            debug_state["elapsed_seconds"] = round(elapsed(), 2)
        write_debug_metadata()
        if debug_metadata_path.is_file():
            shutil.copy2(
                debug_metadata_path, logs_root / (slug + ".debug_metadata.json")
            )
        stage(f"FAILED: {type(exc).__name__}: {exc}")
        with (logs_root / (slug + ".error.txt")).open("w", encoding="utf-8") as stream:
            stream.write(f"{type(exc).__name__}: {exc}\n")
        shutil.rmtree(output_dir, ignore_errors=True)
        log(
            f"[{position}/{total}] FAILED    {candidate_id}: "
            f"{type(exc).__name__}: {exc}"
        )
        return {
            "candidate_id": candidate_id,
            "status": "failed",
            "error": f"{type(exc).__name__}: {exc}",
        }


priority_candidate_id = os.environ.get("SHARD_PRIORITY_CANDIDATE", "").strip()
ids = [item["candidate_id"] for item in candidates]
if len(ids) != total or len(set(ids)) != total:
    raise SystemExit("Invalid or duplicated worker candidate assignment")
if priority_candidate_id:
    if priority_candidate_id not in ("Codeunit 80", "Codeunit 90") or ids != [priority_candidate_id]:
        raise SystemExit("CU80/CU90 worker must contain exactly its dedicated candidate")
elif len(candidates) > 25:
    raise SystemExit("Ordinary worker exceeded 25 candidates")
parallelism = min(6, total)
log(f"Shard {os.environ['SHARD_INDEX']}: {total} candidates; "
    f"priority={priority_candidate_id or 'none'}; parallelism={parallelism}")
with concurrent.futures.ThreadPoolExecutor(max_workers=parallelism) as executor:
    futures = {
        executor.submit(trace_one, position, item): (position, str(item["candidate_id"]))
        for position, item in enumerate(candidates, 1)
    }
    results = [future.result() for future in concurrent.futures.as_completed(futures)]

results.sort(
    key=lambda item: next(
        (
            i
            for i, candidate in enumerate(candidates, 1)
            if str(candidate["candidate_id"]) == item["candidate_id"]
        ),
        0,
    )
)
failed = [item for item in results if item["status"] != "completed"]
summary = {
    "shard": int(os.environ["SHARD_INDEX"]),
    "candidate_count": total,
    "parallelism": parallelism,
    "completed_count": total - len(failed),
    "failed_count": len(failed),
    "results": results,
}
(root / "_worker_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
log(
    f"Shard {os.environ['SHARD_INDEX']} summary: "
    f"{summary['completed_count']}/{total} completed, {len(failed)} failed"
)
if failed:
    raise SystemExit(
        f"{len(failed)} candidate(s) failed; successful candidate ZIPs "
        "are retained for upload and aggregation."
    )

import concurrent.futures, datetime, hashlib, json, os, re, shutil, signal, subprocess, threading, time, zipfile
from pathlib import Path

candidates = json.loads(os.environ["SHARD_CANDIDATES"])
total = int(os.environ["SHARD_CANDIDATE_COUNT"])
root = Path("candidate-output")
root.mkdir(parents=True, exist_ok=True)
logs_root = root / "_logs"
logs_root.mkdir(parents=True, exist_ok=True)
print_lock = threading.Lock()
file_lock = threading.Lock()
shutdown_event = threading.Event()
active_process_lock = threading.Lock()
active_processes = set()
active_debug_writers = {}
failures = []

def log(message):
    with print_lock:
        print(message, flush=True)

def terminate_active_processes(signum, frame):
    if shutdown_event.is_set():
        return
    shutdown_event.set()
    log(f"SHUTDOWN REQUESTED: signal={signum}; bounded_grace_seconds=8")
    with active_process_lock:
        processes = list(active_processes)
        debug_writers = list(active_debug_writers.values())
    for debug_state, write_debug_metadata in debug_writers:
        debug_state["status"] = "cancelled"
        debug_state["phase"] = "terminating_after_signal"
        debug_state["termination_signal"] = signal.Signals(signum).name
        debug_state["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        write_debug_metadata()
        metadata_path = Path(debug_state.get("metadata_path", ""))
        if metadata_path.is_file():
            metadata_slug = metadata_path.parent.parent.name
            shutil.copy2(metadata_path, logs_root / (metadata_slug + ".debug_metadata.json"))
    for process in processes:
        if process.poll() is None:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
    deadline = time.monotonic() + 8
    for process in processes:
        try:
            process.wait(timeout=max(0.0, deadline-time.monotonic()))
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    raise SystemExit(128 + signum)

signal.signal(signal.SIGTERM, terminate_active_processes)
signal.signal(signal.SIGINT, terminate_active_processes)

def candidate_slug(candidate_id):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id).strip("._-") or "nav_process"

if not candidates or len(candidates) != total:
    raise SystemExit(f"Invalid shard payload: expected {total} candidates, received {len(candidates)}")

def trace_one(position, item):
    index = int(item["index"])
    candidate_id = str(item["candidate_id"])
    slug = candidate_slug(candidate_id)
    candidate_dir = root / slug
    candidate_dir.mkdir(parents=True, exist_ok=True)
    output_dir = candidate_dir / "_work"
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)
    metadata = {
        "candidate_id": candidate_id,
        "candidate_index": index,
        "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
        "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"]
    }
    (output_dir / "candidate_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n"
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
        "process": {"pid": None, "process_group": None, "started_at_utc": None,
                    "finished_at_utc": None, "return_code": None},
        "phase_timings_seconds": {},
        "phase_events": [],
    }
    last_phase_tick = trace_started
    def elapsed():
        return time.monotonic() - trace_started

    def write_debug_metadata():
        try:
            with debug_lock:
                debug_state["elapsed_seconds"] = round(elapsed(), 2)
                temp = debug_metadata_path.with_suffix(".json.tmp")
                temp.write_text(
                    json.dumps(debug_state, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8"
                )
                temp.replace(debug_metadata_path)
        except Exception as metadata_error:
            log(f"[{position}/{total} {candidate_id}] DEBUG METADATA WRITE WARNING: {metadata_error}")

    write_debug_metadata()

    def persist_log(message):
        timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
        with file_lock:
            with trace_log_path.open("a", encoding="utf-8") as stream:
                stream.write(f"[{timestamp} +{elapsed():.1f}s] {message}\n")

    def stage(message):
        nonlocal last_phase_tick
        now = time.monotonic()
        timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%S")
        phase = message.split(":", 1)[0].strip().lower().replace(" ", "_")
        with debug_lock:
            previous_phase = debug_state.get("phase", "unknown")
            debug_state["phase_timings_seconds"][previous_phase] = round(
                debug_state["phase_timings_seconds"].get(previous_phase, 0.0)
                + max(0.0, now - last_phase_tick), 3
            )
            debug_state["phase"] = phase
            debug_state["phase_events"].append({
                "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "elapsed_seconds": round(now - trace_started, 2),
                "phase": phase,
                "message": message[:500],
            })
            last_phase_tick = now
        write_debug_metadata()
        formatted = f"[{position}/{total} {candidate_id}] [{timestamp} +{elapsed():.1f}s] {message}"
        persist_log(message)
        log(formatted)

    stage("START candidate tracing")
    command = [
        "nav-intel", "--company", "datascrip", "inventory",
        "--source-root", "data/input/datascrip/datascrip.zip",
        "--offset", str(index), "--limit", "1",
        "--max-depth", "2", "--max-nodes", "150",
        "--max-interprocedural-depth", "2",
        "--skip-global-analysis", "--global-analysis-dir", "global-analysis",
        "--expected-global-fingerprint", os.environ["GLOBAL_FINGERPRINT"],
        "--output-dir", str(output_dir)
    ]
    heartbeat_stop = threading.Event()
    heartbeat_thread = None
    try:
        command_env = os.environ.copy()
        # Do not expose the short-lived artifact credential to NAV source-analysis subprocesses.
        for secret_name in ("ACTIONS_RUNTIME_TOKEN", "ACTIONS_RESULTS_URL", "ACTIONS_RUNTIME_URL"):
            command_env.pop(secret_name, None)
        stage("TRACE COMMAND START: nav-intel inventory; offset=%s limit=1 max_depth=2 max_nodes=150 max_interprocedural_depth=2" % index)
        if shutdown_event.is_set():
            raise RuntimeError("shutdown requested before candidate process start")
        process = subprocess.Popen(
            command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, bufsize=1, env=command_env, start_new_session=True
        )
        with debug_lock:
            debug_state["status"] = "running"
            debug_state["process"].update({
                "pid": process.pid,
                "process_group": process.pid,
                "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            })
        write_debug_metadata()
        with active_process_lock:
            active_processes.add(process)
            active_debug_writers[process.pid] = (debug_state, write_debug_metadata)

        def heartbeat():
            while not heartbeat_stop.wait(30):
                stage("TRACE STILL RUNNING: nav-intel has not emitted a new line")

        heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
        heartbeat_thread.start()
        try:
            for line in process.stdout:
                with debug_lock:
                    debug_state["last_output_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
                line = re.sub(
                    r"(tracing candidate\s+)1/1(:)",
                    rf"\g<1>{position}/{total}\g<2>",
                    line, count=1, flags=re.IGNORECASE
                ).rstrip("\r\n")
                timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%S")
                persist_log("NAV-INTEL: " + line)
                with print_lock:
                    print(f"[{position}/{total} {candidate_id}] [{timestamp} +{elapsed():.1f}s] NAV-INTEL: {line}", flush=True)
            return_code = process.wait()
            with debug_lock:
                debug_state["process"].update({
                    "finished_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    "return_code": return_code,
                })
                debug_state["exit_code"] = return_code
                debug_state["status"] = "process_succeeded" if return_code == 0 else "process_failed"
            write_debug_metadata()
        finally:
            heartbeat_stop.set()
            if heartbeat_thread:
                heartbeat_thread.join(timeout=2)
            with active_process_lock:
                active_processes.discard(process)
                active_debug_writers.pop(process.pid, None)
        if return_code != 0:
            stage("TRACE COMMAND FAILED: nav-intel exit_code=%s" % return_code)
            raise subprocess.CalledProcessError(return_code, command)
        stage("TRACE COMMAND FINISHED successfully")
        stage("VALIDATION START: checking required inventory files")

        for name in ("candidate_progress.json", "process_inventory.json", "process_inventory.md"):
            if not (output_dir / name).is_file():
                raise RuntimeError(f"missing {name}")

        data = json.loads((output_dir / "process_inventory.json").read_text())
        found = data.get("mapping", {}).get("candidates", [])
        if len(found) != 1 or str(found[0].get("object")) != candidate_id:
            raise RuntimeError("candidate identity mismatch")
        progress = json.loads((output_dir / "candidate_progress.json").read_text())
        if progress.get("completed_count") != 1 or progress.get("batch_complete") is not True:
            raise RuntimeError("trace incomplete")

        # Older immutable source revisions may record an unavailable trace
        # without writing its per-object report. Preserve that result as an
        # explicit evidence-gap report instead of failing the whole candidate.
        object_report_dir = output_dir / "objects"
        object_reports = (
            [path for path in object_report_dir.rglob("*.md") if path.is_file()]
            if object_report_dir.is_dir() else []
        )
        trace = data.get("traces", {}).get(candidate_id, {})
        trace_failure = data.get("trace_failures", {}).get(candidate_id, {})
        trace_error = str(
            trace.get("error") or trace_failure.get("error") or ""
        ).replace("\\r", " ").replace("\\n", " ").strip()
        stage("TRACE RESULT: candidate=%s status=%s analysis_kind=%s error=%s" % (
            candidate_id, trace.get("status", "unknown"),
            trace.get("analysis_kind", "unknown"), trace_error or "none"
        ))
        if not object_reports and trace.get("status") == "unavailable":
            object_report_dir.mkdir(parents=True, exist_ok=True)
            candidate = found[0]
            failure = data.get("trace_failures", {}).get(candidate_id, {})
            reason = str(
                trace.get("error")
                or failure.get("error")
                or "The immutable source revision did not provide a detailed trace error."
            ).replace("\r", " ").replace("\n", " ").strip()
            report_name = slug + ".md"
            report_path = object_report_dir / report_name
            report_path.write_text(
                "\n".join([
                    f"# NAV Candidate Evidence Unavailable: {candidate_id}",
                    "",
                    "> This candidate is retained for auditability. No business process or runtime behavior is inferred.",
                    "",
                    "## Candidate",
                    "",
                    f"- Object: {candidate_id}",
                    f"- Name: {candidate.get('name') or 'unknown'}",
                    f"- Origin: {candidate.get('origin') or 'unknown'}",
                    f"- Indexed procedures: {candidate.get('procedure_count', 0)}",
                    f"- Reachable procedures: {candidate.get('reachable_procedure_count', 0)}",
                    "- Trace status: unavailable",
                    "",
                    "## Reason",
                    "",
                    reason,
                    "",
                    "## Interpretation",
                    "",
                    "- No usable object-level trace report was produced by the source revision used for this run.",
                    "- This is an analysis gap, not proof that the object is unused.",
                    "- Review source exports, entry-point metadata, and indexing coverage before drawing business-process conclusions.",
                    "",
                ]) + "\n",
                encoding="utf-8"
            )
            (object_report_dir / (slug + ".json")).write_text(
                json.dumps({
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
                        "business_process_inferred": False
                    }
                }, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8"
            )
            object_reports = [report_path]
            stage("VALIDATION: synthesized explicit unavailable-evidence report for " + candidate_id)

        if not object_reports:
            raise RuntimeError(
                "missing object report for a non-unavailable trace; expected at least one objects/*.md"
            )
        stage("VALIDATION: required files present; object reports=%s; trace_status=%s" % (
            len(object_reports), trace.get("status", "unknown")
        ))
        stage("VALIDATION COMPLETE: candidate identity and progress confirmed")

        # Match Debug Single Candidate output compaction: retain candidate-level
        # trace evidence and reports, while the immutable Global Analysis artifact
        # remains authoritative for global indexes and invocation-wide sections.
        stage("OUTPUT COMPACTION START: removing duplicated Global Analysis sections")
        global_sections = (
            "entrypoints", "entrypoint_bodies", "entrypoint_call_mapping",
            "extended_entrypoints", "entrypoint_traces", "object_coverage",
            "invocation_graph", "invocation_coverage",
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
            "OUTPUT COMPACTION COMPLETE: removed_sections=%s; removed_bytes=%s; "
            "remaining_bytes=%s" % (
                len(removed_sizes), sum(removed_sizes.values()), inventory_path.stat().st_size
            )
        )
        with debug_lock:
            debug_state["status"] = "completed"
            debug_state["phase"] = "output_validated"
            debug_state["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            debug_state["elapsed_seconds"] = round(elapsed(), 2)
        write_debug_metadata()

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

        stage("PACKAGING COMPLETE: ZIP created; bytes=%s" % zip_path.stat().st_size)
        artifact_name = f"candidate-result-{slug}"
        manifest_name = f"candidate-manifest-{slug}"
        uploaded_size = zip_path.stat().st_size
        zip_sha256 = hashlib.sha256(zip_path.read_bytes()).hexdigest()
        required_files = [
            "candidate_metadata.json", "candidate_progress.json",
            "process_inventory.json", "process_inventory.md"
        ]
        if debug_metadata_path.is_file():
            required_files.append("debug_metadata.json")
        stage("UPLOAD START: %s" % artifact_name)
        zip_upload = subprocess.run(
            ["node", "upload_candidate_artifact.mjs", artifact_name, str(zip_path.resolve())],
            check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            env=os.environ.copy()
        )
        for upload_line in zip_upload.stdout.splitlines():
            log(f"[{position}/{total} {candidate_id}] {upload_line}")
        if zip_upload.returncode != 0:
            raise RuntimeError(f"ZIP artifact upload failed with code {zip_upload.returncode}")
        uploaded_record = next(
            (json.loads(line.split("ARTIFACT_UPLOADED", 1)[1].strip())
             for line in zip_upload.stdout.splitlines()
             if "ARTIFACT_UPLOADED" in line),
            None
        )
        if not uploaded_record or not uploaded_record.get("id"):
            raise RuntimeError("ZIP upload succeeded but did not return an artifact ID")
        stage("UPLOAD COMPLETE: %s artifact_id=%s bytes=%s sha256=%s" % (
            artifact_name, uploaded_record.get("id"), uploaded_size, zip_sha256
        ))
        stage("MANIFEST BUILD START: %s" % manifest_name)

        manifest = {
            "schema_version": 1,
            "status": "completed",
            "candidate_id": candidate_id,
            "candidate_index": index,
            "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
            "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"],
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
            "batch_complete": True
        }
        manifest_path = candidate_dir / "candidate-manifest.json"
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        stage("MANIFEST BUILD COMPLETE: %s bytes=%s" % (manifest_path.name, manifest_path.stat().st_size))
        stage("MANIFEST UPLOAD START: %s" % manifest_name)
        manifest_upload = subprocess.run(
            ["node", "upload_candidate_artifact.mjs", manifest_name, str(manifest_path.resolve())],
            check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            env=os.environ.copy()
        )
        for upload_line in manifest_upload.stdout.splitlines():
            log(f"[{position}/{total} {candidate_id}] {upload_line}")
        if manifest_upload.returncode != 0:
            raise RuntimeError(f"manifest artifact upload failed with code {manifest_upload.returncode}")
        stage("MANIFEST UPLOAD COMPLETE: %s" % manifest_name)
        stage("CLEANUP START: removing temporary files")
        shutil.rmtree(output_dir)
        # The artifact is finalized remotely; keeping the local ZIP wastes runner disk.
        zip_path.unlink(missing_ok=True)
        try:
            candidate_dir.rmdir()
        except OSError:
            pass
        stage("CLEANUP COMPLETE")
        log(
            f"[{position}/{total}] COMPLETED {candidate_id}; "
            f"uploaded {artifact_name} ({uploaded_size} bytes) and {manifest_name}; local files cleaned"
        )
        return {
            "candidate_id": candidate_id,
            "status": "completed",
            "artifact_name": artifact_name
        }
    except Exception as exc:
        heartbeat_stop.set()
        if heartbeat_thread:
            heartbeat_thread.join(timeout=2)
        with debug_lock:
            debug_state["status"] = "failed"
            debug_state["phase"] = "failed"
            debug_state["error"] = f"{type(exc).__name__}: {exc}"
            debug_state["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            debug_state["exit_code"] = debug_state.get("exit_code")
            debug_state["elapsed_seconds"] = round(elapsed(), 2)
        write_debug_metadata()
        if debug_metadata_path.is_file():
            shutil.copy2(debug_metadata_path, logs_root / (slug + ".debug_metadata.json"))
        stage("FAILED: %s: %s" % (type(exc).__name__, exc))
        with (logs_root / (slug + ".error.txt")).open("w", encoding="utf-8") as stream:
            stream.write(f"{type(exc).__name__}: {exc}\n")
        shutil.rmtree(output_dir, ignore_errors=True)
        log(f"[{position}/{total}] FAILED    {candidate_id}: {type(exc).__name__}: {exc}")
        return {"candidate_id": candidate_id, "status": "failed", "error": f"{type(exc).__name__}: {exc}"}

parallelism = min(2, len(candidates))
log(f"Shard {os.environ['SHARD_INDEX']}: {total} candidates; parallelism={parallelism}")
with concurrent.futures.ThreadPoolExecutor(max_workers=parallelism) as executor:
    futures = {
        executor.submit(trace_one, position, item): (position, str(item["candidate_id"]))
        for position, item in enumerate(candidates, 1)
    }
    results = [future.result() for future in concurrent.futures.as_completed(futures)]

results.sort(key=lambda item: next(
    (i for i, candidate in enumerate(candidates, 1)
     if str(candidate["candidate_id"]) == item["candidate_id"]), 0
))
failed = [item for item in results if item["status"] != "completed"]
summary = {
    "shard": int(os.environ["SHARD_INDEX"]),
    "candidate_count": total,
    "parallelism": parallelism,
    "completed_count": total - len(failed),
    "failed_count": len(failed),
    "results": results
}
(root / "_worker_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
)
log(f"Shard {os.environ['SHARD_INDEX']} summary: {summary['completed_count']}/{total} completed, {len(failed)} failed")
if failed:
    raise SystemExit(f"{len(failed)} candidate(s) failed; successful candidate ZIPs are retained for upload and aggregation.")

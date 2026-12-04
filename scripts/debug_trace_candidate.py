#!/usr/bin/env python3
"""Run isolated, instrumented tracing for one NAV candidate."""

import datetime
import json
import os
import signal
import subprocess
import threading
import time
from pathlib import Path

candidate_id = os.environ["CANDIDATE_ID"]
index = int(os.environ["CANDIDATE_INDEX"])
output_dir = Path("debug-output")
log_path = Path("debug-logs/trace.log")
output_dir.mkdir(parents=True, exist_ok=True)
log_path.parent.mkdir(parents=True, exist_ok=True)

started = time.monotonic()
lock = threading.RLock()
state = {"phase": "wrapper_initialization", "last_output_at": None, "signal": None}
metadata = {
    "candidate_id": candidate_id,
    "candidate_index": index,
    "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
    "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "status": "starting",
    "phase": state["phase"],
}


def write_metadata() -> None:
    with lock:
        metadata["phase"] = state["phase"]
        metadata["last_output_at_utc"] = state["last_output_at"]
        metadata["termination_signal"] = state["signal"]
        temp = output_dir / "debug_metadata.json.tmp"
        temp.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
        temp.replace(output_dir / "debug_metadata.json")


def log(message: str) -> None:
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    line = f"[{stamp} +{time.monotonic()-started:.1f}s] {message}"
    with lock:
        print(line, flush=True)
        with log_path.open("a", encoding="utf-8") as stream:
            stream.write(line + "\n")
            stream.flush()


write_metadata()

# Instrument the immutable source checkout at runtime for this debug workflow only.
# The patch adds phase/procedure timings without changing analysis decisions
# or persisted Global Analysis.
source_file = Path("src/nav_ai/source_discovery.py")
source_text = source_file.read_text(encoding="utf-8")
replacements = [
    (
        '    while queue:\n'
        '        node = queue.popleft()\n'
        '        current_object = node.rsplit(".", 1)[0] if "." in node else node\n'
        '        log_object_discovered('
        'current_object, f"CALL depth {depth_by_node[node]}")\n'
        '        depth = depth_by_node[node]\n'
        '        if depth >= max_depth:\n'
        '            continue\n'
        '        for target in adjacency.get(node, []):\n',
        '    queue_processed = 0\n'
        '    while queue:\n'
        '        node = queue.popleft()\n'
        '        queue_processed += 1\n'
        '        depth = depth_by_node[node]\n'
        '        node_started = time.monotonic()\n'
        '        targets = adjacency.get(node, [])\n'
        '        trace_log(\n'
        '            f"CALL GRAPH NODE START: {node}; depth={depth}; "\n'
        '            f"processed={queue_processed}; queue_remaining={len(queue)}; "\n'
        '            f"outgoing_calls={len(targets)}"\n'
        '        )\n'
        '        current_object = node.rsplit(".", 1)[0] if "." in node else node\n'
        '        log_object_discovered(current_object, f"CALL depth {depth}")\n'
        '        if depth >= max_depth:\n'
        '            trace_log(\n'
        '                f"CALL GRAPH NODE COMPLETE: {node}; "\n'
        '                "skipped_expansion=max_depth"\n'
        '            )\n'
        '            continue\n'
        '        for target_index, target in enumerate(targets, 1):\n'
        '            if target_index == 1 or target_index % 1000 == 0:\n'
        '                trace_log(\n'
        '                    f"CALL GRAPH EDGE SCAN: {node}; "\n'
        '                    f"scanned={target_index}/{len(targets)}; "\n'
        '                    f"discovered_nodes={len(depth_by_node)}"\n'
        '                )\n',
    ),
    (
        '            queue.append(target)\n'
        '\n'
        '    wanted_objects: set[tuple[str, int]] = set()\n',
        '            queue.append(target)\n'
        '        trace_log(\n'
        '            f"CALL GRAPH NODE COMPLETE: {node}; "\n'
        '            f"scanned_edges={len(targets)}; "\n'
        '            f"discovered_nodes={len(depth_by_node)}; "\n'
        '            f"queue_remaining={len(queue)}; "\n'
        '            f"elapsed={time.monotonic()-node_started:.2f}s"\n'
        '        )\n'
        '    trace_log(\n'
        '        f"CALL GRAPH BFS COMPLETE: processed_nodes={queue_processed}; "\n'
        '        f"discovered_nodes={len(depth_by_node)}; "\n'
        '        f"unresolved_targets={len(unresolved_call_targets)}; "\n'
        '        f"truncated={truncated}"\n'
        '    )\n'
        '\n'
        '    wanted_objects: set[tuple[str, int]] = set()\n',
    ),
    (
        '    wanted_objects: set[tuple[str, int]] = set()\n',
        '    trace_log("PHASE COMPLETE: CALL GRAPH BFS")\n'
        '    wanted_objects: set[tuple[str, int]] = set()\n',
    ),
    (
        '    catalog = (\n'
        '        source_catalog if source_catalog is not None\n'
        '        else build_source_catalog(source_roots, wanted_objects, symbols)\n'
        '    )\n',
        '    phase_started = time.monotonic()\n'
        '    trace_log(\n'
        '        f"PHASE START: source catalog; wanted_objects={len(wanted_objects)}"\n'
        '    )\n'
        '    catalog = (\n'
        '        source_catalog if source_catalog is not None\n'
        '        else build_source_catalog(source_roots, wanted_objects, symbols)\n'
        '    )\n'
        '    trace_log(\n'
        '        f"PHASE COMPLETE: source catalog; catalog_objects={len(catalog)}; "\n'
        '        f"elapsed={time.monotonic()-phase_started:.1f}s"\n'
        '    )\n',
    ),
    (
        '    filter_interprocedural_analysis = analyze_trace_filter_edges(\n'
        '        trace_edges, catalog, symbols, tables,\n'
        '        max_call_depth=max_interprocedural_depth,\n'
        '    )\n',
        '    phase_started = time.monotonic()\n'
        '    trace_log(\n'
        '        f"PHASE START: interprocedural Record-filter effects; "\n'
        '        f"edges={len(trace_edges)}; tables={len(tables)}"\n'
        '    )\n'
        '    filter_interprocedural_analysis = analyze_trace_filter_edges(\n'
        '        trace_edges, catalog, symbols, tables,\n'
        '        max_call_depth=max_interprocedural_depth,\n'
        '    )\n'
        '    analyzed_cnt = filter_interprocedural_analysis.get(\n'
        '        "analyzed_edge_count", 0\n'
        '    )\n'
        '    status_cnts = filter_interprocedural_analysis.get("status_counts", {})\n'
        '    trace_log(\n'
        '        f"PHASE COMPLETE: interprocedural Record-filter effects; "\n'
        '        f"analyzed_edges={analyzed_cnt}; "\n'
        '        f"status_counts={status_cnts}; "\n'
        '        f"elapsed={time.monotonic()-phase_started:.1f}s"\n'
        '    )\n',
    ),
    (
        '    for node, depth in sorted('
        'depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):\n'
        '        row = graph.execute(\n',
        '    for node, depth in sorted('
        'depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):\n'
        '        procedure_started = time.monotonic()\n'
        '        trace_log(f"PROCEDURE ANALYSIS START: {node}; depth={depth}")\n'
        '        row = graph.execute(\n',
    ),
    (
        '        procedures.append(item)\n',
        '        procedures.append(item)\n'
        '        cond_info = item.get("condition_analysis", {})\n'
        '        cond_status = cond_info.get("status", "not_requested")\n'
        '        trace_log(\n'
        '            f"PROCEDURE ANALYSIS COMPLETE: {node}; "\n'
        '            f"condition_status={cond_status}; "\n'
        '            f"elapsed={time.monotonic()-procedure_started:.1f}s"\n'
        '        )\n',
    ),
]

for old, new in replacements:
    count = source_text.count(old)
    if count != 1:
        raise SystemExit(
            f"Debug instrumentation anchor mismatch ({count}): {old[:100]!r}"
        )
    source_text = source_text.replace(old, new, 1)
source_file.write_text(source_text, encoding="utf-8")

# Interprocedural tracing now exposes native progress callbacks and phase
# logging in the source modules. Do not monkey-patch their signatures here:
# doing so duplicates parameters and makes this wrapper depend on stale
# textual anchors whenever the implementation evolves.
log(
    "DEBUG INSTRUMENTATION APPLIED: CALL graph and procedure timings; "
    "interprocedural progress uses native callbacks"
)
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
    "2",
    "--max-nodes",
    "150",
    "--max-interprocedural-depth",
    "2",
    "--skip-global-analysis",
    "--global-analysis-dir",
    "global-analysis",
    "--expected-global-fingerprint",
    os.environ["GLOBAL_FINGERPRINT"],
    "--output-dir",
    str(output_dir),
]
log("DEBUG TRACE START")
log("candidate_id=" + candidate_id)
log("catalog_offset=" + str(index))
log("command=" + " ".join(command))
state["phase"] = "launching_nav_intel"
write_metadata()

process = subprocess.Popen(
    command,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1,
    start_new_session=True,
)
log(
    f"PROCESS STARTED: pid={process.pid}; "
    f"process_group={process.pid}; isolated_session=true"
)
stop = threading.Event()


def terminate_process(signum, frame) -> None:
    if state["signal"] is not None:
        return
    state["signal"] = signal.Signals(signum).name
    state["phase"] = "terminating_after_signal"
    log(f"TERMINATION REQUESTED: signal={state['signal']}; pid={process.pid}")
    write_metadata()
    try:
        os.killpg(process.pid, signal.SIGTERM)
        log("PROCESS GROUP SIGNALLED: SIGTERM")
    except ProcessLookupError:
        log("PROCESS GROUP ALREADY EXITED before SIGTERM")
    deadline = time.monotonic() + 5
    while process.poll() is None and time.monotonic() < deadline:
        time.sleep(0.25)
    if process.poll() is None:
        log(
            "TERMINATION ESCALATION: "
            "process group did not exit after 5s; sending SIGKILL"
        )
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    else:
        log(f"PROCESS EXITED DURING TERMINATION: return_code={process.returncode}")


signal.signal(signal.SIGTERM, terminate_process)
signal.signal(signal.SIGINT, terminate_process)


def heartbeat() -> None:
    while not stop.wait(30):
        elapsed = time.monotonic() - started
        log(
            f"HEARTBEAT: pid={process.pid}; child_status={process.poll()}; "
            f"phase={state['phase']}; elapsed={elapsed:.1f}s; "
            f"last_child_output={state['last_output_at'] or 'none'}"
        )
        write_metadata()


thread = threading.Thread(target=heartbeat, name="trace-heartbeat", daemon=True)
thread.start()
return_code = None
state["phase"] = "nav_intel_running"
metadata["status"] = "running"
write_metadata()

try:
    if process.stdout is not None:
        for line in process.stdout:
            now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
            state["last_output_at"] = now_utc
            log("NAV-INTEL: " + line.rstrip("\r\n"))
    return_code = process.wait()
except BaseException as exc:
    log(f"WRAPPER EXCEPTION: {type(exc).__name__}: {exc}")
    if process.poll() is None:
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
    raise
finally:
    if process.poll() is None:
        log("FINALIZER: child still running; terminating process group")
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
    if process.stdout is not None:
        process.stdout.close()
    stop.set()
    thread.join(timeout=5)
    if return_code is None:
        return_code = process.returncode
    status_val = (
        "cancelled"
        if state["signal"]
        else ("succeeded" if return_code == 0 else "failed")
    )
    metadata.update(
        {
            "finished_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "elapsed_seconds": round(time.monotonic() - started, 2),
            "exit_code": return_code,
            "status": status_val,
        }
    )
    state["phase"] = "finalized"
    write_metadata()
    log(f"PROCESS FINALIZED: return_code={return_code}; signal={state['signal']}")

if state["signal"]:
    sig_code = signal.SIGTERM if state["signal"] == "SIGTERM" else signal.SIGINT
    raise SystemExit(128 + sig_code)
if return_code != 0:
    raise SystemExit(return_code)

required = [
    "candidate_progress.json",
    "process_inventory.json",
    "process_inventory.md",
]
missing = [name for name in required if not (output_dir / name).is_file()]
if missing:
    raise SystemExit(
        "Trace succeeded but required files are missing: " + ", ".join(missing)
    )

data = json.loads((output_dir / "process_inventory.json").read_text(encoding="utf-8"))
progress = json.loads(
    (output_dir / "candidate_progress.json").read_text(encoding="utf-8")
)
found = data.get("mapping", {}).get("candidates", [])
if len(found) != 1 or str(found[0].get("object")) != candidate_id:
    raise SystemExit("Output candidate identity mismatch")
if progress.get("completed_count") != 1 or progress.get("batch_complete") is not True:
    raise SystemExit("Candidate trace progress is incomplete")

# A single-candidate debug artifact must not duplicate the global invocation
# graph and entrypoint indexes. Keep selected candidate evidence and provenance;
# the immutable Global Analysis artifact remains authoritative for global data.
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
        encoded = json.dumps(value, ensure_ascii=False).encode("utf-8")
        removed_sizes[key] = len(encoded)
compact["debug_artifact"] = {
    "kind": "single_candidate",
    "candidate_id": candidate_id,
    "global_analysis_fingerprint": os.environ["GLOBAL_FINGERPRINT"],
    "omitted_global_sections": sorted(removed_sizes),
    "omitted_global_section_bytes": removed_sizes,
    "global_analysis_artifact_is_authoritative_for_omitted_sections": True,
}
inventory_path = output_dir / "process_inventory.json"
inventory_path.write_text(
    json.dumps(compact, ensure_ascii=False, separators=(",", ":")) + "\n",
    encoding="utf-8",
)
log(
    "DEBUG ARTIFACT COMPACTED: "
    f"removed_sections={len(removed_sizes)}; "
    f"remaining_bytes={inventory_path.stat().st_size}"
)

state["phase"] = "output_validated"
log("TRACE OUTPUT VALIDATED")
metadata["status"] = "succeeded"
write_metadata()

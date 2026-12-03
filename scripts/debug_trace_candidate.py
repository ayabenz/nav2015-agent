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
# The patch adds phase/procedure timings without changing analysis decisions or persisted Global Analysis.
source_file = Path("src/nav_ai/source_discovery.py")
source_text = source_file.read_text(encoding="utf-8")
replacements = [
    (
        '    while queue:\n'
        '        node = queue.popleft()\n'
        '        current_object = node.rsplit(".", 1)[0] if "." in node else node\n'
        '        log_object_discovered(current_object, f"CALL depth {depth_by_node[node]}")\n'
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
        '        trace_log(f"CALL GRAPH NODE START: {node}; depth={depth}; processed={queue_processed}; queue_remaining={len(queue)}; outgoing_calls={len(targets)}")\n'
        '        current_object = node.rsplit(".", 1)[0] if "." in node else node\n'
        '        log_object_discovered(current_object, f"CALL depth {depth}")\n'
        '        if depth >= max_depth:\n'
        '            trace_log(f"CALL GRAPH NODE COMPLETE: {node}; skipped_expansion=max_depth")\n'
        '            continue\n'
        '        for target_index, target in enumerate(targets, 1):\n'
        '            if target_index == 1 or target_index % 1000 == 0:\n'
        '                trace_log(f"CALL GRAPH EDGE SCAN: {node}; scanned={target_index}/{len(targets)}; discovered_nodes={len(depth_by_node)}")\n',
    ),
    (
        '            queue.append(target)\n'
        '\n'
        '    wanted_objects: set[tuple[str, int]] = set()\n',
        '            queue.append(target)\n'
        '        trace_log(f"CALL GRAPH NODE COMPLETE: {node}; scanned_edges={len(targets)}; discovered_nodes={len(depth_by_node)}; queue_remaining={len(queue)}; elapsed={time.monotonic()-node_started:.2f}s")\n'
        '    trace_log(f"CALL GRAPH BFS COMPLETE: processed_nodes={queue_processed}; discovered_nodes={len(depth_by_node)}; unresolved_targets={len(unresolved_call_targets)}; truncated={truncated}")\n'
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
        '    trace_log(f"PHASE START: source catalog; wanted_objects={len(wanted_objects)}")\n'
        '    catalog = (\n'
        '        source_catalog if source_catalog is not None\n'
        '        else build_source_catalog(source_roots, wanted_objects, symbols)\n'
        '    )\n'
        '    trace_log(f"PHASE COMPLETE: source catalog; catalog_objects={len(catalog)}; elapsed={time.monotonic()-phase_started:.1f}s")\n',
    ),
    (
        '    filter_interprocedural_analysis = analyze_trace_filter_edges(\n'
        '        trace_edges, catalog, symbols, tables,\n'
        '        max_call_depth=max_interprocedural_depth,\n'
        '    )\n',
        '    phase_started = time.monotonic()\n'
        '    trace_log(f"PHASE START: interprocedural Record-filter effects; edges={len(trace_edges)}; tables={len(tables)}")\n'
        '    filter_interprocedural_analysis = analyze_trace_filter_edges(\n'
        '        trace_edges, catalog, symbols, tables,\n'
        '        max_call_depth=max_interprocedural_depth,\n'
        '    )\n'
        '    trace_log(f"PHASE COMPLETE: interprocedural Record-filter effects; analyzed_edges={len(filter_interprocedural_analysis.get(\'edges\', []))}; elapsed={time.monotonic()-phase_started:.1f}s")\n',
    ),
    (
        '    for node, depth in sorted(depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):\n'
        '        row = graph.execute(\n',
        '    for node, depth in sorted(depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):\n'
        '        procedure_started = time.monotonic()\n'
        '        trace_log(f"PROCEDURE ANALYSIS START: {node}; depth={depth}")\n'
        '        row = graph.execute(\n',
    ),
    (
        '        procedures.append(item)\n',
        '        procedures.append(item)\n'
        '        trace_log(f"PROCEDURE ANALYSIS COMPLETE: {node}; condition_status={item.get(\'condition_analysis\', {}).get(\'status\', \'not_requested\')}; elapsed={time.monotonic()-procedure_started:.1f}s")\n',
    ),
]
for old, new in replacements:
    count = source_text.count(old)
    if count != 1:
        raise SystemExit(f"Debug instrumentation anchor mismatch ({count}): {old[:100]!r}")
    source_text = source_text.replace(old, new, 1)
source_file.write_text(source_text, encoding="utf-8")

# Instrument and optimize interprocedural CALL analysis in this isolated
# debug checkout. The immutable Global Analysis source revision is preserved.
source_file_text = source_file.read_text(encoding="utf-8")
call_anchor = """    interprocedural_analysis = analyze_trace_call_edges(
        trace_edges, catalog, symbols, max_call_depth=max_interprocedural_depth
    )"""
call_replacement = """    phase_started = time.monotonic()
    trace_log(f"PHASE START: interprocedural CALL effects; edges={len(trace_edges)}; depth={max_interprocedural_depth}")
    interprocedural_analysis = analyze_trace_call_edges(
        trace_edges, catalog, symbols, max_call_depth=max_interprocedural_depth,
        progress_callback=trace_log,
    )
    trace_log(f"PHASE COMPLETE: interprocedural CALL effects; analyzed_edges={interprocedural_analysis.get('analyzed_edge_count', 0)}; elapsed={time.monotonic()-phase_started:.1f}s")"""
if source_file_text.count(call_anchor) != 1:
    raise SystemExit("Interprocedural source-discovery instrumentation anchor mismatch")
source_file.write_text(source_file_text.replace(call_anchor, call_replacement, 1), encoding="utf-8")

interproc_file = Path("src/nav_ai/trace_interprocedural.py")
interproc_text = interproc_file.read_text(encoding="utf-8")
interproc_replacements = [
    (
        """from copy import deepcopy
""",
        """from copy import deepcopy
import time
""",
    ),
    (
        """    max_call_depth: int = 2,
) -> dict[str, Any]:""",
        """    max_call_depth: int = 2,
    progress_callback: Any = None,
) -> dict[str, Any]:""",
    ),
    (
        """    edge_info: list[dict[str, Any]] = []""",
        """    edge_info: list[dict[str, Any]] = []
    parsed_source_cache: dict[tuple[str, int], tuple[dict[str, Any], str]] = {}
    parsed_call_cache: dict[tuple[str, int], list[tuple[Any, list[str]]]] = {}
    analysis_started = time.monotonic()

    def report(message: str) -> None:
        if progress_callback is not None:
            progress_callback(message)""",
    ),
    (
        '    for edge in edges:\n        src, dst = edge["src"], edge["dst"]',
        '    for edge_index, edge in enumerate(edges, 1):\n        src, dst = edge["src"], edge["dst"]\n        edge_started = time.monotonic()\n        report(f"INTERPROC CALL EDGE START: {edge_index}/{len(edges)}; {src} -> {dst}")',
    ),
    (
        """        edge_info.append(item)""",
        """        edge_info.append(item)
        report(
            f"INTERPROC CALL EDGE COMPLETE: {edge_index}/{len(edges)}; "
            f"{src} -> {dst}; status={item.get('status')}; "
            f"elapsed={time.monotonic()-edge_started:.2f}s; "
            f"total_elapsed={time.monotonic()-analysis_started:.1f}s"
        )""",
    ),
    (
        """    # Seed each procedure with its own explicit, local VAR assignments.""",
        """    report(f"INTERPROC CALL EDGE BINDING COMPLETE: edges={len(edge_info)}; nodes={len(node_info)}")
    # Seed each procedure with its own explicit, local VAR assignments.""",
    ),
]
for old, new in interproc_replacements:
    if interproc_text.count(old) != 1:
        raise SystemExit(f"Interprocedural instrumentation anchor mismatch: {old[:80]!r}")
    interproc_text = interproc_text.replace(old, new, 1)
interproc_file.write_text(interproc_text, encoding="utf-8")

# Reuse one parsed NAV object across all procedures in the same object.
# The previous implementation reparsed the complete object for every
# procedure and again during each VAR-effect propagation round.
var_file = Path("src/nav_ai/var_mutation.py")
var_text = var_file.read_text(encoding="utf-8")
var_old = """    call_effects: dict[int, list[dict[str, Any]]] | None = None,
) -> dict[str, Any]:"""
var_new = """    call_effects: dict[int, list[dict[str, Any]]] | None = None,
    parsed_data: dict[str, Any] | None = None,
) -> dict[str, Any]:"""
if var_text.count(var_old) != 1:
    raise SystemExit("VAR mutation signature anchor mismatch")
var_text = var_text.replace(var_old, var_new, 1)

var_old = """    objects = split_objects(callee_source)
    if len(objects) != 1:
        raise ValueError(f"{source_file}: expected exactly one NAV object, found {len(objects)}")
    _, block = objects[0]
    parsed = parse_nav_text(block, source_file)"""
var_new = """    if parsed_data is None:
        objects = split_objects(callee_source)
        if len(objects) != 1:
            raise ValueError(f"{source_file}: expected exactly one NAV object, found {len(objects)}")
        _, block = objects[0]
        parsed = parse_nav_text(block, source_file)
    else:
        parsed = parsed_data"""
if var_text.count(var_old) != 1:
    raise SystemExit("VAR mutation parse anchor mismatch")
var_file.write_text(var_text.replace(var_old, var_new, 1), encoding="utf-8")

# Cache parsed objects in interprocedural analysis and emit procedure
# level timings so the next slow candidate cannot become a silent phase.
interproc_text = interproc_file.read_text(encoding="utf-8")
interproc_old = "from typing import Any\n"
interproc_new = "from typing import Any\n\nfrom .parser import parse_nav_text\n"
if interproc_text.count(interproc_old) != 1:
    raise SystemExit("Interprocedural import anchor mismatch")
interproc_text = interproc_text.replace(interproc_old, interproc_new, 1)

interproc_old = """    summaries: dict[str, dict[str, Any]] = {}
    for node, info in node_info.items():
        source = info["source"]
        if source.get("status") != "resolved":
            continue
        try:
            summaries[node] = analyze_var_parameter_mutations(
                source["raw_block"], info["procedure"], source["source_path"]
            )
        except (ValueError, KeyError, OSError):
            continue"""
interproc_new = """    summaries: dict[str, dict[str, Any]] = {}
    parsed_object_cache: dict[str, dict[str, Any]] = {}
    report(f"VAR SUMMARY PHASE START: nodes={len(node_info)}")
    var_phase_started = time.monotonic()
    for procedure_index, (node, info) in enumerate(node_info.items(), 1):
        source = info["source"]
        if source.get("status") != "resolved":
            report(f"VAR SUMMARY SKIP: {procedure_index}/{len(node_info)}; {node}; source_status={source.get('status')}")
            continue
        procedure_started = time.monotonic()
        object_node = info["object_node"]
        try:
            parsed_data = parsed_object_cache.get(object_node)
            if parsed_data is None:
                parse_started = time.monotonic()
                parsed_data = parse_nav_text(source["raw_block"], source["source_path"])
                parsed_object_cache[object_node] = parsed_data
                report(f"VAR OBJECT PARSED: {object_node}; procedures={len(parsed_data.get('procedures', []))}; elapsed={time.monotonic()-parse_started:.2f}s; cache_objects={len(parsed_object_cache)}")
            summaries[node] = analyze_var_parameter_mutations(
                source["raw_block"], info["procedure"], source["source_path"],
                parsed_data=parsed_data,
            )
            report(f"VAR SUMMARY COMPLETE: {procedure_index}/{len(node_info)}; {node}; var_parameters={len(summaries[node].get('var_parameters', []))}; elapsed={time.monotonic()-procedure_started:.2f}s")
        except (ValueError, KeyError, OSError) as exc:
            report(f"VAR SUMMARY UNAVAILABLE: {node}; error={type(exc).__name__}: {exc}; elapsed={time.monotonic()-procedure_started:.2f}s")
            continue
    report(f"VAR SUMMARY PHASE COMPLETE: summaries={len(summaries)}; parsed_objects={len(parsed_object_cache)}; elapsed={time.monotonic()-var_phase_started:.2f}s")"""
if interproc_text.count(interproc_old) != 1:
    raise SystemExit("VAR summary loop anchor mismatch")
interproc_text = interproc_text.replace(interproc_old, interproc_new, 1)

interproc_old = """    for _ in range(max_call_depth):
        effects_by_caller = compose_one_round()"""
interproc_new = """    for propagation_round in range(1, max_call_depth + 1):
        round_started = time.monotonic()
        report(f"VAR PROPAGATION ROUND START: {propagation_round}/{max_call_depth}; edges={len(edge_info)}")
        effects_by_caller = compose_one_round()
        report(f"VAR PROPAGATION MAP COMPLETE: round={propagation_round}; callers={len(effects_by_caller)}; elapsed={time.monotonic()-round_started:.2f}s")"""
if interproc_text.count(interproc_old) != 1:
    raise SystemExit("VAR propagation round anchor mismatch")
interproc_text = interproc_text.replace(interproc_old, interproc_new, 1)
interproc_file.write_text(interproc_text, encoding="utf-8")

log("DEBUG INSTRUMENTATION APPLIED: CALL graph, per-procedure VAR timings, parsed-object cache, propagation timings, phase timings")
command = [
    "nav-intel", "--company", "datascrip", "inventory",
    "--source-root", "data/input/datascrip/datascrip.zip",
    "--offset", str(index), "--limit", "1",
    "--max-depth", "2", "--max-nodes", "150",
    "--max-interprocedural-depth", "1",
    "--skip-global-analysis", "--global-analysis-dir", "global-analysis",
    "--expected-global-fingerprint", os.environ["GLOBAL_FINGERPRINT"],
    "--output-dir", str(output_dir),
]
log("DEBUG TRACE START")
log("candidate_id=" + candidate_id)
log("catalog_offset=" + str(index))
log("command=" + " ".join(command))
state["phase"] = "launching_nav_intel"
write_metadata()

process = subprocess.Popen(
    command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    text=True, bufsize=1, start_new_session=True,
)
log(f"PROCESS STARTED: pid={process.pid}; process_group={process.pid}; isolated_session=true")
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
        log("TERMINATION ESCALATION: process group did not exit after 5s; sending SIGKILL")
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
            state["last_output_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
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
    metadata.update(
        {
            "finished_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "elapsed_seconds": round(time.monotonic() - started, 2),
            "exit_code": return_code,
            "status": "cancelled" if state["signal"] else ("succeeded" if return_code == 0 else "failed"),
        }
    )
    state["phase"] = "finalized"
    write_metadata()
    log(f"PROCESS FINALIZED: return_code={return_code}; signal={state['signal']}")

if state["signal"]:
    raise SystemExit(128 + (signal.SIGTERM if state["signal"] == "SIGTERM" else signal.SIGINT))
if return_code != 0:
    raise SystemExit(return_code)

required = ["candidate_progress.json", "process_inventory.json", "process_inventory.md"]
missing = [name for name in required if not (output_dir / name).is_file()]
if missing:
    raise SystemExit("Trace succeeded but required files are missing: " + ", ".join(missing))

data = json.loads((output_dir / "process_inventory.json").read_text(encoding="utf-8"))
progress = json.loads((output_dir / "candidate_progress.json").read_text(encoding="utf-8"))
found = data.get("mapping", {}).get("candidates", [])
if len(found) != 1 or str(found[0].get("object")) != candidate_id:
    raise SystemExit("Output candidate identity mismatch")
if progress.get("completed_count") != 1 or progress.get("batch_complete") is not True:
    raise SystemExit("Candidate trace progress is incomplete")

state["phase"] = "output_validated"
log("TRACE OUTPUT VALIDATED")
metadata["status"] = "succeeded"
write_metadata()

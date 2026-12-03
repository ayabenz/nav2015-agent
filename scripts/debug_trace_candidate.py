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
        '    filter_edges = filter_interprocedural_analysis.get("edges", [])\n'
        '    trace_log(\n'
        '        f"PHASE COMPLETE: interprocedural Record-filter effects; "\n'
        '        f"analyzed_edges={len(filter_edges)}; "\n'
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

# Instrument and optimize interprocedural CALL analysis in this isolated
# debug checkout. The immutable Global Analysis source revision is preserved.
source_file_text = source_file.read_text(encoding="utf-8")
call_anchor = (
    "    interprocedural_analysis = analyze_trace_call_edges(\n"
    "        trace_edges, catalog, symbols, max_call_depth=max_interprocedural_depth\n"
    "    )"
)
call_replacement = (
    "    phase_started = time.monotonic()\n"
    "    trace_log(\n"
    '        f"PHASE START: interprocedural CALL effects; "\n'
    '        f"edges={len(trace_edges)}; depth={max_interprocedural_depth}"\n'
    "    )\n"
    "    interprocedural_analysis = analyze_trace_call_edges(\n"
    "        trace_edges, catalog, symbols, max_call_depth=max_interprocedural_depth,\n"
    "        progress_callback=trace_log,\n"
    "    )\n"
    '    call_edge_count = interprocedural_analysis.get("analyzed_edge_count", 0)\n'
    "    trace_log(\n"
    '        f"PHASE COMPLETE: interprocedural CALL effects; "\n'
    '        f"analyzed_edges={call_edge_count}; "\n'
    '        f"elapsed={time.monotonic()-phase_started:.1f}s"\n'
    "    )"
)
if source_file_text.count(call_anchor) != 1:
    raise SystemExit(
        "Interprocedural source-discovery instrumentation anchor mismatch"
    )
source_file.write_text(
    source_file_text.replace(call_anchor, call_replacement, 1), encoding="utf-8"
)

interproc_file = Path("src/nav_ai/trace_interprocedural.py")
interproc_text = interproc_file.read_text(encoding="utf-8")
interproc_replacements = [
    (
        "from copy import deepcopy\n",
        "from copy import deepcopy\nimport time\n",
    ),
    (
        "    max_call_depth: int = 2,\n) -> dict[str, Any]:",
        "    max_call_depth: int = 2,\n"
        "    progress_callback: Any = None,\n"
        ") -> dict[str, Any]:",
    ),
    (
        "    edge_info: list[dict[str, Any]] = []",
        "    edge_info: list[dict[str, Any]] = []\n"
        "    parsed_source_cache: dict[\n"
        "        tuple[str, int], tuple[dict[str, Any], str]\n"
        "    ] = {}\n"
        "    parsed_call_cache: dict[\n"
        "        tuple[str, int], list[tuple[Any, list[str]]]\n"
        "    ] = {}\n"
        "    analysis_started = time.monotonic()\n\n"
        "    def report(message: str) -> None:\n"
        "        if progress_callback is not None:\n"
        "            progress_callback(message)",
    ),
    (
        '    for edge in edges:\n        src, dst = edge["src"], edge["dst"]',
        '    for edge_index, edge in enumerate(edges, 1):\n'
        '        src, dst = edge["src"], edge["dst"]\n'
        '        edge_started = time.monotonic()\n'
        '        report(\n'
        '            f"INTERPROC CALL EDGE START: {edge_index}/{len(edges)}; "\n'
        '            f"{src} -> {dst}"\n'
        '        )',
    ),
    (
        "        edge_info.append(item)",
        "        edge_info.append(item)\n"
        '        edge_status = item.get("status")\n'
        "        report(\n"
        '            f"INTERPROC CALL EDGE COMPLETE: {edge_index}/{len(edges)}; "\n'
        '            f"{src} -> {dst}; status={edge_status}; "\n'
        '            f"elapsed={time.monotonic()-edge_started:.2f}s; "\n'
        '            f"total_elapsed={time.monotonic()-analysis_started:.1f}s"\n'
        "        )",
    ),
    (
        "    # Seed each procedure with its own explicit, local VAR assignments.",
        "    report(\n"
        '        f"INTERPROC CALL EDGE BINDING COMPLETE: "\n'
        '        f"edges={len(edge_info)}; nodes={len(node_info)}"\n'
        "    )\n"
        "    # Seed each procedure with its own explicit, local VAR assignments.",
    ),
]
for old, new in interproc_replacements:
    if interproc_text.count(old) != 1:
        raise SystemExit(
            f"Interprocedural instrumentation anchor mismatch: {old[:80]!r}"
        )
    interproc_text = interproc_text.replace(old, new, 1)
interproc_file.write_text(interproc_text, encoding="utf-8")

# Reuse one parsed NAV object across all procedures in the same object.
# The previous implementation reparsed the complete object for every
# procedure and again during each VAR-effect propagation round.
var_file = Path("src/nav_ai/var_mutation.py")
var_text = var_file.read_text(encoding="utf-8")
var_old = (
    "    call_effects: dict[int, list[dict[str, Any]]] | None = None,\n"
    ") -> dict[str, Any]:"
)
var_new = (
    "    call_effects: dict[int, list[dict[str, Any]]] | None = None,\n"
    "    parsed_data: dict[str, Any] | None = None,\n"
    ") -> dict[str, Any]:"
)
if var_text.count(var_old) != 1:
    raise SystemExit("VAR mutation signature anchor mismatch")
var_text = var_text.replace(var_old, var_new, 1)

var_old = (
    "    objects = split_objects(callee_source)\n"
    "    if len(objects) != 1:\n"
    "        raise ValueError("
    'f"{source_file}: expected exactly one NAV object, found {len(objects)}")\n'
    "    _, block = objects[0]\n"
    "    parsed = parse_nav_text(block, source_file)"
)
var_new = (
    "    if parsed_data is None:\n"
    "        objects = split_objects(callee_source)\n"
    "        if len(objects) != 1:\n"
    "            raise ValueError(\n"
    '                f"{source_file}: expected exactly one NAV object, "\n'
    '                f"found {len(objects)}"\n'
    "            )\n"
    "        _, block = objects[0]\n"
    "        parsed = parse_nav_text(block, source_file)\n"
    "    else:\n"
    "        parsed = parsed_data"
)
if var_text.count(var_old) != 1:
    raise SystemExit("VAR mutation parse anchor mismatch")
var_file.write_text(var_text.replace(var_old, var_new, 1), encoding="utf-8")

# Emit sub-phase timings inside a single VAR summary.
var_text = var_file.read_text(encoding="utf-8")
var_import = "from __future__ import annotations\n"
if var_text.count(var_import) != 1:
    raise SystemExit("VAR detail import anchor mismatch")
var_text = var_text.replace(var_import, var_import + "\nimport time\n", 1)

var_anchor = "    procedure = matches[0]\n"
var_replacement = (
    "    procedure = matches[0]\n"
    "    _var_started = time.monotonic()\n"
    '    _proc_lines = len(procedure["raw"].splitlines())\n'
    "    print(\n"
    '        f"VAR DETAIL: PROCEDURE MATCHED {procedure_name}; "\n'
    '        f"lines={_proc_lines}",\n'
    "        flush=True,\n"
    "    )\n"
)
if var_text.count(var_anchor) != 1:
    raise SystemExit("VAR detail procedure anchor mismatch")
var_text = var_text.replace(var_anchor, var_replacement, 1)

flow_anchor = (
    "    tree = analyze_control_flow(body, source_file=source_file,\n"
    '                                line_offset=procedure["line_start"] + begin - 1)\n'
    "    flow = analyze_assignment_flow("
    'tree["nodes"], source_file, call_effects=call_effects)'
)
flow_replacement = (
    "    _phase_started = time.monotonic()\n"
    "    _body_lines = len(raw_lines) - begin\n"
    "    print(\n"
    '        f"VAR DETAIL: CONTROL FLOW START {procedure_name}; "\n'
    '        f"body_lines={_body_lines}",\n'
    "        flush=True,\n"
    "    )\n"
    "    tree = analyze_control_flow(\n"
    "        body,\n"
    "        source_file=source_file,\n"
    '        line_offset=procedure["line_start"] + begin - 1,\n'
    "    )\n"
    '    _tree_nodes = tree.get("nodes", [])\n'
    "    print(\n"
    '        f"VAR DETAIL: CONTROL FLOW COMPLETE {procedure_name}; "\n'
    '        f"nodes={len(_tree_nodes)}; "\n'
    '        f"elapsed={time.monotonic()-_phase_started:.2f}s",\n'
    "        flush=True,\n"
    "    )\n"
    "    _phase_started = time.monotonic()\n"
    "    print(\n"
    '        f"VAR DETAIL: ASSIGNMENT FLOW START {procedure_name}; "\n'
    '        f"nodes={len(_tree_nodes)}",\n'
    "        flush=True,\n"
    "    )\n"
    "    flow = analyze_assignment_flow(\n"
    "        _tree_nodes, source_file, call_effects=call_effects\n"
    "    )\n"
    '    _flow_events = flow.get("events", [])\n'
    "    print(\n"
    '        f"VAR DETAIL: ASSIGNMENT FLOW COMPLETE {procedure_name}; "\n'
    '        f"events={len(_flow_events)}; "\n'
    '        f"elapsed={time.monotonic()-_phase_started:.2f}s; "\n'
    '        f"total={time.monotonic()-_var_started:.2f}s",\n'
    "        flush=True,\n"
    "    )"
)
if var_text.count(flow_anchor) != 1:
    raise SystemExit("VAR detail flow anchor mismatch")
var_text = var_text.replace(flow_anchor, flow_replacement, 1)
var_file.write_text(var_text, encoding="utf-8")

# Cache parsed objects in interprocedural analysis and emit procedure
# level timings so the next slow candidate cannot become a silent phase.
interproc_text = interproc_file.read_text(encoding="utf-8")
interproc_old = "from typing import Any\n"
interproc_new = "from typing import Any\n\nfrom .parser import parse_nav_text\n"
if interproc_text.count(interproc_old) != 1:
    raise SystemExit("Interprocedural import anchor mismatch")
interproc_text = interproc_text.replace(interproc_old, interproc_new, 1)

interproc_old = (
    "    summaries: dict[str, dict[str, Any]] = {}\n"
    "    for node, info in node_info.items():\n"
    '        source = info["source"]\n'
    '        if source.get("status") != "resolved":\n'
    "            continue\n"
    "        try:\n"
    "            summaries[node] = analyze_var_parameter_mutations(\n"
    '                source["raw_block"], info["procedure"], source["source_path"]\n'
    "            )\n"
    "        except (ValueError, KeyError, OSError):\n"
    "            continue"
)
interproc_new = (
    "    summaries: dict[str, dict[str, Any]] = {}\n"
    "    parsed_object_cache: dict[str, dict[str, Any]] = {}\n"
    '    report(f"VAR SUMMARY PHASE START: nodes={len(node_info)}")\n'
    "    var_phase_started = time.monotonic()\n"
    "    for procedure_index, (node, info) in enumerate(node_info.items(), 1):\n"
    '        source = info["source"]\n'
    '        source_status = source.get("status")\n'
    '        if source_status != "resolved":\n'
    "            report(\n"
    '                f"VAR SUMMARY SKIP: {procedure_index}/{len(node_info)}; "\n'
    '                f"{node}; source_status={source_status}"\n'
    "            )\n"
    "            continue\n"
    "        procedure_started = time.monotonic()\n"
    '        object_node = info["object_node"]\n'
    "        try:\n"
    "            parsed_data = parsed_object_cache.get(object_node)\n"
    "            if parsed_data is None:\n"
    "                parse_started = time.monotonic()\n"
    "                parsed_data = parse_nav_text(\n"
    '                    source["raw_block"], source["source_path"]\n'
    "                )\n"
    "                parsed_object_cache[object_node] = parsed_data\n"
    '                proc_count = len(parsed_data.get("procedures", []))\n'
    "                report(\n"
    '                    f"VAR OBJECT PARSED: {object_node}; "\n'
    '                    f"procedures={proc_count}; "\n'
    '                    f"elapsed={time.monotonic()-parse_started:.2f}s; "\n'
    '                    f"cache_objects={len(parsed_object_cache)}"\n'
    "                )\n"
    "            summaries[node] = analyze_var_parameter_mutations(\n"
    '                source["raw_block"], info["procedure"], source["source_path"],\n'
    "                parsed_data=parsed_data,\n"
    "            )\n"
    '            var_param_count = len(summaries[node].get("var_parameters", []))\n'
    "            report(\n"
    '                f"VAR SUMMARY COMPLETE: {procedure_index}/{len(node_info)}; "\n'
    '                f"{node}; "\n'
    '                f"var_parameters={var_param_count}; "\n'
    '                f"elapsed={time.monotonic()-procedure_started:.2f}s"\n'
    "            )\n"
    "        except (ValueError, KeyError, OSError) as exc:\n"
    "            report(\n"
    '                f"VAR SUMMARY UNAVAILABLE: {node}; "\n'
    '                f"error={type(exc).__name__}: {exc}; "\n'
    '                f"elapsed={time.monotonic()-procedure_started:.2f}s"\n'
    "            )\n"
    "            continue\n"
    "    report(\n"
    '        f"VAR SUMMARY PHASE COMPLETE: summaries={len(summaries)}; "\n'
    '        f"parsed_objects={len(parsed_object_cache)}; "\n'
    '        f"elapsed={time.monotonic()-var_phase_started:.2f}s"\n'
    "    )"
)
if interproc_text.count(interproc_old) != 1:
    raise SystemExit("VAR summary loop anchor mismatch")
interproc_text = interproc_text.replace(interproc_old, interproc_new, 1)

interproc_old = (
    "    for _ in range(max_call_depth):\n"
    "        effects_by_caller = compose_one_round()"
)
interproc_new = (
    "    for propagation_round in range(1, max_call_depth + 1):\n"
    "        round_started = time.monotonic()\n"
    "        report(\n"
    '            f"VAR PROPAGATION ROUND START: "\n'
    '            f"{propagation_round}/{max_call_depth}; edges={len(edge_info)}"\n'
    "        )\n"
    "        effects_by_caller = compose_one_round()\n"
    "        report(\n"
    '            f"VAR PROPAGATION MAP COMPLETE: round={propagation_round}; "\n'
    '            f"callers={len(effects_by_caller)}; "\n'
    '            f"elapsed={time.monotonic()-round_started:.2f}s"\n'
    "        )"
)
if interproc_text.count(interproc_old) != 1:
    raise SystemExit("VAR propagation round anchor mismatch")
interproc_text = interproc_text.replace(interproc_old, interproc_new, 1)
interproc_file.write_text(interproc_text, encoding="utf-8")

log(
    "DEBUG INSTRUMENTATION APPLIED: CALL graph, per-procedure VAR timings, "
    "parsed-object cache, propagation timings, phase timings"
)
command = [
    "nav-intel",
    "--company",
    "datascrip",
    "inventory",
    "--source-root",
    "data/input/datascrip/datascrip.zip",
    "--offset",
    str(index),
    "--limit",
    "1",
    "--max-depth",
    "2",
    "--max-nodes",
    "150",
    "--max-interprocedural-depth",
    "1",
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

state["phase"] = "output_validated"
log("TRACE OUTPUT VALIDATED")
metadata["status"] = "succeeded"
write_metadata()

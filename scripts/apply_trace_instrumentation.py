#!/usr/bin/env python3
"""Apply bounded, diagnostic-only tracing instrumentation used by candidate workers.

This modifies only the checked-out Python source in the ephemeral GitHub runner.
It does not change persisted Global Analysis artifacts or analysis limits.
"""
from pathlib import Path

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
        '                f"CALL GRAPH NODE COMPLETE: {node}; skipped_expansion=max_depth"\n'
        '            )\n'
        '            continue\n'
        '        for target_index, target in enumerate(targets, 1):\n'
        '            if target_index == 1 or target_index % 1000 == 0:\n'
        '                trace_log(\n'
        '                    f"CALL GRAPH EDGE SCAN: {node}; scanned={target_index}/{len(targets)}; "\n'
        '                    f"discovered_nodes={len(depth_by_node)}"\n'
        '                )\n',
    ),
    (
        '            queue.append(target)\n'
        '\n'
        '    wanted_objects: set[tuple[str, int]] = set()\n',
        '            queue.append(target)\n'
        '        trace_log(\n'
        '            f"CALL GRAPH NODE COMPLETE: {node}; scanned_edges={len(targets)}; "\n'
        '            f"discovered_nodes={len(depth_by_node)}; queue_remaining={len(queue)}; "\n'
        '            f"elapsed={time.monotonic()-node_started:.2f}s"\n'
        '        )\n'
        '    trace_log(\n'
        '        f"CALL GRAPH BFS COMPLETE: processed_nodes={queue_processed}; "
'
        '        f"discovered_nodes={len(depth_by_node)}; "
'
        '        f"unresolved_targets={len(unresolved_call_targets)}; truncated={truncated}"\n'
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
        '    analyzed_cnt = filter_interprocedural_analysis.get("analyzed_edge_count", 0)\n'
        '    status_cnts = filter_interprocedural_analysis.get("status_counts", {})\n'
        '    trace_log(f"PHASE COMPLETE: interprocedural Record-filter effects; analyzed_edges={analyzed_cnt}; status_counts={status_cnts}; elapsed={time.monotonic()-phase_started:.1f}s")\n',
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
        '        trace_log(f"PROCEDURE ANALYSIS COMPLETE: {node}; condition_status={cond_status}; elapsed={time.monotonic()-procedure_started:.1f}s")\n',
    ),
]
for old, new in replacements:
    count = source_text.count(old)
    if count != 1:
        raise SystemExit(f"Instrumentation anchor mismatch ({count}): {old[:120]!r}")
    source_text = source_text.replace(old, new, 1)
source_file.write_text(source_text, encoding="utf-8")
print("Candidate tracing instrumentation applied: CALL graph nodes, edge scans, source catalog, interprocedural Record filters, procedure timings.")

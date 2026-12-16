#!/usr/bin/env python3
"""Add diagnostic-only logs without changing resumable BFS control flow."""
from pathlib import Path

source_file = Path("src/nav_ai/analysis/source_discovery.py")
source_text = source_file.read_text(encoding="utf-8")
replacements = [
    ('                node = queue.popleft()\n                current_object =', '                node = queue.popleft()\n                trace_log(f"CALL GRAPH NODE START: {node}; depth={depth_by_node[node]}; queue_remaining={len(queue)}")\n                current_object ='),
    ('    # -1 means even the root layer', '    trace_log(f"CALL GRAPH BFS COMPLETE: discovered_nodes={len(depth_by_node)}; frontier={len(queue)}; truncated={truncated}")\n    # -1 means even the root layer'),
    ('    catalog = dict(source_catalog) if source_catalog is not None else {}', '    trace_log(f"PHASE START: source catalog; wanted_objects={len(wanted_objects)}")\n    catalog = dict(source_catalog) if source_catalog is not None else {}'),
    ('    table_dependencies = []', '    trace_log(f"PHASE COMPLETE: source catalog; catalog_objects={len(catalog)}")\n    table_dependencies = []'),
]
for old, new in replacements:
    count = source_text.count(old)
    if count != 1:
        raise SystemExit(f"Instrumentation anchor mismatch ({count}): {old[:120]!r}")
    source_text = source_text.replace(old, new, 1)
compile(source_text, str(source_file), "exec")
source_file.write_text(source_text, encoding="utf-8")
print("Candidate tracing instrumentation applied.")

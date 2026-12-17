"""Automatic source discovery for dependency-graph call traces.

The graph determines reachable procedure nodes. Source roots are only used to
resolve those nodes to exported NAV TXT objects; unresolved or duplicate
matches remain explicit in the result.
"""
from __future__ import annotations

import sqlite3
import re
import hashlib
import json
from copy import deepcopy
import time
import zipfile
from collections import deque
from pathlib import Path
from typing import Any

from .parser import OBJECT_RE, parse_nav_text, split_objects
from .control_flow import analyze_control_flow
from .assignment_flow import analyze_assignment_flow
from .filter_value_resolution import enrich_record_filter_values
from .semantic_conditions import (parse_record_variables, parse_source_table_id,
                                   parse_table_metadata, enrich_control_flow,
                                   enrich_assignment_flow)
from .record_filters import analyze_record_filter_paths, annotate_record_lookup_conditions
from .trace_interprocedural import analyze_trace_call_edges
from .trace_filters import analyze_trace_filter_edges
from .branch_effects import summarize_all_branch_effects

try:
    from _nav_entrypoint_scan import traverse_candidate_call_graph as _rust_candidate_traversal
except ImportError:
    _rust_candidate_traversal = None



def _json_cache_safe(value: Any) -> bool:
    """Persist only values whose JSON roundtrip preserves Python semantics."""
    try:
        # Exact JSON-native containers need no encode/decode roundtrip.
        # Reject tuples, non-string keys, non-finite floats and custom subclasses.
        import math
        def native(v):
            t = type(v)
            if t is str or t is int or t is bool or v is None:
                return True
            if t is float:
                return math.isfinite(v)
            if t is list:
                return all(native(x) for x in v)
            if t is dict:
                return all(type(k) is str and native(x) for k, x in v.items())
            return False
        return native(value)
    except (TypeError, ValueError, OverflowError, RecursionError):
        return False


def _iter_source_texts(root: str, source_labels: set[str] | None = None):
    path = Path(root)
    normalized_labels = {
        label.casefold() for label in (source_labels or set())
    }
    normalized_basenames = {Path(label).name.casefold() for label in normalized_labels}

    def wanted(label: str) -> bool:
        if source_labels is None:
            return True
        return label.casefold() in normalized_labels or Path(label).name.casefold() in normalized_basenames

    if path.is_dir():
        for item in sorted(path.rglob("*")):
            if item.is_file() and item.suffix.lower() == ".txt":
                if wanted(item.name):
                    yield str(item), item.name, item.read_text(encoding="utf-8-sig", errors="replace")
            elif item.is_file() and item.suffix.lower() == ".zip":
                try:
                    with zipfile.ZipFile(item) as archive:
                        for name in archive.namelist():
                            if name.lower().endswith(".txt") and wanted(name):
                                yield f"{item}!{name}", name, archive.read(name).decode("utf-8-sig", errors="replace")
                except (OSError, zipfile.BadZipFile):
                    continue
    elif path.is_file() and path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive:
            for name in archive.namelist():
                if name.lower().endswith(".txt") and wanted(name):
                    yield f"{path}!{name}", name, archive.read(name).decode("utf-8-sig", errors="replace")
    elif path.is_file():
        # A direct TXT path is always read; it may contain several objects.
        if path.suffix.lower() != ".zip" or wanted(path.name):
            yield str(path), path.name, path.read_text(encoding="utf-8-sig", errors="replace")
    else:
        raise FileNotFoundError(f"Source root not found: {root}")


def build_source_catalog(
    source_roots: list[str],
    wanted_keys: set[tuple[str, int]] | None = None,
    symbols: sqlite3.Connection | None = None,
) -> dict[tuple[str, int], list[dict[str, Any]]]:
    """Index exact NAV objects, including objects absent from the procedure symbol index.

    First scan symbol-labelled files for the fast path. If that does not resolve every
    requested object, perform one bounded fallback scan over source roots, parsing only
    the still-missing object type/id keys. This is essential for Pages, Reports and
    XMLports whose executable logic may live outside indexed PROCEDURE declarations.
    """
    catalog: dict[tuple[str, int], list[dict[str, Any]]] = {}
    wanted_key_set = (
        {(kind.casefold(), object_id) for kind, object_id in wanted_keys}
        if wanted_keys is not None else None
    )
    labels: set[str] = set()
    if wanted_keys:
        for object_type, object_id in wanted_keys:
            labels.update(_symbol_source_labels(symbols, object_type, object_id))

    seen: set[tuple[str, str]] = set()

    def scan(source_labels: set[str] | None, only_keys: set[tuple[str, int]] | None) -> None:
        for root in source_roots:
            effective_labels = source_labels
            if source_labels is None and only_keys is not None and Path(root).is_dir():
                from ..source_audit import _export_header_index, _tree_stamp
                index = _export_header_index(str(Path(root).resolve()), _tree_stamp(Path(root)))
                effective_labels = {
                    member if member is not None else Path(path).name
                    for key in only_keys for path, member in index.get(key, ())
                }
            for display_path, source_label, text in _iter_source_texts(root, effective_labels):
                identity_key = (display_path.casefold(), source_label.casefold())
                if identity_key in seen:
                    continue
                seen.add(identity_key)
                normalized_text = text.replace("\r\n", "\n").replace("\r", "\n")
                previous_object_start = 0
                line_offset = 0
                for object_match, block in split_objects(normalized_text):
                    line_offset += normalized_text.count(
                        "\n", previous_object_start, object_match.start()
                    )
                    previous_object_start = object_match.start()
                    header = OBJECT_RE.match(object_match.group(0).strip())
                    if not header:
                        continue
                    header_key = (header.group(1).casefold(), int(header.group(2)))
                    if only_keys is not None and header_key not in only_keys:
                        continue
                    try:
                        parsed = parse_nav_text(block, display_path)
                    except ValueError:
                        continue
                    obj = parsed["object"]
                    key = (obj["type"].casefold(), int(obj["id"]))
                    catalog.setdefault(key, []).append({
                        "source_path": display_path,
                        "source_label": source_label,
                        "object_name": obj["name"],
                        "object_line_offset": line_offset,
                        "raw_block": block,
                        "procedures": {
                            p["name"].casefold(): {
                                "name": p["name"],
                                "line_start": line_offset + p["line_start"],
                                "line_end": line_offset + p["line_end"],
                            }
                            for p in parsed["procedures"]
                        },
                    })

    # Fast path: use symbol-index labels where available.
    scan(labels if labels else None, wanted_key_set)

    # Completeness path: the procedure symbol index cannot name source files for
    # objects with no indexed procedures. Search only unresolved requested objects.
    if wanted_key_set is not None:
        unresolved = {
            key for key in wanted_key_set
            if not catalog.get(key)
        }
        if unresolved and labels:
            scan(None, unresolved)

    return catalog

def _symbol_source_labels(symbols: sqlite3.Connection | None,
                          object_type: str, object_id: int) -> list[str]:
    if symbols is None:
        return []
    try:
        rows = symbols.execute(
            "SELECT DISTINCT source_file FROM symbols "
            "WHERE object_type=? COLLATE NOCASE AND object_id=?",
            (object_type, object_id),
        ).fetchall()
    except sqlite3.Error:
        return []
    return [str(row[0]) for row in rows if row[0]]


def _resolve_source(catalog: dict[tuple[str, int], list[dict[str, Any]]],
                    symbols: sqlite3.Connection | None,
                    object_type: str, object_id: int) -> dict[str, Any]:
    candidates = catalog.get((object_type.casefold(), object_id), [])
    labels = {label.casefold() for label in _symbol_source_labels(symbols, object_type, object_id)}
    matched = [item for item in candidates if item["source_label"].casefold() in labels]
    if len(matched) == 1:
        return {"status": "resolved", **matched[0]}
    if not matched and len(candidates) == 1:
        return {"status": "resolved", **candidates[0]}
    if not candidates:
        return {"status": "missing", "candidate_count": 0}
    remaining = matched if matched else candidates
    return {
        "status": "ambiguous",
        "candidate_count": len(remaining),
        "candidates": [item["source_path"] for item in remaining],
    }



def build_reverse_call_dependencies(
    graph: sqlite3.Connection,
) -> dict[str, list[str]]:
    """Return object-level reverse dependencies for static CALL edges.

    Keys are changed/callee object nodes; values are direct caller object nodes.
    This index is suitable for impact propagation and deliberately does not infer
    dynamic dispatch or non-CALL dependency kinds.
    """
    procedure_objects = {
        str(node): str(object_node)
        for node, object_node in graph.execute(
            "SELECT node,object_node FROM procedures"
        ).fetchall()
    }
    object_nodes = {
        str(row[0]) for row in graph.execute("SELECT node FROM objects").fetchall()
    }
    reverse: dict[str, set[str]] = {}
    for src, dst in graph.execute(
        "SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"
    ):
        src_text, dst_text = str(src), str(dst)
        caller_object = procedure_objects.get(src_text)
        if caller_object is None:
            if src_text in object_nodes:
                caller_object = src_text
            elif src_text.endswith(" TRIGGERS"):
                caller_object = src_text.removesuffix(" TRIGGERS")
        callee_object = procedure_objects.get(dst_text)
        if callee_object is None and dst_text in object_nodes:
            callee_object = dst_text
        if caller_object and callee_object and caller_object.casefold() != callee_object.casefold():
            reverse.setdefault(callee_object.casefold(), set()).add(caller_object)
    return {key: sorted(values, key=str.casefold) for key, values in sorted(reverse.items())}



def changed_objects_for_source_labels(
    symbols: sqlite3.Connection,
    changed_source_labels: set[str],
) -> set[str]:
    """Resolve changed source filenames to indexed NAV object nodes.

    Matching is case-insensitive and supports either full source labels or
    basenames. Objects absent from the symbol index require a separate source
    catalog scan and are intentionally not guessed here.
    """
    normalized = {str(label).replace(chr(92), "/").casefold() for label in changed_source_labels}
    basenames = {Path(label).name for label in normalized}
    if not normalized:
        return set()
    try:
        rows = symbols.execute(
            "SELECT DISTINCT object_type, object_id, source_file FROM symbols"
        ).fetchall()
    except sqlite3.Error:
        return set()
    changed = set()
    for object_type, object_id, source_file in rows:
        label = str(source_file or "").replace(chr(92), "/").casefold()
        if label in normalized or Path(label).name in basenames:
            changed.add(f"{object_type} {int(object_id)}")
    return changed


def affected_candidates_for_source_changes(
    graph: sqlite3.Connection,
    symbols: sqlite3.Connection,
    changed_source_labels: set[str],
) -> list[str]:
    """Map changed source labels to changed objects and transitive CALL callers."""
    changed_objects = changed_objects_for_source_labels(symbols, changed_source_labels)
    return affected_trace_roots(graph, changed_objects)


def affected_trace_roots(
    graph: sqlite3.Connection,
    changed_objects: set[str],
    reverse_dependencies: dict[str, list[str]] | None = None,
) -> list[str]:
    """Find candidate roots that can reach any changed object through CALL edges.

    The changed objects themselves are included because their own reports are
    affected. Traversal is cycle-safe and deterministic.
    """
    reverse = reverse_dependencies or build_reverse_call_dependencies(graph)
    object_names = {
        str(row[0]).casefold(): str(row[0])
        for row in graph.execute("SELECT node FROM objects").fetchall()
    }
    pending = sorted({str(item).casefold() for item in changed_objects})
    affected: set[str] = set()
    while pending:
        current = pending.pop(0)
        if current in affected:
            continue
        affected.add(current)
        for caller in reverse.get(current, []):
            normalized = caller.casefold()
            if normalized not in affected:
                pending.append(normalized)
        pending.sort()
    return sorted(
        (object_names.get(item, item) for item in affected),
        key=str.casefold,
    )


def trace_call_graph(graph: sqlite3.Connection, start: str,
                     source_roots: list[str],
                     symbols: sqlite3.Connection | None = None,
                     max_depth: int = 5,
                     max_nodes: int = 5000,
                     analyze_conditions: bool = False,
                     max_interprocedural_depth: int = 2,
                     source_catalog: dict[tuple[str, int], list[dict[str, Any]]] | None = None,
                     call_graph_index: tuple[dict[str, list[str]], set[str]] | None = None,
                     checkpoint: dict[str, Any] | None = None,
                     checkpoint_identity: str | None = None) -> dict[str, Any]:
    """Trace reachable CALL procedure nodes and resolve each to a source export."""
    if max_depth < 0:
        raise ValueError("max_depth must be zero or greater")
    if max_nodes < 1:
        raise ValueError("max_nodes must be at least 1")

    start_row = graph.execute(
        "SELECT node,type,id,name FROM objects WHERE node=? COLLATE NOCASE",
        (start,),
    ).fetchone()
    if start_row:
        procedure_starts = [row[0] for row in graph.execute(
            "SELECT node FROM procedures WHERE object_node=? ORDER BY node",
            (start_row[0],),
        ).fetchall()]
        start_label = start_row[0]
        object_scope_starts = [start_row[0], f"{start_row[0]} TRIGGERS"]
        has_object_scope_calls = graph.execute(
            "SELECT 1 FROM edges WHERE kind='CALL' AND src IN (?,?) LIMIT 1",
            tuple(object_scope_starts),
        ).fetchone() is not None
        if not procedure_starts and not has_object_scope_calls:
            raise ValueError(f"Object has no indexed procedures or object-scope calls: {start_label}")
        # Object-level code and trigger scope are separate graph sources in
        # depgraph.py; include them as roots so their direct CALL edges are not lost.
        starts = procedure_starts + object_scope_starts
    else:
        proc = graph.execute(
            "SELECT node,object_node FROM procedures WHERE node=? COLLATE NOCASE",
            (start,),
        ).fetchone()
        if not proc:
            raise ValueError(f"Start object/procedure not found in graph: {start}")
        starts = [proc[0]]
        start_label = proc[0]

    if call_graph_index is None:
        adjacency: dict[str, list[str]] = {}
        for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
            adjacency.setdefault(src, []).append(dst)
        procedure_nodes = {
            row[0] for row in graph.execute("SELECT node FROM procedures").fetchall()
        }
    else:
        adjacency, procedure_nodes = call_graph_index

    known_object_nodes = {
        row[0] for row in graph.execute("SELECT node FROM objects").fetchall()
    }
    trace_started = time.monotonic()
    traced_object_nodes: set[str] = set()

    def trace_log(message: str) -> None:
        elapsed = time.monotonic() - trace_started
        print(f"[source-trace +{elapsed:.1f}s] {message}", flush=True)

    def log_object_discovered(object_node: str, reason: str) -> None:
        if object_node in traced_object_nodes:
            return
        traced_object_nodes.add(object_node)
        object_row = graph.execute(
            "SELECT type,id,name FROM objects WHERE node=? COLLATE NOCASE",
            (object_node,),
        ).fetchone()
        if object_row:
            trace_log(
                f"OBJECT DISCOVERED: {object_node} "
                f"(name={object_row['name'] or '-'}; via={reason})"
            )
        else:
            trace_log(f"OBJECT DISCOVERED: {object_node} (via={reason})")

    depth_by_node: dict[str, int] = {}
    parent_by_node: dict[str, str] = {}
    expanded_nodes: set[str] = set()
    queue = deque()
    resumed_from_depth = 0
    # A smaller request must never expose a larger persisted traversal.
    if checkpoint is not None and (
        len(checkpoint.get("depth_by_node", {})) > max_nodes
        or any(depth > max_depth for depth in checkpoint.get("depth_by_node", {}).values())
    ):
        checkpoint = None
    if checkpoint is not None:
        if not checkpoint_identity or checkpoint.get("identity") != checkpoint_identity:
            raise ValueError("Traversal checkpoint identity mismatch; a fresh trace is required")
        if checkpoint.get("schema_version") != 1 or checkpoint.get("start") != start_label:
            raise ValueError("Unsupported traversal checkpoint; a fresh trace is required")
        depth_by_node = {str(k): int(v) for k, v in checkpoint.get("depth_by_node", {}).items()}
        parent_by_node = {str(k): str(v) for k, v in checkpoint.get("parent_by_node", {}).items()}
        expanded_nodes = set(map(str, checkpoint.get("expanded_nodes", [])))
        queue.extend(map(str, checkpoint.get("frontier", [])))
        resumed_from_depth = int(checkpoint.get("completed_depth", 0))
        if not depth_by_node or any(node not in procedure_nodes and node not in starts for node in depth_by_node):
            raise ValueError("Traversal checkpoint references nodes outside the active graph")
        # Nodes on the prior depth boundary were deliberately not expanded.
        if max_depth > resumed_from_depth and not queue:
            queue.extend(
                node for node, depth in depth_by_node.items()
                if depth == resumed_from_depth and node not in expanded_nodes
            )
    else:
        for node in starts:
            if len(depth_by_node) >= max_nodes:
                break
            if node not in depth_by_node:
                depth_by_node[node] = 0
                queue.append(node)
    # A root set can itself exceed the global node budget. Resume adds
    # missing roots before descendants, preserving deterministic BFS order.
    missing_roots = [node for node in starts if node not in depth_by_node]
    for node in missing_roots[:max(0, max_nodes - len(depth_by_node))]:
        depth_by_node[node] = 0
        queue.append(node)
    if missing_roots:
        queue = deque(sorted(set(queue), key=lambda node: (depth_by_node[node], node)))
    truncated = any(node not in depth_by_node for node in starts)
    if checkpoint and checkpoint.get("truncated") and max_nodes == checkpoint.get("node_budget"):
        truncated = True
    unresolved_call_targets: set[tuple[str, str]] = set()
    object_dispatch_targets: set[tuple[str, str]] = set()
    # Reconstruct diagnostics for previously expanded nodes without traversing
    # their descendants again. Otherwise resume silently loses unresolved calls.
    for node in expanded_nodes:
        for target in sorted(set(adjacency.get(node, []))):
            if target not in procedure_nodes:
                if target in known_object_nodes:
                    object_dispatch_targets.add((node, target))
                else:
                    unresolved_call_targets.add((node, target))
    trace_log(
        f"CALL GRAPH START: {start_label}; roots={len(starts)}; "
        f"max_depth={max_depth}; max_nodes={max_nodes}"
    )
    import os
    tracing_backend = os.environ.get("NAV_CALL_GRAPH_BACKEND", "python").lower()
    if tracing_backend == "rust":
        if _rust_candidate_traversal is None:
            raise RuntimeError("NAV_CALL_GRAPH_BACKEND=rust requires native traversal extension")
        (
            depth_by_node, parent_by_node, rust_expanded, rust_frontier, truncated,
            rust_unresolved, rust_dispatch, rust_events,
        ) = _rust_candidate_traversal(
            adjacency, procedure_nodes, known_object_nodes,
            list(queue), depth_by_node, parent_by_node, expanded_nodes,
            truncated, max_depth, max_nodes,
        )
        expanded_nodes = set(rust_expanded)
        queue = deque(rust_frontier)
        unresolved_call_targets.update(map(tuple, rust_unresolved))
        object_dispatch_targets.update(map(tuple, rust_dispatch))
        for event, label, reason in rust_events:
            if event == "object":
                log_object_discovered(label, reason)
            else:
                trace_log(reason)
    else:
        deferred_frontier = deque()
        while queue and not truncated:
            node = queue.popleft()
            current_object = node.rsplit(".", 1)[0] if "." in node else node
            log_object_discovered(current_object, f"CALL depth {depth_by_node[node]}")
            depth = depth_by_node[node]
            if depth >= max_depth:
                # A depth-boundary procedure is complete if every outgoing CALL
                # already resolves to a procedure visited by this traversal.
                # This covers terminal leaves and closed cycles without exploring
                # beyond the requested depth. Unknown dispatch remains blocked.
                if all(
                    target in procedure_nodes and target in depth_by_node
                    for target in adjacency.get(node, [])
                ):
                    expanded_nodes.add(node)
                    continue
                deferred_frontier.append(node)
                continue
            for target in adjacency.get(node, []):
                if target not in procedure_nodes:
                    if target in known_object_nodes:
                        object_dispatch_targets.add((node, target))
                    else:
                        unresolved_call_targets.add((node, target))
                    continue
                if target in depth_by_node:
                    continue
                if len(depth_by_node) >= max_nodes:
                    truncated = True
                    queue.appendleft(node)
                    break
                depth_by_node[target] = depth + 1
                parent_by_node[target] = node
                target_object = target.rsplit(".", 1)[0] if "." in target else target
                log_object_discovered(target_object, f"CALL from {node}")
                trace_log(f"PROCEDURE REACHED: {target} (depth={depth + 1}; caller={node})")
                queue.append(target)
            if truncated:
                break
            expanded_nodes.add(node)

        # Keep unexpanded boundary nodes in their original traversal order.
        # All terminal/closed-cycle nodes at this depth have been consumed;
        # node-budget truncation still preserves every remaining frontier item.
        if deferred_frontier:
            queue.extendleft(reversed(deferred_frontier))

    # -1 means even the root layer is not fully expanded (e.g. max_depth=0
    # or a node budget exhausted before the first root completed).
    completed_depth = -1
    for depth in sorted({value for value in depth_by_node.values()}):
        layer_nodes = {node for node, value in depth_by_node.items() if value == depth}
        if layer_nodes and layer_nodes.issubset(expanded_nodes):
            completed_depth = depth
        else:
            break
    traversal_checkpoint = {
        "schema_version": 1,
        "identity": checkpoint_identity,
        "start": start_label,
        "completed_depth": completed_depth,
        "depth_by_node": dict(sorted(depth_by_node.items())),
        "parent_by_node": dict(sorted(parent_by_node.items())),
        "expanded_nodes": sorted(expanded_nodes),
        "frontier": list(queue),
        "visited_count": len(depth_by_node),
        "truncated": truncated,
        "requested_max_depth": max_depth,
        "node_budget": max_nodes,
        "omitted_root_count": sum(node not in depth_by_node for node in starts),
        "partial_reason": "node_budget" if truncated else ("depth_budget" if queue else None),
    }

    cache_version_valid = (checkpoint or {}).get("analysis_cache_version") == 2
    prior_local = (checkpoint or {}).get("local_analysis_cache", {}) if cache_version_valid else {}
    local_cache = {}
    def memoize_local(kind, inputs, compute):
        # Hash the current descriptor contents rather than assuming mutable
        # dictionaries remain unchanged throughout all analysis callbacks.
        key = hashlib.sha256(json.dumps(
            [checkpoint_identity, kind, inputs], ensure_ascii=False, default=str
        ).encode("utf-8")).hexdigest()
        if key in local_cache:
            return local_cache[key] if kind == 'direct_binding' else deepcopy(local_cache[key])
        # Fresh values belong to this invocation; snapshot only the cache copy.
        # Prior checkpoint values are already isolated from this invocation.
        if key in prior_local:
            local_cache[key] = prior_local[key]
            return prior_local[key] if kind == 'direct_binding' else deepcopy(prior_local[key])
        result = compute()
        local_cache[key] = result if kind == 'direct_binding' else deepcopy(result)
        return result


    wanted_objects: set[tuple[str, int]] = set()
    for node in depth_by_node:
        proc_row = graph.execute(
            "SELECT object_node FROM procedures WHERE node=?", (node,)
        ).fetchone()
        if proc_row:
            object_type, object_id = proc_row[0].rsplit(" ", 1)
            wanted_objects.add((object_type, int(object_id)))
    # Global candidate catalog reachability may have been generated at a
    # shallower depth than this run. Resolve newly reached objects explicitly.
    catalog = dict(source_catalog) if source_catalog is not None else {}
    missing_objects = {
        (kind, object_id) for kind, object_id in wanted_objects
        if (kind.casefold(), object_id) not in catalog
    }
    if missing_objects:
        catalog.update(build_source_catalog(source_roots, missing_objects, symbols))
    table_dependencies = []
    tables: dict[int, dict[str, Any]] = {}
    table_source_status: list[dict[str, Any]] = []
    table_dependency_coverage_complete = bool(analyze_conditions)
    if analyze_conditions:
        required_table_ids: set[int] = set()
        reached_for_tables = sorted({node.rsplit(".", 1)[0] for node in depth_by_node})
        if reached_for_tables:
            placeholders = ",".join("?" for _ in reached_for_tables)
            for row in graph.execute(
                f"SELECT DISTINCT table_node FROM table_usage WHERE src_object IN ({placeholders})",
                tuple(reached_for_tables),
            ):
                label = str(row[0] or "")
                if re.fullmatch(r"Table [0-9]+", label, re.IGNORECASE):
                    required_table_ids.add(int(label.split()[-1]))
                else:
                    table_dependency_coverage_complete = False
        for candidates in catalog.values():
            for candidate in candidates:
                try:
                    compute = lambda: parse_nav_text(candidate["raw_block"], candidate["source_path"])
                    parsed_source = memoize_local(
                        "source_parse", [candidate["raw_block"], candidate["source_path"]], compute
                    ) if checkpoint_identity else compute()
                except ValueError:
                    table_dependency_coverage_complete = False
                    continue
                declarations = "\n".join(
                    variable["raw"] for variable in parsed_source["variables"]
                )
                source_table_id = parse_source_table_id(candidate["raw_block"])
                if source_table_id is not None:
                    required_table_ids.add(source_table_id)
                for procedure in parsed_source["procedures"]:
                    required_table_ids.update(
                        parse_record_variables(declarations + "\n" + procedure["raw"]).values()
                    )
        table_keys = {("Table", table_id) for table_id in required_table_ids}
        # The caller's source_catalog is intentionally limited to graph-reachable
        # objects. Table definitions referenced by Record variables are usually
        # outside that set, so resolve them independently from the same source
        # roots instead of silently treating the partial catalog as complete.
        table_catalog = (
            build_source_catalog(source_roots, table_keys, symbols)
            if table_keys else {}
        )
        for table_key, candidates in table_catalog.items():
            catalog.setdefault(table_key, candidates)
        for table_id in sorted(required_table_ids):
            if ("table", table_id) not in table_catalog:
                table_source_status.append({
                    "table_id": table_id,
                    "status": "missing",
                    "candidates": [],
                })
        for object_type, object_id in table_catalog:
            if object_type != "table":
                continue
            resolved_table = _resolve_source(catalog, symbols, "Table", object_id)
            table_dependencies.append({"object_node": f"Table {object_id}", "source": {k: resolved_table.get(k) for k in ("status", "source_label")}})
            if resolved_table.get("status") != "resolved":
                table_source_status.append({
                    "table_id": object_id,
                    "status": resolved_table.get("status"),
                    "candidates": resolved_table.get("candidates", []),
                })
                continue
            try:
                metadata = parse_table_metadata(
                    resolved_table["raw_block"], resolved_table["source_path"]
                )
                for field in metadata["fields"].values():
                    field["line"] += resolved_table["object_line_offset"]
                tables[object_id] = metadata
            except ValueError as exc:
                table_source_status.append({
                    "table_id": object_id, "status": "parse_error", "error": str(exc)
                })
        if required_table_ids:
            table_status_counts: dict[str, int] = {}
            for status_item in table_source_status:
                status_name = str(status_item.get("status", "unknown"))
                table_status_counts[status_name] = table_status_counts.get(status_name, 0) + 1
            trace_log(
                f"TABLE METADATA RESOLUTION: required={len(required_table_ids)}; "
                f"loaded={len(tables)}; unavailable={len(table_source_status)}; "
                f"status_counts={table_status_counts}"
            )
        else:
            trace_log("TABLE METADATA RESOLUTION: required=0; loaded=0")
    trace_edges = [
        {
            "src": src,
            "dst": dst,
            "src_depth": depth_by_node[src],
            "dst_depth": depth_by_node[dst],
            "tree_edge": parent_by_node.get(dst) == src,
        }
        for src, targets in adjacency.items() if src in depth_by_node
        for dst in targets if dst in depth_by_node
    ]
    phase_started = time.monotonic()
    trace_log(f"PHASE START: interprocedural CALL effects; edges={len(trace_edges)}; depth={max_interprocedural_depth}")
    interprocedural_analysis = analyze_trace_call_edges(
        trace_edges, catalog, symbols, max_call_depth=max_interprocedural_depth,
        progress_callback=trace_log,
        memoize=memoize_local if checkpoint_identity else None,
    )
    trace_log(f"PHASE COMPLETE: interprocedural CALL effects; analyzed_edges={interprocedural_analysis.get('analyzed_edge_count', 0)}; elapsed={time.monotonic()-phase_started:.1f}s")
    call_effects_by_procedure: dict[str, dict[int, list[dict[str, Any]]]] = {}
    for edge_result in interprocedural_analysis.get("edges", []):
        if edge_result.get("status") != "analyzed":
            continue
        target_map = edge_result.get("caller_state_effect_map", {})
        if not target_map:
            continue
        offset = int(edge_result.get("caller_object_line_offset", 0))
        local_map = call_effects_by_procedure.setdefault(edge_result["src"], {})
        for line, effects in target_map.items():
            absolute_line = int(line) + offset
            local_map.setdefault(absolute_line, []).extend(effects)

    filter_interprocedural_analysis = analyze_trace_filter_edges(
        trace_edges, catalog, symbols, tables,
        max_call_depth=max_interprocedural_depth,
        memoize=memoize_local if checkpoint_identity else None,
    )
    filter_effects_by_procedure: dict[str, dict[int, list[dict[str, Any]]]] = {}
    for edge_result in filter_interprocedural_analysis.get("edges", []):
        if edge_result.get("status") != "analyzed":
            continue
        target_map = edge_result.get("caller_filter_effect_map", {})
        if not target_map:
            continue
        offset = int(edge_result.get("caller_object_line_offset", 0))
        local_map = filter_effects_by_procedure.setdefault(edge_result["src"], {})
        for line, effects in target_map.items():
            absolute_line = int(line) + offset
            local_map.setdefault(absolute_line, []).extend(effects)

    procedures = []
    # Cache only successful condition analyses, keyed by their complete inputs.
    # The global table context is included conservatively because it can affect
    # enrichment and published metadata even when the procedure itself is unchanged.
    prior_conditions = (checkpoint or {}).get("condition_cache", {}) if cache_version_valid else {}
    condition_cache = {}
    condition_cache_hits = 0
    condition_analysis_count = 0
    object_cache: dict[str, dict[str, Any]] = {}
    parsed_object_cache: dict[str, dict[str, Any]] = {}
    for node, depth in sorted(depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):
        row = graph.execute(
            "SELECT node,object_node,name,line,is_local,origin FROM procedures WHERE node=?",
            (node,),
        ).fetchone()
        if not row:
            continue
        object_type, object_id = row["object_node"].rsplit(" ", 1)
        object_id_int = int(object_id)
        key = row["object_node"]
        if key not in object_cache:
            source = _resolve_source(catalog, symbols, object_type, object_id_int)
            object_cache[key] = {
                "object_node": key,
                "source": source,
            }
            if source.get("status") == "resolved":
                trace_log(
                    f"SOURCE RESOLVED: {key}; "
                    f"name={source.get('object_name') or '-'}; "
                    f"file={source.get('source_path')}"
                )
            else:
                trace_log(
                    f"SOURCE {str(source.get('status', 'unknown')).upper()}: "
                    f"{key}; candidates={source.get('candidate_count', 0)}"
                )
        source = object_cache[key]["source"]
        source_public = {
            key: value for key, value in source.items() if key != "raw_block"
        }
        path_nodes = [row["node"]]
        parent = parent_by_node.get(row["node"])
        while parent:
            path_nodes.append(parent)
            parent = parent_by_node.get(parent)
        path_nodes.reverse()
        direct_table_usage = [
            dict(usage_row) for usage_row in graph.execute(
                "SELECT table_node,table_name,usage,count,new_vs_original "
                "FROM table_usage WHERE src=? ORDER BY usage,table_node",
                (row["node"],),
            ).fetchall()
        ]
        item = {
            "node": row["node"],
            "object_node": row["object_node"],
            "procedure": row["name"],
            "depth": depth,
            "origin": row["origin"],
            "is_local": bool(row["is_local"]),
            "graph_line": row["line"],
            "call_path": path_nodes,
            "table_usage": direct_table_usage,
            "source": source_public,
        }
        proc_info = None
        if source["status"] == "resolved":
            proc_info = source["procedures"].get(row["name"].casefold())
            if proc_info:
                item["source_line_start"] = proc_info["line_start"]
                item["source_line_end"] = proc_info["line_end"]
            else:
                item["source_procedure_status"] = "not_found_in_resolved_object"

        condition_key = None
        cached_condition = None
        if analyze_conditions and proc_info and checkpoint_identity:
            condition_key = hashlib.sha256(json.dumps(
                [checkpoint_identity, node, source, tables, table_source_status,
                 call_effects_by_procedure.get(node, {}),
                 filter_effects_by_procedure.get(node, {})],
                ensure_ascii=False, default=str,
            ).encode("utf-8")).hexdigest()
            previous = prior_conditions.get(node, {})
            if previous.get("key") == condition_key:
                result = previous.get("result")
                if isinstance(result, dict) and result.get("status") == "analyzed":
                    cached_condition = deepcopy(result)
        if cached_condition is not None:
            item["condition_analysis"] = cached_condition
            condition_analysis_count += 1
            condition_cache_hits += 1
        elif analyze_conditions and source["status"] != "resolved":
            item["condition_analysis"] = {
                "status": "source_unavailable",
                "reason": source["status"],
                "runtime_evaluated": False,
            }
        elif analyze_conditions and not proc_info:
            item["condition_analysis"] = {
                "status": "procedure_not_found",
                "reason": "Procedure name from dependency graph was not found in resolved source object",
                "runtime_evaluated": False,
            }
        elif analyze_conditions and proc_info:
            try:
                if key not in parsed_object_cache:
                    parsed_object_cache[key] = parse_nav_text(
                        source["raw_block"], source["source_path"]
                    )
                parsed_object = parsed_object_cache[key]
                proc_matches = [
                    proc for proc in parsed_object["procedures"]
                    if proc["name"].casefold() == row["name"].casefold()
                ]
                if len(proc_matches) != 1:
                    raise ValueError(
                        f"Expected one source procedure {row['name']!r}; found {len(proc_matches)}"
                    )
                selected_proc = proc_matches[0]
                raw_lines = selected_proc["raw"].splitlines()
                begin = next((
                    index for index, line in enumerate(raw_lines)
                    if line.strip().upper() == "BEGIN"
                ), None)
                if begin is None:
                    raise ValueError(f"Procedure {row['name']} has no BEGIN block")
                code = "\n".join(raw_lines[begin:])
                line_offset = (
                    source["object_line_offset"] + selected_proc["line_start"] + begin - 1
                )
                tree = analyze_control_flow(
                    code, object_type, object_id, source["object_name"],
                    selected_proc["name"], source["source_path"],
                    line_offset=line_offset,
                )
                variable_source = "\n".join(
                    variable["raw"] for variable in parsed_object["variables"]
                ) + "\n" + selected_proc["raw"]
                variables = parse_record_variables(variable_source)
                default_table_id = parse_source_table_id(source["raw_block"])
                if default_table_id is not None:
                    variables.setdefault("rec", default_table_id)
                if tables:
                    enrich_control_flow(tree["nodes"], variables, tables, default_table_id)
                required_for_procedure = set(variables.values())
                if default_table_id is not None:
                    required_for_procedure.add(default_table_id)
                missing_table_ids = sorted(required_for_procedure - set(tables))
                filters = analyze_record_filter_paths(
                    tree["nodes"], variables, tables, source["source_path"],
                    call_effects=filter_effects_by_procedure.get(node, {}),
                )
                annotate_record_lookup_conditions(tree["nodes"], filters["lookups"])
                assignment_flow = analyze_assignment_flow(
                    tree["nodes"], source["source_path"],
                    call_effects=call_effects_by_procedure.get(node, {}),
                )
                enrich_record_filter_values(filters, assignment_flow)
                if tables:
                    enrich_assignment_flow(assignment_flow, tree["nodes"], variables, tables)
                item["condition_analysis"] = {
                    "status": "analyzed",
                    "nodes": tree["nodes"],
                    "assignment_flow_analysis": assignment_flow,
                    "interprocedural_call_effect_count": sum(
                        len(items) for items in call_effects_by_procedure.get(node, {}).values()
                    ),
                    "interprocedural_filter_effect_count": sum(
                        len(items) for items in filter_effects_by_procedure.get(node, {}).values()
                    ),
                    "record_filter_analysis": filters,
                    "semantic_resolution": {
                        "enabled": bool(tables),
                        "record_variables": variables,
                        "default_source_table_id": default_table_id,
                        "table_ids_loaded": sorted(tables),
                        "missing_table_ids_for_procedure": missing_table_ids,
                        "table_source_status": table_source_status,
                        "runtime_evaluated": False,
                    },
                    "runtime_evaluated": False,
                }
                condition_analysis_count += 1
            except (ValueError, KeyError) as exc:
                item["condition_analysis"] = {
                    "status": "unavailable",
                    "reason": str(exc),
                    "runtime_evaluated": False,
                }
        if condition_key and item.get("condition_analysis", {}).get("status") == "analyzed":
            condition_cache[node] = {"key": condition_key, "result": deepcopy(item["condition_analysis"])}
        procedures.append(item)

    traversal_checkpoint["analysis_cache_version"] = 2
    traversal_checkpoint["local_analysis_cache"] = {k: v for k, v in local_cache.items() if _json_cache_safe(v)}
    traversal_checkpoint["condition_cache"] = {k: v for k, v in condition_cache.items() if _json_cache_safe(v)}
    trace_log(f"CONDITION CACHE: hits={condition_cache_hits}; stored={len(condition_cache)}")
    business_flow: list[dict[str, Any]] = []
    effect_counts: dict[str, int] = {}
    for item in procedures:
        analysis = item.get("condition_analysis", {})
        effects = (
            summarize_all_branch_effects(analysis.get("nodes", []))
            if analysis.get("status") == "analyzed" else []
        )
        for effect in effects:
            action = effect["action"]
            effect_counts[action] = effect_counts.get(action, 0) + 1
        business_flow.append({
            "procedure": item["node"],
            "object_node": item["object_node"],
            "origin": item["origin"],
            "depth": item["depth"],
            "call_path": item["call_path"],
            "source_status": item["source"].get("status"),
            "source": {
                "source_path": item["source"].get("source_path"),
                "source_label": item["source"].get("source_label"),
                "object_name": item["source"].get("object_name"),
            },
            "table_usage": item["table_usage"],
            "effects": effects,
            "effect_count": len(effects),
            "condition_analysis_status": analysis.get("status", "not_requested"),
            "runtime_executed": False,
        })

    origin_by_procedure = {item["node"]: item["origin"] for item in procedures}
    origin_transitions = []
    for edge in trace_edges:
        src_origin = origin_by_procedure.get(edge["src"])
        dst_origin = origin_by_procedure.get(edge["dst"])
        if src_origin and dst_origin and src_origin != dst_origin:
            origin_transitions.append({
                "src": edge["src"],
                "src_origin": src_origin,
                "dst": edge["dst"],
                "dst_origin": dst_origin,
                "tree_edge": edge["tree_edge"],
                "evidence": "dependency_graph_CALL_edge",
                "runtime_executed": False,
            })

    reached_objects = sorted({item["object_node"] for item in procedures})
    trace_log(
        f"CALL GRAPH COMPLETE: {len(reached_objects)} objects; "
        f"{len(procedures)} procedures; {len(trace_edges)} CALL edges; "
        f"truncated={truncated}"
    )
    trace_log("REACHED OBJECTS: " + (", ".join(reached_objects) if reached_objects else "(none)"))
    aggregate_table_usage: list[dict[str, Any]] = []
    if reached_objects:
        placeholders = ",".join("?" for _ in reached_objects)
        aggregate_table_usage = [
            dict(row) for row in graph.execute(
                "SELECT table_node,table_name,usage,SUM(count) AS count,"
                "MAX(new_vs_original) AS new_vs_original "
                f"FROM table_usage WHERE src_object IN ({placeholders}) "
                "GROUP BY table_node,table_name,usage ORDER BY usage,table_node",
                tuple(reached_objects),
            ).fetchall()
        ]
    origin_counts: dict[str, int] = {}
    source_status_counts: dict[str, int] = {}
    condition_node_counts = {"if": 0, "case": 0}
    def count_conditions(value: Any) -> None:
        if isinstance(value, dict):
            kind = value.get("type")
            if kind in condition_node_counts:
                condition_node_counts[kind] += 1
            for child in value.values():
                if isinstance(child, (dict, list)):
                    count_conditions(child)
        elif isinstance(value, list):
            for child in value:
                count_conditions(child)
    for item in procedures:
        origin_counts[item["origin"]] = origin_counts.get(item["origin"], 0) + 1
        status = item["source"]["status"]
        source_status_counts[status] = source_status_counts.get(status, 0) + 1
        analysis = item.get("condition_analysis", {})
        if analysis.get("status") == "analyzed":
            count_conditions(analysis.get("nodes", []))
    return {
        "start": start_label,
        "max_depth": max_depth,
        "max_nodes": max_nodes,
        "procedure_count": len(procedures),
        "edge_count": len(trace_edges),
        "truncated": truncated,
        "completed_depth": completed_depth,
        "visited_node_count": len(depth_by_node),
        "resumed_from_depth": resumed_from_depth,
        "traversal_checkpoint": traversal_checkpoint,
        "conditions_analyzed": bool(analyze_conditions),
        "condition_analysis_count": condition_analysis_count,
        "table_metadata_count": len(tables),
        "table_dependencies": table_dependencies,
        "table_dependency_coverage_complete": table_dependency_coverage_complete and not table_source_status,
        "table_source_status": table_source_status,
        "procedures": procedures,
        "business_flow": business_flow,
        "origin_transitions": origin_transitions,
        "call_edges": trace_edges,
        "interprocedural_analysis": interprocedural_analysis,
        "interprocedural_filter_analysis": filter_interprocedural_analysis,
        "table_usage_summary": aggregate_table_usage,
        "process_summary": {
            "procedure_count": len(procedures),
            "call_edge_count": len(trace_edges),
            "origin_counts": origin_counts,
            "source_status_counts": source_status_counts,
            "table_count": len({row["table_node"] for row in aggregate_table_usage}),
            "table_usage_counts": {
                usage: sum(row["count"] for row in aggregate_table_usage if row["usage"] == usage)
                for usage in sorted({row["usage"] for row in aggregate_table_usage})
            },
            "condition_node_counts": condition_node_counts,
            "branch_effect_counts": dict(sorted(effect_counts.items())),
            "business_flow_procedure_count": len(business_flow),
            "origin_transition_count": len(origin_transitions),
            "object_dispatch_target_count": len(object_dispatch_targets),
            "unresolved_call_target_count": len(unresolved_call_targets),
        },
        "object_dispatch_targets": [
            {"src": src, "dst": dst,
             "reason": "CALL target is an indexed NAV object, not a procedure",
             "expanded": False}
            for src, dst in sorted(object_dispatch_targets)
        ],
        "unresolved_call_targets": [
            {"src": src, "dst": dst,
             "reason": "CALL target is neither an indexed procedure nor an indexed object"}
            for src, dst in sorted(unresolved_call_targets)
        ],
        "semantics": {
            "graph_source": "existing dependency graph CALL edges",
            "source_resolution": "exact object type/id; symbol source_file labels used to disambiguate",
            "condition_analysis": (
                "static IF/ELSE/CASE, assignment, filter and branch-effect analysis for resolved procedures"
                if analyze_conditions else "not requested"
            ),
            "interprocedural_analysis": "direct call-site bindings and explicit callee VAR mutations for discovered CALL edges",
            "runtime_evaluated": False,
            "limitations": [
                "Only CALL edges already present in the dependency graph are traversed.",
                "CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.",
                "Only CALL targets absent from both the procedure and object indexes are classified as unresolved.",
                "Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.",
                "Missing or ambiguous source exports are reported rather than inferred.",
                "Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.",
            "Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.",
            ],
        },
    }

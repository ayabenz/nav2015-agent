"""Unified static invocation/reference graph for NAV 2015 objects.

Edges preserve their evidence class. This graph is not a runtime call log.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from typing import Any


def build_invocation_graph(
    graph,
    *,
    source_entrypoints: dict[str, Any] | None = None,
    extended_entrypoints: dict[str, Any] | None = None,
    entrypoint_call_mapping: dict[str, Any] | None = None,
    max_depth: int = 6,
    max_nodes: int = 20000,
    max_roots: int = 2000,
) -> dict[str, Any]:
    if max_depth < 0 or max_nodes < 1 or max_roots < 1:
        raise ValueError("max_depth must be non-negative and max_nodes/max_roots positive")
    source_entrypoints = source_entrypoints or {}
    extended_entrypoints = extended_entrypoints or {}
    entrypoint_call_mapping = entrypoint_call_mapping or {}
    edges: list[dict[str, Any]] = []
    roots: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    non_invocation_references: list[dict[str, Any]] = []
    known_objects = {str(r[0]).casefold(): str(r[0]) for r in graph.execute("SELECT node FROM objects")}
    known_procs = {str(r[0]).casefold(): str(r[0]) for r in graph.execute("SELECT node FROM procedures")}

    def add_edge(src: str | None, dst: str | None, kind: str, evidence: str, **meta: Any) -> None:
        if not src or not dst:
            return
        edges.append({
            "source": src, "target": dst, "edge_type": kind, "evidence": evidence,
            "runtime_invoked": False, "execution_order_proven": False, **meta,
        })

    for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
        add_edge(str(src), str(dst), "static_call", "dependency_graph_CALL_edge")

    for item in extended_entrypoints.get("typed_variable_calls", []):
        owner = str(item.get("caller_object") or "")
        scope = str(item.get("caller_scope") or "")
        src = owner if scope in ("", "<object>") else f"{owner}.{scope}"
        target_procedure = item.get("target_procedure")
        target_object = item.get("target_object")
        method_semantics = item.get("method_semantics")
        metadata = {"source_file": item.get("source"), "receiver": item.get("receiver"),
                    "method": item.get("method"), "resolution": item.get("resolution")}
        if target_procedure:
            add_edge(src, target_procedure, "typed_procedure_call", "unique_typed_procedure", **metadata)
        elif method_semantics == "object_dispatch":
            if str(target_object or "").casefold() in known_objects:
                add_edge(src, target_object, "typed_object_dispatch", "known_NAV_object_dispatch_method", **metadata)
            else:
                unresolved.append({"source": src, "target": target_object, "edge_type": "typed_object_dispatch",
                                   "expression": item.get("method"), "reason": "typed dispatch target is not indexed"})
        elif method_semantics == "platform_api":
            non_invocation_references.append({"source": src, "target": target_object,
                                              "method": item.get("method"), "receiver_type": item.get("receiver_type"),
                                              "evidence": "typed_platform_api_method_not_object_dispatch",
                                              "source_file": item.get("source")})
        else:
            unresolved.append({"source": src, "target": target_object, "edge_type": "typed_procedure_unresolved",
                               "expression": item.get("method"),
                               "reason": "typed target object known; procedure method not found in graph metadata"})

    for item in extended_entrypoints.get("dynamic_run_targets", []):
        owner = str(item.get("caller_object") or "")
        scope = str(item.get("caller_scope") or "")
        src = owner if scope in ("", "<object>") else f"{owner}.{scope}"
        target = item.get("resolved_target")
        if target and str(target).casefold() in known_objects:
            add_edge(src, target, "dynamic_run_resolved", item.get("resolution_evidence", "static_RUN_target"),
                     source_file=item.get("source"), expression=item.get("expression"))
        elif target:
            unresolved.append({"source": src, "target": target, "edge_type": "dynamic_run_target_not_indexed",
                               "expression": item.get("expression"),
                               "reason": "static target expression resolved, but no exact object exists in the dependency graph"})
        else:
            unresolved.append({"source": src, "edge_type": "dynamic_run_unresolved",
                               "expression": item.get("expression"), "reason": item.get("unresolved_reason")})

    # Event dispatch is connected only for exact publisher object + event name matches.
    publishers = extended_entrypoints.get("event_publishers", [])
    subscribers = extended_entrypoints.get("event_subscribers", [])
    for pub in publishers:
        for sub in subscribers:
            event_object = sub.get("event_object_type")
            if sub.get("event_object_id") is not None:
                event_object = f"{event_object} {sub['event_object_id']}"
            elif sub.get("event_object_name"):
                rows = graph.execute(
                    "SELECT node FROM objects WHERE type=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                    (sub.get("event_object_type"), sub.get("event_object_name")),
                ).fetchall()
                event_object = str(rows[0][0]) if len(rows) == 1 else None
            if (str(pub.get("publisher_object", "")).casefold() == str(event_object or "").casefold()
                    and str(pub.get("event_name", "")).casefold() == str(sub.get("event_name", "")).casefold()):
                target = sub.get("subscriber_object")
                if sub.get("subscriber_procedure"):
                    target = f"{target}.{sub['subscriber_procedure']}"
                add_edge(pub.get("publisher_object"), target, "event_subscription",
                         "exact_publisher_object_and_event_name_match",
                         event_name=pub.get("event_name"), publisher_source=pub.get("source"),
                         subscriber_source=sub.get("source"))

    for item in extended_entrypoints.get("job_queue", []):
        if item.get("kind") in {"job_queue_source_consumer_candidate", "standard_job_queue_entry_table"}:
            roots.append({"node": item.get("object"), "root_kind": "possible_job_queue_start",
                          "evidence": item.get("evidence"), "runtime_configured": False})

    for item in extended_entrypoints.get("table_field_triggers", []):
        roots.append({"node": item.get("entry_id"), "root_kind": "possible_table_field_trigger",
                      "object": item.get("object"), "field_id": item.get("field_id"),
                      "trigger": item.get("trigger"), "source": item.get("source"),
                      "line_start": item.get("line_start"), "runtime_invoked": False})
        # Branch-level targets are more precise than flattening all branch bodies.
        for mapped in item.get("branch_call_mapping", []):
            for target in mapped.get("direct_targets", []):
                add_edge(item.get("entry_id"), target.get("target"), "table_trigger_branch_call",
                         "branch_scoped_source_mapping", branch_path=mapped.get("branch_path"),
                         condition=mapped.get("condition"), branch=mapped.get("branch"))

    for entry in source_entrypoints.get("entries", []):
        node = entry.get("object")
        if node:
            roots.append({"node": node, "root_kind": entry.get("entry_kind", "source_entrypoint"),
                          "evidence": "source_entrypoint_declaration", "source": entry.get("source"),
                          "line": entry.get("line"), "runtime_invoked": False})
        if entry.get("target"):
            add_edge(node, entry.get("target"), "declared_run_target", "source_entrypoint_target",
                     source=entry.get("source"))

    for entry in entrypoint_call_mapping.get("entries", []):
        owner = entry.get("object")
        for target in entry.get("direct_targets", []):
            target_node = target.get("target") if isinstance(target, dict) else target
            add_edge(owner, target_node, "entrypoint_direct_target",
                     (target.get("kind") if isinstance(target, dict) else "entrypoint_call_mapping"),
                     entry_id=entry.get("entry_id"))

    # Traverse only edges whose semantics represent a statically identified possible
    # reference. Job queue declarations and field-trigger roots are kept as separate
    # roots; they are not rewritten as ordinary calls.
    adjacency: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for edge in edges:
        adjacency[str(edge["source"]).casefold()].append(edge)
    traversals = []
    traversed_roots = roots[:max_roots]
    for root in traversed_roots:
        start = str(root.get("node") or "")
        if not start:
            continue
        queue = deque([(start, 0, [start])])
        visited: dict[str, int] = {}
        reached_edge_types: Counter[str] = Counter()
        truncated = False
        while queue:
            node, depth, path = queue.popleft()
            key = node.casefold()
            if key in visited and visited[key] <= depth:
                continue
            if len(visited) >= max_nodes:
                truncated = True
                break
            visited[key] = depth
            if depth >= max_depth:
                continue
            for edge in adjacency.get(key, []):
                reached_edge_types[str(edge["edge_type"])] += 1
                target = str(edge["target"])
                if target.casefold() not in visited:
                    queue.append((target, depth + 1, path + [target]))
        traversals.append({
            **root, "start_node": start,
            "reached_nodes": sorted(visited, key=lambda n: (visited[n], n)),
            "reached_edge_count": sum(reached_edge_types.values()),
            "reached_edge_types": dict(sorted(reached_edge_types.items())),
            "max_depth": max_depth, "max_nodes": max_nodes, "truncated": truncated,
            "runtime_invoked": False, "execution_order_proven": False,
        })

    # Stable de-duplication keeps JSON output bounded when multiple scanners report
    # the same edge, while retaining different evidence types as distinct edges.
    unique: dict[tuple[str, str, str, str], dict[str, Any]] = {}
    for edge in edges:
        key = (str(edge["source"]).casefold(), str(edge["target"]).casefold(),
               str(edge["edge_type"]), str(edge["evidence"]))
        unique.setdefault(key, edge)
    edges = sorted(unique.values(), key=lambda e: (e["source"], e["edge_type"], e["target"]))
    return {
        "edge_count": len(edges), "edges": edges,
        "root_count": len(roots), "roots": roots,
        "traversal_count": len(traversals), "traversals": traversals,
        "untraversed_root_count": max(0, len(roots) - len(traversals)),
        "root_limit": max_roots,
        "unresolved_count": len(unresolved), "unresolved": unresolved,
        "non_invocation_reference_count": len(non_invocation_references),
        "non_invocation_references": non_invocation_references,
        "semantics": {
            "runtime_invoked": False, "execution_order_proven": False,
            "meaning": "bounded static invocation/reference reachability, not runtime execution",
            "limitations": [
                "Typed calls with unresolved procedure names remain object-level or unresolved evidence.",
                "Dynamic RUN is traversed only when the target is statically resolved and exists in the indexed object catalog.",
                "Typed platform API methods such as SETTABLEVIEW/SETRECORD are recorded as references, not object invocations; only known dispatch methods become invocation edges.",
                "Event edges require exact publisher object and event-name equality; parameter/signature compatibility is not validated.",
                "Job Queue declarations and Table field triggers are possible entry roots, not proof of configured or fired execution.",
                "CALL edges describe static dependency references, not runtime invocation or ordering.",
                "Traversal output stores reached node sets and edge-type counts, not repeated edge payloads, to bound artifact size.",
                "Root traversal is capped by max_roots; roots beyond the cap remain listed but are not traversed.",
                "External dispatch, RecordRef/FieldRef, reflection, runtime configuration and unsupported syntax may be absent.",
            ],
        },
    }


def summarize_invocation_coverage(invocation_graph: dict[str, Any]) -> dict[str, Any]:
    reached: set[str] = set()
    for traversal in invocation_graph.get("traversals", []):
        reached.update(str(node).casefold() for node in traversal.get("reached_nodes", []))
    edges = invocation_graph.get("edges", [])
    return {
        "root_count": invocation_graph.get("root_count", 0),
        "untraversed_root_count": invocation_graph.get("untraversed_root_count", 0),
        "edge_count": invocation_graph.get("edge_count", 0),
        "objects_reached": sorted(node for node in reached if "." not in node and "field[" not in node.casefold()),
        "nodes_reached_count": len(reached),
        "unresolved_count": invocation_graph.get("unresolved_count", 0),
        "non_invocation_reference_count": invocation_graph.get("non_invocation_reference_count", 0),
        "truncated_traversal_count": sum(bool(item.get("truncated")) for item in invocation_graph.get("traversals", [])),
        "edge_types": dict(sorted({kind: sum(edge.get("edge_type") == kind for edge in edges)
                                   for kind in {edge.get("edge_type") for edge in edges}}.items())),
        "runtime_invoked": False, "execution_order_proven": False,
    }

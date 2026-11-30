"""Company-wide coverage of NAV objects by static entry-point evidence."""
from __future__ import annotations

from collections import Counter
from typing import Any


def build_object_entrypoint_coverage(
    graph,
    *,
    source_entrypoints: dict[str, Any] | None = None,
    extended_entrypoints: dict[str, Any] | None = None,
    entrypoint_call_mapping: dict[str, Any] | None = None,
    source_object_keys: set[str] | None = None,
    invocation_graph: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Classify every indexed object by the static entry-point evidence found for it.

    This is a coverage inventory, not a claim that any entry point is invoked.
    Object keys must use the graph's canonical 'Type ID' spelling.
    """
    source_entrypoints = source_entrypoints or {}
    extended_entrypoints = extended_entrypoints or {}
    entrypoint_call_mapping = entrypoint_call_mapping or {}
    invocation_graph = invocation_graph or {}
    source_object_keys = {str(item).casefold() for item in (source_object_keys or set())}

    rows = graph.execute(
        "SELECT node,type,id,name,origin,procedures FROM objects ORDER BY type,id"
    ).fetchall()
    objects: dict[str, dict[str, Any]] = {}
    for row in rows:
        node = str(row["node"])
        objects[node.casefold()] = {
            "object": node,
            "type": str(row["type"]),
            "id": int(row["id"]),
            "name": row["name"],
            "origin": row["origin"],
            "procedure_count": int(row["procedures"] or 0),
            "source_export_present": node.casefold() in source_object_keys if source_object_keys else None,
            "evidence_kinds": [],
            "evidence_count": 0,
            "targeted_by_static_entrypoint": False,
            "called_from_entrypoint_body": False,
        }

    def add(node: Any, kind: str, *, target: bool = False, called: bool = False) -> None:
        if not node:
            return
        key = str(node).casefold()
        item = objects.get(key)
        if item is None:
            return
        item["evidence_kinds"].append(kind)
        item["targeted_by_static_entrypoint"] |= target
        item["called_from_entrypoint_body"] |= called

    for entry in source_entrypoints.get("entries", []):
        add(entry.get("object"), f"source:{entry.get('entry_kind', 'declaration')}")
        add(entry.get("target"), "source:RunObject_target", target=True)

    for item in extended_entrypoints.get("typed_variable_calls", []):
        add(item.get("caller_object"), "extended:typed_variable_call")
        semantics = item.get("method_semantics")
        if semantics == "platform_api":
            add(item.get("target_object"), "extended:typed_object_api_reference")
        elif item.get("target_procedure") or semantics == "object_dispatch":
            add(item.get("target_object"), "extended:typed_call_target", target=True, called=True)
        else:
            add(item.get("target_object"), "extended:typed_unresolved_method_target_reference")
    for item in extended_entrypoints.get("dynamic_run_targets", []):
        add(item.get("caller_object"), "extended:dynamic_RUN")
        add(item.get("resolved_target"), "extended:resolved_RUN_target", target=True)
    for item in extended_entrypoints.get("event_subscribers", []):
        add(item.get("subscriber_object"), "extended:EventSubscriber")
    for item in extended_entrypoints.get("event_publishers", []):
        add(item.get("publisher_object"), "extended:event_publisher")
    for item in extended_entrypoints.get("table_field_triggers", []):
        add(item.get("object"), "extended:Table_field_trigger")

    for entry in entrypoint_call_mapping.get("entries", []):
        owner = entry.get("object")
        add(owner, "entrypoint_call_mapping:owner")
        for target in entry.get("direct_targets", []):
            target_node = target.get("target") if isinstance(target, dict) else target
            add(target_node, "entrypoint_call_mapping:direct_target", target=True, called=True)
        for procedure in entry.get("reachable_procedures", []):
            target_node = procedure.get("node") if isinstance(procedure, dict) else procedure
            if target_node and "." in str(target_node):
                add(str(target_node).rsplit(".", 1)[0], "entrypoint_call_mapping:reachable_procedure", called=True)

    # Add a separate evidence kind for nodes reached through the unified
    # static invocation graph. This does not overwrite direct-entrypoint flags.
    for traversal in invocation_graph.get("traversals", []):
        start_node = traversal.get("start_node")
        for reached_node in traversal.get("reached_nodes", []):
            node = str(reached_node)
            object_node = node.rsplit(".", 1)[0] if "." in node else node
            if object_node.casefold() != str(start_node or "").casefold():
                add(object_node, "invocation_graph:transitive_static_reachability", called=True)

    counts = Counter()
    for item in objects.values():
        item["evidence_kinds"] = sorted(set(item["evidence_kinds"]))
        item["evidence_count"] = len(item["evidence_kinds"])
        if item["evidence_count"]:
            item["coverage_status"] = "has_static_entrypoint_evidence"
        else:
            item["coverage_status"] = "no_indexed_entrypoint_evidence"
        counts[item["coverage_status"]] += 1

    inventory = sorted(objects.values(), key=lambda item: (item["type"].casefold(), item["id"]))
    no_evidence = [item["object"] for item in inventory if not item["evidence_count"]]
    missing_exports = [
        item["object"] for item in inventory
        if item["source_export_present"] is False
    ]
    return {
        "object_count": len(inventory),
        "objects_with_entrypoint_evidence": counts["has_static_entrypoint_evidence"],
        "objects_without_indexed_entrypoint_evidence": counts["no_indexed_entrypoint_evidence"],
        "source_export_presence_checked": bool(source_object_keys),
        "objects_missing_source_export": len(missing_exports),
        "coverage_ratio": (
            counts["has_static_entrypoint_evidence"] / len(inventory)
            if inventory else 0.0
        ),
        "objects": inventory,
        "objects_without_entrypoint_evidence": no_evidence,
        "objects_missing_source_export_list": missing_exports,
        "semantics": {
            "runtime_invoked": False,
            "coverage_meaning": "presence of indexed source-declared entry-point, mapped call, or bounded static invocation-graph evidence",
            "no_evidence_meaning": "not reached by the scanned static evidence; not proof the object is unused",
            "limitations": [
                "Objects without indexed evidence may be invoked by runtime configuration, external integrations, dynamic dispatch or unindexed triggers.",
                "A source declaration or graph edge does not prove runtime invocation or execution order.",
                "Invocation-graph reachability is static and bounded; indirect evidence is labeled separately from direct declarations.",
                "Only exact canonical object references are matched; unresolved names and expressions remain outside object coverage.",
                "A non-empty source export set is required to classify missing source exports; otherwise source_export_present is null.",\n                "Typed platform API methods are object references, not invocation evidence; only dispatch methods and resolved procedure calls count as calls.",
            ],
        },
    }

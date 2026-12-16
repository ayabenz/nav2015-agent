"""Resolve conservative per-entry-point source calls against the NAV graph."""
from __future__ import annotations

import re
import sqlite3
from collections import deque
from typing import Any

STRING_RE = re.compile(r"'(?:[^']|'')*'")


def _mask_non_code(text: str) -> str:
    text = STRING_RE.sub(" ", text)
    text = re.sub(r"//[^\n]*", " ", text)
    return re.sub(r"\{[^{}]*\}", " ", text)


def build_entrypoint_call_index(graph: sqlite3.Connection) -> dict[str, Any]:
    """Read immutable graph metadata once for many branch mapping requests.

    Caller owns the graph connection and must only reuse this index while the
    graph is unchanged. All row orders match the former uncached reads.
    """
    objects = {
        str(node).casefold(): str(node)
        for (node,) in graph.execute("SELECT node FROM objects")
    }
    procedures = graph.execute(
        "SELECT node, object_node, name FROM procedures ORDER BY node"
    ).fetchall()
    by_object: dict[str, list[tuple[str, str]]] = {}
    for node, object_node, name in procedures:
        by_object.setdefault(str(object_node).casefold(), []).append((str(name), str(node)))

    adjacency: dict[str, list[str]] = {}
    for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
        adjacency.setdefault(str(src).casefold(), []).append(str(dst))

    # Existing immutable NAV depgraph has no table_usage(src) index.
    # Running SELECT ... WHERE src=? for every reached procedure causes
    # repeated full scans of ~54K rows. One rowid-ordered read preserves
    # exactly the former per-procedure result order and indexed evidence.
    table_usage_by_source: dict[str, list[tuple]] = {}
    try:
        for src, table_node, table_name, usage, count in graph.execute(
            "SELECT src,table_node,table_name,usage,count FROM table_usage ORDER BY rowid"
        ):
            table_usage_by_source.setdefault(str(src), []).append(
                (table_node, table_name, usage, count)
            )
    except sqlite3.OperationalError:
        # Older graphs may have no table_usage table.
        table_usage_by_source = {}
    labels = {str(row[0]).casefold(): str(row[0]) for row in procedures}

    return {
        "objects": objects,
        "procedures": procedures,
        "by_object": by_object,
        "adjacency": adjacency,
        "table_usage_by_source": table_usage_by_source,
        "labels": labels,
    }


def map_entrypoint_calls(
    graph: sqlite3.Connection,
    entry_bodies: dict[str, Any],
    *,
    max_depth: int = 5,
    max_nodes: int = 5000,
    precomputed_index: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Map unique same-object procedure identifiers and explicit RUN targets."""
    if max_depth < 0 or max_nodes < 1:
        raise ValueError("max_depth must be non-negative and max_nodes positive")

    index = precomputed_index if precomputed_index is not None else build_entrypoint_call_index(graph)
    objects = index["objects"]
    procedures = index["procedures"]
    by_object = index["by_object"]
    adjacency = index["adjacency"]
    table_usage_by_source = index["table_usage_by_source"]
    labels = index["labels"]

    # Reuse compiled patterns across entrypoints of the same NAV object.
    pattern_cache: dict[str, list[tuple[re.Pattern[str], str]]] = {}
    named_run_cache: dict[tuple[str, str], list[str]] = {}
    mapped: list[dict[str, Any]] = []
    for entry in entry_bodies.get("entries", []):
        owner = str(entry.get("object", ""))
        body = _mask_non_code(str(entry.get("body", "")))
        direct: list[dict[str, Any]] = []
        unresolved: list[dict[str, Any]] = []
        seen: set[str] = set()

        owner_key = owner.casefold()
        if owner_key not in pattern_cache:
            pattern_cache[owner_key] = [
                (re.compile(r'(?<![\\w."])' + re.escape(name.strip('"')) + r"\\s*(?:\\(|;)", re.I), node)
                for name, node in by_object.get(owner_key, [])
            ]
        for pattern, proc_node in pattern_cache[owner_key]:
            if pattern.search(body) and proc_node.casefold() not in seen:
                seen.add(proc_node.casefold())
                direct.append({
                    "target": proc_node,
                    "kind": "local_procedure_name_match",
                    "confidence": "source_identifier_match",
                })

        run_re = re.compile(
            r"\b(CODEUNIT|REPORT|PAGE|XMLPORT)\s*\.\s*RUN(?:MODAL)?\s*\(\s*"
            r"(?:\1\s*::\s*)?(?:(\d+)|\"([^\"]+)\"|([A-Za-z_][A-Za-z0-9_]*))",
            re.I,
        )
        for match in run_re.finditer(body):
            kind = match.group(1).title().replace("Xmlport", "XMLport")
            object_node = None
            if match.group(2):
                object_node = f"{kind} {int(match.group(2))}"
            elif match.group(3):
                lookup_key = (kind.casefold(), match.group(3).casefold())
                if lookup_key not in named_run_cache:
                    named_run_cache[lookup_key] = [str(row[0]) for row in graph.execute(
                        "SELECT node FROM objects WHERE type=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                        (kind, match.group(3)),
                    ).fetchall()]
                rows = named_run_cache[lookup_key]
                if len(rows) == 1:
                    object_node = rows[0]
            if object_node and object_node.casefold() in objects:
                target = objects[object_node.casefold()]
                if target.casefold() not in seen:
                    seen.add(target.casefold())
                    direct.append({
                        "target": target,
                        "kind": "explicit_run_object",
                        "confidence": "explicit_object_reference",
                    })
            else:
                unresolved.append({
                    "expression": match.group(0),
                    "reason": "RUN target is not uniquely resolvable from graph metadata",
                })

        roots = [item["target"] for item in direct if "." in item["target"]]
        reached: dict[str, int] = {}
        parents: dict[str, str] = {}
        queue = deque((root, 0) for root in roots)
        truncated = False
        while queue:
            node, depth = queue.popleft()
            key = node.casefold()
            if key in reached:
                continue
            if len(reached) >= max_nodes:
                truncated = True
                break
            reached[key] = depth
            if depth >= max_depth:
                continue
            for target in adjacency.get(key, []):
                if target.casefold() not in reached:
                    parents[target.casefold()] = key
                    queue.append((target, depth + 1))

        procedures_out = []
        for key, depth in sorted(reached.items(), key=lambda item: (item[1], item[0])):
            path = [labels.get(key, key)]
            parent = parents.get(key)
            while parent:
                path.append(labels.get(parent, parent))
                parent = parents.get(parent)
            path.reverse()
            procedures_out.append({
                "node": labels.get(key, key),
                "depth": depth,
                "call_path": path,
            })

        # Aggregate indexed Table usage for every reachable procedure. This is
        # downstream static effect inventory, not a claim that the trigger ran
        # or that a particular IF/ELSE branch invoked the procedure.
        usage_by_table: dict[str, dict[str, Any]] = {}
        for procedure_item in procedures_out:
            usage_rows = table_usage_by_source.get(procedure_item["node"], ())
            for table_node, table_name, usage, count in usage_rows:
                key = str(table_node)
                table_item = usage_by_table.setdefault(key, {
                    "table_node": str(table_node), "table_name": str(table_name),
                    "usages": {}, "reference_count": 0, "contributing_procedures": [],
                })
                usage_key = str(usage)
                table_item["usages"][usage_key] = table_item["usages"].get(usage_key, 0) + int(count or 0)
                table_item["reference_count"] += int(count or 0)
                table_item["contributing_procedures"].append({
                    "procedure": procedure_item["node"],
                    "depth": procedure_item["depth"],
                    "call_path": procedure_item["call_path"],
                    "usage": usage_key,
                    "count": int(count or 0),
                })
        downstream_table_usage = sorted(usage_by_table.values(), key=lambda item: item["table_node"])
        mapped.append({
            "entry_id": entry.get("entry_id"),
            "object": owner,
            "entry_kind": entry.get("entry_kind"),
            "line_start": entry.get("line_start"),
            "line_end": entry.get("line_end"),
            "direct_targets": direct,
            "reachable_procedures": procedures_out,
            "downstream_table_usage": downstream_table_usage,
            "unresolved_calls": unresolved,
            "truncated": truncated,
            "runtime_executed": False,
            "call_order_proven": False,
            "semantics": "Static source identifier and explicit RUN-reference mapping; not proof of runtime invocation.",
        })

    return {
        "entry_count": len(mapped),
        "entries": mapped,
        "semantics": {
            "runtime_executed": False,
            "limitations": [
                "Only call-shaped, unique same-object procedure identifiers and explicit RUN object references are resolved.",
                "Typed variable method calls, ambiguous identifiers, function-return shorthand, event dispatch, dynamic RUN and indirect calls remain unresolved.",
                "Object RUN targets are reported without expanding object-wide procedures as if they belonged to this individual entry.",
                "Downstream Table usage is aggregated from indexed procedure references and is not correlated to a specific branch or runtime execution.",
            ],
        },
    }

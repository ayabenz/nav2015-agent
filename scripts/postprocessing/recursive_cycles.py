"""Independent, read-only SCC analysis of persisted NAV CALL graphs."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import zipfile

VERSION = 1


def analyze_cycles(nodes, edges, *, coverage="unknown"):
    nodes = set(nodes)
    edges = set(tuple(edge) for edge in edges)
    nodes.update(n for edge in edges for n in edge)
    forward = {n: [] for n in sorted(nodes)}
    reverse = {n: [] for n in sorted(nodes)}
    for src, dst in sorted(edges):
        forward[src].append(dst)
        reverse[dst].append(src)
    # Iterative Kosaraju: no Python recursion limit, O(V+E) traversal.
    seen, order = set(), []
    for root in forward:
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(forward[root]))]
        while stack:
            node, children = stack[-1]
            child = next(children, None)
            if child is None:
                order.append(node)
                stack.pop()
            elif child not in seen:
                seen.add(child)
                stack.append((child, iter(forward[child])))
    assigned, components = set(), []
    for root in reversed(order):
        if root in assigned:
            continue
        assigned.add(root)
        stack, members = [root], []
        while stack:
            node = stack.pop()
            members.append(node)
            for child in reverse[node]:
                if child not in assigned:
                    assigned.add(child)
                    stack.append(child)
        members.sort()
        if len(members) > 1 or (root, root) in edges:
            components.append(members)
    cycles = []
    for members in sorted(components):
        member_set = set(members)
        internal = [[src, dst] for src in members for dst in forward[src]
                    if dst in member_set]
        cycles.append({
            "kind": "direct" if len(members) == 1 else "mutual",
            "members": members,
            "objects": sorted({n.rsplit(".", 1)[0] for n in members}),
            "direct_recursive_members": [n for n in members if (n, n) in edges],
            "call_edges": internal,
        })
    identity = {"version": VERSION, "algorithm_sha256": hashlib.sha256(
        Path(__file__).read_bytes()).hexdigest(), "nodes": sorted(nodes),
        "edges": sorted(edges), "coverage": coverage}
    return {"schema_version": VERSION, "scc_fingerprint": hashlib.sha256(
        json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest(), "coverage": coverage, "node_count": len(nodes),
        "edge_count": len(edges), "cycle_count": len(cycles), "cycles": cycles}


def analyze_trace(trace):
    checkpoint = trace.get("traversal_checkpoint") or {}
    nodes = set(checkpoint.get("depth_by_node", {}))
    edges = [(e["src"], e["dst"]) for e in trace["call_edges"]]
    coverage = "partial" if (checkpoint.get("frontier") or
        checkpoint.get("truncated") or trace.get("truncated") or
        trace.get("unresolved_call_targets") or trace.get("object_dispatch_targets")
    ) else "observed_static_graph"
    return analyze_cycles(nodes, edges, coverage=coverage)


def analyze_inventory(payload):
    return {candidate: analyze_trace(trace)
            for candidate, trace in sorted(payload["traces"].items())
            if "call_edges" in trace}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve() or args.output.exists():
        parser.error("output must be a new separate file")
    if args.input.suffix == ".zip":
        with zipfile.ZipFile(args.input) as archive:
            result = analyze_inventory(json.loads(archive.read("process_inventory.json")))
    elif args.input.suffix in {".db", ".sqlite", ".sqlite3"}:
        with sqlite3.connect(args.input.resolve().as_uri() + "?mode=ro", uri=True) as db:
            nodes = {r[0] for r in db.execute("SELECT node FROM procedures")}
            edges = [(src, dst) for src, dst in db.execute(
                "SELECT src, dst FROM edges WHERE kind = 'CALL'")
                if src in nodes and dst in nodes]
        result = analyze_cycles(nodes, edges, coverage="observed_global_static_graph")
    else:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        result = analyze_inventory(payload) if "traces" in payload else analyze_trace(payload)
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write("\n")


if __name__ == "__main__":
    main()

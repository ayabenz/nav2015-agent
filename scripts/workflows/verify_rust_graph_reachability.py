#!/usr/bin/env python3
"""Reference reachability comparator over immutable NAV SQLite CALL edges."""
import argparse
import json
import sqlite3
from collections import defaultdict, deque
from pathlib import Path


def reference(graph_path, start, depth, limit):
    if limit < 1:
        raise ValueError("positive node bound required")
    graph = defaultdict(list)
    uri = graph_path.resolve().as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        for src, dst in db.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
            graph[src].append(dst)
    q = deque([(start, 0)])
    visited = set()
    nodes = []
    depths = {}
    edges = []
    truncated = False
    while q:
        node, level = q.popleft()
        if node in visited:
            continue
        visited.add(node)
        if len(nodes) >= limit:
            truncated = True
            break
        nodes.append(node)
        depths[node] = level
        if level < depth:
            for child in graph[node]:
                edges.append([node, child])
                if child not in visited:
                    q.append((child, level+1))
    return {
        "start": start, "max_depth": depth, "max_nodes": limit,
        "nodes": nodes, "depths": depths, "edges": edges, "truncated": truncated
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--graph",type=Path,required=True)
    p.add_argument("--rust",type=Path,required=True)
    p.add_argument("--start",default="Codeunit 80")
    p.add_argument("--depth",type=int,default=3)
    p.add_argument("--limit",type=int,default=5000)
    p.add_argument("--report",type=Path,required=True)
    args=p.parse_args()
    expected=reference(args.graph,args.start,args.depth,args.limit)
    actual=json.loads(args.rust.read_text())
    same=actual==expected
    result={"match":same, "node_count":len(expected["nodes"]),
            "call_edges":len(expected["edges"]), "truncated":expected["truncated"],
            "start":args.start,"depth":args.depth,"max_nodes":args.limit,
            "mismatched_keys":[k for k in expected if expected[k]!=actual.get(k)]}
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    if not same:
        raise SystemExit("Rust graph traversal differs from Python reference")


if __name__=="__main__":
    main()

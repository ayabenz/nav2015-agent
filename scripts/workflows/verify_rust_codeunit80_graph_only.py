#!/usr/bin/env python3
"""Fast, fail-closed Codeunit 80 CALL graph comparison.

Only reads the pinned Python candidate graph/checkpoint/metadata and the
standalone Rust CALL-index traversal. Never runs or claims full canonical parity.
Full artifact acceptance remains in verify_native_codeunit80_contract.py.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = "Codeunit 80"
REQUIRED = (
    "candidate_metadata.json",
    "objects/Codeunit_80.json",
    "checkpoints/Codeunit_80.json",
)


def selected_from_zip(blob: bytes, targets: set[str], depth: int = 0) -> dict[str, bytes]:
    if depth > 3:
        raise ValueError("Pinned canonical ZIP nesting exceeds safe limit")
    found: dict[str, bytes] = {}
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        for member in archive.infolist():
            if member.is_dir():
                continue
            name = member.filename.replace("\\", "/")
            if name in targets:
                if name in found:
                    raise ValueError(f"Duplicate canonical entry {name}")
                found[name] = archive.read(member)
            elif name.lower().endswith(".zip"):
                nested = selected_from_zip(archive.read(member), targets, depth + 1)
                for key, payload in nested.items():
                    if key in found:
                        raise ValueError(f"Duplicate canonical entry {key}")
                    found[key] = payload
    return found


def read_reference(root: Path) -> dict[str, dict]:
    if not root.is_dir():
        raise ValueError(f"Canonical folder unavailable: {root}")
    chosen: dict[str, bytes] = {}
    targets = set(REQUIRED)
    for file in sorted(root.rglob("*")):
        if not file.is_file():
            continue
        if file.suffix.lower() == ".zip":
            rows = selected_from_zip(file.read_bytes(), targets)
        else:
            name = file.relative_to(root).as_posix()
            rows = {name: file.read_bytes()} if name in targets else {}
        for name, data in rows.items():
            if name in chosen:
                raise ValueError(f"Duplicate canonical file {name}")
            chosen[name] = data
    missing = targets - chosen.keys()
    if missing:
        raise ValueError(f"Pinned Python canonical missing: {sorted(missing)}")
    return {name: json.loads(data) for name, data in chosen.items()}


def describe(native: dict, canonical: dict) -> dict:
    expected = Counter(tuple(edge.get(k) for k in
        ("src", "dst", "src_depth", "dst_depth", "tree_edge"))
        for edge in canonical["call_edges"])
    actual = Counter(tuple(edge.get(k) for k in
        ("src", "dst", "src_depth", "dst_depth", "tree_edge"))
        for edge in native["call_edges"])
    missing = list((expected - actual).elements())
    extra = list((actual - expected).elements())
    return {
        "expected_edges": sum(expected.values()),
        "native_edges": sum(actual.values()),
        "matched_edges": sum((expected & actual).values()),
        "missing_edges": sum((expected - actual).values()),
        "additional_edges": sum((actual - expected).values()),
        "missing_examples": missing[:5],
        "additional_examples": extra[:5],
    }


def compare(reference: dict, rust: dict) -> dict:
    meta = reference["candidate_metadata.json"]
    obj = reference["objects/Codeunit_80.json"]
    cp = reference["checkpoints/Codeunit_80.json"]
    trace = rust["trace"]
    if meta.get("candidate_id") != ROOT or obj.get("start") != ROOT or cp.get("start") != ROOT:
        raise ValueError("Reference does not identify Codeunit 80")
    if rust.get("mode") != "graph-only" or rust.get("start") != ROOT:
        raise ValueError("Rust graph-only provenance/root mismatch")
    if rust.get("canonical_equivalent") is not False:
        raise ValueError("Graph-only output must not claim full canonical equivalence")
    fingerprint = meta.get("semantic_fingerprint")
    if not isinstance(fingerprint, str) or len(fingerprint) != 64 or any(
        c not in "0123456789abcdefABCDEF" for c in fingerprint
    ) or cp.get("identity") != fingerprint:
        raise ValueError("Pinned Python fingerprint/identity mismatch")
    if obj.get("traversal_checkpoint") != cp:
        raise ValueError("Pinned object and checkpoint traversal differ")
    expected_policy = (obj.get("max_depth"), obj.get("max_nodes"))
    actual_policy = (rust.get("requested_max_depth"), rust.get("node_budget"))
    edge = describe(trace, obj)
    comparisons = {
        "policy": actual_policy == expected_policy and
            cp.get("requested_max_depth") == expected_policy[0] and
            cp.get("node_budget") == expected_policy[1],
        "node_depths": trace.get("depths") == cp.get("depth_by_node"),
        "parents": trace.get("parents") == cp.get("parent_by_node"),
        "expanded": trace.get("expanded") == cp.get("expanded_nodes"),
        "frontier": trace.get("frontier") == cp.get("frontier"),
        "completed_depth": trace.get("completed_depth") == cp.get("completed_depth"),
        "truncated": trace.get("truncated") == cp.get("truncated"),
        "omitted_root_count": trace.get("omitted_root_count") == cp.get("omitted_root_count"),
        "visited_node_count": len(trace.get("depths", {})) == obj.get("visited_node_count") ==
            cp.get("visited_count"),
        "edge_count": edge["missing_edges"] == 0 and edge["additional_edges"] == 0 and
            edge["expected_edges"] == obj.get("edge_count"),
    }
    accepted = all(comparisons.values())
    return {
        "mode": "graph-only",
        "candidate": ROOT,
        "graph_equivalent": accepted,
        "canonical_equivalent": False,
        "full_artifact_contract_evaluated": False,
        "canonical_semantic_fingerprint": fingerprint,
        "source_object_count": rust.get("source_object_count"),
        "native_nodes": len(trace.get("depths", {})),
        "canonical_nodes": obj.get("visited_node_count"),
        "edge_parity": edge,
        "checks": comparisons,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--canonical", required=True, type=Path)
    parser.add_argument("--native", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--emit-policy", action="store_true")
    args = parser.parse_args()
    canonical = read_reference(args.canonical)
    if args.emit_policy:
        obj = canonical["objects/Codeunit_80.json"]
        cp = canonical["checkpoints/Codeunit_80.json"]
        meta = canonical["candidate_metadata.json"]
        depth, nodes = obj.get("max_depth"), obj.get("max_nodes")
        if type(depth) is not int or type(nodes) is not int or not 0 <= depth <= 32 or not 1 <= nodes <= 10_000:
            raise SystemExit("Invalid pinned canonical tracing policy")
        if cp.get("requested_max_depth") != depth or cp.get("node_budget") != nodes:
            raise SystemExit("Pinned policy differs between object and checkpoint")
        if cp.get("identity") != meta.get("semantic_fingerprint"):
            raise SystemExit("Pinned source semantic fingerprint differs from checkpoint")
        print(json.dumps({"max_depth": depth, "max_nodes": nodes}))
        return
    if args.native is None or args.output is None:
        parser.error("--native and --output are required for comparison")
    rust = json.loads(args.native.read_text())
    result = compare(canonical, rust)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    summary = result["edge_parity"]
    print(f"Codeunit 80 graph: {result['native_nodes']}/{result['canonical_nodes']} nodes; " +
          f"{summary['matched_edges']}/{summary['expected_edges']} edges; " +
          f"missing={summary['missing_edges']}; extra={summary['additional_edges']}; " +
          f"graph_equivalent={result['graph_equivalent']}")
    if not result["graph_equivalent"]:
        print("Failed checks:", [name for name, ok in result["checks"].items() if not ok])
        raise SystemExit("Graph-only parity FAILED; full canonical acceptance remains OPEN")


if __name__ == "__main__":
    main()

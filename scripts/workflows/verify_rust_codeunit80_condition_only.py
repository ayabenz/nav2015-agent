#!/usr/bin/env python3
"""Pinned Codeunit 80 condition-only diagnostic; never claims canonical parity."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

PINNED_FINGERPRINT = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"
CONDITION_FIELDS = (
    "nodes", "assignment_flow_analysis", "record_filter_analysis",
    "semantic_resolution", "interprocedural_call_effect_count",
    "interprocedural_filter_effect_count",
)

def first_diff(a, b, path="$"):
    if type(a) is not type(b):
        return {"path": path, "reason": "type", "python": type(a).__name__,
                "rust": type(b).__name__}
    if isinstance(a, dict):
        for key in sorted(set(a) | set(b)):
            if key not in a:
                return {"path": path + "." + key, "reason": "extra_rust_field"}
            if key not in b:
                return {"path": path + "." + key, "reason": "missing_rust_field"}
            diff = first_diff(a[key], b[key], path + "." + key)
            if diff:
                return diff
    elif isinstance(a, list):
        if len(a) != len(b):
            return {"path": path, "reason": "list_length", "python": len(a), "rust": len(b)}
        for i, (x, y) in enumerate(zip(a, b)):
            diff = first_diff(x, y, f"{path}[{i}]")
            if diff:
                return diff
    elif a != b:
        return {"path": path, "reason": "value",
                "python": str(a)[:110], "rust": str(b)[:110]}
    return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--canonical", type=Path, required=True)
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with zipfile.ZipFile(args.canonical / "Codeunit_80.zip") as z:
        pinned = json.loads(z.read("checkpoints/Codeunit_80.json"))
        meta = json.loads(z.read("candidate_metadata.json"))
    if meta.get("candidate_id") != "Codeunit 80" or meta.get("semantic_fingerprint") != PINNED_FINGERPRINT:
        raise SystemExit("Pinned Python identity or semantic fingerprint mismatched")
    reference = pinned["condition_cache"]
    native = json.loads(args.native.read_text())
    if native.get("candidate") != "Codeunit 80" or native.get("semantic_fingerprint") != PINNED_FINGERPRINT:
        raise SystemExit("Native condition diagnostic provenance mismatch")
    if native.get("canonical_equivalent") is not False:
        raise SystemExit("Native incomplete evidence must be noncanonical")
    report = native["condition_analysis"]
    if report.get("canonical_equivalent") is not False:
        raise SystemExit("Native condition evidence incorrectly claims equivalence")
    computed = report["computed"]
    if not isinstance(reference, dict) or not isinstance(computed, dict):
        raise SystemExit("Invalid condition cache or diagnostic result")
    both = sorted(set(reference) & set(computed))
    exact = []
    core_exact = []
    # Diagnostic-only metadata is intentionally not part of the Python cache
    # contract. Keep full JSON mismatch separate from the actual value domains.
    core_fields = ("nodes", "assignment_flow_analysis", "record_filter_analysis")
    component_match = {k: 0 for k in CONDITION_FIELDS}
    component_differences = {k: [] for k in CONDITION_FIELDS}
    first_differences = []
    mismatch_clusters = {}
    for node in both:
        expected = reference[node]["result"]
        observed = computed[node]
        if expected == observed:
            exact.append(node)
        if all(expected.get(field) == observed.get(field) for field in core_fields):
            core_exact.append(node)
        for field in CONDITION_FIELDS:
            if expected.get(field) == observed.get(field):
                component_match[field] += 1
            elif len(component_differences[field]) < 4:
                component_differences[field].append({
                    "node": node,
                    "difference": first_diff(expected.get(field), observed.get(field), "$." + field),
                })
        if expected != observed:
            difference = first_diff(expected, observed)
            # Cluster by structural feature, not by procedure/list index.
            cluster_path = re.sub(r"\\[\\d+\\]", "[]", difference["path"])
            cluster = mismatch_clusters.setdefault(
                (cluster_path, difference["reason"]),
                {"path": cluster_path, "reason": difference["reason"], "count": 0, "samples": []})
            cluster["count"] += 1
            if len(cluster["samples"]) < 5:
                cluster["samples"].append({"node": node, "difference": difference})
            if len(first_differences) < 15:
                first_differences.append({"node": node, "difference": difference})
    output = {
        "candidate": "Codeunit 80",
        "semantic_fingerprint": PINNED_FINGERPRINT,
        "python_condition_cache_entries": len(reference),
        "rust_condition_diagnostic_entries": len(computed),
        "common_nodes": len(both),
        "exact_full_value_nodes": len(exact),
        "exact_core_analysis_nodes": len(core_exact),
        "core_analysis_fields": core_fields,
        "missing_python_nodes": len(set(reference) - set(computed)),
        "unexpected_rust_nodes": len(set(computed) - set(reference)),
        "components_exact": component_match,
        "component_differences": component_differences,
        "first_differences": first_differences,
        "mismatch_clusters": sorted(
            mismatch_clusters.values(), key=lambda cluster: (-cluster["count"], cluster["path"])
        ),
        "diagnostic_vs_canonical_fields_differ": bool(first_differences),
        "note": "Core analysis parity is diagnostic only, not Python condition_cache key/value acceptance.",
        "rust_unavailable_count": len(report.get("unavailable", {})),
        "rust_unsupported_domains": report.get("unsupported_domains", []),
        "canonical_equivalent": False,
        "full_condition_cache_verified": len(reference) == len(computed) == len(exact)
            and not report.get("unsupported_domains")
            and all("key" in value for value in computed.values()),
    }
    if output["full_condition_cache_verified"]:
        raise SystemExit("Condition-only preview cannot be promoted; investigate unexpected full match")
    args.output.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in output.items()
                      if k not in ("component_differences", "first_differences")}, indent=2))
    print(json.dumps({"first_differences": first_differences[:3],
                      "largest_mismatch_clusters": output["mismatch_clusters"][:12],
                      "core_first_differences": {
                          key: component_differences[key][:2]
                          for key in core_fields if component_differences[key]
                      }}, indent=2))
    if len(reference) != 998:
        raise SystemExit(f"Unexpected pinned Python condition cache count: {len(reference)}")
    if not computed:
        raise SystemExit("Rust condition diagnostic returned zero analyzed nodes")
    print("Noncanonical condition evidence compared against pinned Python; strict parity pending")

if __name__ == "__main__":
    main()

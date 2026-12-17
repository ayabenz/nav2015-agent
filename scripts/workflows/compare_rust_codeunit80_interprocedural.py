#!/usr/bin/env python3
"""Independent, fail-closed Rust-vs-Python interprocedural diagnostic.

No Python oracle fields are ever copied into native output. Successful
execution proves inspection only; canonical acceptance requires both exact.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

import ijson


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as inp:
        for data in iter(lambda: inp.read(1048576), b""):
            h.update(data)
    return h.hexdigest()


def read_reference(archive, field):
    with archive.open("objects/Codeunit_80.json") as stream:
        return next(ijson.items(stream, field, use_float=True))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--preview", required=True, type=Path)
    p.add_argument("--oracle", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--require-exact", action="store_true")
    args = p.parse_args()
    root = args.preview / "canonical-preview"
    manifest = json.loads((root / "preview-manifest.json").read_text())
    if manifest["candidate"] != "Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise SystemExit("Invalid preview provenance")
    for name, expected in manifest["file_sha256"].items():
        if digest(root / name) != expected:
            raise SystemExit("Manifest digest mismatch: " + name)
    name = "evidence/Codeunit_80_native_interprocedural_edges.json"
    native = json.loads((root / name).read_text())
    native_rows = native["edges"]
    if len(native_rows) != 1628:
        raise SystemExit("Unverified Rust edge count")
    with zipfile.ZipFile(args.oracle) as reference:
        call = read_reference(reference, "interprocedural_analysis")
        filters = read_reference(reference, "interprocedural_filter_analysis")
    if len(call["edges"]) != 1628 or len(filters["edges"]) != 1628:
        raise SystemExit("Python reference CALL edge coverage changed")
    if len(call["procedure_summaries"]) != 953 or len(filters["procedure_summaries"]) != 953:
        raise SystemExit("Python procedure summary coverage changed")

    def inspect_edges(oracle_edges):
        identity_fields = ("src", "dst", "src_depth", "dst_depth", "tree_edge")
        identity_mismatch = 0
        status_mismatch = 0
        bindings_matched = 0
        bindings_mismatched = 0
        samples = []
        for index, (rust, python) in enumerate(zip(native_rows, oracle_edges)):
            if any(rust.get(field) != python.get(field) for field in identity_fields):
                identity_mismatch += 1
                if len(samples) < 8:
                    samples.append({"index": index, "rust": [rust.get(f) for f in identity_fields],
                                    "python": [python.get(f) for f in identity_fields]})
            if rust.get("status") != python.get("status"):
                status_mismatch += 1
            if "call_binding" in python and rust.get("call_binding") is not None:
                if rust["call_binding"] == python["call_binding"]:
                    bindings_matched += 1
                else:
                    bindings_mismatched += 1
        return {
            "edge_count": len(oracle_edges),
            "identity_mismatch_count": identity_mismatch,
            "status_mismatch_count": status_mismatch,
            "binding_exact_count": bindings_matched,
            "binding_mismatch_count": bindings_mismatched,
            "identity_samples": samples,
        }

    native_var = native["local_var_summaries"]
    oracle_var = {row["procedure"]: row["summary"] for row in call["procedure_summaries"]}
    matching_var = sum(node in oracle_var and summary == oracle_var[node]
                       for node, summary in native_var.items())
    calls = inspect_edges(call["edges"])
    filter_edges = inspect_edges(filters["edges"])
    # Compare the complete Rust-authored CALL/VAR candidate, never an oracle
    # projection or a caller aggregate. Filter candidate remains unavailable.
    call_path = root / "evidence/Codeunit_80_native_interprocedural_call_candidate.json"
    native_call = json.loads(call_path.read_text())
    exact_call = native_call == call
    filter_path = root / "evidence/Codeunit_80_native_interprocedural_filter_candidate.json"
    native_filter = json.loads(filter_path.read_text())
    exact_filters = native_filter == filters
    filter_field_mismatches = [k for k in set(native_filter) | set(filters)
                               if native_filter.get(k) != filters.get(k)]
    filter_edge_mismatch_indices = [i for i, (a, b) in
                                    enumerate(zip(native_filter.get("edges", []), filters["edges"]))
                                    if a != b]
    filter_summary_mismatch_indices = [i for i, (a, b) in
                                       enumerate(zip(native_filter.get("procedure_summaries", []),
                                                     filters["procedure_summaries"])) if a != b]
    call_field_mismatches = [k for k in set(native_call) | set(call)
                             if native_call.get(k) != call.get(k)]
    call_edge_mismatch_indices = [i for i, (a, b) in
                                  enumerate(zip(native_call.get("edges", []), call["edges"]))
                                  if a != b]
    call_summary_mismatch_indices = [i for i, (a, b) in
                                     enumerate(zip(native_call.get("procedure_summaries", []),
                                                   call["procedure_summaries"])) if a != b]
    result = {
        "candidate": "Codeunit 80",
        "schema_version": 1,
        "canonical_equivalent": False,
        "baseline_object_sha256": digest(root / "objects/Codeunit_80.json"),
        "native_edge_evidence_sha256": digest(root / name),
        "python_call_procedure_summaries": len(oracle_var),
        "rust_local_var_summaries": len(native_var),
        "rust_local_var_exact_against_final_count": matching_var,
        "call_edges": calls,
        "call_candidate_top_level_mismatch_fields": sorted(call_field_mismatches),
        "call_candidate_edge_mismatch_count": len(call_edge_mismatch_indices),
        "call_candidate_edge_mismatch_samples": call_edge_mismatch_indices[:12],
        "call_candidate_summary_mismatch_count": len(call_summary_mismatch_indices),
        "call_candidate_summary_mismatch_samples": call_summary_mismatch_indices[:12],
        "native_call_candidate_sha256": digest(call_path),
        "filter_edges": filter_edges,
        "filter_candidate_top_level_mismatch_fields": sorted(filter_field_mismatches),
        "filter_candidate_edge_mismatch_count": len(filter_edge_mismatch_indices),
        "filter_candidate_edge_mismatch_samples": filter_edge_mismatch_indices[:12],
        "filter_candidate_summary_mismatch_count": len(filter_summary_mismatch_indices),
        "filter_candidate_summary_mismatch_samples": filter_summary_mismatch_indices[:12],
        "native_filter_candidate_sha256": digest(filter_path),
        "rust_native_call_effect_procedures": native["native_call_effect_procedures"],
        "rust_native_filter_effect_procedures": native["native_filter_effect_procedures"],
        "interprocedural_analysis_exact": exact_call,
        "interprocedural_filter_analysis_exact": exact_filters,
        "remaining": [
            "Full edge attribution and bounded transitive VAR mutation summaries",
            "Full per-edge filter/lookup propagation and 953 composed filter summaries",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.require_exact and not (exact_call and exact_filters):
        raise SystemExit("Native interprocedural domains not yet canonical-exact")


if __name__ == "__main__":
    main()

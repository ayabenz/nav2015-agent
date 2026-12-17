#!/usr/bin/env python3
"""Strict focused Codeunit80 Rust filter_local cache key/value parity.

Reads ONLY the pinned Python checkpoint and metadata. Never accepts graph or
Table coverage alone as evidence of full candidate canonical equivalence.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def read_python_candidate(folder: Path) -> tuple[dict, dict]:
    matches = list(folder.rglob("Codeunit_80.zip"))
    if len(matches) != 1:
        raise ValueError(f"Exactly one pinned Codeunit_80.zip expected, found {len(matches)}")
    with zipfile.ZipFile(matches[0]) as archive:
        names = set(archive.namelist())
        needed = {"candidate_metadata.json", "checkpoints/Codeunit_80.json"}
        if not needed <= names:
            raise ValueError(f"Pinned Python candidate missing {needed-names}")
        metadata = json.loads(archive.read("candidate_metadata.json"))
        # Deliberately exclude objects/Codeunit_80.json (~1.1 GB) and all
        # unrelated canonical outputs. This checkpoint is ~439 MB expanded.
        checkpoint = json.loads(archive.read("checkpoints/Codeunit_80.json"))
    return metadata, checkpoint


def first_difference(expected, actual, path="$"):
    if type(expected) is not type(actual):
        return {"path": path, "reason": "type",
                "python": type(expected).__name__, "rust": type(actual).__name__}
    if isinstance(expected, dict):
        for key in list(expected) + [key for key in actual if key not in expected]:
            if key not in expected or key not in actual:
                return {"path": f"{path}.{key}", "reason": "missing_key",
                        "python_present": key in expected, "rust_present": key in actual}
            diff = first_difference(expected[key], actual[key], f"{path}.{key}")
            if diff:
                return diff
    elif isinstance(expected, list):
        if len(expected) != len(actual):
            return {"path": path, "reason": "length",
                    "python": len(expected), "rust": len(actual)}
        for index, (left, right) in enumerate(zip(expected, actual)):
            diff = first_difference(left, right, f"{path}[{index}]")
            if diff:
                return diff
    elif expected != actual:
        return {"path": path, "reason": "value",
                "python": str(expected)[:160], "rust": str(actual)[:160]}
    return None


def compare_table_metadata_from_independent_python_parser(native: dict) -> dict:
    context = native.get("table_context_evidence")
    if not isinstance(context, dict) or not isinstance(context.get("tables"), dict):
        return {"present": False, "reason": "native_table_context_unavailable"}
    import sys
    sys.path.insert(0, str(Path("src").resolve()))
    from nav_ai.analysis.semantic_conditions import parse_table_metadata

    snapshot = Path(".cache/nav-source-objects").resolve()
    mismatches = []
    unsafe = []
    for table_id, actual in sorted(context["tables"].items(), key=lambda x: int(x[0])):
        path = Path(actual.get("source_file", "")).resolve()
        if not path.is_relative_to(snapshot) or not path.is_file():
            unsafe.append({"table_id": table_id, "source": str(path)[:180]})
            continue
        expected = parse_table_metadata(path.read_text(encoding="utf-8"), str(path))
        difference = first_difference(expected, actual)
        if difference:
            mismatches.append({"table_id": table_id, "first_difference": difference})
    return {
        "present": True,
        "metadata_count": len(context["tables"]),
        "compared_count": len(context["tables"]) - len(unsafe),
        "metadata_value_mismatch_count": len(mismatches),
        "unsafe_or_missing_sources": unsafe[:15],
        "difference_examples": mismatches[:15],
        "all_table_metadata_values_exact": not mismatches and not unsafe,
        "canonical_equivalent": False,
    }


def compare(metadata: dict, checkpoint: dict, native: dict,
            partial: dict, depgraph_sha: str) -> dict:
    expected_id = metadata.get("semantic_fingerprint")
    if (
        metadata.get("candidate_id") != "Codeunit 80"
        or checkpoint.get("start") != "Codeunit 80"
        or checkpoint.get("identity") != expected_id
        or native.get("candidate") != "Codeunit 80"
        or native.get("mode") != "filter-local-only"
        or native.get("canonical_equivalent") is not False
        or native.get("complete_hardened_analysis") is not False
        or native.get("semantic_fingerprint") != expected_id
        or native.get("depgraph_sha256") != depgraph_sha
    ):
        raise ValueError("Candidate, semantic fingerprint or immutable depgraph mismatch")
    if (
        partial.get("start") != "Codeunit 80"
        or partial.get("identity") != expected_id
        or partial.get("depgraph_sha256") != depgraph_sha
        or partial.get("schema_version") != 1
        or partial.get("analysis_cache_version") != 2
        or partial.get("canonical_equivalent") is not False
        or partial.get("complete_local_analysis_cache") is not False
        or partial.get("condition_cache_complete") is not False
        or "condition_cache" in partial
        or native.get("partial_checkpoint_canonical_equivalent") is not False
    ):
        raise ValueError("Partial local cache checkpoint metadata or provenance mismatch")
    domains = partial.get("cache_domains", {})
    if (
        domains.get("filter_local", {}).get("entry_count") != 953
        or domains.get("filter_local", {}).get("status") !=
           "computed_pending_independent_python_parity"
        or any(domains.get(k, {}).get("entry_count") != 0
               for k in ("source_parse", "var_local", "direct_binding"))
    ):
        raise ValueError("Partial local analysis cache domain manifest inconsistent")
    expected = checkpoint.get("local_analysis_cache")
    actual = partial.get("local_analysis_cache")
    if not isinstance(expected, dict) or not isinstance(actual, dict):
        raise ValueError("Python or Rust local_analysis_cache absent")
    unexpected = sorted(actual.keys() - expected.keys())
    shared = actual.keys() & expected.keys()
    mismatched = sorted(key for key in shared if actual[key] != expected[key])
    exact = len(shared) - len(mismatched)
    expected_filter_count = 953
    passed = (
        not unexpected
        and not mismatched
        and len(actual) == expected_filter_count
        and native.get("filter_cache_entry_count") == expected_filter_count
        and exact == expected_filter_count
        and native.get("analyzed_procedures") == expected_filter_count
        and native.get("missing_source_procedures") == []
        and native.get("visited_nodes") == 1000
        and native.get("call_edges") == 1628
        and native.get("table_metadata_count") == 475
        and native.get("table_usage_rows") == 1805
    )
    return {
        "candidate": "Codeunit 80",
        "mode": "filter-local-only",
        "filter_local_exact": passed,
        "partial_local_analysis_cache_verified": passed,
        "partial_checkpoint_sha256": native.get("partial_checkpoint_sha256"),
        "complete_local_analysis_cache": False,
        "canonical_equivalent": False,
        "full_canonical_acceptance_evaluated": False,
        "python_local_cache_total": len(expected),
        "rust_filter_cache_entries": len(actual),
        "shared_keys": len(shared),
        "exact_values": exact,
        "value_mismatch_count": len(mismatched),
        "unexpected_keys": len(unexpected),
        "unexpected_examples": unexpected[:10],
        "value_mismatch_examples": mismatched[:10],
        "rust_table_metadata_count": native.get("table_metadata_count"),
        "rust_table_usage_rows": native.get("table_usage_rows"),
        "rust_missing_table_sources": native.get("table_missing_source_ids"),
        "graph_source_sha256": depgraph_sha,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--canonical", type=Path, required=True)
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--depgraph-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if len(args.depgraph_sha256) != 64 or any(
        ch not in "0123456789abcdefABCDEF" for ch in args.depgraph_sha256
    ):
        raise SystemExit("Pinned SQLite SHA256 must be 64 hex digits")
    metadata, checkpoint = read_python_candidate(args.canonical)
    native = json.loads(args.native.read_bytes())
    partial_name = native.get("partial_checkpoint_file")
    if partial_name != "Codeunit_80.filter-local.partial-checkpoint.json":
        raise SystemExit("Unrecognized or unsafe native partial checkpoint file")
    partial_path = args.native.parent / partial_name
    partial_bytes = partial_path.read_bytes()
    if hashlib.sha256(partial_bytes).hexdigest() != native.get("partial_checkpoint_sha256"):
        raise SystemExit("Native partial checkpoint SHA256 provenance mismatch")
    partial = json.loads(partial_bytes)
    result = compare(metadata, checkpoint, native, partial, args.depgraph_sha256)
    result["table_metadata_python_parser_diagnostics"] = (
        compare_table_metadata_from_independent_python_parser(native)
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        f"filter_local exact={result['exact_values']}/953; "
        f"rust={result['rust_filter_cache_entries']}; "
        f"unexpected={result['unexpected_keys']}; "
        f"value_mismatch={result['value_mismatch_count']}; "
        f"tables={result['rust_table_metadata_count']}"
    )
    if not result["filter_local_exact"]:
        raise SystemExit("Strict Codeunit80 Rust filter_local parity FAILED")


if __name__ == "__main__":
    main()

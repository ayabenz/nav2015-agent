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


def compare(metadata: dict, checkpoint: dict, native: dict, depgraph_sha: str) -> dict:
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
    expected = checkpoint.get("local_analysis_cache")
    actual = native.get("filter_cache")
    if not isinstance(expected, dict) or not isinstance(actual, dict):
        raise ValueError("Python or Rust filter_local cache absent")
    unexpected = sorted(actual.keys() - expected.keys())
    shared = actual.keys() & expected.keys()
    mismatched = sorted(key for key in shared if actual[key] != expected[key])
    exact = len(shared) - len(mismatched)
    expected_filter_count = 953
    passed = (
        not unexpected
        and not mismatched
        and len(actual) == expected_filter_count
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
    result = compare(metadata, checkpoint, native, args.depgraph_sha256)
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

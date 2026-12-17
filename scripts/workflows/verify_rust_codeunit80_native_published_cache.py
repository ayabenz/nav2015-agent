#!/usr/bin/env python3
"""Fail-closed proof that Rust-emitted Codeunit80 cache matches Python.

The Rust key is recomputed by Rust from a source-bound ordered descriptor
bundle; Python canonical is only an independent comparison oracle here.
This accepts a condition_cache *domain*, not a full candidate generation.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

SEMANTIC = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"


def sha(path):
    hash_value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            hash_value.update(chunk)
    return hash_value.hexdigest()


def verify(canonical_path, native_path, descriptors_path, diagnostic_path, report_path):
    with zipfile.ZipFile(canonical_path) as archive:
        reference = json.loads(archive.read("checkpoints/Codeunit_80.json"))
        metadata = json.loads(archive.read("candidate_metadata.json"))
    published = json.loads(native_path.read_text())
    descriptors = json.loads(descriptors_path.read_text())
    if (reference.get("identity") != SEMANTIC
            or metadata.get("semantic_fingerprint") != SEMANTIC
            or published.get("semantic_fingerprint") != SEMANTIC
            or published.get("candidate") != "Codeunit 80"
            or published.get("schema_version") != 1
            or published.get("canonical_equivalent") is not False
            or published.get("full_candidate_canonical_accepted") is not False
            or published.get("native_key_generation") is not True
            or published.get("domain") != "condition_cache"
            or published.get("native_diagnostic_sha256") != sha(diagnostic_path)
            or published.get("source_descriptor_sha256") != descriptors.get("source_descriptor_sha256")):
        raise ValueError("Rust condition-cache publication source identity or SHA mismatch")
    a = reference.get("condition_cache")
    b = published.get("condition_cache")
    if not isinstance(a, dict) or not isinstance(b, dict) or len(a) != 998 or len(b) != 998:
        raise ValueError("Canonical or Rust condition_cache is incomplete")
    missing = sorted(set(a) - set(b))
    extra = sorted(set(b) - set(a))
    key_mismatches = [node for node in sorted(set(a) & set(b))
                      if a[node]["key"] != b[node]["key"]]
    value_mismatches = [node for node in sorted(set(a) & set(b))
                        if a[node]["result"] != b[node]["result"]]
    result = {
        "candidate": "Codeunit 80", "semantic_fingerprint": SEMANTIC,
        "native_condition_cache_sha256": sha(native_path),
        "source_descriptor_input_sha256": sha(descriptors_path),
        "native_diagnostic_sha256": sha(diagnostic_path),
        "canonical_count": len(a), "native_count": len(b),
        "exact_key_count": len(a) - len(missing) - len(key_mismatches),
        "exact_value_count": len(a) - len(missing) - len(value_mismatches),
        "missing_nodes": missing[:20], "unexpected_nodes": extra[:20],
        "key_mismatches": key_mismatches[:20],
        "value_mismatches": value_mismatches[:20],
        "domain_exact": not (missing or extra or key_mismatches or value_mismatches),
        "full_candidate_canonical_accepted": False,
    }
    report_path.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if not result["domain_exact"]:
        raise SystemExit("Rust-emitted condition cache key or result differs from pinned Python")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--canonical", type=Path, required=True)
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--descriptors", type=Path, required=True)
    parser.add_argument("--diagnostic", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    verify(args.canonical, args.native, args.descriptors, args.diagnostic, args.output)


if __name__ == "__main__":
    main()

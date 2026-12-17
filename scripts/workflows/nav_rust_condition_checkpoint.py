#!/usr/bin/env python3
"""Immutable, verified Codeunit80 native condition generation checkpoint.

Save the generation checkpoint BEFORE running Python parity or any later step.
The exact source-bound cache key is selected in GitHub Actions. Verify its
contents independently: binary, pinned source/graph, pinned filter cache,
generation policy, identities, output checksums and noncanonical status.
"""
import argparse
import hashlib
import json
from pathlib import Path

FILES = {
    "summary": Path("codeunit80-condition-summary.json"),
    "condition": Path("Codeunit_80.condition-diagnostics.json"),
    "partial": Path("Codeunit_80.filter-local.partial-checkpoint.json"),
}
RECEIPT = Path(".cache/nav-condition-checkpoint/manifest.json")
BINARY = Path("native/nav_intel_rs/target/release/nav-intel-rs")
COMPANY = Path("data/input/datascrip/datascrip.zip")
BASELINE = Path("data/input/original/original.zip")
GRAPH = Path("pinned-indexes/depgraph/datascrip/depgraph.db")
FILTER = Path("pinned-filter-cache/Codeunit_80.filter-local.partial-checkpoint.json")
FILTER_RECEIPT = Path("pinned-filter-cache/codeunit80-filter-local-parity.json")
SEMANTIC = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"
COMPANY_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
GRAPH_SHA = "ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6"
POLICY = {"max_depth": 5, "max_nodes": 1000,
          "filter_artifact_run_id": 50016031262,
          "native_mode": "canonical-condition-only",
          "checkpoint_schema": 1}


def checksum(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty checkpoint input: {path}")
    h = hashlib.sha256()
    with path.open("rb") as fd:
        for chunk in iter(lambda: fd.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inputs():
    values = {
        "binary": checksum(BINARY),
        "company": checksum(COMPANY),
        "baseline": checksum(BASELINE),
        "graph": checksum(GRAPH),
        "verified_filter": checksum(FILTER),
        "verified_filter_receipt": checksum(FILTER_RECEIPT),
    }
    if values["company"] != COMPANY_SHA or values["graph"] != GRAPH_SHA:
        raise ValueError("Pinned condition inputs changed")
    filter_receipt = json.loads(FILTER_RECEIPT.read_text())
    if (filter_receipt.get("filter_local_exact") is not True
            or filter_receipt.get("exact_values") != 953
            or filter_receipt.get("partial_checkpoint_sha256") != values["verified_filter"]
            or filter_receipt.get("graph_source_sha256") != GRAPH_SHA):
        raise ValueError("Pinned 953/953 exact filter receipt is incompatible")
    return values


def output_receipt():
    summary = json.loads(FILES["summary"].read_text())
    condition = json.loads(FILES["condition"].read_text())
    if (summary.get("candidate") != "Codeunit 80"
            or summary.get("semantic_fingerprint") != SEMANTIC
            or summary.get("source_sha256") != COMPANY_SHA
            or summary.get("depgraph_sha256") != GRAPH_SHA
            or summary.get("canonical_equivalent") is not False
            or summary.get("reused_verified_filter") is not True
            or summary.get("filter_cache_entry_count") != 953
            or summary.get("partial_checkpoint_sha256") != checksum(FILES["partial"])
            or condition.get("candidate") != "Codeunit 80"
            or condition.get("semantic_fingerprint") != SEMANTIC
            or condition.get("canonical_equivalent") is not False):
        raise ValueError("Native condition generation checkpoint has incompatible provenance")
    evidence = condition.get("condition_analysis", {})
    results = evidence.get("computed")
    if (evidence.get("canonical_equivalent") is not False
            or not isinstance(results, dict) or not results
            or evidence.get("computed_procedures") != len(results)):
        raise ValueError("Native condition checkpoint is missing complete diagnostic results")
    return {name: checksum(path) for name, path in FILES.items()}, len(results)


def seal():
    if RECEIPT.exists():
        raise ValueError("Refusing to overwrite existing condition checkpoint receipt")
    pinned = inputs()
    files, count = output_receipt()
    RECEIPT.parent.mkdir(parents=True, exist_ok=True)
    record = {"schema_version": 1, "candidate": "Codeunit 80",
              "semantic_fingerprint": SEMANTIC, "policy": POLICY,
              "inputs_sha256": pinned, "output_sha256": files,
              "diagnostic_nodes": count, "canonical_equivalent": False}
    RECEIPT.write_text(json.dumps(record, sort_keys=True, indent=2) + "\n")
    verify()
    print(f"SEALED native condition checkpoint nodes={count}, binary={pinned['binary']}")


def verify():
    if not RECEIPT.is_file():
        raise ValueError("No cached condition checkpoint manifest")
    record = json.loads(RECEIPT.read_text())
    pinned = inputs()
    files, count = output_receipt()
    if (record.get("schema_version") != 1
            or record.get("candidate") != "Codeunit 80"
            or record.get("semantic_fingerprint") != SEMANTIC
            or record.get("canonical_equivalent") is not False
            or record.get("policy") != POLICY
            or record.get("inputs_sha256") != pinned
            or record.get("output_sha256") != files
            or record.get("diagnostic_nodes") != count):
        raise ValueError("Cached condition fingerprint or SHA-256 mismatch; refuse reuse")
    print(f"VERIFIED native condition checkpoint nodes={count} with exact inputs and SHA-256")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["seal", "verify"])
    args = parser.parse_args()
    {"seal": seal, "verify": verify}[args.mode]()

#!/usr/bin/env python3
"""Fail-closed, source-bound reuse for Codeunit 80 condition *upstream* phases.

This cache holds resolved procedures and composed CALL/filter effects, not
condition results or canonical cache keys. Only the two downstream modules
may change without invalidating the upstream phase. Any change to an
unclassified Rust module invalidates the cache conservatively.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path

ROOT = Path("native/nav_intel_rs")
CACHE = Path(".cache/nav-condition-phases")
DATA = CACHE / "phase.json"
MANIFEST = CACHE / "manifest.json"
# Do not allow an unclassified module change to reuse prepared effects.
DOWNSTREAM_ONLY = {"src/canonical_condition.rs", "src/canonical_semantic.rs"}
INPUTS = (
    Path("data/input/datascrip/datascrip.zip"),
    Path("data/input/original/original.zip"),
    Path("pinned-indexes/depgraph/datascrip/depgraph.db"),
    Path("pinned-filter-cache/Codeunit_80.filter-local.partial-checkpoint.json"),
    Path("pinned-filter-cache/codeunit80-filter-local-parity.json"),
)
POLICY = {
    "version": 1, "candidate": "Codeunit 80", "max_depth": 5,
    "max_nodes": 1000, "max_call_depth": 2,
    "source_fingerprint": "92c48aa8dc07334f9b9a523bc0ac0681b04d246cccc1421c3f105f882011a754",
    "semantic_fingerprint": "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321",
}
def sha(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty phase input: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def signature():
    sources = sorted((ROOT / "src").rglob("*.rs")) + sorted(ROOT.glob("*.toml"))
    sources += [p for name in ("build.rs", "Cargo.lock") if (p := ROOT / name).exists()]
    sources += sorted(p for p in (ROOT / "data").rglob("*") if p.is_file())
    file_hashes = {
        p.relative_to(ROOT).as_posix(): sha(p)
        for p in sources if p.is_file() and p.relative_to(ROOT).as_posix() not in DOWNSTREAM_ONLY
    }
    if not file_hashes or not DOWNSTREAM_ONLY.issubset(
            {p.relative_to(ROOT).as_posix() for p in (ROOT / "src").rglob("*.rs")}):
        raise ValueError("Incomplete Rust source inventory; refusing phase reuse")
    file_hashes["workflow/nav_rust_condition_phase_cache.py"] = sha(Path(__file__))
    inputs = {str(p): sha(p) for p in INPUTS}
    if inputs[str(INPUTS[0])] != "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86":
        raise ValueError("Pinned company source changed")
    if inputs[str(INPUTS[2])] != "ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6":
        raise ValueError("Pinned dependency graph changed")
    receipt = json.loads(INPUTS[4].read_text())
    if (receipt.get("filter_local_exact") is not True
            or receipt.get("exact_values") != 953
            or receipt.get("partial_checkpoint_sha256") != inputs[str(INPUTS[3])]
            or receipt.get("graph_source_sha256") != inputs[str(INPUTS[2])]):
        raise ValueError("Pinned verified filter cache is incompatible")
    spec = {"policy": POLICY, "upstream_sources": file_hashes, "inputs": inputs}
    fingerprint = hashlib.sha256(json.dumps(spec, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return fingerprint, spec

def prepare():
    digest, _ = signature()
    key = "nav2015-condition-upstream-v1-" + digest
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as stream:
            stream.write(f"key={key}\n")
            stream.write(f"digest={digest}\n")
    print(f"UPSTREAM_PHASE_KEY {key}")

def validate_data(data, digest):
    if (data.get("schema_version") != 1 or data.get("phase_key") != digest
            or data.get("candidate") != POLICY["candidate"]
            or data.get("semantic_fingerprint") != POLICY["semantic_fingerprint"]
            or data.get("canonical_equivalent") is not False):
        raise ValueError("Phase data policy or semantic identity mismatch")
    procedures = data.get("procedures", {})
    if not isinstance(procedures, dict) or procedures.get("candidate") != POLICY["candidate"]:
        raise ValueError("Prepared procedures missing")
    for name in ("call_maps", "filter_maps"):
        if not isinstance(data.get(name), dict):
            raise ValueError(f"Invalid upstream {name} payload")

def seal():
    digest, spec = signature()
    if MANIFEST.exists():
        raise ValueError("Refusing to overwrite immutable phase manifest")
    data = json.loads(DATA.read_text())
    validate_data(data, digest)
    record = {"schema_version": 1, "phase_key": digest,
              "spec": spec, "data_sha256": sha(DATA), "canonical_equivalent": False}
    CACHE.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(record, sort_keys=True, indent=2) + "\n")
    verify()

def verify():
    digest, spec = signature()
    record = json.loads(MANIFEST.read_text())
    data = json.loads(DATA.read_text())
    validate_data(data, digest)
    if (record.get("schema_version") != 1 or record.get("phase_key") != digest
            or record.get("spec") != spec or record.get("data_sha256") != sha(DATA)
            or record.get("canonical_equivalent") is not False):
        raise ValueError("Cached upstream phase digest mismatch; refuse reuse")
    print(f"VERIFIED UPSTREAM_PHASE_KEY {digest}, procedures={len(data['procedures'].get('procedures', []))}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("prepare", "seal", "verify"))
    args = parser.parse_args()
    {"prepare": prepare, "seal": seal, "verify": verify}[args.command]()

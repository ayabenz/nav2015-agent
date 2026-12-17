#!/usr/bin/env python3
"""Fail-closed per-procedure condition-result cache for the Rust Codeunit80 probe.

The engine implementation fingerprint is exact for ALL Rust sources, the
Cargo configuration/data and this verifier. A changed engine cannot reuse
cached results. With the same engine, the Rust analyzer independently hashes
each procedure's actual source, metadata, Table context, and composed effects
before accepting a single cached node. An unrelated source change can therefore
reuse unaffected nodes but cannot silently promote stale canonical evidence.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path

ROOT = Path("native/nav_intel_rs")
PREVIOUS = Path(".cache/nav-condition-node-previous")
CURRENT = Path(".cache/nav-condition-node")
RESULTS = "node-results.json"
RECEIPT = "manifest.json"
CANDIDATE = "Codeunit 80"
SEMANTIC = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"


def digest(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty node cache evidence: {path}")
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def engine():
    files = sorted((ROOT / "src").rglob("*.rs"))
    files += sorted(ROOT.glob("*.toml"))
    files += [p for name in ("build.rs", "Cargo.lock") if (p := ROOT / name).is_file()]
    files += sorted(p for p in (ROOT / "data").rglob("*") if p.is_file())
    files.append(Path(__file__))
    if not files or not any(p.name == "canonical_condition.rs" for p in files):
        raise ValueError("Incomplete native analyzer inventory")
    data = {str(p): digest(p) for p in files}
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def validate(folder):
    data_file, receipt_file = folder / RESULTS, folder / RECEIPT
    data = json.loads(data_file.read_text())
    receipt = json.loads(receipt_file.read_text())
    identity = engine()
    if (data.get("schema_version") != 1 or data.get("candidate") != CANDIDATE
            or data.get("semantic_fingerprint") != SEMANTIC
            or data.get("engine_fingerprint") != identity
            or data.get("canonical_equivalent") is not False
            or not isinstance(data.get("entries"), dict)
            or receipt.get("schema_version") != 1
            or receipt.get("engine_fingerprint") != identity
            or receipt.get("canonical_equivalent") is not False
            or receipt.get("data_sha256") != digest(data_file)):
        raise ValueError("Per-node condition cache has incompatible identity or checksum")
    for key, item in data["entries"].items():
        if (not key or not isinstance(item, dict)
                or any(not isinstance(item.get(p), str) or len(item[p]) != 64
                       or any(c not in "0123456789abcdef" for c in item[p])
                       for p in ("input_sha256", "result_sha256"))
                or not isinstance(item.get("result"), dict)
                or item["result"].get("status") != "analyzed"):
            raise ValueError(f"Invalid cached condition node: {key}")
    print(f"VERIFIED_CONDITION_NODE_CACHE entries={len(data['entries'])} engine={identity}")


def prepare():
    identity = engine()
    key = f"nav2015-condition-node-v1-{identity}-source92c48aa8-graph-ec213357"
    with_output = os.environ.get("GITHUB_OUTPUT")
    if with_output:
        with open(with_output, "a", encoding="utf-8") as stream:
            stream.write(f"key={key}\nengine={identity}\n")
    print(f"CONDITION_NODE_ENGINE {identity}")


def seal():
    target = CURRENT / RECEIPT
    if target.exists():
        raise ValueError("Refusing overwrite of node cache receipt")
    data = json.loads((CURRENT / RESULTS).read_text())
    identity = engine()
    if (data.get("schema_version") != 1 or data.get("candidate") != CANDIDATE
            or data.get("semantic_fingerprint") != SEMANTIC
            or data.get("engine_fingerprint") != identity
            or data.get("canonical_equivalent") is not False
            or not isinstance(data.get("entries"), dict)
            or len(data["entries"]) != 998):
        raise ValueError("Incomplete or inconsistent Codeunit 80 node cache")
    CURRENT.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps({
        "schema_version": 1, "engine_fingerprint": identity,
        "canonical_equivalent": False, "data_sha256": digest(CURRENT / RESULTS),
    }, sort_keys=True, indent=2) + "\n")
    validate(CURRENT)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "seal", "verify-previous", "verify-current"))
    args = parser.parse_args()
    if args.mode == "prepare":
        prepare()
    elif args.mode == "seal":
        seal()
    else:
        validate(PREVIOUS if args.mode == "verify-previous" else CURRENT)

#!/usr/bin/env python3
"""Offline digest-bound per-node snapshot acceptance and tamper tests."""
import json
import tempfile
from pathlib import Path
from unittest.mock import patch
import nav_rust_condition_node_cache as cache


def check_failure(callback, label):
    try:
        callback()
    except (ValueError, KeyError, json.JSONDecodeError):
        return
    raise AssertionError(f"unsafe per-node cache accepted: {label}")


def main():
    with tempfile.TemporaryDirectory() as root:
        root = Path(root)
        current, previous = root / "next", root / "prior"
        current.mkdir()
        previous.mkdir()
        identity = "a" * 64
        entry = {
            "input_sha256": "b" * 64, "result_sha256": "c" * 64,
            "result": {"status": "analyzed"},
        }
        specimen = {
            "schema_version": 1, "candidate": "Codeunit 80",
            "semantic_fingerprint": cache.SEMANTIC,
            "engine_fingerprint": identity, "canonical_equivalent": False,
            "entries": {f"Codeunit 80.Node{i}": entry for i in range(998)},
        }
        with patch.object(cache, "CURRENT", current), patch.object(cache, "PREVIOUS", previous), patch.object(cache, "engine", return_value=identity):
            (current / cache.RESULTS).write_text(json.dumps(specimen))
            cache.seal()
            cache.validate(current)
            for name in (cache.RESULTS, cache.RECEIPT):
                (previous / name).write_bytes((current / name).read_bytes())
            cache.validate(previous)
            (previous / cache.RESULTS).write_text((previous / cache.RESULTS).read_text() + " ")
            check_failure(lambda: cache.validate(previous), "tampered data")
            (previous / cache.RESULTS).write_bytes((current / cache.RESULTS).read_bytes())
            with patch.object(cache, "engine", return_value="f" * 64):
                check_failure(lambda: cache.validate(previous), "changed engine")
            specimen["entries"]["Codeunit 80.Node0"]["result"]["status"] = "native_partial"
            (previous / cache.RESULTS).write_text(json.dumps(specimen))
            check_failure(lambda: cache.validate(previous), "noncanonical incomplete node")
        print("Node snapshot: seal, reuse, corrupted data, changed engine, incomplete node PASS")


if __name__ == "__main__":
    main()

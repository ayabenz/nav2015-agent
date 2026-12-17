#!/usr/bin/env python3
"""Focused contract tests for condition generation checkpoint reuse."""
import importlib.util
import json
from pathlib import Path
import tempfile

MODULE = Path("scripts/workflows/nav_rust_condition_checkpoint.py").resolve()
spec = importlib.util.spec_from_file_location("condition_checkpoint", MODULE)
checkpoint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checkpoint)


def main():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        checkpoint.BINARY = root / "native/nav_intel_rs/target/release/nav-intel-rs"
        checkpoint.COMPANY = root / "data/input/datascrip/datascrip.zip"
        checkpoint.BASELINE = root / "data/input/original/original.zip"
        checkpoint.GRAPH = root / "pinned-indexes/depgraph/datascrip/depgraph.db"
        checkpoint.FILTER = root / "pinned-filter-cache/Codeunit_80.filter-local.partial-checkpoint.json"
        checkpoint.FILTER_RECEIPT = root / "pinned-filter-cache/codeunit80-filter-local-parity.json"
        checkpoint.RECEIPT = root / ".cache/nav-condition-checkpoint/manifest.json"
        checkpoint.FILES = {
            "summary": root / "codeunit80-condition-summary.json",
            "condition": root / "Codeunit_80.condition-diagnostics.json",
            "partial": root / "Codeunit_80.filter-local.partial-checkpoint.json",
        }

        def write(path, value):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(value if isinstance(value, bytes)
                             else json.dumps(value).encode("utf-8"))

        write(checkpoint.BINARY, b"verified-native-release-binary")
        write(checkpoint.COMPANY, b"datascrip pinned test archive")
        write(checkpoint.BASELINE, b"original pinned test archive")
        write(checkpoint.GRAPH, b"read-only depgraph test database")
        write(checkpoint.FILTER, b"pinned exact filter cache")
        checkpoint.COMPANY_SHA = checkpoint.checksum(checkpoint.COMPANY)
        checkpoint.GRAPH_SHA = checkpoint.checksum(checkpoint.GRAPH)
        write(checkpoint.FILTER_RECEIPT, {
            "filter_local_exact": True,
            "exact_values": 953,
            "partial_checkpoint_sha256": checkpoint.checksum(checkpoint.FILTER),
            "graph_source_sha256": checkpoint.GRAPH_SHA,
        })
        write(checkpoint.FILES["partial"], b"verified native partial filter checkpoint")
        write(checkpoint.FILES["summary"], {
            "candidate": "Codeunit 80",
            "semantic_fingerprint": checkpoint.SEMANTIC,
            "source_sha256": checkpoint.COMPANY_SHA,
            "depgraph_sha256": checkpoint.GRAPH_SHA,
            "canonical_equivalent": False,
            "reused_verified_filter": True,
            "filter_cache_entry_count": 953,
            "partial_checkpoint_sha256": checkpoint.checksum(checkpoint.FILES["partial"]),
        })
        write(checkpoint.FILES["condition"], {
            "candidate": "Codeunit 80",
            "semantic_fingerprint": checkpoint.SEMANTIC,
            "canonical_equivalent": False,
            "condition_analysis": {
                "canonical_equivalent": False,
                "computed_procedures": 1,
                "computed": {"Codeunit 80.Post": {"status": "native_partial"}},
            },
        })
        checkpoint.seal()
        checkpoint.verify()
        try:
            checkpoint.seal()
        except ValueError:
            pass
        else:
            raise AssertionError("Immutable receipt was overwritten")

        # A failed comparison never affects generation checkpoint validation.
        write(root / "codeunit80-condition-parity.json", {"comparison": "failed"})
        checkpoint.verify()

        # Tampering with diagnostic bytes must invalidate reuse.
        with checkpoint.FILES["condition"].open("ab") as stream:
            stream.write(b" ")
        try:
            checkpoint.verify()
        except ValueError:
            pass
        else:
            raise AssertionError("Tampered condition evidence was reused")

        # Tampering with exact source contents must also invalidate reuse.
        write(checkpoint.FILES["condition"], {
            "candidate": "Codeunit 80",
            "semantic_fingerprint": checkpoint.SEMANTIC,
            "canonical_equivalent": False,
            "condition_analysis": {
                "canonical_equivalent": False,
                "computed_procedures": 1,
                "computed": {"Codeunit 80.Post": {"status": "native_partial"}},
            },
        })
        write(checkpoint.COMPANY, b"modified datascrip source")
        try:
            checkpoint.verify()
        except ValueError:
            pass
        else:
            raise AssertionError("Checkpoint reused on changed source")
    print("PASS: checkpoint seal/reuse, independent comparison failure, output/source tampering")


if __name__ == "__main__":
    main()

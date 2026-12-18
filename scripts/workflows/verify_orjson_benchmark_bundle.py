#!/usr/bin/env python3
"""Fail-closed verification of the immutable original 785-candidate ZIP bundle.

The source ZIPs are downloaded once, then cached before running any benchmark.
A failed benchmark cannot destroy or invalidate the independently attested bundle.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

from inventory_utils import slug


def main() -> None:
    reference = list(Path("baseline-reference").rglob("candidate_manifest.json"))
    if len(reference) != 1:
        raise SystemExit(f"Expected exactly one immutable baseline candidate registry, found {len(reference)}")
    registry = json.loads(reference[0].read_text(encoding="utf-8"))
    for field, expected in (
        ("source_sha", os.environ["SOURCE_SHA"]),
        ("global_analysis_fingerprint", os.environ["EXPECTED_GLOBAL_FINGERPRINT"]),
        ("analysis_fingerprint", os.environ["ANALYSIS_FINGERPRINT"]),
    ):
        if registry.get(field) != expected:
            raise SystemExit(f"Immutable baseline registry {field} mismatch")
    records = registry.get("candidates")
    expected_count = int(os.environ["EXPECTED_CANDIDATE_COUNT"])
    if not isinstance(records, dict) or len(records) != expected_count:
        raise SystemExit("Immutable baseline registry candidate coverage mismatch")
    root = Path("candidate-results/current-run")
    expected_files: set[Path] = set()
    verified_bytes = 0
    for candidate_id, record in sorted(records.items()):
        if record.get("status") != "completed" or str(record.get("completed_run_id")) != os.environ["CANDIDATE_ARTIFACT_RUN_ID"]:
            raise SystemExit(f"Invalid source provenance for candidate {candidate_id}")
        name = slug(candidate_id)
        filename = root / name / f"{name}.zip"
        if not filename.is_file() or filename.is_symlink():
            raise SystemExit(f"Missing or unsafe immutable ZIP: {filename}")
        expected_files.add(filename)
        expected_sha256 = record.get("zip_sha256")
        if not isinstance(expected_sha256, str) or len(expected_sha256) != 64:
            raise SystemExit(f"Missing digest for {candidate_id}")
        digest = hashlib.sha256()
        with filename.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected_sha256:
            raise SystemExit(f"ZIP SHA-256 mismatch for {candidate_id}")
        verified_bytes += filename.stat().st_size
    actual_files = set(root.rglob("*.zip"))
    if actual_files != expected_files:
        raise SystemExit(f"Unexpected ZIP inventory: extra={len(actual_files - expected_files)}, missing={len(expected_files - actual_files)}")
    print(f"[orjson source bundle] VERIFIED {len(expected_files)}/{expected_count} SHA-256 checks; source_run={os.environ['CANDIDATE_ARTIFACT_RUN_ID']} bytes={verified_bytes}", flush=True)


if __name__ == "__main__":
    main()

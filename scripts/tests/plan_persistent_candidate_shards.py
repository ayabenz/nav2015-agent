#!/usr/bin/env python3
"""Plan persistent candidate-inventory shards from a verified Global Analysis artifact."""

import hashlib
import json
import os
from pathlib import Path


def main() -> None:
    root = Path("global-analysis")
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("complete") is not True:
        raise SystemExit("Global Analysis artifact is incomplete")

    fingerprint = os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
    actual = manifest.get(
        "global_analysis_fingerprint", manifest.get("source_fingerprint")
    )
    if actual != fingerprint:
        raise SystemExit(
            f"Global Analysis fingerprint mismatch: expected={fingerprint}; actual={actual}"
        )

    required = (
        "candidate_catalog.json",
        "call_graph_index.json",
        "entrypoints.json",
        "entrypoint_bodies.json",
        "entrypoint_call_mapping.json",
        "extended_entrypoints.json",
        "invocation_graph.json",
        "invocation_coverage.json",
        "object_entrypoint_coverage.json",
        "entrypoint_traces.json",
    )
    for name in required:
        expected = manifest.get("files", {}).get(name)
        path = root / name
        if not expected or not path.is_file():
            raise SystemExit(f"Missing Global Analysis artifact/checksum: {name}")
        actual_sha = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual_sha != expected:
            raise SystemExit(f"Global Analysis checksum mismatch: {name}")

    catalog = json.loads((root / "candidate_catalog.json").read_text(encoding="utf-8"))
    candidates = catalog.get("candidates", [])
    if not candidates:
        raise SystemExit("Global Analysis candidate catalog is empty")

    source_sha = manifest.get("source_commit_sha")
    if not source_sha:
        raise SystemExit("Global Analysis manifest has no source_commit_sha")

    shard_size = int(os.environ.get("MAX_CANDIDATE_PER_SHARD", "25"))
    if not 1 <= shard_size <= 25:
        raise SystemExit("MAX_CANDIDATE_PER_SHARD must be between 1 and 25")

    shards = []
    for candidate_index, candidate in enumerate(candidates):
        shards.append(
            {
                "shard": candidate_index,
                "offset": candidate_index,
                "limit": 1,
                "candidate_ids": [str(candidate["object"])],
            }
        )

    output = {"include": shards}
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
        stream.write("matrix=" + json.dumps(output, separators=(",", ":")) + "\n")
        stream.write("source_sha=" + source_sha + "\n")
        stream.write("global_fingerprint=" + fingerprint + "\n")
        stream.write("candidate_count=" + str(len(candidates)) + "\n")
        stream.write("shard_count=" + str(len(shards)) + "\n")

    print(f"Global Analysis fingerprint: {fingerprint}")
    print(f"Source commit: {source_sha}")
    print(f"Candidates: {len(candidates)}")
    print("Cache granularity: one independently restorable cache entry per candidate.")
    print(f"Candidate cache entries planned: {len(shards)}")
    print("Each candidate remains assigned to the existing six-shard/ten-worker execution layout.")


if __name__ == "__main__":
    main()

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

    catalog_candidate_count = len(candidates)
    candidate_limit = int(os.environ.get("MAX_CANDIDATES", str(catalog_candidate_count)))
    if candidate_limit == 0:
        candidate_limit = catalog_candidate_count
    if not 1 <= candidate_limit <= catalog_candidate_count:
        raise SystemExit(
            f"MAX_CANDIDATES must be 0 (all) or between 1 and {catalog_candidate_count}"
        )
    candidates = candidates[:candidate_limit]

    shard_size = int(os.environ.get("MAX_CANDIDATE_PER_SHARD", "25"))
    if not 1 <= shard_size <= 25:
        raise SystemExit("MAX_CANDIDATE_PER_SHARD must be between 1 and 25")

    shards = []
    for shard_index, offset in enumerate(range(0, len(candidates), shard_size)):
        batch = candidates[offset : offset + shard_size]
        shards.append(
            {
                "shard": shard_index,
                "offset": offset,
                "limit": len(batch),
                "candidate_ids": [str(item["object"]) for item in batch],
            }
        )

    output = {"include": shards}
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
        stream.write("matrix=" + json.dumps(output, separators=(",", ":")) + "\n")
        stream.write("source_sha=" + source_sha + "\n")
        stream.write("global_fingerprint=" + fingerprint + "\n")
        stream.write("candidate_count=" + str(len(candidates)) + "\n")
        stream.write("catalog_candidate_count=" + str(catalog_candidate_count) + "\n")
        stream.write("shard_count=" + str(len(shards)) + "\n")

    print(f"Global Analysis fingerprint: {fingerprint}")
    print(f"Source commit: {source_sha}")
    print(f"Candidates selected: {len(candidates)} / {catalog_candidate_count}")
    print(f"Shard size: {shard_size}")
    print(f"Persistent worker shards: {len(shards)}")
    print("Each shard runs up to ten candidate workers; each successful candidate is cached independently.")


if __name__ == "__main__":
    main()

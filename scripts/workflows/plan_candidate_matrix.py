#!/usr/bin/env python3
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from inventory_utils import (\n    compute_legacy_analysis_fingerprint,\n    compute_candidate_semantic_fingerprint,\n    slug,\n)


def main() -> None:
    root = Path("global-analysis")
    manifest = json.loads((root / "manifest.json").read_text())
    if manifest.get("schema_version") != 3:
        raise SystemExit("Global Analysis manifest schema version is unsupported")
    if manifest.get("complete") is not True:
        raise SystemExit("Global Analysis artifact is incomplete")

    fingerprint = os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
    if manifest.get("global_analysis_fingerprint", manifest.get("source_fingerprint")) != fingerprint:
        raise SystemExit("Global Analysis fingerprint mismatch")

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
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Global Analysis checksum mismatch: {name}")

    catalog = json.loads((root / "candidate_catalog.json").read_text())
    candidates = catalog.get("candidates", [])
    if not candidates:
        raise SystemExit("Candidate catalog is empty")

    source_sha = manifest.get("source_commit_sha")
    if not source_sha:
        raise SystemExit("Global Analysis manifest has no source_commit_sha")
    subprocess.run(["git", "cat-file", "-e", f"{source_sha}^{{commit}}"], check=True)

    analysis_fingerprint = compute_legacy_analysis_fingerprint(fingerprint)\n    semantic_fingerprint = compute_candidate_semantic_fingerprint(fingerprint)

    state_path = Path("reports/datascrip/business_process/candidate_manifest.json")
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    same_run = state.get("global_analysis_fingerprint") == fingerprint
    records = state.get("candidates", {}) if same_run else {}
    skip_completed = os.environ["SKIP_COMPLETED_CANDIDATE"].lower() == "true"
    retry = not skip_completed

    requested_raw = os.environ.get("REQUESTED_CANDIDATE_IDS", "").strip()
    requested_ids = []
    if requested_raw:
        requested_ids = list(
            dict.fromkeys(item for item in re.split(r"[,;\s]+", requested_raw) if item)
        )
        catalog_by_id = {str(item["object"]): i for i, item in enumerate(candidates)}
        unknown = [item for item in requested_ids if item not in catalog_by_id]
        if unknown:
            raise SystemExit(
                "Unknown candidate ID(s): "
                + ", ".join(unknown)
                + ". Use exact object IDs from candidate_catalog.json."
            )
        selected = [
            (catalog_by_id[item], candidates[catalog_by_id[item]])
            for item in requested_ids
        ]
    else:
        selected = list(enumerate(candidates))

    validated_ids_path = Path("validated_candidate_artifact_ids.json")
    validated_artifact_ids = (
        set(json.loads(validated_ids_path.read_text()))
        if validated_ids_path.exists()
        else set()
    )

    pending = []
    artifact_skipped = 0
    for index, candidate in selected:
        candidate_id = str(candidate["object"])
        candidate_key = slug(candidate_id)
        record = records.get(candidate_id, {})
        report_dir = Path("reports/datascrip/business_process") / "candidates"
        report = report_dir / f"{candidate_key}.md"
        legacy_report = report_dir / f"{str(index).zfill(5)}.md"
        reusable = (
            record.get("status") in ("completed", "completed_with_gaps")
            and record.get("global_analysis_fingerprint") == fingerprint
            and record.get("analysis_fingerprint") == analysis_fingerprint
            and (report.is_file() or legacy_report.is_file())
        )
        artifact_name = f"candidate-result-{candidate_key}"
        if candidate_id in validated_artifact_ids and not retry:
            artifact_skipped += 1
            print(
                f"Skipping {candidate_id}: validated artifact {artifact_name} matches the current "
                "Global Analysis fingerprint; it will be included in aggregation"
            )
            continue
        if reusable and not retry:
            continue
        pending.append({"index": index, "candidate_id": candidate_id})

    if not pending:
        print(
            "No pending candidates: all selected candidates are already complete or reusable. "
            "The workflow will run its zero-work aggregation path."
        )

    try:
        shard_size = int(os.environ["MAX_CANDIDATE_PER_SHARD"])
    except (KeyError, ValueError):
        raise SystemExit("max_candidate_per_shard must be a positive integer")
    if shard_size < 1:
        raise SystemExit("max_candidate_per_shard must be greater than zero")
    if shard_size > 25:
        raise SystemExit(
            "max_candidate_per_shard cannot exceed 25; each worker uploads at most 50 candidate artifacts (ZIP and manifest)."
        )

    shard_count = (len(pending) + shard_size - 1) // shard_size
    if shard_count > 256:
        raise SystemExit(
            f"max_candidate_per_shard={shard_size} creates {shard_count} shards; "
            "GitHub Actions supports at most 256 matrix jobs. Increase max_candidate_per_shard."
        )

    shards = []
    for shard, start in enumerate(range(0, len(pending), shard_size)):
        group = pending[start : start + shard_size]
        shards.append(
            {
                "shard": shard,
                "shard_candidate_count": len(group),
                "candidates": group,
            }
        )

    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        out.write("matrix=" + json.dumps({"include": shards}, separators=(",", ":")) + "\n")
        out.write("source_sha=" + source_sha + "\n")
        out.write("candidate_count=" + str(len(candidates)) + "\n")
        out.write("pending_count=" + str(len(pending)) + "\n")
        out.write("analysis_fingerprint=" + analysis_fingerprint + "\n")
        out.write("semantic_fingerprint=" + semantic_fingerprint + "\n")

    print(f"Candidate catalog: {len(candidates)}")
    print(
        f"Targeted selection: {requested_ids if requested_ids else 'automatic pending candidates'}"
    )
    print(f"Pending candidates scheduled: {len(pending)}")
    print(f"Skipped by validated reusable artifact: {artifact_skipped}")
    print(f"Maximum candidates per shard: {shard_size}")
    print(f"Shard count: {shard_count}")
    print(f"Source commit: {source_sha}")
    print(f"Legacy-compatible analysis fingerprint: {analysis_fingerprint}")
    print(f"Candidate semantic fingerprint: {semantic_fingerprint}")


if __name__ == "__main__":
    main()

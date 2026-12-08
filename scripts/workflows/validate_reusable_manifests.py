#!/usr/bin/env python3
import io
import json
import os
import re
import zipfile
from pathlib import Path

from inventory_utils import (
    compute_legacy_analysis_fingerprint,
    compute_candidate_semantic_fingerprint,
    download_artifacts_parallel,
    slug,
)


def main() -> None:
    catalog = json.loads(Path("global-analysis/candidate_catalog.json").read_text())
    candidates = catalog.get("candidates", [])
    requested_raw = os.environ.get("REQUESTED_CANDIDATE_IDS", "").strip()
    requested = (
        set(x for x in re.split(r"[,;\s]+", requested_raw) if x)
        if requested_raw
        else None
    )
    candidate_ids = [
        str(item["object"])
        for item in candidates
        if requested is None or str(item["object"]) in requested
    ]
    wanted = set(candidate_ids)

    artifact_index_path = Path("existing_candidate_artifacts.json")
    if not artifact_index_path.is_file():
        raise SystemExit("Existing candidate artifact index file is missing")

    artifacts = json.loads(artifact_index_path.read_text())
    slug_to_id = {slug(candidate_id): candidate_id for candidate_id in wanted}
    result_artifact_ids = {
        int(item["id"]): item
        for item in artifacts
        if item.get("name", "").startswith("candidate-result-")
    }
    manifests = sorted(
        (
            item
            for item in artifacts
            if item.get("name", "").startswith("candidate-manifest-")
        ),
        key=lambda item: item.get("created_at", ""),
        reverse=True,
    )

    fingerprint = os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
    analysis_fingerprint = compute_legacy_analysis_fingerprint(fingerprint)
    semantic_fingerprint = compute_candidate_semantic_fingerprint(fingerprint)

    newest_manifests = []
    newest_candidate_ids = set()
    for item in manifests:
        name = str(item.get("name", ""))
        candidate_id = slug_to_id.get(name[len("candidate-manifest-"):])
        if candidate_id and candidate_id not in newest_candidate_ids:
            newest_candidate_ids.add(candidate_id)
            newest_manifests.append(item)

    manifest_ids = [int(item["id"]) for item in newest_manifests]
    manifest_sizes = {int(item["id"]): int(item["size_in_bytes"]) for item in newest_manifests if item.get("size_in_bytes") is not None}
    max_workers = max(1, min(10, int(os.environ.get("MANIFEST_DOWNLOAD_WORKERS", "10"))))
    print(
        f"[manifest-only] Downloading {len(manifest_ids)} newest candidate manifests "
        f"concurrently; max_workers={max_workers}",
        flush=True,
    )
    manifest_payloads = download_artifacts_parallel(
        manifest_ids, max_workers=max_workers, artifact_sizes=manifest_sizes
    )
    print(
        f"[manifest-only] Download complete: {len(manifest_payloads)} manifests",
        flush=True,
    )

    # The committed checkpoint is only an aggregation snapshot. It must not
    # gate artifact reuse: each candidate manifest is independently validated
    # against the current Global Analysis and candidate analysis fingerprints.
    # Only manifest artifacts are downloaded here; candidate result ZIPs are
    # checked using repository artifact metadata and are not downloaded here.
    valid = {}
    seen_candidates = set()
    checked = rejected = 0

    for artifact in newest_manifests:
        name = str(artifact.get("name", ""))
        candidate_slug = name[len("candidate-manifest-") :]
        candidate_id = slug_to_id.get(candidate_slug)
        seen_candidates.add(candidate_id)
        checked += 1
        print(
            f"[manifest-only] START name={name} id={artifact.get('id')} candidate={candidate_id}",
            flush=True,
        )
        try:
            payload = manifest_payloads[int(artifact["id"])]
            with zipfile.ZipFile(io.BytesIO(payload)) as outer:
                entries = [
                    entry
                    for entry in outer.namelist()
                    if entry.endswith("candidate-manifest.json")
                ]
                if len(entries) != 1:
                    raise ValueError(
                        f"expected one candidate-manifest.json; found {len(entries)}"
                    )
                manifest = json.loads(outer.read(entries[0]))

            expected_zip = "candidate-result-" + candidate_slug
            required = {
                "candidate_metadata.json",
                "candidate_progress.json",
                "process_inventory.json",
                "process_inventory.md",
            }
            declared_files = set(manifest.get("required_files", []))
            if "debug_metadata.json" in declared_files:
                required.add("debug_metadata.json")

            if manifest.get("schema_version") != 1 or manifest.get("status") != "completed":
                raise ValueError("unsupported schema or incomplete manifest status")
            if str(manifest.get("candidate_id")) != candidate_id:
                raise ValueError("candidate ID mismatch")
            if manifest.get("global_analysis_fingerprint") != fingerprint:
                raise ValueError("Global Analysis fingerprint mismatch")
            # Manifest contract v2 is intentionally distinct from the embedded
            # candidate_metadata.json result contract v3. The exact analysis
            # fingerprint binds this manifest to the current trace implementation.
            if manifest.get("fingerprint_contract_version") != 2:
                raise ValueError("unsupported candidate manifest fingerprint contract; re-tracing is required")
            if manifest.get("analysis_fingerprint") != analysis_fingerprint:
                raise ValueError("Candidate analysis fingerprint mismatch; re-tracing is required")
            declared_semantic = manifest.get("semantic_fingerprint")
            if declared_semantic is not None and (
                manifest.get("semantic_fingerprint_contract_version") != 1
                or declared_semantic != semantic_fingerprint
            ):
                raise ValueError("Candidate semantic fingerprint mismatch; artifact semantics are incompatible")
            dependency_snapshot = manifest.get("dependency_snapshot")
            if dependency_snapshot is not None:
                if (
                    dependency_snapshot.get("schema_version") != 1
                    or str(dependency_snapshot.get("candidate_id")) != candidate_id
                    or not isinstance(dependency_snapshot.get("objects"), list)
                    or not isinstance(dependency_snapshot.get("call_edges"), list)
                    or not isinstance(dependency_snapshot.get("source_labels"), dict)
                ):
                    raise ValueError("invalid candidate dependency snapshot")
            if manifest.get("zip_artifact_name") != expected_zip:
                raise ValueError("ZIP artifact name mismatch")

            zip_artifact_id = int(manifest.get("zip_artifact_id", 0))
            if zip_artifact_id not in result_artifact_ids:
                raise ValueError("referenced ZIP artifact is missing or expired")
            if result_artifact_ids[zip_artifact_id].get("name") != expected_zip:
                raise ValueError("manifest ZIP artifact ID has an unexpected name")
            if (
                not isinstance(manifest.get("zip_size_bytes"), int)
                or manifest["zip_size_bytes"] <= 0
            ):
                raise ValueError("invalid ZIP size")
            if not re.fullmatch(r"[0-9a-f]{64}", str(manifest.get("zip_sha256", ""))):
                raise ValueError("invalid ZIP SHA-256")
            if not required.issubset(set(manifest.get("required_files", []))):
                raise ValueError("required inventory files are not declared")

            reports = manifest.get("object_reports", [])
            if not reports or not all(
                isinstance(p, str) and p.startswith("objects/") and p.endswith(".md")
                for p in reports
            ):
                raise ValueError("object report is not declared")

            valid[candidate_id] = {
                "candidate_id": candidate_id,
                "manifest_artifact_id": artifact["id"],
                "manifest_artifact_name": name,
                "result_artifact_id": zip_artifact_id,
                "result_artifact_name": expected_zip,
                "zip_size_bytes": manifest["zip_size_bytes"],
                "zip_sha256": manifest["zip_sha256"],
                "legacy_analysis_fingerprint": analysis_fingerprint,
                "semantic_fingerprint": semantic_fingerprint,
                "legacy_completed_only": declared_semantic is None,
                "completed_depth": manifest.get("completed_depth"),
                "checkpoint_schema_version": manifest.get("checkpoint_schema_version"),
                "checkpoint_file": manifest.get("checkpoint_file"),
                "visited_node_count": manifest.get("visited_node_count"),
                "run_policy": manifest.get("run_policy"),
                "dependency_snapshot": dependency_snapshot,
            }
            print(
                f"[manifest-only] VALID name={name} candidate={candidate_id} zip={expected_zip}",
                flush=True,
            )
        except Exception as exc:
            rejected += 1
            print(
                f"[manifest-only] REJECT name={name} candidate={candidate_id}: {type(exc).__name__}: {exc}",
                flush=True,
            )

    Path("validated_candidate_artifacts.json").write_text(
        json.dumps(valid, ensure_ascii=False, indent=2) + "\n"
    )
    Path("validated_candidate_artifact_ids.json").write_text(
        json.dumps(sorted(valid), ensure_ascii=False, indent=2) + "\n"
    )
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"count={len(valid)}\n")
    print(
        f"Manifest-only reuse scan: {len(manifests)} listed, {checked} checked, "
        f"{len(valid)} reusable, {rejected} rejected; candidate result ZIPs were not downloaded during validation."
    )


if __name__ == "__main__":
    main()

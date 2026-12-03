#!/usr/bin/env python3
import io
import json
import os
import re
import zipfile
from pathlib import Path

from inventory_utils import compute_analysis_fingerprint, download_artifact, slug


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
    analysis_fingerprint = compute_analysis_fingerprint(fingerprint)

    checkpoint_path = Path("reports/datascrip/business_process/candidate_manifest.json")
    if checkpoint_path.is_file():
        checkpoint = json.loads(checkpoint_path.read_text())
        checkpoint_matches = (
            checkpoint.get("global_analysis_fingerprint") == fingerprint
            and checkpoint.get("analysis_fingerprint") == analysis_fingerprint
        )
        if not checkpoint_matches:
            Path("validated_candidate_artifacts.json").write_text("{}\n")
            Path("validated_candidate_artifact_ids.json").write_text("[]\n")
            with open(os.environ["GITHUB_OUTPUT"], "a") as output:
                output.write("count=0\n")
            print(
                "Skipping historical manifest downloads: the committed candidate checkpoint "
                "has a different Global Analysis or candidate analysis fingerprint. "
                "All candidates will be planned from the current catalog and re-traced as needed.",
                flush=True,
            )
            raise SystemExit(0)

    valid = {}
    seen_candidates = set()
    checked = rejected = 0

    for artifact in manifests:
        name = str(artifact.get("name", ""))
        candidate_slug = name[len("candidate-manifest-") :]
        candidate_id = slug_to_id.get(candidate_slug)
        # Artifacts are newest-first. Inspect only the newest manifest for
        # each candidate; older versions cannot supersede a newer result.
        if not candidate_id or candidate_id in seen_candidates:
            continue
        seen_candidates.add(candidate_id)
        checked += 1
        print(
            f"[manifest download] START name={name} id={artifact.get('id')} candidate={candidate_id}",
            flush=True,
        )
        try:
            payload = download_artifact(int(artifact["id"]))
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
            if manifest.get("analysis_fingerprint") != analysis_fingerprint:
                raise ValueError(
                    "Candidate analysis fingerprint mismatch; re-tracing is required"
                )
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
            }
            print(
                f"[manifest download] VALID name={name} candidate={candidate_id} zip={expected_zip}",
                flush=True,
            )
        except Exception as exc:
            rejected += 1
            print(
                f"[manifest download] REJECT name={name} candidate={candidate_id}: {type(exc).__name__}: {exc}",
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
        f"Manifest reuse scan: {len(manifests)} listed, {checked} checked, "
        f"{len(valid)} reusable, {rejected} rejected; candidate ZIPs were not downloaded."
    )


if __name__ == "__main__":
    main()

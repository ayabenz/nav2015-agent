#!/usr/bin/env python3
"""Publish a generation-consistent manifest cache only after Aggregate succeeds.

The Prepare-time cache is necessarily stale after a rebuild.  This artifact is
built from the current run's immutable manifest IDs and checked against the
merged candidate registry; future Prepare runs still independently validate
every reused artifact against current fingerprints and GitHub artifact metadata.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import urllib.request
import zipfile
from pathlib import Path

from inventory_utils import download_artifact, download_artifacts_parallel, slug


def api_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "nav2015-candidate-inventory",
    })
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.load(response)


def run_artifacts(run_id: str) -> list[dict]:
    base = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/runs/{run_id}/artifacts"
    artifacts = []
    for page in range(1, 100):
        batch = api_json(f"{base}?per_page=100&page={page}").get("artifacts", [])
        artifacts.extend(item for item in batch if not item.get("expired"))
        if len(batch) < 100:
            return artifacts
    raise RuntimeError("Artifact pagination exceeded safe limit")


def previous_generation() -> dict:
    repo = os.environ["GH_REPOSITORY"]
    branch = os.environ["GITHUB_REF_NAME"]
    url = f"https://api.github.com/repos/{repo}/actions/artifacts?name=consolidated-candidate-manifest-generation&per_page=100"
    for artifact in sorted(
        api_json(url).get("artifacts", []),
        key=lambda a: (a.get("created_at") or "", int(a["id"])),
        reverse=True,
    ):
        if artifact.get("expired") or artifact.get("name") != "consolidated-candidate-manifest-generation":
            continue
        producer = artifact.get("workflow_run") or {}
        if producer.get("id") == int(os.environ["GITHUB_RUN_ID"]):
            continue
        run = api_json(f"https://api.github.com/repos/{repo}/actions/runs/{producer['id']}")
        if run.get("conclusion") != "success" or run.get("head_branch") != branch:
            continue
        payload = download_artifact(int(artifact["id"]))
        if artifact.get("digest") and hashlib.sha256(payload).hexdigest() != artifact["digest"].removeprefix("sha256:"):
            raise RuntimeError("Prior generation artifact SHA256 mismatch")
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            document = json.loads(archive.read("consolidated-candidate-manifest.json"))
        if document.get("schema_version") != 1 or not isinstance(document.get("manifests"), dict):
            raise RuntimeError("Prior consolidated manifest schema mismatch")
        print(f"[generation] Reusing verified prior generation artifact {artifact['id']}")
        return document["manifests"]
    return {}


def dependency_metadata(manifests: dict, registry_candidates: dict) -> dict:
    """Bind dependency metadata to the active aggregate ZIP digest, not artifact ID.

    Historical manifests remain intact; GitHub artifact IDs are not a valid
    chronological or active-generation ordering. Incomplete snapshots remain
    fail-closed for source-change reuse.
    """
    by_candidate = {}
    for manifest in manifests.values():
        candidate_id = str(manifest.get("candidate_id") or "")
        if candidate_id not in registry_candidates:
            raise ValueError("Unknown candidate in consolidated generation")
        record = registry_candidates[candidate_id]
        if manifest.get("zip_sha256") == record.get("zip_sha256"):
            by_candidate.setdefault(candidate_id, []).append(manifest)
    if set(by_candidate) != set(registry_candidates):
        raise ValueError("Consolidated dependency metadata lacks active ZIP digest evidence")

    metadata = {}
    for candidate_id in sorted(by_candidate, key=str.casefold):
        versions = by_candidate[candidate_id]
        # Identical ZIP digests must have identical dependency snapshots.
        snapshots = [
            json.dumps(item.get("dependency_snapshot"), sort_keys=True, separators=(",", ":"))
            for item in versions
        ]
        if len(set(snapshots)) != 1:
            raise ValueError("Conflicting dependency snapshots for active ZIP: " + candidate_id)
        manifest = versions[0]
        snapshot = manifest.get("dependency_snapshot")
        if not isinstance(snapshot, dict) or snapshot.get("candidate_id") != candidate_id:
            metadata[candidate_id] = {"coverage_complete": False, "reason": "missing_dependency_snapshot"}
            continue
        objects = snapshot.get("objects")
        labels = snapshot.get("source_labels")
        coverage = snapshot.get("coverage")
        valid = (
            snapshot.get("schema_version") == 2
            and isinstance(objects, list) and bool(objects)
            and all(isinstance(item, str) and item for item in objects)
            and len(objects) == len(set(objects))
            and isinstance(labels, dict)
            and all(
                isinstance(labels.get(item), list)
                and bool(labels[item])
                and all(isinstance(label, str) and label for label in labels[item])
                for item in objects
            )
            and isinstance(coverage, dict)
            and coverage.get("schema_version") == 3
            and coverage.get("frontier_count") == 0
            and coverage.get("source_resolution_complete") is True
            and coverage.get("static_call_graph_complete") is True
        )
        snapshot_digest = hashlib.sha256(
            json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()
        if valid:
            incomplete_reasons = []
        elif isinstance(coverage, dict) and isinstance(coverage.get("incomplete_reasons"), list):
            incomplete_reasons = coverage["incomplete_reasons"]
        else:
            # Older immutable snapshots predate explicit coverage diagnostics.
            # Reconstruct reasons from their existing evidence without tracing.
            incomplete_reasons = []
            if not isinstance(coverage, dict) or coverage.get("frontier_count") is None:
                incomplete_reasons.append("missing_traversal_checkpoint")
            elif coverage.get("frontier_count") != 0:
                incomplete_reasons.append("unfinished_call_frontier")
            if not isinstance(coverage, dict) or coverage.get("source_resolution_complete") is not True:
                incomplete_reasons.append("unresolved_procedure_sources")
            if not isinstance(coverage, dict) or coverage.get("static_call_graph_complete") is not True:
                incomplete_reasons.append("incomplete_static_graph")
            if isinstance(coverage, dict) and (coverage.get("object_dispatch_target_count") or 0) > 0:
                incomplete_reasons.append("unresolved_object_dispatch")
            if isinstance(coverage, dict) and (coverage.get("unresolved_call_target_count") or 0) > 0:
                incomplete_reasons.append("unresolved_call_targets")
        metadata[candidate_id] = {
            "snapshot_sha256": snapshot_digest,
            "coverage_complete": valid,
            "objects": sorted(objects, key=str.casefold) if valid else [],
            "source_labels": {
                obj: sorted(set(labels[obj]), key=str.casefold)
                for obj in sorted(objects, key=str.casefold)
            } if valid else {},
            "reason": "complete_static_graph" if valid else "incomplete_dependency_coverage",
            "incomplete_reasons": incomplete_reasons,
        }
    return dict(sorted(metadata.items(), key=lambda item: item[0].casefold()))


def main() -> None:
    run_id = os.environ["GITHUB_RUN_ID"]
    expected = int(os.environ["EXPECTED_PENDING_COUNT"])
    registry = json.loads(Path("reports/datascrip/business_process/candidate_manifest.json").read_text())
    if len(registry.get("candidates", {})) != int(os.environ["EXPECTED_CANDIDATE_COUNT"]):
        raise SystemExit("Aggregate registry does not contain the complete candidate catalog")
    if (registry.get("global_analysis_fingerprint") != os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
            or registry.get("analysis_fingerprint") != os.environ["ANALYSIS_FINGERPRINT"]
            or registry.get("source_sha") != os.environ["SOURCE_SHA"]):
        raise SystemExit("Aggregate registry fingerprint/source mismatch")

    artifacts = run_artifacts(run_id)
    manifests = {a["name"].removeprefix("candidate-manifest-"): a for a in artifacts
                 if a["name"].startswith("candidate-manifest-")}
    results = {a["id"]: a for a in artifacts if a["name"].startswith("candidate-result-")}
    if len(manifests) != expected or len(results) != expected:
        raise SystemExit(f"Generation artifact counts mismatch: expected={expected} manifests={len(manifests)} results={len(results)}")
    payloads = download_artifacts_parallel(
        [int(a["id"]) for a in manifests.values()], max_workers=12,
        artifact_sizes={int(a["id"]): int(a["size_in_bytes"]) for a in manifests.values()},
    )
    if len(payloads) != expected:
        raise SystemExit(f"Only {len(payloads)} of {expected} candidate manifests downloaded")

    consolidated = previous_generation() if expected < int(os.environ["EXPECTED_CANDIDATE_COUNT"]) else {}
    registry_ids = set(registry["candidates"])
    for candidate_slug, artifact in manifests.items():
        outer = payloads[int(artifact["id"])]
        digest = artifact.get("digest")
        if digest and hashlib.sha256(outer).hexdigest() != digest.removeprefix("sha256:"):
            raise SystemExit(f"GitHub manifest artifact digest mismatch: {candidate_slug}")
        with zipfile.ZipFile(io.BytesIO(outer)) as archive:
            members = [x for x in archive.namelist() if x.endswith("candidate-manifest.json")]
            if len(members) != 1:
                raise SystemExit(f"Missing or ambiguous candidate manifest: {candidate_slug}")
            manifest = json.loads(archive.read(members[0]))
        candidate_id = str(manifest.get("candidate_id"))
        result = results.get(manifest.get("zip_artifact_id"))
        if (candidate_id not in registry_ids or slug(candidate_id) != candidate_slug
                or manifest.get("schema_version") != 1 or manifest.get("status") != "completed"
                or manifest.get("global_analysis_fingerprint") != os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
                or manifest.get("analysis_fingerprint") != os.environ["ANALYSIS_FINGERPRINT"]
                or manifest.get("source_commit_sha") != os.environ["SOURCE_SHA"]
                or not result or result["name"] != manifest.get("zip_artifact_name")):
            raise SystemExit(f"Candidate manifest/aggregate identity mismatch: {candidate_slug}")
        consolidated[str(artifact["id"])] = manifest

    # Only cache entries from this run or the previous verified generation.
    # The Prepare consumer filters again by live non-expired artifact IDs.
    target = Path("consolidated-candidate-manifest.json")
    metadata = dependency_metadata(consolidated, registry["candidates"])
    if set(metadata) != registry_ids:
        raise SystemExit("Consolidated dependency metadata does not cover the candidate catalog")
    target.write_text(json.dumps({
        "schema_version": 1,
        "manifests": consolidated,
        "dependency_metadata": {
            "schema_version": 1,
            "source_sha": os.environ["SOURCE_SHA"],
            "global_analysis_fingerprint": os.environ["EXPECTED_GLOBAL_FINGERPRINT"],
            "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"],
            "candidates": metadata,
        },
    }, ensure_ascii=False, separators=(",", ":")))
    print(f"[generation] Published {len(consolidated)} cached manifest records; "
          f"current-run={expected}; registry={len(registry_ids)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import hashlib
import io
import json
import os
import re
import subprocess
import time
import zipfile
from pathlib import Path

from inventory_utils import (
    compute_legacy_analysis_fingerprint,
    compute_candidate_semantic_fingerprint,
    assess_candidate_source_impact,
    changed_source_labels,
    source_archive_member_hashes,
    download_artifacts_parallel,
    slug,
)


SOURCE_ARCHIVE_PATH = "data/input/datascrip/datascrip.zip"


def _source_hashes_for_commit(commit_sha: str, cache: dict[str, dict[str, str]]) -> dict[str, str]:
    if not re.fullmatch(r"[0-9a-f]{40}", str(commit_sha or "")):
        raise ValueError("source commit SHA is missing or malformed")
    if commit_sha not in cache:
        if subprocess.run(["git", "cat-file", "-e", f"{commit_sha}^{{commit}}"], capture_output=True).returncode:
            subprocess.run(["git", "fetch", "--no-tags", "--depth=1", "origin", commit_sha], check=True, capture_output=True)
        result = subprocess.run(
            ["git", "show", f"{commit_sha}:{SOURCE_ARCHIVE_PATH}"],
            check=True,
            capture_output=True,
        )
        cache[commit_sha] = source_archive_member_hashes(result.stdout)
    return cache[commit_sha]


def _cross_revision_proof(
    manifest: dict,
    candidate_id: str,
    current_source_sha: str,
    current_source_hashes: dict[str, str],
    source_hash_cache: dict[str, dict[str, str]],
    semantic_fingerprint: str,
) -> dict:
    if (
        manifest.get("semantic_fingerprint_contract_version") != 2
        or manifest.get("semantic_fingerprint") != semantic_fingerprint
    ):
        raise ValueError("candidate semantic fingerprint is incompatible")
    if not re.fullmatch(r"[0-9a-f]{64}", str(manifest.get("global_analysis_fingerprint") or "")):
        raise ValueError("prior manifest has no valid Global Analysis fingerprint")
    if not re.fullmatch(r"[0-9a-f]{64}", str(manifest.get("analysis_fingerprint") or "")):
        raise ValueError("prior manifest has no valid legacy analysis fingerprint")
    previous_source_sha = manifest.get("source_commit_sha")
    if not re.fullmatch(r"[0-9a-f]{40}", str(previous_source_sha or "")):
        raise ValueError("prior manifest has no trusted source commit SHA")
    if previous_source_sha == current_source_sha:
        raise ValueError("Global Analysis changed without a source revision change")
    previous_hashes = _source_hashes_for_commit(previous_source_sha, source_hash_cache)
    previous_members = set(previous_hashes)
    current_members = set(current_source_hashes)
    if previous_members != current_members:
        raise ValueError("source archive member additions/deletions are not reusable")
    changed = changed_source_labels(previous_hashes, current_source_hashes)
    snapshot = manifest.get("dependency_snapshot")
    identical_source = previous_hashes == current_source_hashes
    impact = {"reusable": True} if identical_source else assess_candidate_source_impact(snapshot, changed)
    if not impact.get("reusable"):
        raise ValueError(
            "candidate source dependencies changed or snapshot is incomplete: "
            + str(impact.get("reason"))
        )
    if not isinstance(snapshot, dict) or str(snapshot.get("candidate_id")) != candidate_id:
        raise ValueError("dependency snapshot candidate identity mismatch")
    snapshot_digest = hashlib.sha256(
        json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return {
        "schema_version": 1,
        "candidate_id": candidate_id,
        "previous_source_commit_sha": previous_source_sha,
        "current_source_commit_sha": current_source_sha,
        "previous_global_analysis_fingerprint": manifest.get("global_analysis_fingerprint"),
        "semantic_fingerprint": semantic_fingerprint,
        "dependency_snapshot_sha256": snapshot_digest,
        "changed_source_labels": sorted(changed, key=str.casefold),
        "proof": "unchanged_candidate_source_dependencies",
        "source_equivalence": "all_archive_members_identical" if identical_source else "dependency_impact",
    }


def require_exact_source_or_cross_revision_proof(manifest: dict, fingerprint: str, current_source_sha: str) -> bool:
    """Return True only for an exact Global Analysis and source revision match.

    A matching analysis fingerprint does not by itself prove source-commit
    equivalence; cross-revision reuse must use the dependency proof path.
    """
    if manifest.get("global_analysis_fingerprint") != fingerprint:
        return False
    return manifest.get("source_commit_sha") == current_source_sha


def parse_requested_candidate_ids(raw: str) -> set[str] | None:
    return {x.strip() for x in re.split(r"[,;\n]+", raw) if x.strip()} if raw.strip() else None


def validated_checkpoint_metadata(manifest, candidate_id, declared_required_files):
    """Separate reusable results from resumable traversal metadata."""
    checkpoint_file = manifest.get("checkpoint_file")
    checkpoint_schema = manifest.get("checkpoint_schema_version")
    depth = manifest.get("completed_depth")
    visited = manifest.get("visited_node_count")
    if checkpoint_file is not None:
        if (checkpoint_file not in (f"checkpoints/{slug(candidate_id)}.json", f"checkpoints/{slug(candidate_id)}.sqlite")
                or checkpoint_file not in declared_required_files
                or checkpoint_schema != 1):
            raise ValueError("candidate checkpoint metadata is incomplete or inconsistent")
        # A restored checkpoint can survive a structural-only result. It is not
        # evidence of a resumable traversal; retain the result, not the checkpoint.
        if depth is None and visited is None and manifest.get("trace_truncated") is False:
            return None, None
        if type(depth) is not int or depth < -1 or type(visited) is not int or visited < 0:
            raise ValueError("candidate checkpoint metadata is incomplete or inconsistent")
    elif checkpoint_schema is not None:
        raise ValueError("checkpoint schema is declared without a checkpoint file")
    return checkpoint_file, checkpoint_schema


def select_manifest_history(manifests, slug_to_id, max_history):
    """Keep newest-first, bounded candidates so rejected recent runs can fall back."""
    if not isinstance(max_history, int) or max_history < 1:
        raise ValueError("manifest history limit must be positive")
    selected = []
    counts = {}
    for item in manifests:
        name = str(item.get("name", ""))
        if not name.startswith("candidate-manifest-"):
            continue
        candidate_id = slug_to_id.get(name[len("candidate-manifest-"):])
        if candidate_id and counts.get(candidate_id, 0) < max_history:
            counts[candidate_id] = counts.get(candidate_id, 0) + 1
            selected.append(item)
    return selected


def manifest_history_limit(raw):
    try:
        value = int(raw)
    except (TypeError, ValueError) as exc:
        raise ValueError("MANIFEST_HISTORY_PER_CANDIDATE must be an integer between 1 and 5") from exc
    if not 1 <= value <= 5:
        raise ValueError("MANIFEST_HISTORY_PER_CANDIDATE must be between 1 and 5")
    return value


def manifest_history_batch(history_by_candidate: dict, validated: dict, depth: int) -> list[dict]:
    """Return only unresolved candidates at this history depth, in stable order."""
    if depth < 0:
        raise ValueError("manifest history depth must be non-negative")
    return [versions[depth] for candidate_id, versions in history_by_candidate.items()
            if candidate_id not in validated and depth < len(versions)]


def should_validate_manifest(candidate_id, validated):
    """A rejected newer artifact never prevents testing an older candidate manifest."""
    return candidate_id is not None and candidate_id not in validated


def build_discovery_receipt(selected, checked, rejected, validated, wanted, history_limit, reasons):
    """Fail closed if the reconciliation evidence contradicts validation results."""
    if checked != rejected + len(validated) or checked > len(selected):
        raise ValueError("discovery receipt counts are inconsistent")
    if len(reasons) != rejected or len(validated) > len(wanted):
        raise ValueError("discovery receipt rejection or candidate counts are inconsistent")
    return {
        "schema_version": 1,
        "selected_manifest_count": len(selected),
        "checked_manifest_count": checked,
        "rejected_manifest_count": rejected,
        "validated_candidate_count": len(validated),
        "requested_candidate_count": len(wanted),
        "manifest_history_per_candidate": history_limit,
        "validated_candidates": sorted(validated),
        "rejections": reasons,
    }


def main() -> None:
    phase = time.monotonic()
    catalog = json.loads(Path("global-analysis/candidate_catalog.json").read_text())
    candidates = catalog.get("candidates", [])
    from plan_candidate_matrix import validate_candidate_catalog
    catalog_ids = set(validate_candidate_catalog(candidates))
    print(f'[prepare profile] catalog={time.monotonic()-phase:.3f}s', flush=True)
    requested_raw = os.environ.get("REQUESTED_CANDIDATE_IDS", "").strip()
    requested = parse_requested_candidate_ids(requested_raw)
    if requested is not None and not requested.issubset(catalog_ids):
        raise SystemExit("Unknown requested candidate ID(s): " + ", ".join(sorted(requested - catalog_ids)))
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
    require_mcp = os.environ.get("REQUIRE_MCP_WORKER_PROJECTION") == "true"
    mcp_artifact_ids = {
        int(item["id"]): item for item in artifacts
        if item.get("name", "").startswith("nav-mcp-candidate-evidence-")
    }
    internal_artifact_ids = {
        int(item["id"]): item for item in artifacts
        if item.get("name", "").startswith("nav-internal-candidate-references-")
    }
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
    phase = time.monotonic()
    analysis_fingerprint = compute_legacy_analysis_fingerprint(fingerprint)
    print(f'[prepare profile] legacy fingerprint={time.monotonic()-phase:.3f}s', flush=True)
    phase = time.monotonic()
    semantic_fingerprint = compute_candidate_semantic_fingerprint()
    print(f'[prepare profile] semantic fingerprint={time.monotonic()-phase:.3f}s', flush=True)
    global_manifest = json.loads(Path("global-analysis/manifest.json").read_text())
    current_source_sha = str(global_manifest.get("source_commit_sha") or "")
    source_hash_cache: dict[str, dict[str, str]] = {}
    current_source_hashes = None
    if not re.fullmatch(r"[0-9a-f]{40}", current_source_sha):
        raise SystemExit("Global Analysis manifest has no valid source_commit_sha")

    # Try a bounded history per candidate. A corrupt or expired newest manifest
    # must not conceal an older, independently compatible result.
    max_history = manifest_history_limit(os.environ.get("MANIFEST_HISTORY_PER_CANDIDATE", "3"))
    newest_manifests = select_manifest_history(manifests, slug_to_id, max_history)

    # Download newest manifests first; fetch older evidence only for candidates
    # whose newer manifest was rejected. Avoid downloading 3x the normal workload.
    history_by_candidate = {}
    for artifact in newest_manifests:
        candidate_id = slug_to_id.get(str(artifact.get("name", ""))[len("candidate-manifest-"):])
        history_by_candidate.setdefault(candidate_id, []).append(artifact)
    max_workers = max(1, min(10, int(os.environ.get("MANIFEST_DOWNLOAD_WORKERS", "10"))))

    # The committed checkpoint is only an aggregation snapshot. It must not
    # gate artifact reuse: each candidate manifest is independently validated
    # against the current Global Analysis and candidate analysis fingerprints.
    # Only manifest artifacts are downloaded here; candidate result ZIPs are
    # checked using repository artifact metadata and are not downloaded here.
    valid = {}
    seen_candidates = set()
    checked = rejected = 0
    rejection_reasons = []

    phase = time.monotonic()
    consolidated_path = Path("consolidated-candidate-manifest.json")
    # Metadata-only index. Never load old schema-v1 bundled manifest bodies:
    # dependency_snapshot and per-object reports can grow without bound.
    consolidated = {}
    if os.environ.get("CONSOLIDATED_MANIFEST") == "true" and consolidated_path.is_file():
        try:
            document = json.loads(consolidated_path.read_text())
            if document.get("schema_version") == 3 and isinstance(document.get("entries"), dict):
                consolidated = document["entries"]
            else:
                print("[prepare profile] ignoring legacy/incomplete manifest index", flush=True)
        except (OSError, ValueError, TypeError):
            pass
    print(f'[prepare profile] metadata-only index entries={len(consolidated)} load={time.monotonic()-phase:.3f}s', flush=True)
    # Consolidated-only recovery: never download per-candidate manifests in Prepare.
    # A missing or incompatible entry is scheduled for rebuild, not probed through
    # historical individual manifests. Aggregate is the sole index publisher.
    valid = {}
    reasons = []
    for entry in consolidated.values():
        if not isinstance(entry, dict):
            continue
        cid = entry.get("candidate_id")
        if cid not in wanted or cid in valid:
            continue
        record = entry.get("validated_record")
        if not isinstance(record, dict):
            continue
        manifest = next((x for x in artifacts if x.get("id") == record.get("manifest_artifact_id")), None)
        result = result_artifact_ids.get(record.get("result_artifact_id"))
        mcp = mcp_artifact_ids.get(record.get("mcp_evidence_artifact_id"))
        internal = internal_artifact_ids.get(record.get("internal_artifact_id"))
        if (not isinstance(manifest, dict) or not isinstance(result, dict)
                or record.get("candidate_id") != cid
                or entry.get("manifest_artifact_name") != manifest.get("name")
                or entry.get("manifest_size_bytes") != manifest.get("size_in_bytes")
                or record.get("manifest_artifact_name") != manifest.get("name")
                or record.get("result_artifact_name") != result.get("name")
                or result.get("name") != "candidate-result-" + slug(cid)
                or record.get("global_analysis_fingerprint") != fingerprint
                or record.get("legacy_analysis_fingerprint") != analysis_fingerprint
                or record.get("semantic_fingerprint") != semantic_fingerprint
                or record.get("source_commit_sha") != current_source_sha
                or (record.get("internal_projection_version") is not None and (
                    record.get("internal_projection_version") != 1
                    or not isinstance(internal, dict)
                    or internal.get("name") != "nav-internal-candidate-references-" + slug(cid)
                    or record.get("internal_artifact_name") != internal.get("name")
                    or not re.fullmatch(r"[0-9a-f]{64}", str(record.get("internal_sqlite_sha256", "")))
                    or not isinstance(record.get("internal_sqlite_bytes"), int)
                    or record["internal_sqlite_bytes"] <= 0))
                or record.get("source_compatibility_proof") is not None
                or not isinstance(record.get("zip_size_bytes"), int)
                or record["zip_size_bytes"] <= 0
                or not re.fullmatch(r"[0-9a-f]{64}", str(record.get("zip_sha256", "")))
                or not isinstance(record.get("run_policy"), dict)
                or record.get("dependency_snapshot") is not None
                or (require_mcp and (
                    not isinstance(mcp, dict)
                    or record.get("mcp_projection_version") != 2
                    or mcp.get("name") != "nav-mcp-candidate-evidence-" + slug(cid)
                    or record.get("mcp_evidence_artifact_name") != mcp.get("name")
                    or not re.fullmatch(r"[0-9a-f]{64}", str(record.get("mcp_evidence_sha256", "")))
                    or not isinstance(record.get("mcp_evidence_bytes"), int)
                    or record["mcp_evidence_bytes"] <= 0))):
            reasons.append(cid)
            continue
        valid[cid] = {**record, "manifest_size_bytes": manifest["size_in_bytes"]}
    receipt = {
        "schema_version": 1, "mode": "consolidated_only",
        "selected_manifest_count": len(consolidated),
        "checked_manifest_count": len(consolidated),
        "rejected_manifest_count": len(reasons),
        "validated_candidate_count": len(valid),
        "requested_candidate_count": len(wanted),
        "manifest_history_per_candidate": 0,
        "validated_candidates": sorted(valid),
        "rejections": [{"candidate_id": x, "reason": "incompatible consolidated entry"} for x in reasons],
        "consolidated_manifest_hits": len(valid),
        "download_requested_manifest_count": 0,
    }
    Path("candidate-discovery-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    Path("validated_candidate_artifacts.json").write_text(json.dumps(valid, indent=2) + "\n")
    Path("validated_candidate_artifact_ids.json").write_text(json.dumps(sorted(valid), indent=2) + "\n")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"count={len(valid)}\n")
    print(f"Consolidated-only reuse: {len(valid)}/{len(wanted)} validated; 0 individual manifests downloaded.", flush=True)
    return

    cache_hits = 0
    discovery_started_at = time.monotonic()
    history_rounds = []
    downloaded_manifest_count = 0
    for history_depth in range(max_history):
        batch = manifest_history_batch(history_by_candidate, valid, history_depth)
        if not batch:
            break
        round_started_at = time.monotonic()
        # Entries in the previously validated metadata index are accepted only
        # when current exact fingerprints AND live artifact identities match.
        # Incomplete, expired, or cross-revision entries fall back to individual
        # manifests for full provenance/dependency validation.
        fetch_batch = []
        for artifact in batch:
            candidate_id = slug_to_id.get(str(artifact.get("name", ""))[len("candidate-manifest-"):])
            cached = consolidated.get(str(artifact.get("id")))
            if candidate_id in valid:
                continue
            result = (result_artifact_ids.get(cached.get("result_artifact_id"))
                      if isinstance(cached, dict) else None)
            record = cached.get("validated_record") if isinstance(cached, dict) else None
            mcp_artifact = (mcp_artifact_ids.get(record.get("mcp_evidence_artifact_id"))
                            if isinstance(record, dict) else None)
            mcp_cache_ok = (not require_mcp or (
                record.get("mcp_projection_version") == 2
                and isinstance(mcp_artifact, dict)
                and mcp_artifact.get("name") == "nav-mcp-candidate-evidence-" + slug(candidate_id)
                and record.get("mcp_evidence_artifact_name") == mcp_artifact["name"]
                and re.fullmatch(r"[0-9a-f]{64}", str(record.get("mcp_evidence_sha256") or ""))
                and type(record.get("mcp_evidence_bytes")) is int
                and record["mcp_evidence_bytes"] > 0))
            if (mcp_cache_ok and isinstance(record, dict)
                    and cached.get("candidate_id") == candidate_id
                    and cached.get("manifest_artifact_name") == artifact.get("name")
                    and cached.get("manifest_size_bytes") == artifact.get("size_in_bytes")
                    and record.get("manifest_artifact_id") == artifact.get("id")
                    and record.get("manifest_artifact_name") == artifact.get("name")
                    and record.get("result_artifact_id") == cached.get("result_artifact_id")
                    and isinstance(result, dict)
                    and result.get("name") == record.get("result_artifact_name")
                    and result.get("name") == "candidate-result-" + slug(candidate_id)
                    and record.get("candidate_id") == candidate_id
                    and record.get("global_analysis_fingerprint") == fingerprint
                    and record.get("legacy_analysis_fingerprint") == analysis_fingerprint
                    and record.get("semantic_fingerprint") == semantic_fingerprint
                    and record.get("source_commit_sha") == current_source_sha
                    and record.get("source_compatibility_proof") is None
                    and type(record.get("zip_size_bytes")) is int
                    and record["zip_size_bytes"] > 0
                    and re.fullmatch(r"[0-9a-f]{64}", str(record.get("zip_sha256", "")))
                    and isinstance(record.get("run_policy"), dict)
                    and record.get("dependency_snapshot") is None):
                valid[candidate_id] = {**record, "manifest_size_bytes": artifact["size_in_bytes"]}
                seen_candidates.add(candidate_id)
                checked += 1
                cache_hits += 1
                continue
            fetch_batch.append(artifact)
        # Bound simultaneous manifest ZIP payload memory to sixteen artifacts.
        for offset in range(0, len(fetch_batch), 16):
            part = fetch_batch[offset:offset + 16]
            downloaded_manifest_count += len(part)
            manifest_ids = [int(item["id"]) for item in part]
            manifest_sizes = {int(item["id"]): int(item["size_in_bytes"])
                              for item in part if item.get("size_in_bytes") is not None}
            manifest_payloads = download_artifacts_parallel(
                manifest_ids, max_workers=max_workers, artifact_sizes=manifest_sizes
            ) if manifest_ids else {}
            for artifact in part:
                name = str(artifact.get("name", ""))
                candidate_slug = name[len("candidate-manifest-") :]
                candidate_id = slug_to_id.get(candidate_slug)
                if not should_validate_manifest(candidate_id, valid):
                    continue
                seen_candidates.add(candidate_id)
                checked += 1
                if os.environ.get("MANIFEST_VERBOSE") == "true":
                    print(f"[manifest-only] START name={name} id={artifact.get('id')} candidate={candidate_id}", flush=True)
                try:
                    key = str(artifact["id"])
                    payload = manifest_payloads[int(artifact["id"])]
                    with zipfile.ZipFile(io.BytesIO(payload)) as outer:
                        entries = [
                            entry for entry in outer.namelist()
                            if entry.endswith("candidate-manifest.json")
                        ]
                        if len(entries) != 1:
                            raise ValueError("expected one candidate-manifest.json")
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
                    if manifest.get("fingerprint_contract_version") != 2:
                        raise ValueError("unsupported candidate manifest fingerprint contract; re-tracing is required")
                    if require_exact_source_or_cross_revision_proof(manifest, fingerprint, current_source_sha):
                        if manifest.get("analysis_fingerprint") != analysis_fingerprint:
                            raise ValueError("Candidate analysis fingerprint mismatch; re-tracing is required")
                        source_proof = None
                    else:
                        if current_source_hashes is None:
                            current_source_hashes = _source_hashes_for_commit(
                                current_source_sha, source_hash_cache
                            )
                        source_proof = _cross_revision_proof(
                            manifest,
                            candidate_id,
                            current_source_sha,
                            current_source_hashes,
                            source_hash_cache,
                            semantic_fingerprint,
                        )
                    declared_semantic = manifest.get("semantic_fingerprint")
                    if declared_semantic is not None and (
                        manifest.get("semantic_fingerprint_contract_version") != 2
                        or declared_semantic != semantic_fingerprint
                    ):
                        raise ValueError("Candidate semantic fingerprint mismatch; artifact semantics are incompatible")
                    dependency_snapshot = manifest.get("dependency_snapshot")
                    if dependency_snapshot is not None:
                        if (
                            dependency_snapshot.get("schema_version") not in (1, 2)
                            or str(dependency_snapshot.get("candidate_id")) != candidate_id
                            or not isinstance(dependency_snapshot.get("objects"), list)
                            or not isinstance(dependency_snapshot.get("call_edges"), list)
                            or not isinstance(dependency_snapshot.get("source_labels"), dict)
                        ):
                            raise ValueError("invalid candidate dependency snapshot")
                    if require_mcp:
                        mcp_artifact_id = int(manifest.get("mcp_evidence_artifact_id") or 0)
                        mcp_expected_name = "nav-mcp-candidate-evidence-" + candidate_slug
                        mcp_artifact = mcp_artifact_ids.get(mcp_artifact_id)
                        if manifest.get("mcp_projection_version") != 2:
                            raise ValueError("worker MCP v2 projection missing; rebuild required")
                        if manifest.get("mcp_evidence_artifact_name") != mcp_expected_name:
                            raise ValueError("worker MCP evidence artifact name mismatch")
                        if not mcp_artifact or mcp_artifact.get("name") != mcp_expected_name:
                            raise ValueError("worker MCP evidence artifact missing or expired")
                        if not re.fullmatch(r"[0-9a-f]{64}", str(manifest.get("mcp_evidence_sha256") or "")):
                            raise ValueError("worker MCP evidence SHA256 absent")
                        if not isinstance(manifest.get("mcp_evidence_bytes"), int) or manifest["mcp_evidence_bytes"] <= 0:
                            raise ValueError("worker MCP evidence size absent")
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
                    declared_required_files = set(manifest.get("required_files", []))
                    if not required.issubset(declared_required_files):
                        raise ValueError("required inventory files are not declared")
                    checkpoint_file, checkpoint_schema = validated_checkpoint_metadata(
                        manifest, candidate_id, declared_required_files
                    )

                    reports = manifest.get("object_reports", [])
                    if not reports or not all(
                        isinstance(p, str) and p.startswith("objects/") and p.endswith(".md")
                        for p in reports
                    ):
                        raise ValueError("object report is not declared")

                    valid[candidate_id] = {
                        "candidate_id": candidate_id,
                        "mcp_projection_version": manifest.get("mcp_projection_version"),
                        "mcp_evidence_artifact_id": manifest.get("mcp_evidence_artifact_id"),
                        "mcp_evidence_artifact_name": manifest.get("mcp_evidence_artifact_name"),
                        "mcp_evidence_sha256": manifest.get("mcp_evidence_sha256"),
                        "mcp_evidence_bytes": manifest.get("mcp_evidence_bytes"),
                        "manifest_artifact_id": artifact["id"],
                        "manifest_artifact_name": name,
                        "manifest_size_bytes": artifact["size_in_bytes"],
                        "result_artifact_id": zip_artifact_id,
                        "result_artifact_name": expected_zip,
                        "zip_size_bytes": manifest["zip_size_bytes"],
                        "zip_sha256": manifest["zip_sha256"],
                        "legacy_analysis_fingerprint": manifest.get("analysis_fingerprint"),
                        "semantic_fingerprint": semantic_fingerprint,
                        "legacy_completed_only": declared_semantic is None,
                        "source_commit_sha": manifest.get("source_commit_sha"),
                        "global_analysis_fingerprint": manifest.get("global_analysis_fingerprint"),
                        "source_compatibility_proof": source_proof,
                        "completed_depth": manifest.get("completed_depth"),
                        "trace_truncated": manifest.get("trace_truncated"),
                        "checkpoint_schema_version": checkpoint_schema,
                        "checkpoint_file": checkpoint_file,
                        "visited_node_count": manifest.get("visited_node_count"),
                        "run_policy": manifest.get("run_policy"),
                        "dependency_snapshot": dependency_snapshot,
                    }
                    if os.environ.get("MANIFEST_VERBOSE") == "true":
                        print(f"[manifest-only] VALID name={name} candidate={candidate_id} zip={expected_zip}", flush=True)
                except Exception as exc:
                    rejected += 1
                    rejection_reasons.append({"candidate_id": candidate_id, "manifest_artifact_id": artifact.get("id"), "reason_type": type(exc).__name__, "reason": str(exc)[:500]})
                    print(
                        f"[manifest-only] REJECT name={name} candidate={candidate_id}: {type(exc).__name__}: {exc}",
                        flush=True,
                    )

        history_rounds.append({"depth": history_depth + 1, "requested": len(batch),
                               "download_seconds": round(time.monotonic() - round_started_at, 3)})
        print(f"[manifest-only] History round {history_depth + 1}: processed {len(batch)} manifests; metadata hits={cache_hits}", flush=True)

    receipt = build_discovery_receipt(
        newest_manifests, checked, rejected, valid, wanted, max_history, rejection_reasons
    )
    receipt["consolidated_manifest_hits"] = cache_hits
    receipt["discovery_elapsed_seconds"] = round(time.monotonic() - discovery_started_at, 3)
    receipt["history_download_rounds"] = history_rounds
    receipt["download_requested_manifest_count"] = downloaded_manifest_count
    receipt["avoided_historical_download_count"] = len(newest_manifests) - downloaded_manifest_count
    Path("candidate-discovery-receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"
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

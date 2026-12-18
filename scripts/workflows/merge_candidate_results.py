#!/usr/bin/env python3
import hashlib
import json
import os
import shutil
import zipfile
from pathlib import Path, PurePosixPath

from inventory_utils import build_candidate_dependency_snapshot, compute_candidate_semantic_fingerprint, slug


def _safe_member_name(name: str) -> str:
    normalized = name.replace("\\", "/")
    path = PurePosixPath(normalized)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Unsafe path in candidate ZIP: {name}")
    return str(path)


def _matching_members(names: list[str], suffix: str) -> list[str]:
    suffix = suffix.lstrip("/")
    return [name for name in names if name == suffix or name.endswith("/" + suffix)]


def _read_zip_json(archive, names: list[str], suffix: str, artifact: Path):
    matches = _matching_members(names, suffix)
    if len(matches) != 1:
        raise SystemExit(
            f"Expected exactly one {suffix} in {artifact}, found {len(matches)}"
        )
    try:
        with archive.open(matches[0]) as stream:
            return json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(
            f"Invalid {suffix} in {artifact}: {type(exc).__name__}: {exc}"
        ) from exc


def _validate_candidate_fingerprints(
    inventory: dict, progress: dict, fingerprint: str, artifact: Path
) -> None:
    for label, payload in (("process_inventory.json", inventory), ("candidate_progress.json", progress)):
        actual = payload.get("global_analysis_fingerprint")
        if actual != fingerprint:
            raise SystemExit(
                f"Candidate artifact Global Analysis fingerprint mismatch in {label}: "
                f"{artifact}; expected={fingerprint}, actual={actual}"
            )
    inventory_source = inventory.get("source_fingerprint")
    progress_source = progress.get("source_fingerprint")
    if inventory_source and progress_source and inventory_source != progress_source:
        raise SystemExit(f"Candidate artifact source fingerprint mismatch: {artifact}")


def _candidate_registry_metadata(candidate: dict, trace: dict) -> dict:
    classification = candidate.get("domain_classification") or {}
    operational = classification.get("operational_profile") or {}
    return {
        "candidate_type": candidate.get("type"),
        "candidate_name": candidate.get("name"),
        "origin": candidate.get("origin"),
        "domain": classification.get("primary_domain") or "unclassified",
        "domain_confidence": classification.get("confidence") or "unknown",
        "role_hint": operational.get("role_hint") or "undetermined",
        "analysis_kind": str(trace.get("analysis_kind") or "not_specified"),
        "evidence_class": str(trace.get("evidence_class") or "not_specified"),
    }


def _process_zip(
    zip_path: Path,
    destination: Path,
    records: dict,
    fingerprint: str,
    analysis_fp: str,
    source_sha: str,
    run_id: str,
    validated_artifacts: dict,
) -> str:
    try:
        with zipfile.ZipFile(zip_path) as archive:
            names = []
            for member in archive.infolist():
                if member.is_dir():
                    continue
                names.append(_safe_member_name(member.filename))

            inventory = _read_zip_json(
                archive, names, "process_inventory.json", zip_path
            )
            progress = _read_zip_json(
                archive, names, "candidate_progress.json", zip_path
            )
            candidates = inventory.get("mapping", {}).get("candidates", [])
            if (
                len(candidates) != 1
                or progress.get("batch_complete") is not True
                or int(progress.get("completed_count", 0)) != 1
            ):
                raise SystemExit(f"Candidate artifact failed validation: {zip_path}")

            candidate = candidates[0]
            candidate_id = str(candidate["object"])
            metadata_matches = _matching_members(names, "candidate_metadata.json")
            if metadata_matches:
                if len(metadata_matches) != 1:
                    raise SystemExit(
                        f"Expected one candidate_metadata.json in {zip_path}"
                    )
                with archive.open(metadata_matches[0]) as stream:
                    metadata = json.load(stream)
                if str(metadata.get("candidate_id")) != candidate_id:
                    raise SystemExit(
                        f"Candidate metadata identity mismatch: {zip_path}"
                    )
                candidate_proof_record = validated_artifacts.get(candidate_id, {})
                source_proof = candidate_proof_record.get("source_compatibility_proof")
                artifact_fingerprint = metadata.get("global_analysis_fingerprint")
                if source_proof and artifact_fingerprint != fingerprint:
                    digest = hashlib.sha256()
                    with zip_path.open("rb") as stream:
                        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                            digest.update(chunk)
                    embedded_snapshot = build_candidate_dependency_snapshot(
                        inventory.get("traces", {}).get(candidate_id, {}), candidate_id
                    )
                    if (
                        digest.hexdigest() != candidate_proof_record.get("zip_sha256")
                        or embedded_snapshot != candidate_proof_record.get("dependency_snapshot")
                        or inventory.get("traces", {}).get(candidate_id) != progress.get("traces", {}).get(candidate_id)
                        or
                        source_proof.get("schema_version") != 1
                        or source_proof.get("candidate_id") != candidate_id
                        or source_proof.get("current_source_commit_sha") != source_sha
                        or source_proof.get("previous_source_commit_sha") != metadata.get("source_commit_sha")
                        or source_proof.get("previous_global_analysis_fingerprint") != artifact_fingerprint
                        or candidate_proof_record.get("global_analysis_fingerprint") != artifact_fingerprint
                        or candidate_proof_record.get("source_commit_sha") != metadata.get("source_commit_sha")
                        or source_proof.get("semantic_fingerprint") != compute_candidate_semantic_fingerprint()
                        or metadata.get("semantic_fingerprint") != source_proof.get("semantic_fingerprint")
                        or metadata.get("semantic_fingerprint_contract_version") != 2
                        or metadata.get("analysis_fingerprint") != candidate_proof_record.get("legacy_analysis_fingerprint")
                        or source_proof.get("dependency_snapshot_sha256") != hashlib.sha256(
                            json.dumps(
                                candidate_proof_record.get("dependency_snapshot"),
                                sort_keys=True,
                                separators=(",", ":"),
                            ).encode("utf-8")
                        ).hexdigest()
                    ):
                        raise SystemExit(f"Invalid cross-revision compatibility proof for {candidate_id}: {zip_path}")
                    _validate_candidate_fingerprints(
                        inventory, progress, artifact_fingerprint, zip_path
                    )
                else:
                    if artifact_fingerprint != fingerprint:
                        raise SystemExit(
                            "Candidate artifact Global Analysis fingerprint mismatch: "
                            f"{zip_path}"
                        )
                    if metadata.get("analysis_fingerprint") != analysis_fp:
                        raise SystemExit(
                            "Candidate artifact analysis fingerprint mismatch: "
                            f"{zip_path}"
                        )
                    _validate_candidate_fingerprints(inventory, progress, fingerprint, zip_path)
                if metadata.get("fingerprint_contract_version") != 3:
                    raise SystemExit(
                        "Candidate artifact fingerprint contract mismatch: "
                        f"{zip_path}"
                    )
                index = int(metadata["candidate_index"])
            else:
                raise SystemExit(f"Missing candidate metadata required by fingerprint contract v3: {zip_path}")

            trace = inventory.get("traces", {}).get(candidate_id, {})
            if trace != progress.get("traces", {}).get(candidate_id):
                raise SystemExit(f"Candidate inventory/progress trace mismatch: {zip_path}")
            incoming_depth = trace.get("completed_depth")
            existing_record = records.get(candidate_id, {})
            existing_depth = existing_record.get("completed_depth")
            if (
                isinstance(incoming_depth, int)
                and isinstance(existing_depth, int)
                and incoming_depth < existing_depth
            ):
                print(
                    f"[merge] PRESERVE deeper result candidate={candidate_id}; "
                    f"incoming_completed_depth={incoming_depth}; existing_completed_depth={existing_depth}",
                    flush=True,
                )
                return candidate_id
            report_name = f"{slug(candidate_id)}.md"
            expected_report = f"objects/{report_name}"
            report_matches = _matching_members(names, expected_report)
            if len(report_matches) == 1:
                report_member = report_matches[0]
            elif not report_matches:
                report_matches = [
                    name
                    for name in names
                    if name.lower().endswith(".md")
                    and PurePosixPath(name).parent.name == "objects"
                ]
                if len(report_matches) != 1:
                    raise SystemExit(
                        f"Expected one candidate report in {zip_path}, "
                        f"found {len(report_matches)}"
                    )
                report_member = report_matches[0]
            else:
                raise SystemExit(
                    f"Expected one {expected_report} in {zip_path}, "
                    f"found {len(report_matches)}"
                )

            # Stream only the report needed by the durable registry. Do not extract
            # the candidate ZIP: the full reusable set can exceed several GiB.
            report_target = destination / report_name
            with archive.open(report_member) as source, report_target.open("wb") as target:
                shutil.copyfileobj(source, target)

            with zip_path.open("rb") as digest_stream:
                zip_digest = hashlib.file_digest(digest_stream, "sha256").hexdigest()
            records[candidate_id] = {
                "candidate_id": candidate_id,
                "candidate_index": index,
                "status": (
                    "completed"
                    if trace.get("status") == "generated"
                    else "completed_with_gaps"
                ),
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": analysis_fp,
                "report": f"candidates/{report_name}",
                "trace_status": trace.get("status", "unknown"),
                "procedure_count": trace.get("procedure_count", 0),
                "truncated": trace.get("truncated", False),
                "completed_depth": incoming_depth,
                "requested_max_depth": (metadata.get("run_policy") or {}).get("requested_max_depth"),
                "visited_node_count": trace.get("visited_node_count"),
                **_candidate_registry_metadata(candidate, trace),
                "zip_sha256": zip_digest,
                "report_sha256": hashlib.sha256(report_target.read_bytes()).hexdigest(),
                "completed_run_id": run_id,
                "source_sha": source_sha,
                "source_compatibility_proof": source_proof,
            }
            # Optional structured evidence: validate the complete sidecar before
            # advertising it in the durable manifest. Legacy Markdown-only
            # candidates remain readable, but are not mergeable as graph proof.
            evidence_matches = _matching_members(names, f"evidence/{slug(candidate_id)}.json")
            if len(evidence_matches) > 1:
                raise SystemExit(f"Duplicate structured evidence sidecar: {candidate_id}")
            if evidence_matches:
                from nav_ai.cross_candidate_evidence import _digest
                member = archive.getinfo(evidence_matches[0])
                if member.file_size > 20_000_000:
                    raise SystemExit(f"Oversized evidence sidecar: {candidate_id}")
                raw_evidence = archive.read(member)
                try:
                    payload = json.loads(raw_evidence)
                except (UnicodeError, json.JSONDecodeError) as exc:
                    raise SystemExit(f"Invalid evidence sidecar: {candidate_id}") from exc
                if (
                    not isinstance(payload, dict)
                    or payload.get("candidate_id") != candidate_id
                    or payload.get("source_sha") != source_sha
                    or payload.get("analysis_fingerprint") != analysis_fp
                    or payload.get("global_analysis_fingerprint") != fingerprint
                    or not isinstance(payload.get("evidence"), list)
                    or payload.get("evidence_sha256") != _digest(payload["evidence"])
                ):
                    raise SystemExit(f"Incompatible structured evidence: {candidate_id}")
                evidence_target = destination / f"{slug(candidate_id)}.evidence.json"
                evidence_target.write_bytes(raw_evidence)
                records[candidate_id]["evidence_file"] = f"candidates/{evidence_target.name}"
                records[candidate_id]["evidence_file_sha256"] = hashlib.sha256(raw_evidence).hexdigest()
            return candidate_id
    except zipfile.BadZipFile as exc:
        raise SystemExit(f"Invalid candidate ZIP {zip_path}: {exc}") from exc


def _process_directory(
    artifact: Path,
    destination: Path,
    records: dict,
    fingerprint: str,
    analysis_fp: str,
    source_sha: str,
    run_id: str,
) -> str:
    inventory_path = artifact / "process_inventory.json"
    progress_path = artifact / "candidate_progress.json"
    if not inventory_path.is_file() or not progress_path.is_file():
        raise SystemExit(f"Incomplete candidate artifact: {artifact}")

    inventory = json.loads(inventory_path.read_text())
    progress = json.loads(progress_path.read_text())
    _validate_candidate_fingerprints(inventory, progress, fingerprint, artifact)
    candidates = inventory.get("mapping", {}).get("candidates", [])
    if (
        len(candidates) != 1
        or progress.get("batch_complete") is not True
        or int(progress.get("completed_count", 0)) != 1
    ):
        raise SystemExit(f"Candidate artifact failed validation: {artifact}")

    candidate = candidates[0]
    candidate_id = str(candidate["object"])
    metadata_path = artifact / "candidate_metadata.json"
    if metadata_path.is_file():
        metadata = json.loads(metadata_path.read_text())
        if str(metadata.get("candidate_id")) != candidate_id:
            raise SystemExit(f"Candidate metadata identity mismatch: {artifact}")
        if metadata.get("global_analysis_fingerprint") != fingerprint:
            raise SystemExit(
                f"Candidate artifact Global Analysis fingerprint mismatch: {artifact}"
            )
        if metadata.get("fingerprint_contract_version") != 3 or metadata.get("analysis_fingerprint") != analysis_fp:
            raise SystemExit(f"Candidate artifact analysis fingerprint/contract mismatch: {artifact}")
        index = int(metadata["candidate_index"])
    else:
        raise SystemExit(f"Missing candidate metadata required by fingerprint contract v3: {artifact}")

    trace = inventory.get("traces", {}).get(candidate_id, {})
    report_name = f"{slug(candidate_id)}.md"
    report_src = artifact / "objects" / report_name
    if not report_src.is_file():
        objects = list((artifact / "objects").glob("*.md"))
        if len(objects) != 1:
            raise SystemExit(
                f"Expected one candidate report in {artifact}, found {len(objects)}"
            )
        report_src = objects[0]

    shutil.copy2(report_src, destination / report_name)
    records[candidate_id] = {
        "candidate_id": candidate_id,
        "candidate_index": index,
        "status": (
            "completed"
            if trace.get("status") == "generated"
            else "completed_with_gaps"
        ),
        "global_analysis_fingerprint": fingerprint,
        "analysis_fingerprint": analysis_fp,
        "report": f"candidates/{report_name}",
        "trace_status": trace.get("status", "unknown"),
        "procedure_count": trace.get("procedure_count", 0),
        "truncated": trace.get("truncated", False),
        **_candidate_registry_metadata(candidate, trace),
        "completed_run_id": run_id,
        "source_sha": source_sha,
    }
    return candidate_id


def main() -> None:
    base = Path("reports/datascrip/business_process")
    manifest_path = base / "candidate_manifest.json"
    fingerprint = os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
    analysis_fp = os.environ["ANALYSIS_FINGERPRINT"]
    expected_count = int(os.environ["EXPECTED_CANDIDATE_COUNT"])
    source_sha = os.environ["SOURCE_SHA"]
    run_id = os.environ["GITHUB_RUN_ID"]
    recovered_run_id = os.environ.get("CANDIDATE_ARTIFACT_RUN_ID", "").strip()
    if recovered_run_id and recovered_run_id != run_id:
        # Never attribute recovered immutable ZIPs to the new coordinator run.
        # The same fail-closed remote attestation required by the downloader
        # must pass again in the merger process before publication.
        from download_current_run_candidate_zips import verify_recovery_run_with_github
        verify_recovery_run_with_github(os.environ)
        run_id = recovered_run_id
    validated_index_path = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    validated_artifacts = (
        json.loads(validated_index_path.read_text())
        if validated_index_path.is_file() else {}
    )

    state = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    if (
        state.get("global_analysis_fingerprint") != fingerprint
        or state.get("analysis_fingerprint") != analysis_fp
        or state.get("source_sha") != source_sha
    ):
        # A manifest proof alone does not establish that the existing report
        # matches the validated ZIP. Rebuild cross-revision registry entries
        # only after _process_zip verifies the actual artifact.
        preserved = {}
        state = {
            "schema_version": 1,
            "global_analysis_fingerprint": fingerprint,
            "analysis_fingerprint": analysis_fp,
            "source_sha": source_sha,
            "total_candidate_count": expected_count,
            "candidates": preserved,
        }

    records = state.setdefault("candidates", {})
    catalog_path = Path("global-analysis/candidate_catalog.json")
    if not catalog_path.is_file():
        raise SystemExit(
            "Missing Global Analysis candidate_catalog.json; refusing to finalize "
            "candidate inventory without the authoritative candidate identity set."
        )
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    catalog_candidates = catalog.get("candidates", [])
    if not isinstance(catalog_candidates, list):
        raise SystemExit("Invalid Global Analysis candidate catalog: candidates must be a list")
    try:
        expected_ids = [str(item["object"]) for item in catalog_candidates]
    except (KeyError, TypeError) as exc:
        raise SystemExit(f"Invalid Global Analysis candidate identity in catalog: {exc}") from exc
    expected_set = set(expected_ids)
    if len(expected_ids) != expected_count or len(expected_set) != len(expected_ids):
        raise SystemExit(
            "Global Analysis candidate catalog count/identity mismatch: "
            f"expected={expected_count}, catalog={len(expected_ids)}, "
            f"unique={len(expected_set)}"
        )
    records = {
        candidate_id: item
        for candidate_id, item in records.items()
        if candidate_id in expected_set
        and item.get("candidate_id") == candidate_id
        and item.get("global_analysis_fingerprint") == fingerprint
        and item.get("analysis_fingerprint") == analysis_fp
        and item.get("status") in ("completed", "completed_with_gaps")
        and (Path("reports/datascrip/business_process") / item.get("report", "")).is_file()
    }
    state["candidates"] = records
    previous_completed_count = sum(
        1
        for item in records.values()
        if item.get("status") in ("completed", "completed_with_gaps")
        and item.get("global_analysis_fingerprint") == fingerprint
        and item.get("analysis_fingerprint") == analysis_fp
    )
    destination = base / "candidates"
    destination.mkdir(parents=True, exist_ok=True)
    zip_paths = sorted(Path("candidate-results").rglob("*.zip"))
    directory_roots = [
        path.parent
        for path in Path("candidate-results").rglob("process_inventory.json")
    ]
    total = len(zip_paths) + len(directory_roots)
    merged = 0
    seen_this_run: set[str] = set()
    print(
        f"[aggregate] streaming {total} candidate artifacts without extracting ZIP contents",
        flush=True,
    )

    for number, zip_path in enumerate(zip_paths, start=1):
        candidate_id = _process_zip(
            zip_path,
            destination,
            records,
            fingerprint,
            analysis_fp,
            source_sha,
            run_id,
            validated_artifacts,
        )
        if candidate_id in seen_this_run:
            raise SystemExit(f"Duplicate candidate result in current run: {candidate_id}")
        seen_this_run.add(candidate_id)
        if expected_ids is not None and candidate_id not in set(expected_ids):
            raise SystemExit(f"Candidate result is not present in Global Analysis catalog: {candidate_id}")
        merged += 1
        if number == 1 or number % 25 == 0 or number == total:
            print(
                f"[aggregate] processed={number}/{total} candidate={candidate_id}",
                flush=True,
            )

    for directory in directory_roots:
        candidate_id = _process_directory(
            directory,
            destination,
            records,
            fingerprint,
            analysis_fp,
            source_sha,
            run_id,
        )
        if candidate_id in seen_this_run:
            raise SystemExit(f"Duplicate candidate result in current run: {candidate_id}")
        seen_this_run.add(candidate_id)
        if expected_ids is not None and candidate_id not in set(expected_ids):
            raise SystemExit(f"Candidate result is not present in Global Analysis catalog: {candidate_id}")
        merged += 1
        print(
            f"[aggregate] processed={merged}/{total} candidate={candidate_id} source=directory",
            flush=True,
        )

    if merged == 0:
        expected_pending = int(os.environ.get("EXPECTED_PENDING_COUNT", "-1"))
        if expected_pending != 0:
            raise SystemExit(
                "No candidate results were found to aggregate despite "
                f"EXPECTED_PENDING_COUNT={expected_pending}"
            )
        print(
            "[aggregate] zero-work run: preserving the existing completed candidate registry",
            flush=True,
        )

    completed_ids = {
        candidate_id
        for candidate_id, item in records.items()
        if item.get("candidate_id") == candidate_id
        and item.get("status") in ("completed", "completed_with_gaps")
        and item.get("global_analysis_fingerprint") == fingerprint
        and item.get("analysis_fingerprint") == analysis_fp
        and (base / item.get("report", "")).is_file()
    }
    if expected_ids is not None:
        unexpected = completed_ids - set(expected_ids)
        if unexpected:
            raise SystemExit(f"Registry contains candidates outside the current catalog: {sorted(unexpected)[:10]}")
        missing = set(expected_ids) - completed_ids
        completed_count = len(completed_ids)
    else:
        completed_count = len(completed_ids)
        missing = set()
    remaining_count = expected_count - completed_count
    if remaining_count < 0:
        raise SystemExit(
            f"Candidate registry exceeds expected catalog: completed={completed_count}, expected={expected_count}"
        )
    if remaining_count != 0:
        missing_preview = ", ".join(sorted(missing)[:10]) if missing else "not available"
        raise SystemExit(
            "Candidate aggregation is incomplete; refusing to publish a successful registry: "
            f"completed={completed_count}, expected={expected_count}, remaining={remaining_count}, "
            f"missing_candidates={missing_preview}"
        )
    state.update(
        {
            "schema_version": 1,
            "global_analysis_fingerprint": fingerprint,
            "analysis_fingerprint": analysis_fp,
            "source_sha": source_sha,
            "total_candidate_count": expected_count,
            "completed_candidate_count": completed_count,
            "remaining_candidate_count": remaining_count,
            "last_updated_run_id": run_id,
            "last_run_newly_completed_count": max(0, completed_count - previous_completed_count),
        }
    )
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in state.items() if k != "candidates"}, indent=2))
    print(f"Updated candidate records: {merged}")


if __name__ == "__main__":
    main()

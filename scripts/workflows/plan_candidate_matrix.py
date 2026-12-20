#!/usr/bin/env python3
import hashlib
import math
import statistics
import json
import os
import re
from pathlib import Path

from inventory_utils import (
    compute_legacy_analysis_fingerprint,
    compute_candidate_semantic_fingerprint,
    candidate_policy_requires_extension,
    slug,
)


def balanced_candidate_groups(pending, max_per_shard, parallel_workers=6):
    """Fill available worker slots first, then balance bounded matrix jobs."""
    count = len(pending)
    if not count:
        return []
    shard_count = max(min(count, parallel_workers), (count + max_per_shard - 1) // max_per_shard)
    if shard_count > 256:
        raise ValueError("Candidate rebuild requires more than 256 GitHub Actions matrix shards")
    base, extra = divmod(count, shard_count)
    groups = []
    start = 0
    for index in range(shard_count):
        size = base + (index < extra)
        groups.append(pending[start:start + size])
        start += size
    return groups



def dedicated_candidate_groups(pending, max_per_shard, weight, parallel_workers=24):
    """CU80/CU90 each occupy a single-candidate worker; all others <= 25."""
    dedicated_ids = ("Codeunit 80", "Codeunit 90")
    by_id = {item["candidate_id"]: item for item in pending}
    special = [
        {"priority_candidate_id": cid, "candidates": [by_id[cid]]}
        for cid in dedicated_ids if cid in by_id
    ]
    other = [item for item in pending if item["candidate_id"] not in dedicated_ids]
    groups = balanced_candidate_groups(other, max_per_shard, parallel_workers)
    if groups:
        capacities = [len(group) for group in groups]
        groups = [[] for _ in capacities]
        slots = [[0.0] * 6 for _ in groups]
        for item in sorted(other, key=lambda item: (-weight(item), item["index"])):
            duration = weight(item)
            def projected(i):
                slot = min(range(6), key=lambda j: (slots[i][j], j))
                return (max(max(slots[i]), slots[i][slot] + duration),
                        sum(slots[i]), len(groups[i]), i)
            target = min((i for i, cap in enumerate(capacities) if len(groups[i]) < cap),
                         key=projected)
            slot = min(range(6), key=lambda j: (slots[target][j], j))
            slots[target][slot] += duration
            groups[target].append(item)
        # Start estimated longest shards first when matrix slots are limited.
        ordered = sorted(zip(groups, slots), key=lambda pair: -max(pair[1]))
        groups = [group for group, _ in ordered]
        print(f"Estimated ordinary shard makespans: {[round(max(v), 2) for _, v in ordered]}")
    assignments = special + [
        {"priority_candidate_id": "", "candidates": group} for group in groups
    ]
    assigned = [item["candidate_id"] for batch in assignments for item in batch["candidates"]]
    if (len(assigned) != len(pending) or len(set(assigned)) != len(pending)
            or set(assigned) != {item["candidate_id"] for item in pending}
            or any(not batch["candidates"] or len(batch["candidates"]) > max_per_shard
                   or (batch["priority_candidate_id"]
                       and [item["candidate_id"] for item in batch["candidates"]]
                       != [batch["priority_candidate_id"]])
                   for batch in assignments)):
        raise ValueError("Dedicated worker assignment lost or duplicated candidates")
    return assignments, len(special)


def validate_reuse_index(artifact_ids, index, expected_source_sha=None):
    if not isinstance(artifact_ids, set) or not isinstance(index, dict):
        raise ValueError('Invalid reusable artifact index')
    if set(index) != artifact_ids:
        raise ValueError('Reusable artifact index and verified IDs disagree')
    for candidate_id in artifact_ids:
        record = index[candidate_id]
        if not isinstance(record, dict) or record.get('candidate_id') != candidate_id:
            raise ValueError('Reusable artifact candidate identity mismatch')
        if (type(record.get('result_artifact_id')) is not int
                or record['result_artifact_id'] <= 0
                or type(record.get('manifest_artifact_id')) is not int
                or record['manifest_artifact_id'] <= 0):
            raise ValueError('Reusable artifact has no verified GitHub artifact IDs')
        checksum = record.get('zip_sha256')
        if (not isinstance(checksum, str) or len(checksum) != 64
                or any(ch not in '0123456789abcdef' for ch in checksum)):
            raise ValueError('Reusable artifact has no valid ZIP checksum')
        if expected_source_sha is not None and record.get('source_compatibility_proof') is None:
            if record.get('source_commit_sha') != expected_source_sha:
                raise ValueError('Reusable artifact source revision mismatch without cross-revision proof')
        if record.get('source_compatibility_proof') is not None:
            proof = record['source_compatibility_proof']
            if (not isinstance(proof, dict) or proof.get('candidate_id') != candidate_id
                    or proof.get('proof') != 'unchanged_candidate_source_dependencies'
                    or proof.get('semantic_fingerprint') != record.get('semantic_fingerprint')
                    or (expected_source_sha is not None and proof.get('current_source_commit_sha') != expected_source_sha)
                    or proof.get('schema_version') != 1
                    or not isinstance(proof.get('previous_source_commit_sha'), str)
                    or not re.fullmatch(r'[0-9a-f]{40}', proof['previous_source_commit_sha'])
                    or record.get('source_commit_sha') != proof['previous_source_commit_sha']
                    or not re.fullmatch(r'[0-9a-f]{64}', str(proof.get('dependency_snapshot_sha256', '')))
                    or not isinstance(record.get('dependency_snapshot'), dict)
                    or hashlib.sha256(json.dumps(record['dependency_snapshot'], sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest() != proof.get('dependency_snapshot_sha256')
                    or not isinstance(proof.get('changed_source_labels'), list)
                    or any(not isinstance(label, str) for label in proof['changed_source_labels'])):
                raise ValueError('Reusable artifact has invalid cross-revision proof')


def validate_candidate_catalog(candidates):
    """Reject ambiguous candidate identity before selective scheduling."""
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("Candidate catalog is empty or malformed")
    ids = []
    for item in candidates:
        if not isinstance(item, dict) or not isinstance(item.get("object"), str) or not item["object"].strip():
            raise ValueError("Candidate catalog contains an invalid object identity")
        ids.append(item["object"])
    if len(ids) != len(set(ids)):
        raise ValueError("Candidate catalog contains duplicate object identities")
    slugs = [slug(item) for item in ids]
    if len(slugs) != len(set(slugs)) or len({value.casefold() for value in slugs}) != len(slugs):
        raise ValueError("Candidate catalog contains colliding artifact slugs")
    return ids


def validate_lifecycle_decisions(decisions, selected_ids, retired_ids, reuse_count, pending_count):
    """Prevent incomplete or contradictory selective rebuild plans from being archived."""
    actions = {"reuse", "rebuild", "retire"}
    if not isinstance(decisions, list) or not all(isinstance(item, dict) for item in decisions):
        raise ValueError("Candidate lifecycle plan decisions must be objects")
    ids = [item.get("candidate_id") for item in decisions]
    if (any(not isinstance(i, str) or not i for i in ids)
            or len(ids) != len(set(ids))):
        raise ValueError("Candidate lifecycle plan has duplicate or invalid candidate IDs")
    if any(item.get("action") not in actions for item in decisions):
        raise ValueError("Candidate lifecycle plan contains an unknown action")
    if (len(selected_ids) != len(set(selected_ids))
            or len(retired_ids) != len(set(retired_ids))
            or set(selected_ids) & set(retired_ids)):
        raise ValueError("Candidate lifecycle plan selection and retirement overlap or duplicate")
    by_action = {action: {item["candidate_id"] for item in decisions if item["action"] == action}
                 for action in actions}
    if (by_action["reuse"] | by_action["rebuild"] != set(selected_ids)
            or by_action["retire"] != set(retired_ids)
            or len(by_action["reuse"]) != reuse_count
            or len(by_action["rebuild"]) != pending_count):
        raise ValueError("Candidate lifecycle plan does not reconcile with selected candidates")



def verify_archived_lifecycle_plan(root=Path("global-analysis"),
                                   plan_path=Path("candidate-lifecycle-plan.json"),
                                   reuse_path=Path("validated_candidate_artifacts.json")):
    """Fail closed if the persisted scheduling receipt is stale or contradictory."""
    receipt = json.loads(plan_path.read_text())
    manifest_path, catalog_path = root / "manifest.json", root / "candidate_catalog.json"
    all_ids = validate_candidate_catalog(json.loads(catalog_path.read_text())["candidates"])
    source_sha = json.loads(manifest_path.read_text())["source_commit_sha"]
    snapshot = receipt.get("input_snapshot")
    if not isinstance(snapshot, dict) or receipt.get("schema_version") != 1:
        raise ValueError("Invalid lifecycle input snapshot")
    selected = snapshot.get("selected_candidate_ids")
    if not isinstance(selected, list) or len(selected) != len(set(selected)) or not set(selected) <= set(all_ids):
        raise ValueError("Stale lifecycle candidate selection")
    index = json.loads(reuse_path.read_text()) if reuse_path.exists() else {}
    expected = {
        "global_manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
        "catalog_sha256": hashlib.sha256(catalog_path.read_bytes()).hexdigest(),
        "source_commit_sha": source_sha,
        "selected_candidate_ids": selected,
        "requested_depth": snapshot.get("requested_depth"),
        "requested_nodes": snapshot.get("requested_nodes"),
        "skip_completed": snapshot.get("skip_completed"),
        "simulated_changed_candidate_ids": snapshot.get("simulated_changed_candidate_ids", []),
        "per_candidate_run_policy": snapshot.get("per_candidate_run_policy", {}),
        "validated_reuse_index_sha256": hashlib.sha256(
            json.dumps(index, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
    }
    sha = hashlib.sha256(json.dumps(expected, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if (snapshot != expected or receipt.get("input_snapshot_sha256") != sha
            or receipt.get("source_commit_sha") != source_sha
            or receipt.get("catalog_sha256") != expected["catalog_sha256"]):
        raise ValueError("Stale lifecycle plan input evidence")
    if receipt.get("run_policy") != {"requested_max_depth": expected["requested_depth"],
                                     "max_nodes": expected["requested_nodes"]}:
        raise ValueError("Lifecycle plan run policy mismatch")
    overrides = expected["per_candidate_run_policy"]
    if not isinstance(overrides, dict):
        raise ValueError("Invalid per-candidate policy overrides")
    if overrides:
        approved = {"Codeunit 2", "Codeunit 12", "Codeunit 22",
                    "Codeunit 103", "Codeunit 5704", "Codeunit 5705",
                    "Page 403", "Page 5753", "Page 50205", "Report 121"}
        if (set(overrides) != approved or
                any(policy != {"requested_max_depth": 7, "max_nodes": 2000}
                    for policy in overrides.values()) or
                expected["requested_depth"] != 5 or expected["requested_nodes"] != 1000):
            raise ValueError("Unauthorized per-candidate trace policy extension")
    decisions = receipt.get("decisions")
    counts = receipt.get("counts")
    if not isinstance(decisions, list) or not isinstance(counts, dict):
        raise ValueError("Lifecycle plan decisions missing")
    retired = [r["candidate_id"] for r in decisions if isinstance(r, dict) and r.get("action") == "retire"]
    validate_lifecycle_decisions(decisions, selected, retired, counts.get("reuse"), counts.get("rebuild"))
    if overrides:
        selected_actions = {d["candidate_id"]: d for d in decisions}
        resumed_ids = set(overrides) - {"Codeunit 103"}
        if (counts.get("rebuild") != 9 or counts.get("reuse") != len(selected) - 9
                or not all(selected_actions[cid]["action"] == "rebuild"
                           and selected_actions[cid]["reason"] == "trace_budget_extension"
                           for cid in resumed_ids)
                or selected_actions["Codeunit 103"]["action"] != "reuse"
                or selected_actions["Codeunit 103"]["reason"] != "no_call_graph_checkpoint_to_extend"):
            raise ValueError("Ten-object policy extension changed unrelated candidate or omitted checkpoint")
    simulated = expected["simulated_changed_candidate_ids"]
    if (not isinstance(simulated, list) or simulated != sorted(set(simulated))
            or (simulated and (len(simulated) not in (5, 10)
                               or set(simulated) - set(selected)
                               or {"Codeunit 80", "Codeunit 90"} & set(simulated)
                               or any(r["action"] != "rebuild" or r.get("reason") != "simulated_changed_object"
                                      for r in decisions if r["candidate_id"] in simulated)))):
        raise ValueError("Simulated changed object lifecycle proof invalid")
    if (receipt.get("decisions_sha256") != hashlib.sha256(
            json.dumps(decisions, sort_keys=True, separators=(",", ":")).encode()).hexdigest()):
        raise ValueError("Lifecycle plan decisions checksum mismatch")
    if any(r["candidate_id"] not in index for r in decisions if r["action"] == "reuse"):
        raise ValueError("Lifecycle plan reuse evidence missing")
    validate_reuse_index(set(index), index, source_sha)
    if receipt.get("payload_verification") != "required_before_aggregation":
        raise ValueError("Lifecycle plan payload verification contract mismatch")
    return receipt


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
    validate_candidate_catalog(candidates)

    source_sha = manifest.get("source_commit_sha")
    if not source_sha:
        raise SystemExit("Global Analysis manifest has no source_commit_sha")
    if not isinstance(source_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", source_sha):
        raise SystemExit("Global Analysis source commit SHA is invalid")

    analysis_fingerprint = compute_legacy_analysis_fingerprint(fingerprint)
    semantic_fingerprint = compute_candidate_semantic_fingerprint()

    state_path = Path("reports/datascrip/business_process/candidate_manifest.json")
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    if not isinstance(state, dict) or not isinstance(state.get("candidates", {}), dict):
        raise ValueError("Candidate lifecycle state must be an object with a candidate mapping")
    same_run = state.get("global_analysis_fingerprint") == fingerprint
    records = state.get("candidates", {}) if same_run else {}
    skip_completed = os.environ["SKIP_COMPLETED_CANDIDATE"].lower() == "true"
    retry = not skip_completed
    # Isolated testing: simulate changed candidate source/dependencies without
    # modifying canonical source files or weakening fingerprint/provenance checks.
    simulation_raw = os.environ.get("SIMULATED_CHANGED_CANDIDATE_IDS", "").strip()
    simulated_changed = set(
        item.strip() for item in re.split(r"[,;\n]+", simulation_raw) if item.strip()
    )
    if simulated_changed:
        catalog_ids = {str(item["object"]) for item in candidates}
        if (len(simulated_changed) not in (5, 10)
                or any(item in ("Codeunit 80", "Codeunit 90") for item in simulated_changed)
                or not simulated_changed.issubset(catalog_ids)
                or not skip_completed):
            raise SystemExit("Changed-object simulation must select exactly five or ten catalog candidates excluding CU80/CU90 with reuse enabled")
        print(f"[simulation] forcing targeted rebuild for changed objects: {sorted(simulated_changed)}")

    requested_raw = os.environ.get("REQUESTED_CANDIDATE_IDS", "").strip()
    requested_ids = []
    if requested_raw:
        requested_ids = list(
            dict.fromkeys(item.strip() for item in re.split(r"[,;\n]+", requested_raw) if item.strip())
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
    validated_index_path = Path("validated_candidate_artifacts.json")
    validated_index = (
        json.loads(validated_index_path.read_text())
        if validated_index_path.exists() else {}
    )
    validate_reuse_index(validated_artifact_ids, validated_index, source_sha)
    requested_depth = int(os.environ.get("CANDIDATE_MAX_DEPTH", "2"))
    if requested_depth < 0:
        raise SystemExit("CANDIDATE_MAX_DEPTH must be non-negative")
    requested_nodes = int(os.environ.get("CANDIDATE_MAX_NODES", "500"))
    if requested_nodes < 1:
        raise SystemExit("CANDIDATE_MAX_NODES must be positive")
    # Exact per-object extension; global policy stays at 5/1000 so unrelated
    # 775 candidates are not inadvertently scheduled or modified.
    extension_ids = {
        "Codeunit 2", "Codeunit 12", "Codeunit 22", "Codeunit 103",
        "Codeunit 5704", "Codeunit 5705", "Page 403", "Page 5753",
        "Page 50205", "Report 121",
    } if os.environ.get("TEN_OBJECT_RESUME_ONLY") == "true" else set()
    if extension_ids:
        if (not skip_completed or requested_ids or simulated_changed
                or requested_depth != 5 or requested_nodes != 1000
                or not extension_ids.issubset({str(c["object"]) for c in candidates})):
            raise SystemExit("Ten-object resume requires exact full catalog, baseline policy 5/1000, and verified reuse")
        if not extension_ids.issubset(validated_artifact_ids):
            raise SystemExit("Ten-object resume requires all ten prior verified artifact identities")
    policy_overrides = {
        cid: {"requested_max_depth": 7, "max_nodes": 2000}
        for cid in sorted(extension_ids)
    }


    pending = []
    lifecycle_decisions = []
    artifact_skipped = 0
    depth_extensions = 0
    for index, candidate in selected:
        candidate_id = str(candidate["object"])
        candidate_key = slug(candidate_id)
        record = records.get(candidate_id, {})
        if not isinstance(record, dict):
            raise ValueError(f"Candidate lifecycle state record must be an object: {candidate_id}")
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
        validated = validated_index.get(candidate_id, {})
        prior_policy = validated.get("run_policy") or {}
        if not isinstance(prior_policy, dict):
            raise ValueError(f"Reusable artifact run_policy must be an object: {candidate_id}")
        prior_depth = prior_policy.get("requested_max_depth")
        prior_nodes = prior_policy.get("max_nodes")
        if validated.get("legacy_completed_only") is True:
            # The pinned legacy fingerprint contract hard-coded depth 2 and 500 nodes;
            # legacy artifacts have no resumable frontier.
            prior_depth = 2 if prior_depth is None else prior_depth
            prior_nodes = 500 if prior_nodes is None else prior_nodes
        target_extension = candidate_id in extension_ids
        candidate_depth = 7 if target_extension else requested_depth
        candidate_nodes = 2000 if target_extension else requested_nodes
        has_checkpoint = (
            validated.get("checkpoint_schema_version") == 1
            and validated.get("checkpoint_file") in (f"checkpoints/{candidate_key}.json", f"checkpoints/{candidate_key}.sqlite")
            and validated.get("semantic_fingerprint") == semantic_fingerprint
            and type(validated.get("completed_depth")) is int
            and validated["completed_depth"] >= -1
            and type(validated.get("visited_node_count")) is int
            and validated["visited_node_count"] >= 0
        )
        needs_depth_extension = (
            candidate_id in validated_artifact_ids
            and candidate_policy_requires_extension(
                prior_policy,
                requested_depth=candidate_depth,
                requested_nodes=candidate_nodes,
                legacy_completed_only=validated.get("legacy_completed_only") is True,
                prior_truncated=validated.get("trace_truncated"),
            )
        )
        if target_extension:
            # Structural-only evidence has no CALL frontier to extend. Preserve
            # its verified existing artifact instead of retracing from scratch.
            if (not has_checkpoint and validated.get("checkpoint_file") is None
                    and validated.get("completed_depth") is None
                    and validated.get("visited_node_count") is None
                    and validated.get("trace_truncated") is None):
                lifecycle_decisions.append({
                    "candidate_id": candidate_id, "action": "reuse",
                    "reason": "no_call_graph_checkpoint_to_extend",
                    "original_provenance": validated,
                })
                artifact_skipped += 1
                print(f"[resume-only] Structural candidate {candidate_id} has no CALL frontier; verified artifact reused")
                continue
            if (not has_checkpoint or not needs_depth_extension
                    or candidate_nodes <= validated.get("visited_node_count", 2000)):
                raise SystemExit(f"Unsafe ten-object extension: {candidate_id} has no eligible validated resumable CALL frontier")
        if candidate_id in validated_artifact_ids and not retry and not needs_depth_extension and candidate_id not in simulated_changed:
            lifecycle_decisions.append({
                "candidate_id": candidate_id, "action": "reuse",
                "reason": "verified_cross_revision_dependencies" if validated.get("source_compatibility_proof") else "validated_exact_identity_artifact",
                "original_provenance": validated,
            })
            artifact_skipped += 1
            print(
                f"Skipping {candidate_id}: validated artifact {artifact_name} already covers "
                f"requested depth {requested_depth}"
            )
            continue
        lifecycle_decisions.append({
            "candidate_id": candidate_id, "action": "rebuild",
            "reason": "trace_budget_extension" if needs_depth_extension else
                      "explicit_retry" if retry else "simulated_changed_object" if candidate_id in simulated_changed else "missing_or_unproved_compatible_artifact",
        })
        if needs_depth_extension:
            depth_extensions += 1
            resume_checkpoint = bool(
                has_checkpoint
                and candidate_nodes > int(validated.get("visited_node_count", 0))
            )
            print(
                f"Scheduling trace extension for {candidate_id}: prior_depth={prior_depth}; "
                f"requested_depth={candidate_depth}; prior_nodes={prior_nodes}; "
                f"requested_nodes={candidate_nodes}; resume_checkpoint={resume_checkpoint}; "
                f"has_checkpoint={has_checkpoint}; checkpoint_file={validated.get('checkpoint_file')}; "
                f"visited_nodes={validated.get('visited_node_count')}; "
                f"semantic_match={validated.get('semantic_fingerprint') == semantic_fingerprint}"
            )
            pending.append({
                "index": index,
                "candidate_id": candidate_id,
                "resume_checkpoint": resume_checkpoint,
                **({"requested_max_depth": candidate_depth,
                    "max_nodes": candidate_nodes,
                    "require_resume_checkpoint": True,
                    "checkpoint_file": validated["checkpoint_file"]} if target_extension else {}),
            })
            continue
        # Registry reports alone do not establish depth coverage or checkpoint integrity.
        # Without a validated artifact, schedule a fresh trace.
        pending.append({
            "index": index,
            "candidate_id": candidate_id,
            "resume_checkpoint": False,
        })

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

    # Reserve isolated first-phase slots for the two historically slowest objects.
    # After each has completed, the same worker processes up to 25 other objects.
    # All ordinary shards continue to have at most max_candidate_per_shard entries.
    def complexity(item):
        record = records.get(item["candidate_id"], {})
        prior = validated_index.get(item["candidate_id"], {})
        counts = [record.get("procedure_count"), record.get("visited_node_count"),
                  prior.get("visited_node_count")]
        known = [v for v in counts if isinstance(v, int) and v > 0]
        return max(known, default=100)

    timing = {}
    try:
        history = json.loads(Path("consolidated-candidate-manifest.previous.json").read_text())
        if history.get("schema_version") == 3:
            for entry in history["entries"].values():
                value = entry.get("tracing_seconds")
                if (isinstance(value, (int, float)) and not isinstance(value, bool)
                        and math.isfinite(value) and value > 0):
                    timing[entry["candidate_id"]] = value
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        timing = {}
    ratios = [timing[item["candidate_id"]] / complexity(item)
              for item in pending if item["candidate_id"] in timing]
    scale = statistics.median(ratios) if ratios else 1.0
    print(f"Historical tracing estimates: {sum(item['candidate_id'] in timing for item in pending)}/{len(pending)}")
    def weight(item):
        return timing.get(item["candidate_id"], max(0.001, complexity(item) * scale))

    assignments, dedicated_count = dedicated_candidate_groups(pending, shard_size, weight)
    print(f"Dedicated first-phase candidates: "
          f"{[batch['priority_candidate_id'] for batch in assignments[:dedicated_count]]}")
    shard_count = len(assignments)
    if shard_count > 256:
        raise SystemExit(
            f"max_candidate_per_shard={shard_size} creates {shard_count} shards; "
            "GitHub Actions supports at most 256 matrix jobs. Increase max_candidate_per_shard."
        )

    shards = []
    for shard, batch in enumerate(assignments):
        shards.append({
            "shard": shard,
            "shard_candidate_count": len(batch["candidates"]),
            "priority_candidate_id": batch["priority_candidate_id"],
            "candidates": batch["candidates"],
        })

    priority_shards = [row for row in shards if row["priority_candidate_id"]]
    ordinary_shards = [row for row in shards if not row["priority_candidate_id"]]
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        out.write("matrix=" + json.dumps({"include": shards}, separators=(",", ":")) + "\n")
        out.write("priority_matrix=" + json.dumps({"include": priority_shards}, separators=(",", ":")) + "\n")
        out.write("ordinary_matrix=" + json.dumps({"include": ordinary_shards}, separators=(",", ":")) + "\n")
        out.write("priority_count=" + str(len(priority_shards)) + "\n")
        out.write("ordinary_count=" + str(len(ordinary_shards)) + "\n")
        out.write(
            "pending_candidate_ids="
            + json.dumps([item["candidate_id"] for item in pending], separators=(",", ":"))
            + "\n"
        )
        out.write("source_sha=" + source_sha + "\n")
        out.write("candidate_count=" + str(len(candidates)) + "\n")
        out.write("pending_count=" + str(len(pending)) + "\n")
        out.write("analysis_fingerprint=" + analysis_fingerprint + "\n")
        out.write("semantic_fingerprint=" + semantic_fingerprint + "\n")
        out.write("max_depth=" + str(requested_depth) + "\n")
        out.write("max_nodes=" + str(requested_nodes) + "\n")

    # An additive receipt describes actual Hardened decisions; it does not grant reuse.
    # Payload checks still occur in the existing ZIP downloader/aggregator.
    current_ids = {str(item["object"]) for item in candidates}
    retired = sorted(set(state.get("candidates", {})) - current_ids) if not requested_ids else []
    # Retire only records with a valid candidate identity; stale state is untrusted.
    if any(not isinstance(key, str) or not key for key in retired):
        raise ValueError("Candidate lifecycle plan contains invalid retired candidate IDs")
    lifecycle_decisions.extend({"candidate_id": key, "action": "retire",
                               "reason": "removed_from_current_catalog"} for key in retired)
    validate_lifecycle_decisions(
        lifecycle_decisions, [str(item["object"]) for _, item in selected],
        retired, artifact_skipped, len(pending)
    )
    # Bind the archived plan to the exact inputs used by this scheduling decision.
    # Reusing a checkpoint with a different catalog, policy or artifact index
    # must require replanning, even when the legacy fingerprint is unchanged.
    input_snapshot = {
        "global_manifest_sha256": hashlib.sha256((root / "manifest.json").read_bytes()).hexdigest(),
        "catalog_sha256": hashlib.sha256((root / "candidate_catalog.json").read_bytes()).hexdigest(),
        "source_commit_sha": source_sha,
        "selected_candidate_ids": [str(item["object"]) for _, item in selected],
        "requested_depth": requested_depth,
        "requested_nodes": requested_nodes,
        "skip_completed": skip_completed,
        "simulated_changed_candidate_ids": sorted(simulated_changed),
        "per_candidate_run_policy": policy_overrides,
        "validated_reuse_index_sha256": hashlib.sha256(
            json.dumps(validated_index, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest(),
    }
    input_snapshot_sha256 = hashlib.sha256(
        json.dumps(input_snapshot, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    receipt = {
        "schema_version": 1, "source_commit_sha": source_sha,
        "input_snapshot_sha256": input_snapshot_sha256,
        "input_snapshot": input_snapshot,
        "global_analysis_fingerprint": fingerprint,
        "candidate_semantic_fingerprint": semantic_fingerprint,
        "legacy_analysis_fingerprint": analysis_fingerprint,
        "run_policy": {"requested_max_depth": requested_depth, "max_nodes": requested_nodes},
        "catalog_sha256": hashlib.sha256((root / "candidate_catalog.json").read_bytes()).hexdigest(),
        "counts": {"reuse": artifact_skipped, "rebuild": len(pending), "retire": len(retired)},
        "decisions_sha256": hashlib.sha256(
            json.dumps(sorted(lifecycle_decisions, key=lambda item: item["candidate_id"]),
                       sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "decisions": sorted(lifecycle_decisions, key=lambda item: item["candidate_id"]),
        "payload_verification": "required_before_aggregation",
        "runtime_verified": False,
    }
    Path("candidate-lifecycle-plan.json").write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")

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
    print(f"Requested maximum depth: {requested_depth}")
    print(f"Depth extensions scheduled: {depth_extensions}")
    print(f"Requested cumulative node budget: {requested_nodes}")


if __name__ == "__main__":
    if os.environ.get("VERIFY_ARCHIVED_LIFECYCLE_PLAN") == "true":
        verified = verify_archived_lifecycle_plan()
        print("Verified native candidate lifecycle plan:", verified["input_snapshot_sha256"])
    else:
        main()

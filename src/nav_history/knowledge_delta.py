"""Conservative immutable knowledge unit reconciliation (never auto-activates)."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path

from src.nav_history.stage_reuse import _source_receipt_valid, plan_verified_unit_reuse


def reconcile_knowledge_units(impact: dict, stage: str,
                              previous_receipts: dict, new_receipts: dict,
                              artifact_directory: Path,
                              dependency_attestation: dict | None = None,
                              attestation_sha256: str | None = None) -> dict:
    """Preserve validated units; reject incomplete source-generation coverage.

    Selective suggestions are not authorization to omit changed shared
    dependencies. Until an independently verified complete dependency scope
    exists, source-changing generations require fresh receipts for every unit.
    """
    plan = plan_verified_unit_reuse(impact, stage, previous_receipts,
                                    artifact_directory)
    objects = impact["current_object_sha256"]
    analyzer = impact.get("analyzer_fingerprint")
    old_allowed = set(plan["reusable_objects"]) if (
        plan["mode"] == "reuse_verified" and plan["producer_skip_permitted"]
    ) else set()
    changes = impact.get("source_changes", [])
    if (plan["mode"] == "selective_candidate"
            and changes
            and all(item.get("kind") == "modified"
                    and item.get("classification") == "non_executable_source_edit"
                    for item in changes)
            and impact.get("previous_graph_sha256")
            and impact["previous_graph_sha256"] == impact.get("current_graph_sha256")):
        # Source/graph-proven comment-only or whitespace-only updates cannot
        # change another object's executable dependency. Changed objects
        # themselves must still produce new source/citation evidence.
        old_allowed.update(plan["reusable_objects"])
    if plan["mode"] == "selective_candidate" and isinstance(dependency_attestation, dict):
        # A graph edge is not an independent proof of completeness.
        # Partial reuse requires complete externally SHA-pinned dependency scope.
        digest = hashlib.sha256(json.dumps(
            dependency_attestation, sort_keys=True,
            separators=(",", ":")
        ).encode()).hexdigest()
        required = {
            "schema": "nav-dependency-completeness-v1",
            "impact_sha256": impact["plan_sha256"],
            "previous_graph_sha256": impact["previous_graph_sha256"],
            "current_graph_sha256": impact["current_graph_sha256"],
            "analyzer_fingerprint": analyzer,
            "complete": True,
            "unresolved_dependencies": 0,
            "unit_inventory": sorted(objects),
        }
        if (digest == attestation_sha256
                and all(dependency_attestation.get(k) == v
                        for k, v in required.items())
                and isinstance(dependency_attestation.get("safe_reuse_candidates"), list)
                and set(dependency_attestation["safe_reuse_candidates"]).issubset(
                    set(plan["reusable_objects"]))
                and len(set(dependency_attestation["safe_reuse_candidates"])) ==
                    len(dependency_attestation["safe_reuse_candidates"])):
            old_allowed = set(dependency_attestation["safe_reuse_candidates"])
    old_reused, replaced = [], []
    receipts = {}
    for unit, source_sha in sorted(objects.items()):
        if unit in old_allowed:
            record = previous_receipts[unit]
            old_reused.append(unit)
        else:
            record = new_receipts.get(unit)
            if not _source_receipt_valid(unit, record, source_sha, stage,
                                         analyzer, artifact_directory):
                raise ValueError("Missing or invalid generation artifact for " + unit)
            replaced.append(unit)
        receipts[unit] = record
    result = {
        "schema": "nav-incremental-unit-generation-v1",
        "stage": stage,
        "source_snapshot": impact["after_snapshot"],
        "source_zip_sha256": impact["after_zip_sha256"],
        "analyzer_fingerprint": analyzer,
        "source_impact_sha256": impact["plan_sha256"],
        "unit_count": len(objects),
        "reused": old_reused,
        "replaced": replaced,
        "receipts": receipts,
        "dependency_attestation_sha256": attestation_sha256 if old_allowed and plan["mode"] == "selective_candidate" else None,
        "activation_authorized": False,
    }
    encoded = json.dumps(result, sort_keys=True, separators=(",", ":")).encode()
    result["manifest_sha256"] = hashlib.sha256(encoded).hexdigest()
    return result


def stage_verified_unit_generation(
    impact: dict, stage: str, previous_receipts: dict, new_receipts: dict,
    artifact_directory: Path, generation_store,
    dependency_attestation: dict | None = None,
    attestation_sha256: str | None = None,
) -> dict:
    """Materialize an immutable complete unit generation from original artifacts.

    Unchanged unit artifacts are reused by exact source/content SHA. Changed
    units require new, independently verifiable files. Never promote a
    generation or equate receipt completeness with semantic correctness.
    """
    result = reconcile_knowledge_units(
        impact, stage, previous_receipts, new_receipts, artifact_directory,
        dependency_attestation, attestation_sha256,
    )
    source_files = {}
    for unit, record in sorted(result["receipts"].items()):
        relative = record["artifact_path"]
        content_sha = record["artifact_sha256"]
        if relative in source_files:
            raise ValueError("Duplicate per-unit artifact path in NAV generation")
        source_files[relative] = content_sha
    if not source_files:
        raise ValueError("No complete source-backed units to stage")
    snapshot = {
        "source_zip_sha256": impact["after_zip_sha256"],
        "source_snapshot": impact["after_snapshot"],
        "analyzer_fingerprint": impact["analyzer_fingerprint"],
        "impact_sha256": impact["plan_sha256"],
        "stage": stage,
        "unit_receipt_manifest_sha256": result["manifest_sha256"],
        "unit_count": result["unit_count"],
        "reused_units": len(result["reused"]),
        "replaced_units": len(result["replaced"]),
        "scope": "staging_only_original_source_byte_attested_units",
        "activation_authorized": False,
        "semantic_answer_accuracy_verified": False,
    }
    if generation_store.state()["active"] is not None:
        raise ValueError("NAV unit producer requires isolated store without active pointer")
    generation = generation_store.stage(
        artifact_directory, snapshot=snapshot,
        files=source_files,
        dependencies={file: {} for file in source_files},
    )
    folder, manifest = generation_store.validate(generation)
    if manifest["snapshot"] != snapshot:
        raise ValueError("Staged NAV units have incompatible source snapshot")
    if generation_store.state()["active"] is not None:
        # This builder is only used in an isolated staging store. Never touch
        # existing production or even locally promoted generation pointers.
        raise ValueError("NAV unit builder must use a store without active pointer")
    return {
        "schema": "nav-immutable-unit-generation-receipt-v1",
        "stage": stage,
        "generation": generation,
        "source_zip_sha256": impact["after_zip_sha256"],
        "source_snapshot": impact["after_snapshot"],
        "source_impact_sha256": impact["plan_sha256"],
        "unit_manifest_sha256": result["manifest_sha256"],
        "unit_count": result["unit_count"],
        "reused": result["reused"],
        "replaced": result["replaced"],
        "staged_directory": str(folder),
        "activation_authorized": False,
        "semantic_answer_accuracy_verified": False,
    }


def write_immutable_generation_manifest(generation: dict, output: Path) -> None:
    """Atomic staging-only receipt file. Does not modify the MCP active pointer."""
    raw = json.dumps(generation, ensure_ascii=False, sort_keys=True, indent=2).encode()
    output.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temp = tempfile.mkstemp(prefix=".generation-", suffix=".tmp",
                                       dir=output.parent)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, output)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)

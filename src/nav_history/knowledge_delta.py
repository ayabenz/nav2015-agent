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
                              artifact_directory: Path) -> dict:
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
        "activation_authorized": False,
    }
    encoded = json.dumps(result, sort_keys=True, separators=(",", ":")).encode()
    result["manifest_sha256"] = hashlib.sha256(encoded).hexdigest()
    return result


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

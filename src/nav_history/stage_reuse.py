"""Strict reusable-unit verification shared by NAV pipeline stages.

This module *plans* work only. It never claims that a cached CALL edge proves
runtime behavior, and never activates a knowledge generation.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

_SHA = re.compile(r"^[0-9a-f]{64}$")
_ALLOWED = {"nav_test", "extended_validation", "global_analysis",
            "hardened_stage_knowledge", "current_evidence"}


def _source_receipt_valid(unit: str, receipt: dict, source_sha: str, stage: str,
                          analyzer: str, root: Path) -> bool:
    if not isinstance(receipt, dict) or receipt.get("stage") != stage:
        return False
    if receipt.get("object_source_sha256") != source_sha:
        return False
    if receipt.get("analyzer_fingerprint") != analyzer:
        return False
    digest = receipt.get("artifact_sha256")
    location = receipt.get("artifact_path")
    if not isinstance(digest, str) or not _SHA.fullmatch(digest):
        return False
    if not isinstance(location, str) or not location or len(location) > 240:
        return False
    relative = Path(location)
    if relative.is_absolute() or ".." in relative.parts or "\\" in location:
        return False
    try:
        full = (root / relative).resolve(strict=True)
        full.relative_to(root.resolve())
        if not full.is_file() or full.stat().st_size > 1024 * 1024 * 1024:
            return False
        calculated = hashlib.sha256()
        with full.open("rb") as stream:
            for data in iter(lambda: stream.read(1024 * 1024), b""):
                calculated.update(data)
        return calculated.hexdigest() == digest
    except (OSError, ValueError):
        return False


def plan_verified_unit_reuse(impact: dict, stage: str, prior_receipts: dict,
                             artifact_directory: Path) -> dict:
    """Plan per-unit reuse; deny unverifiable or partially attested shortcuts."""
    if stage not in _ALLOWED:
        raise ValueError("Unknown NAV pipeline stage")
    if impact.get("schema") != "nav-universal-change-impact-v1":
        raise ValueError("Unsupported source impact contract")
    digest = impact.get("plan_sha256")
    without_digest = {k: v for k, v in impact.items() if k != "plan_sha256"}
    expected = hashlib.sha256(json.dumps(
        without_digest, separators=(",", ":"), sort_keys=True
    ).encode()).hexdigest()
    if digest != expected:
        raise ValueError("Tampered source impact fingerprint")
    sources = impact.get("current_object_sha256")
    if not isinstance(sources, dict) or any(
        not isinstance(k, str) or not isinstance(v, str) or not _SHA.fullmatch(v)
        for k, v in sources.items()
    ):
        raise ValueError("Invalid original NAV object digests")
    entry = impact.get("stages", {}).get(stage)
    if not isinstance(entry, dict):
        raise ValueError("Stage missing from source impact manifest")
    mode = entry.get("mode")
    analyzer = impact.get("analyzer_fingerprint")
    if not isinstance(prior_receipts, dict):
        raise ValueError("Receipts must be keyed by object identity")
    if mode not in {"reuse_verified", "selective_candidate", "revalidate_all"}:
        raise ValueError("Unrecognized impact mode")
    unsafe = impact.get("requires_full_analysis") is True or not _SHA.fullmatch(analyzer or "")
    affected = set(entry.get("affected_objects", [])) if mode == "selective_candidate" else set()
    reusable, rebuild = [], []
    for unit, source_sha in sorted(sources.items()):
        receipt = prior_receipts.get(unit)
        allowed = (mode != "revalidate_all" and unit not in affected and not unsafe)
        if allowed and _source_receipt_valid(unit, receipt, source_sha, stage,
                                             analyzer, artifact_directory):
            reusable.append(unit)
        else:
            rebuild.append(unit)
    return {
        "stage": stage,
        "impact_sha256": digest,
        "mode": mode,
        "reusable_objects": reusable,
        "rebuild_objects": rebuild,
        "reusable_count": len(reusable),
        "rebuild_count": len(rebuild),
        "requires_global_attestation": True,
        "producer_skip_permitted": not rebuild and mode == "reuse_verified",
        "activation_permitted": False,
    }

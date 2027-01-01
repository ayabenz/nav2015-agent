"""Pre-activation gate for one source-consistent NAV evidence generation.

This creates an immutable *candidate* receipt. It never updates the active
Railway pointer or deploys production.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from src.nav_history.stage_reuse import _source_receipt_valid

_SHA = re.compile(r"^[0-9a-f]{64}$")
_REQUIRED_STAGES = ("extended_validation", "global_analysis",
                    "hardened_stage_knowledge")
# Technical evidence roles, not NAV business-specific names. A caller cannot
# claim a complete current MCP generation by listing only convenient artifacts.
_REQUIRED_CURRENT_EVIDENCE = frozenset(
    ("native_sqlite", "semantic_index", "dependency_graph", "symbol_index")
)


def _digest(value: dict) -> str:
    return hashlib.sha256(json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode()).hexdigest()


def propose_current_generation(impact: dict, stage_receipts: dict,
                               evidence_artifacts: dict,
                               required_evidence_roles: list[str],
                               artifact_root: Path) -> dict:
    """Validate full evidence coverage and provenance; return an inactive receipt."""
    if impact.get("schema") != "nav-universal-change-impact-v1":
        raise ValueError("Invalid source impact contract")
    if _digest({k: v for k, v in impact.items() if k != "plan_sha256"}) != impact.get("plan_sha256"):
        raise ValueError("Tampered source impact plan")
    if not isinstance(required_evidence_roles, list) or not required_evidence_roles:
        raise ValueError("Explicit nonempty current evidence roles required")
    if len(set(required_evidence_roles)) != len(required_evidence_roles):
        raise ValueError("Duplicate required evidence role")
    absent = _REQUIRED_CURRENT_EVIDENCE - set(required_evidence_roles)
    if absent:
        raise ValueError("Missing mandatory current MCP evidence roles: " + ", ".join(sorted(absent)))
    if not isinstance(evidence_artifacts, dict) or set(evidence_artifacts) != set(required_evidence_roles):
        raise ValueError("Current evidence artifact coverage incomplete")
    sources = impact.get("current_object_sha256")
    if not isinstance(sources, dict) or not sources:
        raise ValueError("Missing current original-source inventory")
    if not _SHA.fullmatch(impact.get("analyzer_fingerprint") or ""):
        raise ValueError("Current analyzer provenance not attested")
    if not isinstance(stage_receipts, dict) or set(stage_receipts) != set(_REQUIRED_STAGES):
        raise ValueError("Missing mandatory NAV analysis stage generation")
    accepted = {}
    for stage in _REQUIRED_STAGES:
        receipt = stage_receipts[stage]
        if not isinstance(receipt, dict) or receipt.get("schema") != "nav-incremental-unit-generation-v1":
            raise ValueError("Invalid stage generation " + stage)
        if _digest({k: v for k, v in receipt.items() if k != "manifest_sha256"}) != receipt.get("manifest_sha256"):
            raise ValueError("Stage generation checksum mismatch: " + stage)
        if (receipt.get("stage") != stage
                or receipt.get("source_snapshot") != impact["after_snapshot"]
                or receipt.get("source_zip_sha256") != impact["after_zip_sha256"]
                or receipt.get("source_impact_sha256") != impact["plan_sha256"]
                or receipt.get("analyzer_fingerprint") != impact["analyzer_fingerprint"]
                or receipt.get("unit_count") != len(sources)
                or set(receipt.get("receipts", {})) != set(sources)):
            raise ValueError("Stage generation source/coverage mismatch: " + stage)
        for unit, source_sha in sources.items():
            if not _source_receipt_valid(
                unit, receipt["receipts"][unit], source_sha,
                stage, impact["analyzer_fingerprint"], artifact_root
            ):
                raise ValueError("Stage source/byte proof missing: " + stage)
        accepted[stage] = receipt["manifest_sha256"]
    output_evidence = {}
    for role in required_evidence_roles:
        item = evidence_artifacts[role]
        if not isinstance(item, dict):
            raise ValueError("Evidence receipt missing: " + role)
        # The exact generation must have been attested against the source
        # and analyzer. A path or SHA alone is insufficient.
        if (item.get("source_zip_sha256") != impact["after_zip_sha256"]
                or item.get("analyzer_fingerprint") != impact["analyzer_fingerprint"]
                or not _SHA.fullmatch(item.get("sha256") or "")):
            raise ValueError("Evidence source/analyzer provenance mismatch: " + role)
        filename = item.get("path")
        if not isinstance(filename, str) or not filename or "\\" in filename:
            raise ValueError("Unsafe evidence artifact path")
        relative = Path(filename)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unsafe evidence artifact path")
        try:
            target = (artifact_root / relative).resolve(strict=True)
            target.relative_to(artifact_root.resolve())
            if not target.is_file() or target.stat().st_size > 4 * 1024**3:
                raise ValueError("Evidence artifact invalid")
            digest = hashlib.sha256()
            with target.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
        except (OSError, ValueError) as exc:
            raise ValueError("Evidence artifact missing/unsafe: " + role) from exc
        if digest.hexdigest() != item["sha256"]:
            raise ValueError("Evidence file digest mismatch: " + role)
        output_evidence[role] = item["sha256"]
    receipt = {
        "schema": "nav-current-generation-candidate-v1",
        "source_snapshot": impact["after_snapshot"],
        "source_zip_sha256": impact["after_zip_sha256"],
        "analyzer_fingerprint": impact["analyzer_fingerprint"],
        "change_impact_sha256": impact["plan_sha256"],
        "stages": accepted,
        "evidence": output_evidence,
        "activation_authorized": False,
        "semantic_answer_accuracy_verified": False,
    }
    receipt["candidate_sha256"] = _digest(receipt)
    return receipt

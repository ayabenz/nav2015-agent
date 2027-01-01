"""P11 immutable, complete current NAV generation bundle (staging only).

Consumes a P11 candidate already validated against source History, old/new
dependency graphs, all three stage receipts, actual four SQLite files and the
semantic source manifest. Physically packages those bytes in a single
GenerationStore generation, rather than merely linking external paths.
Never changes an active pointer or authorizes production deployment.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import tempfile

from src.nav_history.current_generation_gate import _digest
from src.nav_history.runtime_evidence_gate import verify_runtime_evidence_roles
from src.nav_history.native_candidate_inventory import verify_native_candidate_catalog

_REQUIRED = frozenset(
    ("native_sqlite", "semantic_index", "dependency_graph", "symbol_index")
)
_STAGES = frozenset(
    ("extended_validation", "global_analysis", "hardened_stage_knowledge")
)


def _sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def package_current_generation(candidate: dict, evidence: dict,
                               stage_receipts: dict, root: Path, store,
                               source_zip_path: str,
                               semantic_manifest_path: str,
                               native_catalog_path: str | None = None) -> dict:
    root = Path(root).resolve(strict=True)
    if (candidate.get("schema") != "nav-current-generation-candidate-v1"
            or candidate.get("candidate_sha256") != _digest({
                key: value for key, value in candidate.items()
                if key != "candidate_sha256"
            })
            or candidate.get("activation_authorized") is not False
            or candidate.get("semantic_answer_accuracy_verified") is not False):
        raise ValueError("Unverified current-generation candidate")
    if set(evidence) != _REQUIRED or set(stage_receipts) != _STAGES:
        raise ValueError("Incomplete native/semantic/graph/symbol/stage inventory")
    if not native_catalog_path:
        raise ValueError("Complete P11 current generation requires per-candidate Native SQLite inventory")
    if store.state()["active"] is not None:
        raise ValueError("Current generation staging requires isolated inactive store")

    def safe(relative):
        if not isinstance(relative, str) or not relative:
            raise ValueError("Empty bundle source path")
        value = Path(relative)
        if value.is_absolute() or ".." in value.parts or "\\" in relative:
            raise ValueError("Unsafe bundle source path")
        located = (root / value).resolve(strict=True)
        located.relative_to(root)
        if not located.is_file() or located.is_symlink():
            raise ValueError("Missing source-backed bundle file")
        return located

    source = safe(source_zip_path)
    if _sha(source) != candidate["source_zip_sha256"]:
        raise ValueError("Bundled original NAV ZIP does not match candidate")
    manifest = safe(semantic_manifest_path)
    physical = verify_runtime_evidence_roles(
        evidence, root, candidate["source_zip_sha256"],
        semantic_manifest_path,
    )
    if candidate.get("runtime_evidence_integrity") != physical:
        raise ValueError("P11 physical verification receipt mismatches source")
    if (physical.get("roles", {}).get("semantic_manifest_sha256")
            != _sha(manifest)):
        raise ValueError("Semantic source manifest changed")
    for role, item in evidence.items():
        if (candidate["evidence"].get(role) != item["sha256"]
                or physical["roles"][role]["sha256"] != item["sha256"]):
            raise ValueError("Current evidence source/role inconsistency")
    for stage, receipt in stage_receipts.items():
        if (receipt.get("stage") != stage
                or receipt.get("schema") != "nav-incremental-unit-generation-v1"
                or receipt.get("manifest_sha256") != candidate["stages"][stage]
                or _digest({k: v for k, v in receipt.items()
                            if k != "manifest_sha256"}) != receipt["manifest_sha256"]
                or set(receipt.get("receipts", {})) == set()):
            raise ValueError("Incomplete stage generation manifest")

    # Build a transient, restricted source layout, then let GenerationStore
    # copy/rehash every file and atomically rename the generation directory.
    # Stage records are embedded beside their source-backed per-unit bytes.
    with tempfile.TemporaryDirectory(prefix="nav-p11-complete-") as temp:
        payload = Path(temp)
        files = {}

        def add(label, original, expected=None):
            if label in files:
                raise ValueError("Duplicate current-generation artifact identity")
            target = payload / label
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, target)
            digest = _sha(target)
            if expected is not None and digest != expected:
                raise ValueError("Current-generation source artifact changed")
            files[label] = digest
            return label

        source_label = add("source/original-nav.zip", source,
                           candidate["source_zip_sha256"])
        semantic_label = add("semantic/source-manifest.json", manifest,
                             physical["roles"]["semantic_manifest_sha256"])
        evidence_labels = {}
        for role, item in sorted(evidence.items()):
            evidence_labels[role] = add(
                "evidence/" + role + ".sqlite",
                safe(item["path"]), item["sha256"],
            )
        native_inventory = None
        if native_catalog_path:
            native_inventory = verify_native_candidate_catalog(
                safe(native_catalog_path), root,
                expected_source_commit=candidate["source_snapshot"],
            )
            add("native/catalog.sqlite", safe(native_catalog_path),
                native_inventory["catalog_sha256"])
            # Catalog paths are rooted at its producer artifact root.
            # Re-root them once inside the immutable bundle; never duplicate
            # the existing catalog directory prefix.
            catalog_parent = Path(native_catalog_path).parent
            def bundled_native_path(original_path):
                rel = Path(original_path)
                try:
                    rel = rel.relative_to(catalog_parent)
                except ValueError:
                    pass
                return "native/" + rel.as_posix()
            for entry in native_inventory["artifacts"]:
                unit = entry["sqlite"]
                add(bundled_native_path(unit["path"]), safe(unit["path"]),
                    unit["sha256"])
                if "structural" in entry:
                    extra = entry["structural"]
                    add(bundled_native_path(extra["path"]), safe(extra["path"]),
                        extra["sha256"])
        stage_file_labels = {}
        for stage, receipt in sorted(stage_receipts.items()):
            stage_file_labels[stage] = []
            for unit, record in sorted(receipt["receipts"].items()):
                original = safe(record["artifact_path"])
                if _sha(original) != record["artifact_sha256"]:
                    raise ValueError("Stage unit artifact checksum mismatch")
                label = "stages/" + stage + "/units/" + unit + ".bin"
                stage_file_labels[stage].append(
                    add(label, original, record["artifact_sha256"]))
            stage_json = payload / ("stages/" + stage + "/receipt.json")
            stage_json.parent.mkdir(parents=True, exist_ok=True)
            stage_json.write_text(
                json.dumps(receipt, sort_keys=True, separators=(",", ":")),
                encoding="utf-8")
            add("stages/" + stage + "/manifest.json", stage_json)
        candidate_path = payload / "candidate-original.json"
        candidate_path.write_text(
            json.dumps(candidate, sort_keys=True, separators=(",", ":")),
            encoding="utf-8")
        add("candidate/current-source.json", candidate_path)
        dependencies = {
            label: ({source_label: files[source_label]}
                    if label != source_label else {})
            for label in files
        }
        dependencies[semantic_label][evidence_labels["semantic_index"]] = (
            files[evidence_labels["semantic_index"]])
        for stage, labels in stage_file_labels.items():
            artifact = "stages/" + stage + "/manifest.json"
            dependencies[artifact].update({
                label: files[label] for label in labels})
        snapshot = {
            "source_zip_sha256": candidate["source_zip_sha256"],
            "source_snapshot": candidate["source_snapshot"],
            "analyzer_fingerprint": candidate["analyzer_fingerprint"],
            "candidate_sha256": candidate["candidate_sha256"],
            "stage_manifest_sha256": dict(candidate["stages"]),
            "evidence_sha256": dict(candidate["evidence"]),
            "artifact_count": len(files),
            "native_candidate_inventory_verified": native_inventory is not None,
            "native_candidate_count": (
                native_inventory["candidate_count"] if native_inventory else 0
            ),
            "activation_authorized": False,
            "semantic_answer_accuracy_verified": False,
            "authenticated_remote_mcp_verified": False,
        }
        generation = store.stage(
            payload, snapshot=snapshot, files=files, dependencies=dependencies)
        _, verified = store.validate(generation)
        if verified["snapshot"] != snapshot or verified["files"] != files:
            raise ValueError("Stored complete current-generation content mismatch")
        if store.state()["active"] is not None:
            raise ValueError("Current-generation staging unexpectedly changed pointer")
        return {
            "schema": "nav-complete-staged-current-evidence-v1",
            "generation": generation,
            "source_zip_sha256": candidate["source_zip_sha256"],
            "candidate_sha256": candidate["candidate_sha256"],
            "artifact_count": len(files),
            "unit_artifact_count": sum(len(v) for v in stage_file_labels.values()),
            "native_candidate_inventory_verified": native_inventory is not None,
            "native_candidate_count": (
                native_inventory["candidate_count"] if native_inventory else 0
            ),
            "activation_authorized": False,
            "authenticated_remote_mcp_verified": False,
            "semantic_answer_accuracy_verified": False,
        }

"""Build complete incremental NAV source-backed unit generation, staging only.

Consumes independently recorded old/new per-unit producer artifacts; it NEVER
manufactures evidence, edits the active pointer, deploys, or runs Hardened.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from src.nav_history.incremental_pipeline import verify_impact_manifest
from src.nav_history.knowledge_delta import stage_verified_unit_generation

WORKFLOW_ROOT = REPO / "scripts" / "workflows"
if str(WORKFLOW_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKFLOW_ROOT))
from knowledge_generation import GenerationStore, atomic_json


def stage_from_config(config_path: Path, output: Path) -> dict:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if config.get("schema") != "nav-unit-stage-config-v1":
        raise ValueError("Unsupported NAV unit staging contract")
    parent = config_path.resolve().parent

    def safe(relative):
        if not isinstance(relative, str) or not relative:
            raise ValueError("Missing staging input")
        value = Path(relative)
        if value.is_absolute() or ".." in value.parts:
            raise ValueError("Unit staging path escapes configured root")
        location = (parent / value).resolve(strict=True)
        location.relative_to(parent)
        return location

    plan = json.loads(safe(config["impact_manifest"]).read_text())
    database = safe(config["history_database"])
    before = safe(config["previous_graph"]) if config.get("previous_graph") else None
    after = safe(config["current_graph"]) if config.get("current_graph") else None
    verify_impact_manifest(plan, database, before, after)
    old = json.loads(safe(config["previous_receipts"]).read_text())
    new = json.loads(safe(config["new_receipts"]).read_text())
    proof = (json.loads(safe(config["dependency_attestation"]).read_text())
             if config.get("dependency_attestation") else None)
    artifacts = safe(config["artifact_directory"])
    if not artifacts.is_dir():
        raise ValueError("Missing immutable unit artifact directory")
    store_root = (parent / config["isolated_store"]).resolve()
    if not store_root.is_relative_to(parent) or store_root == parent:
        raise ValueError("Staging store cannot escape input root")
    if output.resolve().is_relative_to(store_root):
        raise ValueError("Receipt output must not be staged inside its own generation")
    store = GenerationStore(store_root, company="datascrip")
    result = stage_verified_unit_generation(
        plan, config["stage"], old, new, artifacts, store,
        proof, config.get("dependency_attestation_sha256"),
    )
    atomic_json(output, result)
    print("NAV_INCREMENTAL_UNIT_GENERATION_STAGED",
          result["stage"], result["generation"],
          "reused", len(result["reused"]),
          "replaced", len(result["replaced"]),
          "active_pointer_unchanged=true")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    stage_from_config(args.config, args.receipt)


if __name__ == "__main__":
    main()

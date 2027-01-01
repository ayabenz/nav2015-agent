"""Stage P11 single complete, source-linked current NAV MCP generation offline.

The input config points only to already verified original-source history,
paired dependency graphs, three stage receipts and four SQLite artifacts.
This entrypoint verifies every source byte again before staging and leaves
the active pointer unchanged; authenticated promotion is a separate gate.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
WORKFLOW = ROOT / "scripts/workflows"
if str(WORKFLOW) not in sys.path:
    sys.path.insert(0, str(WORKFLOW))

from knowledge_generation import GenerationStore, atomic_json
from verify_nav_incremental_generation import verify_staging_config
from src.nav_history.current_generation_bundle import package_current_generation


def require_isolated_current_store(store: Path, source_root: Path, config_root: Path) -> None:
    """Keep immutable generation output outside all input artifact trees."""
    store, source_root, config_root = (p.resolve() for p in (store, source_root, config_root))
    if (store == config_root or store.is_relative_to(source_root)
            or source_root.is_relative_to(store)):
        raise ValueError("Current evidence store overlaps input evidence or configuration root")


def stage_from_config(config_file: Path, output_file: Path):
    config_file = config_file.resolve(strict=True)
    config = json.loads(config_file.read_text(encoding="utf-8"))
    base = config_file.parent

    def relative_path(value: str, *, existing: bool = True) -> Path:
        if not isinstance(value, str) or not value or "\\" in value:
            raise ValueError("Unsafe current generation path")
        part = Path(value)
        if part.is_absolute() or ".." in part.parts:
            raise ValueError("Current generation cannot escape root")
        absolute = (base / part).resolve(strict=existing)
        absolute.relative_to(base)
        return absolute

    candidate = verify_staging_config(config_file)
    receipts = config.get("stage_receipts")
    if not isinstance(receipts, dict) or len(receipts) != 3:
        raise ValueError("Complete three-stage source-backed producer receipts required")
    stages = {
        stage: json.loads(relative_path(value).read_text(encoding="utf-8"))
        for stage, value in receipts.items()
    }
    evidence_root = relative_path(config["artifact_root"])
    source_path = relative_path(config["source_zip_path"])
    semantic_path = relative_path(config["semantic_manifest_path"])
    source_relative = str(source_path.relative_to(evidence_root))
    semantic_relative = str(semantic_path.relative_to(evidence_root))
    isolated_store = relative_path(config["isolated_current_store"], existing=False)
    require_isolated_current_store(isolated_store, evidence_root, base)
    if output_file.resolve().is_relative_to(isolated_store):
        raise ValueError("Current evidence output cannot be inside its own generation")
    store = GenerationStore(isolated_store)
    record = package_current_generation(
        candidate, config["evidence_artifacts"], stages,
        evidence_root, store, source_relative, semantic_relative,
        (str(relative_path(config["native_candidate_catalog"]).relative_to(evidence_root))
         if config.get("native_candidate_catalog") else None),
    )
    atomic_json(output_file, record)
    print("NAV_P11_COMPLETE_CURRENT_GENERATION_STAGED",
          record["generation"], "units", record["unit_artifact_count"],
          "files", record["artifact_count"],
          "active_pointer_unchanged=true",
          "authenticated_remote_generation_verified=false")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    stage_from_config(args.config, args.receipt)


if __name__ == "__main__":
    main()

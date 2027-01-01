"""Read-only, source-attested current NAV evidence gate for staging.

Validates SHA-pinned complete source/graph history, required producer receipts,
and all named evidence role files. It does NOT activate any knowledge pointer.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = str(Path(__file__).resolve().parents[2])
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src.nav_history.incremental_pipeline import verify_impact_manifest
from src.nav_history.current_generation_gate import propose_current_generation


def verify_staging_config(config_path: Path) -> dict:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if config.get("schema") != "nav-staging-current-evidence-config-v1":
        raise ValueError("Unsupported P11 generation verification configuration")
    root = config_path.parent.resolve()
    def path(value: str) -> Path:
        if not isinstance(value, str) or not value:
            raise ValueError("Missing generation file path")
        relative = Path(value)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Source/evidence paths must remain within staging root")
        file = (root / relative).resolve(strict=True)
        file.relative_to(root)
        return file
    impact_path = path(config["impact_manifest"])
    history_db = path(config["history_database"])
    before_graph = path(config["previous_graph"]) if config.get("previous_graph") else None
    after_graph = path(config["current_graph"]) if config.get("current_graph") else None
    impact = json.loads(impact_path.read_text(encoding="utf-8"))
    verify_impact_manifest(impact, history_db, before_graph, after_graph)
    receipt_files = config.get("stage_receipts")
    stage_configs = config.get("stage_reconcile_configs")
    if stage_configs is not None:
        # P9 producer adapter is the sole path for deriving receipts from
        # old/new SHA-pinned object artifacts. Never trust an ad-hoc merge.
        from reconcile_nav_stage_units import produce
        expected = {"extended_validation", "global_analysis",
                    "hardened_stage_knowledge"}
        if (not isinstance(stage_configs, dict)
                or set(stage_configs) != expected
                or receipt_files is not None):
            raise ValueError("Incomplete or conflicting P9 source producer configs")
        produced = {}
        for stage in sorted(expected):
            destination = root / ".nav-staging-generated-receipts" / (stage + ".json")
            destination.parent.mkdir(parents=True, exist_ok=True)
            staged = produce(path(stage_configs[stage]), destination)
            if staged["stage"] != stage:
                raise ValueError("Stage identity mismatch in P9 producer output")
            produced[stage] = staged
        stages = produced
    else:
        if not isinstance(receipt_files, dict):
            raise ValueError("Missing staged producer receipts")
        stages = {stage: json.loads(path(filename).read_text(encoding="utf-8"))
                  for stage, filename in receipt_files.items()}
    evidence = config.get("evidence_artifacts")
    roles = config.get("required_evidence_roles")
    if not isinstance(evidence, dict) or not isinstance(roles, list):
        raise ValueError("Required native/semantic/graph evidence mapping missing")
    artifact_dir = path(config["artifact_root"])
    if not artifact_dir.is_dir():
        raise ValueError("Not an evidence artifact directory")
    generation = propose_current_generation(impact, stages, evidence, roles, artifact_dir)
    # P11 current-generation acceptance must inspect actual runtime SQLite,
    # not merely SHA metadata. Older synthetic fixtures can invoke the lower
    # level propose_current_generation separately without acceptance claims.
    if config.get("verify_runtime_sqlite_integrity") is not True:
        raise ValueError("P11 requires physical SQLite and original semantic provenance")
    if not isinstance(config.get("semantic_manifest_path"), str) or not config["semantic_manifest_path"]:
        raise ValueError("P11 requires source-bound semantic manifest path")
    if True:
        from src.nav_history.runtime_evidence_gate import verify_runtime_evidence_roles
        physical = verify_runtime_evidence_roles(
            evidence, artifact_dir, impact["after_zip_sha256"],
            config.get("semantic_manifest_path"),
        )
        generation["runtime_evidence_integrity"] = physical
        # The candidate digest must remain bound to the complete content:
        # never attach post-hoc verification metadata without rehashing.
        from src.nav_history.current_generation_gate import _digest
        generation["candidate_sha256"] = _digest({
            k: v for k, v in generation.items() if k != "candidate_sha256"
        })
    if generation["activation_authorized"] or generation["semantic_answer_accuracy_verified"]:
        raise ValueError("Staging preflight must not authorize MCP activation")
    return generation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    candidate = verify_staging_config(args.config)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(candidate, indent=2, sort_keys=True) + "\n")
    print("NAV_P11_CURRENT_EVIDENCE_STAGING_VERIFIED",
          candidate["candidate_sha256"],
          "activation_authorized=false")


if __name__ == "__main__":
    main()

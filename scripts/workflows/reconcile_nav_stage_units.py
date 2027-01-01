"""P9 source-backed staged knowledge producer: emit complete verified unit receipt.

This is a producer adapter, not an authorization to activate or publish the
generation. It accepts *only* existing checksummed per-object stage artifacts,
revalidates both old/new dependency graphs and writes an inactive candidate.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from src.nav_history.incremental_pipeline import verify_impact_manifest
from src.nav_history.knowledge_delta import (
    reconcile_knowledge_units, write_immutable_generation_manifest,
)


def produce(config_path: Path, output: Path) -> dict:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if config.get("schema") != "nav-knowledge-reconcile-config-v1":
        raise ValueError("Unsupported P9 stage configuration")
    root = config_path.parent.resolve()
    def local(name):
        if not isinstance(name, str):
            raise ValueError("Invalid stage manifest path")
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unsafe P9 stage manifest path")
        resolved = (root / relative).resolve(strict=True)
        resolved.relative_to(root)
        return resolved
    impact = json.loads(local(config["impact_manifest"]).read_text(encoding="utf-8"))
    verify_impact_manifest(
        impact, local(config["history_database"]),
        local(config["previous_graph"]) if config.get("previous_graph") else None,
        local(config["current_graph"]) if config.get("current_graph") else None,
    )
    stage = config["stage"]
    old = json.loads(local(config["previous_receipts"]).read_text(encoding="utf-8"))
    fresh = json.loads(local(config["new_receipts"]).read_text(encoding="utf-8"))
    proof = None
    proof_sha = None
    if config.get("dependency_attestation"):
        proof = json.loads(local(config["dependency_attestation"]).read_text(encoding="utf-8"))
        proof_sha = config.get("dependency_attestation_sha256")
    result = reconcile_knowledge_units(
        impact, stage, old, fresh, local(config["artifact_directory"]),
        proof, proof_sha,
    )
    if result["activation_authorized"]:
        raise ValueError("P9 staging adapter must not authorize activation")
    if output.resolve().is_relative_to(root) is False:
        raise ValueError("P9 receipt must be written inside isolated staging")
    write_immutable_generation_manifest(result, output)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = produce(args.config, args.output)
    print(json.dumps({"stage": result["stage"],
                      "reused": len(result["reused"]),
                      "replaced": len(result["replaced"]),
                      "manifest_sha256": result["manifest_sha256"],
                      "activation_authorized": False}))


if __name__ == "__main__":
    main()

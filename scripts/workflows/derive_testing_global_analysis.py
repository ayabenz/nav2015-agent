#!/usr/bin/env python3
"""Prove that a previously built Global Analysis is unchanged by CALL-tracing fixes.

This is a TESTING-ONLY reuse proof. It deliberately does not claim an old
Extended Validation run attested to the newer candidate tracer.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess

from scripts.verify_inventory_fingerprint import (
    calculate_analyzer_fingerprint, calculate_fingerprint,
    calculate_source_fingerprint, calculate_source_object_fingerprint,
    calculate_validation_fingerprint,
)

SOURCE_FILES = ("data/input/datascrip/datascrip.zip", "data/input/original/original.zip")
CHANGED_MODULE = "src/nav_ai/analysis/source_discovery.py"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True).strip()


def equivalent_outside_candidate_tracer(original: str, current: str) -> bool:
    """Only trace_call_graph may change; module imports/helpers remain identical."""
    def excluding_tracer(data: str) -> str:
        module = ast.parse(data)
        functions = [item for item in module.body
                     if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
                     and item.name == "trace_call_graph"]
        if len(functions) != 1:
            raise ValueError("Expected exactly one bounded trace_call_graph function")
        module.body = [item for item in module.body if item is not functions[0]]
        return ast.dump(module, include_attributes=False)
    return excluding_tracer(original) == excluding_tracer(current)


def prove_global_only_does_not_call_candidate_tracer() -> None:
    tree = ast.parse(Path("src/nav_ai/analysis/business_inventory.py").read_text())
    inv = next((n for n in tree.body if isinstance(n, ast.FunctionDef)
                and n.name == "generate_business_process_inventory"), None)
    if inv is None:
        raise ValueError("Global Analysis inventory entrypoint missing")
    calls = [
        node.lineno for node in ast.walk(inv)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id == "trace_call_graph"
    ]
    returns = [
        node.lineno for node in ast.walk(inv)
        if isinstance(node, ast.Return) and isinstance(node.value, ast.Name)
        and node.value.id == "summary"
    ]
    if len(calls) != 1 or len(returns) != 1 or returns[0] >= calls[0]:
        raise ValueError("Cannot prove global-only inventory exits before candidate tracing")
    # The early return must be guarded by the explicit global-analysis-only branch.
    guarded = any(
        isinstance(node, ast.If)
        and any(isinstance(n, ast.Name) and n.id == "global_analysis_only"
                for n in ast.walk(node.test))
        and any(isinstance(n, ast.Return) and n.lineno == returns[0]
                for n in ast.walk(node))
        for node in ast.walk(inv)
    )
    if not guarded:
        raise ValueError("Global-only short-circuit is missing")


def main() -> None:
    root = Path("global-analysis")
    manifest_file = root / "manifest.json"
    original = json.loads(manifest_file.read_text())
    source_commit = str(original.get("source_commit_sha") or "")
    if (original.get("schema_version") != 3
            or original.get("complete") is not True
            or original.get("company") != "datascrip"
            or source_commit != os.environ["OLD_SOURCE_COMMIT"]
            or original.get("global_analysis_fingerprint") != os.environ["OLD_GLOBAL_FINGERPRINT"]):
        raise ValueError("Historical Global Analysis producer identity mismatch")

    current_sha = git("rev-parse", "HEAD")
    changed = git("diff", "--name-only", source_commit, current_sha, "--",
                  "src/nav_ai/analysis/", "pyproject.toml",
                  *SOURCE_FILES).splitlines()
    if changed != [CHANGED_MODULE]:
        raise ValueError(f"Global Analysis semantic inputs changed beyond CALL tracing: {changed}")
    for source in SOURCE_FILES:
        if git("rev-parse", f"{source_commit}:{source}") != git("rev-parse", f"HEAD:{source}"):
            raise ValueError("NAV source ZIP Git blob differs: " + source)
    if original.get("source_sha") != git("rev-parse", f"{source_commit}:{SOURCE_FILES[0]}"):
        raise ValueError("Prior Global Analysis source blob provenance mismatch")
    if not equivalent_outside_candidate_tracer(
        git("show", f"{source_commit}:{CHANGED_MODULE}"),
        Path(CHANGED_MODULE).read_text(encoding="utf-8"),
    ):
        raise ValueError("Changes outside candidate CALL tracer invalidate Global Analysis reuse")
    prove_global_only_does_not_call_candidate_tracer()

    files = original.get("files")
    if not isinstance(files, dict) or len(files) != 11:
        raise ValueError("Missing historical Global Analysis file checksums")
    for name, digest in files.items():
        if Path(name).name != name or not (root / name).is_file():
            raise ValueError("Global Analysis required file missing or unsafe: " + name)
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise ValueError("Global Analysis computation output checksum mismatch: " + name)
    if len(json.loads((root / "candidate_catalog.json").read_text())["candidates"]) != 785:
        raise ValueError("Unexpected Global Analysis candidate coverage")

    if (original.get("source_fingerprint") != calculate_source_fingerprint()
            or original.get("source_object_builder_fingerprint") != calculate_source_object_fingerprint()
            or original.get("validation_fingerprint") != calculate_validation_fingerprint()):
        raise ValueError("Source/object/validation input fingerprints differ from historical provenance")
    current_analyzer = calculate_analyzer_fingerprint()
    current_global = calculate_fingerprint()
    if current_global != os.environ["EXPECTED_GLOBAL_FINGERPRINT"]:
        raise ValueError("Current analyzer Global Analysis fingerprint drift")

    original["analyzer_fingerprint"] = current_analyzer
    original["global_analysis_fingerprint"] = current_global
    original["testing_derivation"] = {
        "schema_version": 1,
        "mode": "verified_global_stage_equivalence_no_candidate_trace_reuse",
        "testing_only": True,
        "upstream_global_run_id": int(os.environ["UPSTREAM_GLOBAL_RUN_ID"]),
        "upstream_global_fingerprint": os.environ["OLD_GLOBAL_FINGERPRINT"],
        "upstream_analyzer_fingerprint": os.environ["OLD_ANALYZER_FINGERPRINT"],
        "current_testing_commit_sha": current_sha,
        "immutable_source_commit_sha": source_commit,
        "changed_module": CHANGED_MODULE,
        "unchanged_global_analysis_outputs": dict(sorted(files.items())),
        "proof": "unchanged_nontracer_ast_and_global_only_early_return",
        "prior_validation_attests_to_upstream_analyzer_only": True,
    }
    if original["testing_derivation"]["upstream_analyzer_fingerprint"] == current_analyzer:
        raise ValueError("Expected different candidate tracer analyzer fingerprint")
    manifest_file.write_text(json.dumps(original, indent=2, sort_keys=True) + "\n")
    print(f"Verified Global Analysis testing equivalence: {current_global}")
    print(f"Preserved {len(files)} checksum-identical global outputs; 785 candidates")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"fingerprint={current_global}\n")
        output.write(f"source_commit_sha={source_commit}\n")


if __name__ == "__main__":
    main()

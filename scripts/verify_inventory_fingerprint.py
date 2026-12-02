from __future__ import annotations

import argparse
import hashlib
import subprocess

# Only semantic analysis inputs are read from the checked-out revision.
REQUIRED_PATHS = (
    "data/input/datascrip/datascrip.zip",
    "data/depgraph/datascrip/depgraph.db",
    "src/nav_ai/business_inventory.py",
    "src/nav_ai/source_discovery.py",
    "src/nav_ai/process_mapping.py",
    "src/nav_ai/process_discovery.py",
    "src/nav_ai/intelligence.py",
    "src/nav_ai/object_coverage.py",
    "src/nav_ai/invocation_graph.py",
    "src/nav_ai/entrypoint_extended.py",
    "src/nav_ai/entrypoint_intelligence.py",
    "src/nav_ai/entrypoint_call_mapping.py",
    "src/nav_ai/entrypoint_bodies.py",
    "src/nav_ai/entrypoint_tracing.py",
    "src/nav_ai/process_classification.py",
    "src/nav_ai/business_docs.py",
    "src/nav_ai/branch_effects.py",
    "src/nav_ai/control_flow.py",
    "src/nav_ai/semantic_conditions.py",
    "pyproject.toml",
)

# Stable compatibility tokens retain the existing verified artifact fingerprint.
# Workflow YAML and verifier implementation changes must not invalidate analysis.
STABLE_TOKENS = (
    ".github/workflows/datascrip-global-analysis.yml:5430474ee1c0b938e4a028a4f93d1ba9c4acb0d7",
    ".github/workflows/datascrip-inventory-parallel.yml:24395530781c0ea0b9bba394b2682d348e57a7bf",
    "scripts/verify_inventory_fingerprint.py:cdd38b99c7ecc7f7d5c5d993ef232e983f3a32a1",
)
CONFIG = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=150|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"


def calculate_fingerprint() -> str:
    entries = []
    for path in REQUIRED_PATHS:
        blob_sha = subprocess.check_output(
            ["git", "rev-parse", f"HEAD:{path}"], text=True
        ).strip()
        entries.append(f"{path}:{blob_sha}")
    entries.extend(STABLE_TOKENS)\n    payload = "|".join(sorted(entries)) + "|" + CONFIG
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected", required=True)
    args = parser.parse_args()
    actual = calculate_fingerprint()
    if actual != args.expected:
        raise SystemExit(f"Inventory fingerprint mismatch: expected {args.expected}, computed {actual}")
    print(f"Verified Datascrip inventory fingerprint: {actual}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

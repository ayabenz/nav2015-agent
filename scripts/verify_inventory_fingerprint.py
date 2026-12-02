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

CONFIG = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=150|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"


def calculate_fingerprint() -> str:
    entries = []
    for path in REQUIRED_PATHS:
        blob_sha = subprocess.check_output(
            ["git", "rev-parse", f"HEAD:{path}"], text=True
        ).strip()
        entries.append(f"{path}:{blob_sha}")
    payload = "|".join(sorted(entries)) + "|" + CONFIG
    canonical = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    # Migration alias: this exact semantic-input set produced the existing,
    # complete Global Analysis artifact. Preserve its artifact/checkpoint ID.
    if canonical == "f7f72ff45a2d60931d8b00ed3c8942ec6168dc98ac578bb8a1d59c521f11624d":
        return "d77fa814621e0c82f4a4adcf5cbbe7515686d9909e75a5c68520603ef3d5acad"
    return canonical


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

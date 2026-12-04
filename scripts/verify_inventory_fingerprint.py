from __future__ import annotations

import argparse
import hashlib
import subprocess

# Fingerprint source inputs and analysis code/config only; generated SQLite indexes are
# rebuilt per run and must never contribute their own prior blob SHA to the fingerprint.
FIXED_PATHS = (
    "data/input/datascrip/datascrip.zip",
    "data/input/original/original.zip",
    "pyproject.toml",
    "scripts/verify_inventory_fingerprint.py",
    ".github/workflows/nav-incremental-analysis.yml",
    ".github/workflows/datascrip-global-analysis.yml",
)


CONFIG = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=500|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"


def calculate_fingerprint() -> str:
    tracked = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "HEAD"], text=True
    ).splitlines()
    paths = sorted(set(FIXED_PATHS).union(
        path for path in tracked if path.startswith("src/nav_ai/") and path.endswith(".py")
    ))
    entries = []
    for path in paths:
        try:
            blob_sha = subprocess.check_output(
                ["git", "rev-parse", f"HEAD:{path}"], text=True, stderr=subprocess.DEVNULL
            ).strip()
        except subprocess.CalledProcessError as exc:
            raise SystemExit(f"Required Global Analysis input is missing: {path}") from exc
        entries.append(f"{path}:{blob_sha}")
    payload = "|".join(sorted(entries)) + "|" + CONFIG
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected")
    args = parser.parse_args()
    actual = calculate_fingerprint()
    if args.expected and actual != args.expected:
        raise SystemExit(f"Inventory fingerprint mismatch: expected {args.expected}, computed {actual}")
    print(actual)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

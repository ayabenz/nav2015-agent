from __future__ import annotations

import argparse
import hashlib
import subprocess

# The source identity contains NAV export archives only. Analyzer implementation
# and stable analysis configuration are fingerprinted independently.
SOURCE_PATHS = (
    "data/input/datascrip/datascrip.zip",
    "data/input/original/original.zip",
)

ANALYZER_FIXED_PATHS = ("pyproject.toml",)

CONFIG = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=500|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"


def _git_blob_entries(paths: list[str]) -> list[str]:
    entries = []
    for path in sorted(set(paths)):
        try:
            blob_sha = subprocess.check_output(
                ["git", "rev-parse", f"HEAD:{path}"], text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
        except subprocess.CalledProcessError as exc:
            raise SystemExit(f"Required fingerprint input is missing: {path}") from exc
        entries.append(f"{path}:{blob_sha}")
    return entries


def calculate_source_fingerprint() -> str:
    return hashlib.sha256(
        "|".join(_git_blob_entries(list(SOURCE_PATHS))).encode("utf-8")
    ).hexdigest()


def calculate_analyzer_fingerprint() -> str:
    tracked = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "HEAD"], text=True
    ).splitlines()
    analyzer_paths = [
        path for path in tracked
        if path.startswith("src/nav_ai/") and path.endswith(".py")
    ]
    entries = _git_blob_entries(list(ANALYZER_FIXED_PATHS) + analyzer_paths)
    payload = "|".join(entries) + "|" + CONFIG
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def calculate_fingerprint() -> str:
    # Global Analysis is reusable only when both the NAV inputs and the
    # analyzer implementation/configuration are identical.
    source = calculate_source_fingerprint()
    analyzer = calculate_analyzer_fingerprint()
    return hashlib.sha256(f"{source}|{analyzer}".encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected")
    parser.add_argument("--kind", choices=("global", "source", "analyzer"), default="global")
    args = parser.parse_args()
    calculators = {
        "global": calculate_fingerprint,
        "source": calculate_source_fingerprint,
        "analyzer": calculate_analyzer_fingerprint,
    }
    actual = calculators[args.kind]()
    if args.expected and actual != args.expected:
        raise SystemExit(f"{args.kind.title()} fingerprint mismatch: expected {args.expected}, computed {actual}")
    print(actual)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

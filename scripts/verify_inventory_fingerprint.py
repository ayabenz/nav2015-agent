from __future__ import annotations

import argparse
import hashlib
import subprocess

SOURCE_PATHS = (
    "data/input/datascrip/datascrip.zip",
    "data/input/original/original.zip",
)
SOURCE_OBJECT_PATHS = (
    ".github/actions/restore-nav-source-object-cache/action.yml",
    "scripts/tests/nav_source_object_cache.py",
    "src/nav_ai/analysis/parser.py",
)
CONFIG = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=500|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"
NON_ANALYZER_MODULES = {"src/nav_ai/analysis/incremental.py", "src/nav_ai/agent.py", "src/nav_ai/agent_contract.py", "src/nav_ai/mcp_server.py", "src/nav_ai/candidate_results.py", "src/nav_ai/orchestration.py", "src/nav_ai/conversation.py", "src/nav_ai/grounded_response.py", "src/nav_ai/openai_compatible.py", "src/nav_ai/agent_tools.py", "src/nav_ai/agents/__init__.py", "src/nav_ai/agents/base.py", "src/nav_ai/agents/code_intelligence.py", "src/nav_ai/agents/debugging.py", "src/nav_ai/core/__init__.py", "src/nav_ai/core/registry.py", "src/nav_ai/core/multi_agent.py"}

# Compatibility anchors for the already-published immutable Global Analysis
# artifacts. These operational files are no longer read from HEAD, so edits to
# workflow orchestration cannot invalidate existing analysis artifacts.
LEGACY_OPERATIONAL_BLOBS = {
    "scripts/verify_inventory_fingerprint.py": "e3959d3dcca394dbee891e9a66b4ec511deac3ba",
    ".github/workflows/nav-incremental-analysis.yml": "838f2cdef3e79ca01d13581b626a72e2339bae80",
    ".github/workflows/datascrip-global-analysis.yml": "ac70ba7e0f889c3c750a2947c18d567ca9bcd85d",
    "pyproject.toml": "64b6a5ef754b0f9f55ca196eca75f5e4e682894a",
}


def _tracked_paths() -> list[str]:
    return subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "HEAD"], text=True
    ).splitlines()


def _blob(path: str) -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", f"HEAD:{path}"], text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except subprocess.CalledProcessError as exc:
        raise SystemExit(f"Required fingerprint input is missing: {path}") from exc


def _hash_entries(entries: list[str]) -> str:
    return hashlib.sha256("|".join(sorted(entries)).encode("utf-8")).hexdigest()


def calculate_source_fingerprint() -> str:
    return _hash_entries([f"{path}:{_blob(path)}" for path in SOURCE_PATHS])


def calculate_source_object_fingerprint() -> str:
    return _hash_entries([f"{path}:{_blob(path)}" for path in SOURCE_OBJECT_PATHS])


def calculate_analyzer_fingerprint() -> str:
    paths = [
        path for path in _tracked_paths()
        if path.startswith("src/nav_ai/analysis/") and path.endswith(".py")
        and path not in NON_ANALYZER_MODULES
    ]
    paths.append("pyproject.toml")
    entries = [f"{path}:{_blob(path)}" for path in paths]
    return hashlib.sha256(
        ("|".join(sorted(entries)) + "|" + CONFIG).encode("utf-8")
    ).hexdigest()


def calculate_fingerprint() -> str:
    # Preserve the published Global Analysis artifact key while replacing
    # mutable workflow/script hashes with fixed compatibility anchors.
    paths = list(SOURCE_PATHS)
    paths += [
        path for path in _tracked_paths()
        if path.startswith("src/nav_ai/analysis/") and path.endswith(".py")
        and path not in NON_ANALYZER_MODULES
    ]
    entries = [f"{path}:{_blob(path)}" for path in paths]
    entries += [
        f"{path}:{blob}" for path, blob in LEGACY_OPERATIONAL_BLOBS.items()
    ]
    payload = "|".join(sorted(entries)) + "|" + CONFIG
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected")
    parser.add_argument("--kind", choices=("global", "source", "analyzer", "source-object"), default="global")
    args = parser.parse_args()
    calculators = {
        "global": calculate_fingerprint,
        "source": calculate_source_fingerprint,
        "analyzer": calculate_analyzer_fingerprint,
        "source-object": calculate_source_object_fingerprint,
    }
    actual = calculators[args.kind]()
    if args.expected and actual != args.expected:
        raise SystemExit(f"{args.kind.title()} fingerprint mismatch: expected {args.expected}, computed {actual}")
    print(actual)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

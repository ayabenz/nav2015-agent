from __future__ import annotations

import argparse
import hashlib
import subprocess
from pathlib import Path
import os

SOURCE_PATHS = (
    "data/input/datascrip/datascrip.zip",
    "data/input/original/original.zip",
)
SOURCE_OBJECT_PATHS = (
    ".github/actions/restore-nav-source-object-cache/action.yml",
    ".github/workflows/nav-datascrip-source-object-cache.yml",
    "scripts/nav_source_object_cache.py",
    "src/nav_ai/analysis/parser.py",
    "src/nav_ai/analysis/ingest.py",
    "src/nav_ai/analysis/clean.py",
)
CONFIG = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=500|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"
FINGERPRINT_CONTRACT_VERSION = 2
VALIDATION_CONFIG = "extended-entrypoints|six-workers|codeunit-9180-audit|procedure-index-validation|schema=1"
VALIDATION_PATHS = (
    "scripts/extended_entrypoint_validation_report.py",
    "scripts/validate_extended_entrypoints.py",
    "scripts/audit_codeunit_9180.py",
    ".github/workflows/nav-extended-entrypoint-validation.yml",
)
DISCOVERY_INDEX_MODULES = {"src/nav_ai/analysis/search.py", "src/nav_ai/analysis/depgraph.py"}

DISCOVERY_COMPATIBILITY_BLOBS = {
    "src/nav_ai/analysis/search.py": "506e28e38488d0f1ee184d3bd257d5f978fbace5",
    "src/nav_ai/analysis/depgraph.py": "6afb0496bc7022eadf6cda9dbf2ad0c94881772a",
}

NON_ANALYZER_MODULES = DISCOVERY_INDEX_MODULES | {"src/nav_ai/analysis/incremental.py", "src/nav_ai/agent.py", "src/nav_ai/agent_contract.py", "src/nav_ai/mcp_server.py", "src/nav_ai/candidate_results.py", "src/nav_ai/orchestration.py", "src/nav_ai/conversation.py", "src/nav_ai/grounded_response.py", "src/nav_ai/openai_compatible.py", "src/nav_ai/agent_tools.py", "src/nav_ai/agents/__init__.py", "src/nav_ai/agents/base.py", "src/nav_ai/agents/code_intelligence.py", "src/nav_ai/agents/debugging.py", "src/nav_ai/core/__init__.py", "src/nav_ai/core/registry.py", "src/nav_ai/core/multi_agent.py"}

# Global Analysis identity contains only result-producing inputs and configuration.
# Workflow orchestration and this verifier implementation are not analysis semantics.
GLOBAL_OPERATIONAL_PATHS = (
    "pyproject.toml",
)


def _tracked_paths() -> list[str]:
    if os.getenv('NAV_FINGERPRINT_BUILD_TREE') == '1':
        return sorted(p.as_posix() for p in Path('src/nav_ai/analysis').rglob('*.py') if p.is_file())
    return subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "HEAD"], text=True
    ).splitlines()


def _blob(path: str) -> str:
    if os.getenv('NAV_FINGERPRINT_BUILD_TREE') == '1':
        data = Path(path).read_bytes()
        return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\x00' + data).hexdigest()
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
    entries.extend(f"{path}:{blob}" for path, blob in DISCOVERY_COMPATIBILITY_BLOBS.items())
    return hashlib.sha256(
        ("|".join(sorted(entries)) + "|" + CONFIG + "|fingerprint-contract=" + str(FINGERPRINT_CONTRACT_VERSION)).encode("utf-8")
    ).hexdigest()


def calculate_validation_fingerprint() -> str:
    entries = [path + ":" + _blob(path) for path in VALIDATION_PATHS]
    payload = "|".join(sorted(entries)) + "|" + VALIDATION_CONFIG + "|contract=" + str(FINGERPRINT_CONTRACT_VERSION)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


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
    entries.extend(f"{path}:{blob}" for path, blob in DISCOVERY_COMPATIBILITY_BLOBS.items())
    entries += [f"{path}:{_blob(path)}" for path in GLOBAL_OPERATIONAL_PATHS]
    payload = "|".join(sorted(entries)) + "|" + CONFIG + "|fingerprint-contract=" + str(FINGERPRINT_CONTRACT_VERSION)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def calculate_discovery_index_fingerprint(kind: str) -> str:
    """Independent source-index identity; never a tracing invalidator."""
    modules = {
        "search": ("src/nav_ai/analysis/search.py", "src/nav_ai/analysis/parser.py"),
        "depgraph": ("src/nav_ai/analysis/depgraph.py",),
    }
    if kind not in modules:
        raise ValueError(f"Unknown discovery index kind: {kind}")
    return _hash_entries([f"{path}:{_blob(path)}" for path in modules[kind]])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected")
    parser.add_argument("--kind", choices=("global", "source", "analyzer", "source-object", "validation", "search-index", "depgraph-index", "discovery"), default="global")
    args = parser.parse_args()
    calculators = {
        "global": calculate_fingerprint,
        "source": calculate_source_fingerprint,
        "analyzer": calculate_analyzer_fingerprint,
        "source-object": calculate_source_object_fingerprint,
        "validation": calculate_validation_fingerprint,
        "search-index": lambda: calculate_discovery_index_fingerprint("search"),
        "depgraph-index": lambda: calculate_discovery_index_fingerprint("depgraph"),
        "discovery": lambda: _hash_entries([calculate_discovery_index_fingerprint("search"), calculate_discovery_index_fingerprint("depgraph")]),
    }
    actual = calculators[args.kind]()
    if args.expected and actual != args.expected:
        raise SystemExit(f"{args.kind.title()} fingerprint mismatch: expected {args.expected}, computed {actual}")
    print(actual)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

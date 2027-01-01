"""Select explicit NAV test groups without repeating shared test files."""
import json
import os
import subprocess
from pathlib import Path

GROUPS = {
    "source": ["test_source_audit.py"],
    "recursive_dispatch": ["test_recursive_dispatch.py"],
    "mcp_recursive": ["test_mcp_recursive.py"],
    "recursive": ["test_recursive_dispatch.py", "test_mcp_recursive.py"],
    "discovery": ["test_object_resolver.py", "test_object_resolver_datascrip.py",
                  "test_business_discovery.py", "test_business_discovery_stage6.py",
                  "test_business_process_analysis.py", "test_discovery_stage5.py"],
    "mcp": ["test_mcp_server.py", "test_mcp_http.py", "test_mcp_recursive.py",
            "test_mcp_candidate_results.py", "test_remote_mcp.py", "test_agent_tools.py"],
    "analysis": ["test_depgraph_procedure_parser.py", "test_incremental_ingest.py",
                 "test_cal_lexer.py", "test_entrypoint_call_mapping.py", "test_source_discovery.py"],
    "selector": ["test_nav_test_batch_selector.py"],
    "orchestration": ["test_business_process_orchestrator.py", "test_business_process_analysis.py",
                      "test_reconstruction_retrieval.py"],
    "stage15": ["test_plan_candidate_matrix.py", "test_knowledge_lifecycle.py",
                "test_knowledge_generation.py", "test_verify_remote_generation.py",
                "test_knowledge_trigger.py"],
}


def select(batch):
    scopes = batch.get("nav_scopes", [batch.get("nav_scope")])
    if not isinstance(scopes, list) or not scopes or any(
        not isinstance(scope, str) or scope not in {*GROUPS, "full", "skip"}
        for scope in scopes
    ):
        raise ValueError("Invalid NAV test scopes")
    if "full" in scopes or "skip" in scopes:
        if len(set(scopes)) != 1:
            raise ValueError("full and skip must be exclusive")
        return scopes[0], []
    return "selected", sorted({f"tests/{name}" for scope in scopes for name in GROUPS[scope]})


def select_source_impact(impact_path, database_path, previous_graph,
                         current_graph, coverage_path, expected_coverage_sha,
                         scopes, coverage_strategy=None, source_root=None):
    """Explicit, source-backed NAV Test selection (manual opt-in).

    Any missing or stale source/graph/coverage input fails closed to the
    existing explicit test scope. Never silently select fewer tests.
    """
    import sys
    repository_root = str(Path(__file__).resolve().parents[1])
    if repository_root not in sys.path:
        sys.path.insert(0, repository_root)
    from src.nav_history.incremental_pipeline import verify_impact_manifest
    from src.nav_history.test_impact import plan_nav_test_impact
    _, tests = select({"nav_scopes": scopes})
    impact = json.loads(Path(impact_path).read_text())
    verify_impact_manifest(
        impact, Path(database_path),
        Path(previous_graph) if previous_graph else None,
        Path(current_graph) if current_graph else None,
    )
    test_root = Path(source_root) if source_root else Path.cwd()
    if coverage_strategy == "certified_static":
        if coverage_path or expected_coverage_sha:
            raise ValueError("Cannot combine source-independent producer with external coverage")
        from src.nav_history.test_coverage_producer import produce_conservative_coverage
        key = os.environ.get("NAV_TEST_COVERAGE_ATTESTATION_KEY", "")
        if len(key) >= 32:
            coverage = produce_conservative_coverage(impact, tests, test_root, key)
            import hashlib
            expected_coverage_sha = hashlib.sha256(json.dumps(
                coverage, sort_keys=True, separators=(",", ":")
            ).encode()).hexdigest()
        else:
            coverage = None
    elif coverage_strategy is None or coverage_strategy == "external_receipt":
        coverage = (json.loads(Path(coverage_path).read_text())
                    if coverage_path and expected_coverage_sha else None)
    else:
        raise ValueError("Unsupported NAV Test coverage strategy")
    result = plan_nav_test_impact(
        impact, coverage, tests, test_root, expected_coverage_sha
    )
    if not set(result["selected"]).issubset(set(tests)):
        raise ValueError("Source impact selector selected a test outside explicit scope")
    return ("selected", result["selected"], result["mode"])


def select_source_impact_config(configuration_file):
    """Manual NAV Test provider config, pinned to local original evidence.

    All paths must refer to files already materialized inside the checked-out
    repository. A malformed or missing config is an error, never a skip.
    """
    root = Path(__file__).resolve().parents[1]
    config_file = Path(configuration_file)
    if config_file.is_absolute() or ".." in config_file.parts:
        raise ValueError("Unsafe NAV Test source impact config")
    path = (root / config_file).resolve(strict=True)
    path.relative_to(root)
    config = json.loads(path.read_text(encoding="utf-8"))
    if config.get("schema") != "nav-test-impact-run-v1":
        raise ValueError("Invalid NAV Test source impact schema")
    def local(name):
        if not name:
            return None
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unsafe NAV Test original source evidence path")
        resolved = (root / relative).resolve(strict=True)
        resolved.relative_to(root)
        return resolved
    scopes = config.get("scopes")
    if not isinstance(scopes, list) or not scopes:
        raise ValueError("Missing explicit NAV Test scopes")
    return select_source_impact(
        local(config["impact_manifest"]), local(config["history_database"]),
        local(config["previous_graph"]), local(config["current_graph"]),
        local(config.get("coverage")), config.get("coverage_sha256"),
        scopes, config.get("coverage_strategy"),
    )


def available_test(path):
    """Allow pinned Git objects to stand in for tests not yet materialized by sparse checkout."""
    if Path(path).is_file():
        return True
    if os.environ.get("NAV_SPARSE_TEST_SELECTION") != "1":
        return False
    return subprocess.run(
        ["git", "cat-file", "-e", f"HEAD:{path}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
    ).returncode == 0


def select_changed(paths):
    """Union known dependency groups; fail safe for unknown executable inputs."""
    scopes, tests = set(), set()
    exact = {
        "src/nav_ai/source_audit.py": ("source", "recursive", "mcp"),
        "src/nav_ai/recursive_dispatch.py": ("recursive",),
        "src/nav_ai/mcp_recursive.py": ("mcp_recursive",),
        "scripts/select_nav_test_batch.py": ("selector",),
        ".github/workflows/python-tests.yml": ("selector",),
        "src/nav_ai/object_resolver.py": ("discovery", "mcp"),
        "src/nav_ai/business_discovery.py": ("discovery",),
        "src/nav_ai/business_process_analysis.py": ("discovery", "orchestration"),
        "src/nav_ai/business_process_orchestrator.py": ("orchestration",),
    }
    for path in filter(None, paths):
        if path in exact:
            scopes.update(exact[path])
        elif path.startswith("tests/test_") and path.endswith(".py"):
            if not available_test(path):
                return "full", []
            tests.add(path)
        elif path.startswith(".github/workflows/") and path.endswith((".yml", ".yaml")):
            # Workflow edits must not silently trigger the entire NAV regression.
            # Validate the selector and lifecycle orchestration contracts instead.
            scopes.update(("selector", "stage15"))
        elif path.startswith("src/nav_ai/mcp") and path.endswith(".py"):
            scopes.add("mcp")
        elif path.startswith("docs/") or path in {
            "README.md", "EXECUTION_PLAN.md", "EXECUTION_STATE.json", "EXECUTION_LOG.md",
            "MASTER_PLAN.md", "EXECUTION_STATUS.md", "HANDOFF.md", "WORKFLOW_FAILURES.md"
        }:
            continue
        else:
            return "full", []
    if scopes:
        _, files = select({"nav_scopes": sorted(scopes)})
        tests.update(files)
    return ("selected", sorted(tests)) if tests else ("skip", [])


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["--source-impact-config"]:
        if len(sys.argv) != 3:
            raise ValueError("Expected one explicit NAV Test impact config")
        mode, files, detail = select_source_impact_config(sys.argv[2])
    elif sys.argv[1:2] == ["--source-impact"]:
        import argparse
        p = argparse.ArgumentParser(description="Explicit source-backed NAV Test selection")
        p.add_argument("--source-impact", required=True)
        p.add_argument("--database", required=True)
        p.add_argument("--previous-graph")
        p.add_argument("--current-graph")
        p.add_argument("--coverage")
        p.add_argument("--coverage-sha256")
        p.add_argument("--scopes", required=True)
        a = p.parse_args()
        mode, files, detail = select_source_impact(
            a.source_impact, a.database, a.previous_graph, a.current_graph,
            a.coverage, a.coverage_sha256,
            [scope.strip() for scope in a.scopes.split(",")],
        )
    elif sys.argv[1:] == ["--changed"]:
        mode, files = select_changed(sys.stdin.read().split("\0"))
    elif len(sys.argv) == 3 and sys.argv[1] == "--scopes":
        mode, files = select({"nav_scopes": [scope.strip() for scope in sys.argv[2].split(",")]})
    elif not sys.argv[1:]:
        mode, files = select(json.loads(Path("ci/nav-test-batch.json").read_text()))
    else:
        raise ValueError("Unknown selector arguments")
    for file in files:
        if not available_test(file):
            raise FileNotFoundError(file)
    print(f"mode={mode}")
    if sys.argv[1:2] in (["--source-impact"], ["--source-impact-config"]):
        print("source_impact_mode=" + detail)
    print("test_files=" + " ".join(files))

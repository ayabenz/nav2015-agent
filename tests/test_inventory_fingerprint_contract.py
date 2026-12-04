import re
from pathlib import Path


def test_autonomous_runner_uses_the_canonical_global_analysis_fingerprint():
    verifier = Path("scripts/verify_inventory_fingerprint.py").read_text(encoding="utf-8")
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")

    config = re.search(r'^CONFIG = "([^"]+)"$', verifier, re.MULTILINE)
    runner_config = re.search(r'const config = "([^"]+)"', runner)
    assert config is not None
    assert runner_config is not None
    assert runner_config.group(1) == config.group(1)

    start = runner.index("async function inventoryFingerprint")
    end = runner.index("async function findIncrementalArtifact", start)
    fingerprint_function = runner[start:end]
    assert '"data/input/datascrip/datascrip.zip"' in fingerprint_function
    assert '"data/input/original/original.zip"' in fingerprint_function
    assert '"pyproject.toml"' in fingerprint_function
    assert '"scripts/verify_inventory_fingerprint.py"' in fingerprint_function
    assert '".github/workflows/nav-incremental-analysis.yml"' in fingerprint_function
    assert '".github/workflows/datascrip-global-analysis.yml"' in fingerprint_function
    assert '"data/depgraph/datascrip/depgraph.db"' not in fingerprint_function


def test_runner_validation_gate_tracks_all_analyzer_modules_and_fingerprint_inputs():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    start = runner.index("const analysisRelevantPaths")
    end = runner.index("const event =", start)
    relevant = runner[start:end]
    assert r"/^src\/nav_ai\/.*\.py$/" in relevant
    assert r"scripts\/verify_inventory_fingerprint" in relevant
    assert r"data\/input\/original" in relevant
    assert "...analysisRelevantPaths" in relevant

def test_candidate_trace_limit_matches_its_reuse_fingerprint():
    worker = Path("scripts/run_candidate_inventory_shard.py").read_text(encoding="utf-8")
    fingerprint = Path("scripts/workflows/inventory_utils.py").read_text(encoding="utf-8")
    assert '"500"' in worker
    assert '"max_nodes": 500' in fingerprint
    assert "scripts/run_candidate_inventory_shard.py" in fingerprint
    assert "scripts/apply_trace_instrumentation.py" in fingerprint
    assert "datascrip-candidate-inventory-hardened.yml" in fingerprint
    assert "scripts/workflows/plan_candidate_matrix.py" in fingerprint
    assert "scripts/workflows/build_candidate_inventory_summary.py" not in fingerprint
    assert '"candidate_pipeline_code": code_hashes' in fingerprint

def test_candidate_trace_overlay_is_pinned_to_the_same_run_commit():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    start = workflow.index("Checkout candidate tracing fixes from this run's commit")
    end = workflow.index("Apply latest semantic and interprocedural tracing fixes", start)
    block = workflow[start:end]
    assert "ref: ${{ github.sha }}" in block
    assert "ref: datascrip" not in block

def test_runner_required_paths_match_verifier_fixed_paths():
    verifier = Path("scripts/verify_inventory_fingerprint.py").read_text(encoding="utf-8")
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    fixed = re.search(r"FIXED_PATHS = \((.*?)\)", verifier, re.DOTALL)
    assert fixed is not None
    start = runner.index("async function inventoryFingerprint")
    end = runner.index("async function findIncrementalArtifact", start)
    function = runner[start:end]
    for path in re.findall(r'"([^"]+)"', fixed.group(1)):
        assert f'"{path}"' in function

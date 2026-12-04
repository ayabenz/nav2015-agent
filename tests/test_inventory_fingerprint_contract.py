import re
from pathlib import Path


def test_global_fingerprint_separates_nav_source_from_analyzer_implementation():
    verifier = Path("scripts/verify_inventory_fingerprint.py").read_text(encoding="utf-8")
    assert 'SOURCE_PATHS = (' in verifier
    assert '"data/input/datascrip/datascrip.zip"' in verifier
    assert '"data/input/original/original.zip"' in verifier
    assert 'ANALYZER_FIXED_PATHS = ("pyproject.toml",)' in verifier
    assert 'path.startswith("src/nav_ai/")' in verifier
    assert '".github/workflows/' not in verifier
    assert '"scripts/verify_inventory_fingerprint.py"' not in verifier
    assert 'choices=("global", "source", "analyzer")' in verifier


def test_autonomous_runner_uses_the_same_source_and_analyzer_fingerprint_contract():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    start = runner.index("async function inventoryFingerprint")
    end = runner.index("async function findGlobalArtifact", start)
    function = runner[start:end]
    assert '"data/input/datascrip/datascrip.zip"' in function
    assert '"data/input/original/original.zip"' in function
    assert 'path.startsWith("src/nav_ai/")' in function
    assert 'const config = "datascrip|catalog=all|min_similarity=0.25|max_depth=2|max_nodes=500|max_interprocedural_depth=1|analyze_conditions=true|include_standard=false|schema=1"' in function
    assert '"scripts/verify_inventory_fingerprint.py"' not in function
    assert '".github/workflows/nav-incremental-analysis.yml"' not in function


def test_candidate_fingerprint_excludes_execution_and_orchestration_files():
    fingerprint = Path("scripts/workflows/inventory_utils.py").read_text(encoding="utf-8")
    start = fingerprint.index("def compute_analysis_fingerprint")
    end = fingerprint.index("def artifact_cache_path", start)
    function = fingerprint[start:end]
    assert '"global_analysis_fingerprint": global_fingerprint' in function
    assert '"candidate_analysis_schema": 2' in function
    assert "candidate_pipeline_code" not in function
    assert "datascrip-candidate-inventory-hardened.yml" not in function
    assert "def compute_execution_fingerprint(config: dict)" in function


def test_global_manifest_keeps_distinct_source_analyzer_and_global_fingerprints():
    workflow = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert '"source_fingerprint": calculate_source_fingerprint()' in workflow
    assert '"analyzer_fingerprint": calculate_analyzer_fingerprint()' in workflow
    assert '"global_analysis_fingerprint": os.environ["SOURCE_FINGERPRINT"]' in workflow


def test_plan_accepts_legacy_global_manifest_field_during_migration():
    plan = Path("scripts/workflows/plan_candidate_matrix.py").read_text(encoding="utf-8")
    assert 'manifest.get("global_analysis_fingerprint", manifest.get("source_fingerprint"))' in plan

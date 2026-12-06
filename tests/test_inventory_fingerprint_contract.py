from pathlib import Path


def test_global_fingerprint_uses_stable_compatibility_anchors():
    verifier = Path("scripts/verify_inventory_fingerprint.py").read_text(encoding="utf-8")
    assert "LEGACY_OPERATIONAL_BLOBS" in verifier
    assert "calculate_source_fingerprint" in verifier
    assert "calculate_analyzer_fingerprint" in verifier
    assert "calculate_fingerprint" in verifier
    analyzer = verifier.split("def calculate_analyzer_fingerprint")[1].split("def calculate_fingerprint")[0]
    assert "scripts/verify_inventory_fingerprint.py" not in analyzer
    assert "src/nav_ai/incremental.py" not in analyzer
    non_analyzer = verifier.split("NON_ANALYZER_MODULES = ")[1].split("\n")[0]
    assert "src/nav_ai/analysis/incremental.py" in non_analyzer
    assert "src/nav_ai/agent.py" in non_analyzer
    assert "src/nav_ai/agent_contract.py" in non_analyzer
    assert "src/nav_ai/mcp_server.py" in non_analyzer
    assert "src/nav_ai/candidate_results.py" in non_analyzer
    assert "src/nav_ai/orchestration.py" in non_analyzer
    assert "src/nav_ai/conversation.py" in non_analyzer
    assert "src/nav_ai/grounded_response.py" in non_analyzer
    assert "src/nav_ai/openai_compatible.py" in non_analyzer
    assert "src/nav_ai/agent_tools.py" in non_analyzer
    assert "src/nav_ai/agents/" in non_analyzer
    assert "src/nav_ai/core/" in non_analyzer
    global_calculator = verifier.split("def calculate_fingerprint")[1].split("def main")[0]
    assert "NON_ANALYZER_MODULES" in global_calculator


def test_autonomous_runner_matches_legacy_compatible_global_fingerprint():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    start = runner.index("async function inventoryFingerprint")
    end = runner.index("async function findGlobalArtifact", start)
    function = runner[start:end]
    assert '"scripts/verify_inventory_fingerprint.py": "e3959d3dcca394dbee891e9a66b4ec511deac3ba"' in function
    assert '"data/input/datascrip/datascrip.zip"' in function
    assert 'path.startsWith("src/nav_ai/")' in function
    assert 'path !== "src/nav_ai/incremental.py"' in function
    assert 'path !== "src/nav_ai/orchestration.py"' in function
    assert 'path !== "src/nav_ai/conversation.py"' in function
    assert 'path !== "src/nav_ai/grounded_response.py"' in function
    assert '!path.startsWith("src/nav_ai/agents/")' in function
    assert '!path.startsWith("src/nav_ai/core/")' in function
    assert 'path !== "src/nav_ai/agent_tools.py"' in function


def test_candidate_fingerprint_excludes_execution_and_orchestration_files():
    fingerprint = Path("scripts/workflows/inventory_utils.py").read_text(encoding="utf-8")
    start = fingerprint.index("def compute_analysis_fingerprint")
    end = fingerprint.index("def compute_execution_fingerprint", start)
    function = fingerprint[start:end]
    assert '"candidate_analyzer_code": code_hashes' in function
    assert 'startswith(("src/nav_ai/agents/", "src/nav_ai/core/"))' in function
    assert '"src/nav_ai/agent_tools.py"' in function
    assert "run_candidate_inventory_shard.py" not in function
    assert "datascrip-candidate-inventory-hardened.yml" not in function
    assert "def compute_execution_fingerprint(config: dict)" in fingerprint


def test_new_candidate_manifests_record_contract_and_execution_identity():
    worker = Path("scripts/run_candidate_inventory_shard.py").read_text(encoding="utf-8")
    assert '"fingerprint_contract_version": 2' in worker
    assert '"execution_fingerprint": execution_fingerprint' in worker


def test_legacy_candidate_artifacts_are_accepted_only_with_matching_global_identity():
    validator = Path("scripts/workflows/validate_reusable_manifests.py").read_text(encoding="utf-8")
    assert 'manifest.get("fingerprint_contract_version") == 2' in validator
    assert "LEGACY-COMPAT" in validator
    assert 'manifest.get("global_analysis_fingerprint") != fingerprint' in validator


def test_incremental_planner_does_not_change_published_global_fingerprint():
    import subprocess
    import sys

    actual = subprocess.check_output(
        [sys.executable, "scripts/verify_inventory_fingerprint.py"],
        text=True,
    ).strip()
    assert actual == "607dea0a1af34f67340da0ba1f1188c8a1b546d367bf0eed41348aa54abe6c51"


def test_candidate_inventory_requires_exact_global_analysis_fingerprint():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "Compute expected Global Analysis fingerprint" in workflow
    assert 'a.name === "nav-datascrip-global-" + expectedFingerprint' in workflow
    assert "fingerprint-matched Global Analysis run" in workflow


def test_candidate_inventory_replacement_cancels_stale_fingerprint_run():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert "cancel-in-progress: true" in workflow
    start = runner.index("async function dispatchCandidateInventory")
    end = runner.index("// Persistent idempotency checkpoint", start)
    dispatch = runner[start:end]
    assert "activeFingerprint !== currentFingerprint" in dispatch
    assert "datascrip-candidate-inventory-hardened.yml" in dispatch
    assert "inventory_utils.py" in dispatch


def test_runner_does_not_silently_leave_stale_candidate_run_active():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    loop = runner[runner.index('for (const [stage, file]'):runner.index('core.notice("All configured stages')]
    assert 'if (stage === "inventory")' in loop
    assert "await dispatchCandidateInventory()" in loop



def test_incremental_source_analysis_skips_agent_adapter_only_changes():
    workflow = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert '- "src/nav_ai/**"' in workflow
    assert '- "!src/nav_ai/agent.py"' in workflow
    assert '- "!src/nav_ai/agent_contract.py"' in workflow
    assert '- "!src/nav_ai/candidate_results.py"' in workflow
    assert '- "!src/nav_ai/orchestration.py"' in workflow
    assert '- "!src/nav_ai/conversation.py"' in workflow
    assert '- "!src/nav_ai/grounded_response.py"' in workflow
    assert '- "!src/nav_ai/openai_compatible.py"' in workflow
    assert '- "!src/nav_ai/agent_tools.py"' in workflow
    assert '- "!src/nav_ai/agents/**"' in workflow
    assert '- "!src/nav_ai/core/**"' in workflow
    assert '"scripts/verify_inventory_fingerprint.py"' not in workflow
    assert '.github/workflows/nav-incremental-analysis.yml' not in workflow



def test_autonomous_runner_requires_explicit_manual_confirmation():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert "manual_confirmation:" in runner
    assert "if: inputs.manual_confirmation == 'yes'" in runner
    assert "if: always() && inputs.manual_confirmation == 'yes'" in runner
    assert "async function sourceFingerprint(ref)" in runner
    assert "findIncrementalArtifact(sourceKey)" in runner

from pathlib import Path


def test_all_github_workflow_files_are_valid_yaml():
    import yaml

    for workflow in sorted(Path(".github/workflows").glob("*.yml")):
        yaml.load(workflow.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def test_global_fingerprint_tracks_executable_contract_and_configuration():
    verifier = Path("scripts/verify_inventory_fingerprint.py").read_text(encoding="utf-8")
    assert "GLOBAL_OPERATIONAL_PATHS" in verifier
    assert "pyproject.toml" in verifier.split("GLOBAL_OPERATIONAL_PATHS = ", 1)[1]
    assert "LEGACY_OPERATIONAL_BLOBS" not in verifier
    assert "calculate_source_fingerprint" in verifier
    assert "calculate_analyzer_fingerprint" in verifier
    assert "calculate_fingerprint" in verifier
    assert "calculate_validation_fingerprint" in verifier
    assert "FINGERPRINT_CONTRACT_VERSION = 2" in verifier
    assert "VALIDATION_PATHS" in verifier
    assert ".github/workflows/datascrip-global-analysis.yml" not in verifier.split("GLOBAL_OPERATIONAL_PATHS = ", 1)[1].split(")", 1)[0]
    analyzer = verifier.split("def calculate_analyzer_fingerprint")[1].split("def calculate_fingerprint")[0]
    assert "scripts/verify_inventory_fingerprint.py" not in analyzer
    assert "NON_ANALYZER_MODULES" in analyzer
    non_analyzer = verifier.split("NON_ANALYZER_MODULES = ")[1].split("\n")[0]
    assert ".github/workflows/nav-incremental-analysis.yml" not in analyzer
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


def test_autonomous_runner_delegates_pipeline_order_to_nav_tests():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert "Manual recovery always restarts at NAV Agent Tests" in runner
    assert 'workflow_id: "python-tests.yml"' in runner
    assert "Downstream stages are dispatched only by their successful upstream workflows" in runner

def test_candidate_fingerprint_covers_result_producing_code_and_dependencies():
    fingerprint = Path("scripts/workflows/inventory_utils.py").read_text(encoding="utf-8")
    start = fingerprint.index("def compute_analysis_fingerprint")
    end = fingerprint.index("def compute_execution_fingerprint", start)
    function = fingerprint[start:end]
    assert '"candidate_analyzer_code": code_hashes' in function
    assert 'sorted((root / "src/nav_ai/analysis").glob("*.py"))' in function
    assert "if path.relative_to(root).as_posix()" not in function
    for path in (
        "pyproject.toml",
        ".github/actions/restore-nav-source-object-cache/action.yml",
        "scripts/nav_source_object_cache.py",
        "scripts/run_candidate_inventory_shard.py",
        "scripts/apply_trace_instrumentation.py",
        "scripts/workflows/inventory_utils.py",
        "scripts/workflows/plan_candidate_matrix.py",
        "scripts/workflows/validate_reusable_manifests.py",
        "scripts/workflows/merge_candidate_results.py",
        "scripts/workflows/build_candidate_inventory_summary.py",
        "scripts/workflows/download_current_run_candidate_zips.py",
        ".github/workflows/datascrip-candidate-inventory-hardened.yml",
    ):
        assert path in function
    assert "def compute_execution_fingerprint(config: dict)" in fingerprint


def test_new_candidate_manifests_record_contract_and_execution_identity():
    worker = Path("scripts/run_candidate_inventory_shard.py").read_text(encoding="utf-8")
    assert '"fingerprint_contract_version": 3' in worker
    assert '"execution_fingerprint": execution_fingerprint' in worker


def test_reusable_candidate_artifacts_require_exact_current_fingerprint_contract():
    validator = Path("scripts/workflows/validate_reusable_manifests.py").read_text(encoding="utf-8")
    assert 'manifest.get("fingerprint_contract_version") != 2' in validator
    assert 'manifest.get("analysis_fingerprint") != analysis_fingerprint' in validator
    assert "LEGACY-COMPAT" not in validator


def test_global_fingerprint_is_a_stable_sha256_for_the_checked_out_contract():
    import re
    import subprocess
    import sys

    for kind in ("global", "source", "analyzer", "source-object", "validation"):
        command = [sys.executable, "scripts/verify_inventory_fingerprint.py", "--kind", kind]
        first = subprocess.check_output(command, text=True).strip()
        second = subprocess.check_output(command, text=True).strip()
        assert re.fullmatch(r"[0-9a-f]{64}", first), kind
        assert first == second, kind


def test_candidate_inventory_requires_exact_global_analysis_fingerprint():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "Compute expected Global Analysis and runtime fingerprints" in workflow
    assert 'const artifactName = "nav-datascrip-global-" + expectedFingerprint' in workflow
    assert "github.rest.actions.listArtifactsForRepo" in workflow
    assert "artifact.name === artifactName" in workflow
    assert "run.path !== \".github/workflows/datascrip-global-analysis.yml\"" in workflow
    assert "Automatically selected latest successful Global Analysis run" in workflow
    assert "No run ID is required from the operator" in workflow
    assert "const artifactName = \"nav-datascrip-global-\" + expectedFingerprint" in workflow
    aggregate = workflow.split("  aggregate:", 1)[1].split("  finalize:", 1)[0]
    assert "ref: ${{ inputs.expected_commit_sha || github.sha }}" in aggregate
    assert 'remote="$(git rev-parse "origin/$target_branch")"' in aggregate
    assert 'git merge-base --is-ancestor "$snapshot" "$remote"' in aggregate
    assert 'git diff --quiet "$snapshot" "$remote"' in aggregate
    assert 'if ! git merge-base --is-ancestor "$remote" HEAD; then' in aggregate
    assert 'git rebase "$remote"' in aggregate
    assert 'git push --force' not in aggregate


def test_global_and_candidate_workflows_share_exclusive_concurrency():
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "group: nav-datascrip-analysis-inventory-${{ github.ref }}" in global_analysis
    assert "group: nav-datascrip-analysis-inventory-${{ github.ref }}" in candidate
    assert "cancel-in-progress: false" in candidate

def test_manual_runner_refuses_duplicate_pipeline_dispatches():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert 'const pendingStatuses = new Set(["queued", "pending", "waiting", "requested"])' in runner
    assert "run.status === \"in_progress\"" in runner
    assert "pendingStatuses.has(run.status) && run.head_sha === head" in runner
    assert "if (active)" in runner
    assert "workflowIds" in runner
    assert "no duplicate dispatch" in runner
def test_candidate_only_changes_dispatch_hardened_without_rebuilding_global_analysis():
    tests = Path(".github/workflows/python-tests.yml").read_text(encoding="utf-8")
    assert "const candidatePaths = new Set([" in tests
    assert "candidateInputs = changedFiles.filter(path => candidatePaths.has(path))" in tests
    assert "candidateInputs.length > 0 && analysisInputs.length === 0" in tests
    assert "workflow_id: 'datascrip-candidate-inventory-hardened.yml'" in tests
    assert "expectedArtifact = 'nav-datascrip-global-' + expectedFingerprint" in tests
    assert "globalInvalidators" in tests
    assert "status: 'success', per_page: 20" in tests
    assert "github.paginate(github.rest.actions.listWorkflowRuns" not in tests
    assert "'.github/workflows/nav-extended-entrypoint-validation.yml'" in tests
    assert "'.github/workflows/datascrip-global-analysis.yml'" in tests
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    # The optimized Hardened orchestration consumes a verified immutable Global
    # manifest, rather than the former text-based local-history classification.
    assert "Verify Global Analysis artifact provenance" in candidate
    assert "Verify Extended Validation provenance of reused Global Analysis" in candidate
    assert "Global Analysis manifest fingerprint does not match the selected artifact" in candidate


def test_incremental_source_analysis_is_dispatch_only_after_validation_gate():
    workflow = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in workflow
    assert "\n  push:" not in workflow
    assert "nav-extended-entrypoint-validation.yml" in workflow
    tests = Path(".github/workflows/python-tests.yml").read_text(encoding="utf-8")
    assert '"scripts/**"' in tests
    assert "NAV Test passed" in tests
    assert "nav-datascrip-source-object-cache.yml" in tests
    assert "no NAV analysis inputs changed" in tests
    assert "src/nav_ai/analysis/" in tests
    assert "scripts/verify_inventory_fingerprint.py" in tests
    assert "scripts/run_candidate_inventory_shard.py" in tests
    assert "github.rest.repos.compareCommits" in tests
    assert "sourceObjectPaths" in tests
    assert "reusableCacheRun" in tests
    assert "nav-incremental-analysis.yml" in tests
    assert "source_cache_commit_sha" in Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert "NAV_TEST_RUN_ID" in Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")



def test_candidate_pipeline_validation_gates_bind_exact_incremental_and_global_artifacts():
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "incremental_run_id:" in extended
    assert "steps.incremental-attestation.outputs.run_id" in extended
    assert "--kind source" in extended
    assert "workflow_id: 'python-tests.yml'" in extended
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "source_fingerprint=$SOURCE_FINGERPRINT" in global_analysis
    assert "steps.fingerprint.outputs.source_fingerprint" in global_analysis
    assert "nav-extended-entrypoint-validation.yml" in global_analysis
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "global_analysis_run_id:" in candidate
    assert "source_commit_sha" in candidate
    assert "validation_run_id" in candidate
    assert "steps.global-provenance.outputs.source_commit_sha" in candidate
def test_autonomous_runner_requires_explicit_manual_confirmation():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert "manual_confirmation:" in runner
    assert "if: inputs.manual_confirmation == 'yes'" in runner
    assert "if: always() && inputs.manual_confirmation == 'yes'" in runner
    assert 'workflow_id: "python-tests.yml"' in runner
    assert "async function sourceFingerprint(ref)" not in runner

def test_pipeline_stages_require_exact_upstream_run_attestations():
    source_cache = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    assert "nav_test_run_id:" in source_cache
    assert "EXPECTED_COMMIT_SHA" in source_cache
    assert "nav-incremental-analysis.yml" in source_cache
    incremental = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert "source_cache_run_id:" in incremental
    assert "nav-datascrip-source-object-cache.yml" in incremental
    assert "listWorkflowRunArtifacts" in incremental
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "incremental_run_id:" in extended
    assert "listWorkflowRunArtifacts" in extended
    assert extended.index("Upload full validation evidence") < extended.index("Dispatch Global Analysis")
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "validation_run_id:" in global_analysis
    assert "listWorkflowRunArtifacts" in global_analysis
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    dispatch_inputs = candidate.split("  workflow_dispatch:", 1)[1].split("\npermissions:", 1)[0]
    assert "global_analysis_run_id:" not in dispatch_inputs
    assert "inputs.global_analysis_run_id" not in candidate
    assert "const artifactName = \"nav-datascrip-global-\" + expectedFingerprint" in candidate
    assert "global_analysis_fingerprint" in candidate
    assert "cancel-in-progress: false" in candidate


def test_nav_tests_dispatches_the_pipeline_with_run_and_commit_attestation():
    tests = Path(".github/workflows/python-tests.yml").read_text(encoding="utf-8")
    assert "github.event_name == 'workflow_dispatch'" in tests
    assert "nav_test_run_id: String(context.runId)" in tests
    assert "expected_commit_sha: testedSha" in tests


def test_validation_evidence_is_uploaded_before_global_analysis_dispatch():
    workflow = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert workflow.index("Upload full validation evidence") < workflow.index("Dispatch Global Analysis")
    assert "if-no-files-found: error" in workflow


def test_workflow_handoffs_wait_for_completion_and_pin_the_attested_commit():
    cache = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    assert "const deadline = Date.now() + 12 * 60 * 1000" in cache
    assert "ref: context.ref.replace(" in cache
    incremental = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert "ref: ${{ inputs.expected_commit_sha }}" in incremental
    assert "const deadline = Date.now() + 12 * 60 * 1000" in incremental
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "ref: ${{ inputs.expected_commit_sha }}" in extended
    assert "const deadline = Date.now() + 12 * 60 * 1000" in extended
    assert "ref: context.ref.replace(" in extended
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "ref: ${{ inputs.expected_commit_sha }}" in global_analysis
    assert "const deadline = Date.now() + 12 * 60 * 1000" in global_analysis
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "const deadline = Date.now() + 12 * 60 * 1000" in candidate
    assert "run.status !== \"completed\"" in candidate
    assert "run.conclusion !== \"success\"" in candidate


def test_workflow_dispatch_uses_branch_refs_but_checks_out_exact_attested_sha():
    tests = Path(".github/workflows/python-tests.yml").read_text(encoding="utf-8")
    assert "ref: dispatchRef" in tests
    cache = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    assert "ref: context.ref.replace(" in cache
    incremental = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert "ref: ${{ inputs.expected_commit_sha }}" in incremental
    assert "ref: context.ref.replace(" in incremental
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "ref: ${{ inputs.expected_commit_sha }}" in extended
    assert "ref: context.ref.replace(" in extended
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "ref: ${{ inputs.expected_commit_sha }}" in global_analysis


def test_extended_validation_cache_includes_original_archive_and_attestation():
    workflow = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "extended-entrypoints-v9-layered-" in workflow
    assert "validation_fingerprint=" in workflow
    assert "analyzer_fingerprint=" in workflow
    assert "cache_hash=" in workflow
    assert "source_object_fingerprint=" in workflow
    assert "validation-attestation.json" in workflow
    assert "source_commit_sha" in workflow
    assert "analyzer_fingerprint" in workflow


def test_validation_fingerprint_is_attested_through_global_and_hardened_stages():
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert '"validation_fingerprint": os.environ["VALIDATION_FINGERPRINT"]' in extended
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "--kind validation" in global_analysis
    assert '"validation_fingerprint": os.environ["EXPECTED_VALIDATION_FINGERPRINT"]' in global_analysis
    assert '"validation_fingerprint": calculate_validation_fingerprint()' in global_analysis
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "EXPECTED_VALIDATION_FINGERPRINT" in candidate
    assert "manifest.get('validation_fingerprint')" in candidate


def test_global_analysis_verifies_exact_validation_artifact_attestation():
    workflow = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "Download exact Extended Validation evidence artifact" in workflow
    assert "validation-attestation.json" in workflow
    assert "EXPECTED_VALIDATION_RUN_ID" in workflow
    assert '"validation_run_id": int(os.environ["VALIDATION_RUN_ID"])' in workflow


def test_candidate_uses_global_manifest_source_and_validation_identity():
    workflow = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "id: global-provenance" in workflow
    assert "manifest.get('validation_run_id')" in workflow
    assert "EXPECTED_VALIDATION_RUN_ID" in workflow
    assert "needs.bootstrap.result == 'failure'" in workflow
    assert "Verify Extended Validation provenance of reused Global Analysis" in workflow
    assert "validated.head_branch !== context.ref.replace(/^refs\\/heads\\//, \'\')" in workflow
    assert "Verify Global Analysis artifact provenance" in workflow
    assert "Global Analysis manifest fingerprint does not match the selected artifact" in workflow


def test_extended_validation_cleanup_protects_required_attestation_artifact():
    workflow = Path(".github/workflows/cleanup-unneeded-artifacts.yml").read_text(encoding="utf-8")
    assert '"nav-extended-entrypoint-runtime-validation"' in workflow


def test_validation_and_global_analysis_are_bound_to_pinned_source_not_branch_head():
    source_cache = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    assert "SOURCE_COMMIT_SHA: ${{ inputs.expected_commit_sha || github.sha }}" in source_cache
    incremental = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    assert "metadata/source_info.json" in incremental
    assert "source_archive_sha256" in incremental
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "EXPECTED_COMMIT_SHA: ${{ inputs.expected_commit_sha }}" in extended
    assert "validation_fingerprint" in extended
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "EXPECTED_SOURCE_SHA: ${{ inputs.expected_commit_sha }}" in global_analysis
    assert "Current branch is not a descendant" in global_analysis


def test_extended_validation_cache_preserves_all_required_evidence_files():
    workflow = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "find reports/datascrip/runtime_validation/extended_entrypoints -maxdepth 1 -type f" in workflow
    assert "codeunit_9180_source_audit.json" in workflow
    assert "codeunit_9180_source_audit.md" in workflow
    assert "procedure_index_validation.json" in workflow
    assert "extended_entrypoint_validation_metrics.json" in workflow
    assert "--kind validation" in workflow
    assert "validation_fingerprint" in workflow


def test_global_and_candidate_artifacts_are_checksum_verified():
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "evidence_files = attestation.get" in global_analysis
    assert "hashlib.sha256(evidence_file.read_bytes())" in global_analysis
    assert '"schema_version": 3' in global_analysis
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "hashlib.sha256(artifact_file.read_bytes())" in candidate
    assert "manifest.get('schema_version') != 3" in candidate
    assert "EXPECTED_ANALYZER_FINGERPRINT" in candidate
    assert "EXPECTED_SOURCE_OBJECT_FINGERPRINT" in candidate
    assert "Verify Extended Validation provenance of reused Global Analysis" in candidate
    assert "Global Analysis artifact checksum mismatch" in candidate
    assert "validated.head_branch !== context.ref.replace(/^refs\\/heads\\//, \'\')" in candidate
    assert "Changes after Extended Validation may be truncated" not in candidate


def test_extended_validation_evidence_retention_matches_global_analysis():
    workflow = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    assert "retention-days: 90" in workflow


def test_source_object_cache_key_tracks_extractor_and_parser_implementation():
    action = Path(".github/actions/restore-nav-source-object-cache/action.yml").read_text(encoding="utf-8")
    verifier = Path("scripts/verify_inventory_fingerprint.py").read_text(encoding="utf-8")
    assert "nav-source-objects-v4-$SHA256-$BUILDER_FINGERPRINT" in action
    assert "calculate_source_object_fingerprint" in verifier
    assert "scripts/nav_source_object_cache.py" in verifier
    assert ".github/workflows/nav-datascrip-source-object-cache.yml" in verifier
    assert "src/nav_ai/analysis/parser.py" in verifier
    assert "src/nav_ai/analysis/ingest.py" in verifier
    assert "src/nav_ai/analysis/clean.py" in verifier


def test_global_analysis_cache_key_tracks_analyzer_and_source_object_builder():
    workflow = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    assert "nav-datascrip-global-analysis-v2-" in workflow
    assert "steps.fingerprint.outputs.analyzer_fingerprint" in workflow
    assert "steps.fingerprint.outputs.source_object_fingerprint" in workflow
    assert '"source_object_builder_fingerprint"' in workflow


def test_global_analysis_and_candidate_inventory_are_mutually_exclusive():
    global_analysis = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    group = "nav-datascrip-analysis-inventory-${{ github.ref }}"
    assert f"group: {group}" in global_analysis
    assert f"group: {group}" in candidate
    assert "Candidate Inventory is blocked because another Global Analysis run is active or recently queued" in candidate
    assert "staleQueueMs = 60 * 60 * 1000" in candidate
    assert "if (item.id === runId) return false" in candidate
    assert "GLOBAL_ANALYSIS_RUN_ID" not in candidate
    assert "inputs.global_analysis_run_id" not in candidate


def test_candidate_merge_rejects_wrong_analysis_fingerprint_and_old_contract():
    merge = Path("scripts/workflows/merge_candidate_results.py").read_text(encoding="utf-8")
    assert 'metadata.get("fingerprint_contract_version") != 3' in merge
    assert 'metadata.get("analysis_fingerprint") != analysis_fp' in merge
    assert "Missing candidate metadata required by fingerprint contract v3" in merge


def test_dispatch_inputs_are_passed_through_environment_not_javascript_interpolation():
    extended = Path(".github/workflows/nav-extended-entrypoint-validation.yml").read_text(encoding="utf-8")
    incremental = Path(".github/workflows/nav-incremental-analysis.yml").read_text(encoding="utf-8")
    candidate = Path(".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text(encoding="utf-8")
    assert "EXPECTED_COMMIT_SHA: ${{ inputs.expected_commit_sha }}" in extended
    assert "expected_commit_sha: process.env.EXPECTED_COMMIT_SHA" in extended
    assert "expected_commit_sha: process.env.EXPECTED_COMMIT_SHA" in incremental
    assert "EXPECTED_GLOBAL_FINGERPRINT: ${{ steps.expected.outputs.fingerprint }}" in candidate
    assert "Number(process.env.GLOBAL_ANALYSIS_RUN_ID)" not in candidate
    assert "inputs.global_analysis_run_id" not in candidate


def test_global_analysis_cache_restore_and_save_use_identical_runtime_key():
    workflow = Path(".github/workflows/datascrip-global-analysis.yml").read_text(encoding="utf-8")
    key = "nav-datascrip-global-analysis-v2-${{ steps.fingerprint.outputs.fingerprint }}-${{ steps.fingerprint.outputs.analyzer_fingerprint }}-${{ steps.fingerprint.outputs.source_object_fingerprint }}"
    assert workflow.count(key) == 2


def test_candidate_merge_rejects_legacy_directory_artifacts():
    merge = Path("scripts/workflows/merge_candidate_results.py").read_text(encoding="utf-8")
    assert "Missing candidate metadata required by fingerprint contract v3" in merge


def test_source_cache_cannot_succeed_for_code_push_without_nav_test_attestation():
    workflow = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    assert "Code changed in this push but no NAV Agent Tests attestation was supplied" in workflow
    assert "core.notice('Code changed in this push; waiting for NAV Agent Tests" not in workflow
    action = Path(".github/actions/restore-nav-source-object-cache/action.yml").read_text(encoding="utf-8")
    save_step = action.split("name: Save source-object snapshot under canonical fingerprint key", 1)[1]
    assert "continue-on-error: true" not in save_step


def test_source_cache_push_trigger_is_reserved_for_source_archive_changes():
    workflow = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    push = workflow.split("  push:", 1)[1].split("  workflow_dispatch:", 1)[0]
    assert "data/input/datascrip/datascrip.zip" in push
    assert "data/input/original/original.zip" in push
    assert "nav-datascrip-source-object-cache.yml" not in push
    tests = Path(".github/workflows/python-tests.yml").read_text(encoding="utf-8")
    assert '".github/workflows/**"' in tests
    assert '".github/actions/**"' in tests


def test_manual_orchestrator_restarts_only_at_nav_tests():
    workflow = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    block = workflow.split("name: Advance the verified pipeline", 1)[1].split("  sync-project-docs:", 1)[0]
    dispatch = block.split("await github.rest.actions.createWorkflowDispatch", 1)[1]
    assert 'workflow_id: "python-tests.yml"' in dispatch
    assert "Downstream stages are dispatched only by their successful upstream workflows" in block
    assert "workflows.incremental" not in block
    assert "workflows.validation" not in block
    assert "workflows.globalAnalysis" not in block
    assert "workflows.inventory" not in block


def test_manual_source_cache_requires_nav_test_run_and_commit_sha():
    workflow = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    dispatch = workflow.split("  workflow_dispatch:", 1)[1]
    assert 'nav_test_run_id:' in dispatch
    assert 'expected_commit_sha:' in dispatch
    assert dispatch.count("required: true") >= 2


def test_source_cache_concurrency_group_is_versioned_for_builder_migration():
    workflow = Path(".github/workflows/nav-datascrip-source-object-cache.yml").read_text(encoding="utf-8")
    assert "group: nav-datascrip-source-object-cache-v2" in workflow


def test_candidate_manifest_writer_and_reuse_validator_use_matching_manifest_contract():
    runner = Path("scripts/run_candidate_inventory_shard.py").read_text(encoding="utf-8")
    validator = Path("scripts/workflows/validate_reusable_manifests.py").read_text(encoding="utf-8")
    merge = Path("scripts/workflows/merge_candidate_results.py").read_text(encoding="utf-8")
    assert '"fingerprint_contract_version": 2' in runner
    assert 'manifest.get("fingerprint_contract_version") != 2' in validator
    assert 'metadata.get("fingerprint_contract_version") != 3' in merge
    assert 'manifest.get("analysis_fingerprint") != analysis_fingerprint' in validator


def test_manual_runner_ignores_stale_queued_runs_but_blocks_in_progress_runs():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert 'const pendingStatuses = new Set(["queued", "pending", "waiting", "requested"])' in runner
    assert 'run.status === "in_progress" ||' in runner
    assert "pendingStatuses.has(run.status) && run.head_sha === head" in runner
    assert "const head = branchInfo.data.commit.sha" in runner


def test_execution_snapshot_reports_every_pipeline_stage():
    runner = Path(".github/workflows/autonomous-project-runner.yml").read_text(encoding="utf-8")
    assert '{ id: "nav-datascrip-source-object-cache.yml", label: "Source Object Cache" }' in runner
    assert '{ id: "nav-incremental-analysis.yml", label: "Incremental Source Analysis" }' in runner

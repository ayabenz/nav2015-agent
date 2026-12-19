import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts/workflows'))
from knowledge_trigger import decide_trigger
from knowledge_lifecycle import identity


def test_documentation_noop_and_migration_gate():
    current=dict.fromkeys(['source','source_object','analyzer','candidate_semantic','search_index','depgraph_index'],'original')
    assert decide_trigger(current,current,policy={})['action']=='noop'
    assert decide_trigger({},current,policy={})['action']=='blocked'
    acceptance=dict(status='passed',baseline_preserved=True,selective_full_equivalence=True,
                    authenticated_remote_generation=True,rollback_verified=True,failure_recovery_verified=True)
    policy=dict(acceptance_mode='strict', automatic_production_rebuild=True,conservative_dispatch_verified=True,migration_acceptance_evidence=dict(run_id=123, artifact_id=456, artifact_digest='sha256:'+'a'*64, head_sha='b'*40),migration_acceptance_receipt=identity(acceptance))
    assert decide_trigger({},current,policy=policy,acceptance=acceptance)['action']=='dispatch'
    runs=[dict(snapshot=identity(current),status='in_progress',scope='production_generation',
               acceptance_receipt=identity(acceptance))]
    assert decide_trigger({},current,policy=policy,acceptance=acceptance,active_runs=runs)['action']=='deduplicate'
    acceptance['rollback_verified']=False
    assert decide_trigger({},current,policy=policy,acceptance=acceptance)['action']=='blocked'


def test_legacy_production_dispatch_held_during_migration():
    import json
    root = Path(__file__).resolve().parents[1]
    policy = json.loads((root / 'ci/knowledge-lifecycle-policy.json').read_text())
    assert policy['automatic_production_rebuild'] is False
    workflow = (root / '.github/workflows/python-tests.yml').read_text()
    guard = "if (!isManual && context.ref === 'refs/heads/datascrip' && !explicitRequest) {"
    assert guard in workflow
    block = workflow.split(guard, 1)[1].split('}', 1)[0]
    assert 'return;' in block
    assert "context.payload.head_commit?.message?.startsWith('ci: request full NAV tests and verified downstream analysis pipeline')" not in workflow
    assert "includes('.github/nav-pipeline-request.txt')" in workflow
    assert workflow.index(guard) < workflow.index('github.rest.actions.createWorkflowDispatch')


def test_hardened_publication_checks_pinned_snapshot_before_rebase():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text()
    publication = workflow.split('Commit candidate registry and reports', 1)[1]
    assert publication.index('git merge-base --is-ancestor') < publication.index('git rebase')
    assert publication.index('git diff --quiet "$snapshot"') < publication.index('git push origin')
    assert 'refusing stale inventory publication' in publication


def test_hardened_direct_push_and_controlled_rebase_contract():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text()
    publication = workflow.split('Commit candidate registry and reports', 1)[1]
    assert 'if [ "$snapshot" = "$remote" ]; then' in publication
    assert 'Publication decision: direct push' in publication
    assert 'Publication decision: controlled rebase' in publication
    assert 'if ! git merge-base --is-ancestor "$remote" HEAD; then' in publication
    assert 'git rebase "$remote"' in publication
    assert 'git push --force' not in publication


def test_verified_aggregate_retained_before_publication():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text()
    start = workflow.index('Preserve verified aggregate for snapshot replanning')
    end = workflow.index('Commit candidate registry and reports')
    assert workflow.index('Record verified publication digests') < start < end
    step = workflow[start:end]
    assert 'candidate_manifest.json' in step
    assert 'candidate_zero_work_receipt.json' in step
    assert 'candidates/' in step
    assert 'github.run_attempt' in step
    assert 'if-no-files-found: error' in step


def test_hardened_downstream_staging_is_explicitly_gated_and_never_promotes():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text()
    config = workflow.split('stage_knowledge_generation:', 1)[1].split('candidate_ids:', 1)[0]
    # Keep staging opt-in for manual requests; a verified full rebuild explicitly
    # dispatches staging without enabling automatic production promotion.
    assert 'default: false' in config
    global_dispatch = (root / '.github/workflows/datascrip-global-analysis.yml').read_text()
    assert "stage_knowledge_generation: focused ? 'false' : 'true'" in global_dispatch
    stage = workflow.split('  stage-knowledge:', 1)[1].split('  finalize:', 1)[0]
    assert 'inputs.stage_knowledge_generation' in stage
    assert "(github.event_name == 'push' && contains(github.event.head_commit.message, '[codeunit-80-only]') && 'Codeunit 80' || inputs.candidate_ids) == ''" in stage
    assert "needs.aggregate.result == 'success'" in stage
    assert "needs.prepare.outputs.zero_work_verified == 'true'" in stage
    assert 'candidate-aggregate-snapshot-' in stage
    assert 'needs: [prepare, bootstrap, aggregate]' in workflow
    assert "needs.bootstrap.outputs.immutable_index_run_id == ''" in stage
    assert "needs.bootstrap.outputs.immutable_index_run_id != ''" in stage
    assert "nav-datascrip-analysis-indexes-" in stage
    assert "STAGE_KNOWLEDGE_INDEX_PROVENANCE_PASS" in stage
    assert 'build_knowledge_generation.py --reconcile' in stage
    assert 'contents: read' in stage
    assert 'git push' not in stage
    assert 'generation-receipt.json' in stage
    finalize = workflow.split('  finalize:', 1)[1].split('  report-failure:', 1)[0]
    assert "needs.stage-knowledge.result == 'success'" in finalize
    assert "workflow_id:'datascrip-business-process-reconstruction.yml'" in finalize
    assert 'hardened_run_id:String(context.runId)' in finalize
    assert 'production-deploy.yml' not in finalize

def test_validation_runs_cannot_suppress_production_or_bypass_gate():
    current = dict.fromkeys(['source','source_object','analyzer','candidate_semantic',
                             'search_index','depgraph_index'], 'x')
    acceptance = dict(status='passed', baseline_preserved=True,
                      selective_full_equivalence=True, authenticated_remote_generation=True,
                      rollback_verified=True, failure_recovery_verified=True)
    receipt = identity(acceptance)
    policy = dict(acceptance_mode='strict', automatic_production_rebuild=True, conservative_dispatch_verified=True, migration_acceptance_evidence=dict(run_id=123, artifact_id=456, artifact_digest='sha256:'+'a'*64, head_sha='b'*40), migration_acceptance_receipt=receipt)
    validation = dict(snapshot=identity(current), status='completed', conclusion='success',
                      scope='validation_only_not_production', acceptance_receipt=receipt)
    assert decide_trigger({}, current, policy=policy, acceptance=acceptance,
                          active_runs=[validation])['action'] == 'dispatch'
    assert decide_trigger({}, current, policy={}, active_runs=[
        dict(validation, scope='production_generation')])['action'] == 'blocked'
    assert decide_trigger({}, current, policy=policy, acceptance=acceptance,
                          active_runs=[dict(validation, scope='production_generation',
                                            acceptance_receipt='wrong')])['action'] == 'dispatch'


def test_analyzer_change_requires_accepted_migration_and_never_deduplicates_validation():
    current = dict.fromkeys(
        ['source', 'source_object', 'analyzer', 'candidate_semantic', 'search_index', 'depgraph_index'],
        'baseline',
    )
    previous = dict(current)
    current['analyzer'] = 'changed-analyzer-fingerprint'
    validation = dict(snapshot=identity(current), status='completed', conclusion='success',
                      scope='validation_only_not_production')
    blocked = decide_trigger(previous, current, policy={'automatic_production_rebuild': False},
                             active_runs=[validation])
    assert blocked['action'] == 'blocked'
    assert blocked['changed'] == ['analyzer']
    acceptance = dict(status='passed', baseline_preserved=True,
                      selective_full_equivalence=True, authenticated_remote_generation=True,
                      rollback_verified=True, failure_recovery_verified=True)
    receipt = identity(acceptance)
    policy = dict(acceptance_mode='strict', automatic_production_rebuild=True, conservative_dispatch_verified=True, migration_acceptance_evidence=dict(run_id=123, artifact_id=456, artifact_digest='sha256:'+'a'*64, head_sha='b'*40), migration_acceptance_receipt=receipt)
    dispatched = decide_trigger(previous, current, policy=policy, acceptance=acceptance,
                                active_runs=[validation])
    assert dispatched['action'] == 'dispatch'
    assert dispatched['changed'] == ['analyzer']
    assert dispatched['maximum_attempts_per_failure_class'] == 3
    production = dict(validation, scope='production_generation', acceptance_receipt=receipt,
                      status='in_progress')
    deduplicated = decide_trigger(previous, current, policy=policy, acceptance=acceptance,
                                  active_runs=[production])
    assert deduplicated['action'] == 'deduplicate'


def test_validation_only_policy_requires_conservative_fallback():
    current = dict.fromkeys(['source','source_object','analyzer','candidate_semantic','search_index','depgraph_index'], 'new')
    policy = dict(acceptance_mode='validation_only', automatic_production_rebuild=False,
                  unknown_compatibility_action='full_rebuild', operational_acceptance=dict(status='passed', generation='g', artifact_digest='d'))
    assert decide_trigger(current,current,policy=policy)['action']=='noop'
    decision = decide_trigger({},current,policy=policy)
    assert decision['action']=='blocked'
    assert decision['required_build_mode']=='full_if_compatibility_unproved'


def test_validation_only_never_dispatches_even_when_flags_are_enabled():
    current = dict.fromkeys(['source','source_object','analyzer','candidate_semantic',
                             'search_index','depgraph_index'], 'new')
    operational = dict(status='passed', generation='g', artifact_digest='d')
    policy = dict(acceptance_mode='validation_only', automatic_production_rebuild=True,
                  conservative_dispatch_verified=True, unknown_compatibility_action='full_rebuild',
                  operational_acceptance=operational)
    decision = decide_trigger({}, current, policy=policy)
    assert decision['action'] == 'blocked'
    assert decision['reason'] == 'conservative_dispatch_not_enabled'
    run = dict(snapshot=identity(current), acceptance_receipt=identity(operational),
               status='in_progress', scope='production_generation')
    assert decide_trigger({}, current, policy=policy, active_runs=[run])['action'] == 'blocked'


def test_strict_receipt_requires_verified_dispatch_gate():
    current = dict.fromkeys(['source','source_object','analyzer','candidate_semantic',
                             'search_index','depgraph_index'], 'changed')
    acceptance = dict(status='passed', baseline_preserved=True,
                      selective_full_equivalence=True, authenticated_remote_generation=True,
                      rollback_verified=True, failure_recovery_verified=True)
    policy = dict(acceptance_mode='strict', automatic_production_rebuild=True,
                  migration_acceptance_receipt=identity(acceptance))
    assert decide_trigger({}, current, policy=policy, acceptance=acceptance)['action'] == 'blocked'
    policy['conservative_dispatch_verified'] = True
    assert decide_trigger({}, current, policy=policy, acceptance=acceptance)['action'] == 'blocked'
    policy['migration_acceptance_evidence'] = dict(run_id=123, artifact_id=456, artifact_digest='sha256:'+'a'*64, head_sha='b'*40)
    assert decide_trigger({}, current, policy=policy, acceptance=acceptance)['action'] == 'dispatch'


def test_conservative_workflow_requires_independent_strict_provenance():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / '.github/workflows/stage15-conservative-dispatch.yml').read_text()
    assert 'policy.migration_acceptance_evidence' in workflow
    assert "strictRun.path !== '.github/workflows/stage15-strict-migration-acceptance.yml'" in workflow
    assert 'strictRun.head_sha !== policy.migration_acceptance_evidence.head_sha' in workflow
    assert 'strictArtifact.digest !== evidence.artifact_digest' in workflow
    assert 'strictArtifact.workflow_run?.id !== strictRun.id' in workflow
    assert workflow.index('Independent strict acceptance artifact missing') < workflow.index('createWorkflowDispatch')
    assert workflow.index('Strict acceptance workflow or pinned commit mismatch') < workflow.index('createWorkflowDispatch')
    assert workflow.index('Strict migration acceptance is absent') < workflow.index('createWorkflowDispatch')


def test_unknown_acceptance_modes_fail_closed_even_with_valid_receipt():
    current = dict.fromkeys(['source','source_object','analyzer','candidate_semantic',
                             'search_index','depgraph_index'], 'changed')
    acceptance = dict(status='passed', baseline_preserved=True,
                      selective_full_equivalence=True, authenticated_remote_generation=True,
                      rollback_verified=True, failure_recovery_verified=True)
    policy = dict(automatic_production_rebuild=True, conservative_dispatch_verified=True,
                  migration_acceptance_receipt=identity(acceptance))
    for mode in (None, 'unknown', 'validation_only', ''):
        policy['acceptance_mode'] = mode
        result = decide_trigger({}, current, policy=policy, acceptance=acceptance)
        assert result['action'] == 'blocked', mode
        assert result['reason'] == 'conservative_dispatch_not_enabled', mode


def test_strict_planner_rejects_invalid_evidence_metadata():
    current = dict.fromkeys(['source','source_object','analyzer','candidate_semantic',
                             'search_index','depgraph_index'], 'new')
    acceptance = dict(status='passed', baseline_preserved=True,
                      selective_full_equivalence=True, authenticated_remote_generation=True,
                      rollback_verified=True, failure_recovery_verified=True)
    policy = dict(acceptance_mode='strict', automatic_production_rebuild=True,
                  conservative_dispatch_verified=True, migration_acceptance_receipt=identity(acceptance),
                  migration_acceptance_evidence=dict(run_id=123, artifact_id=456, artifact_digest='sha256:'+'a'*64, head_sha='b'*40))
    assert decide_trigger({}, current, policy=policy, acceptance=acceptance)['action'] == 'dispatch'
    for invalid in (None, {}, {'run_id': True, 'artifact_id': 456,
                               'artifact_digest': 'sha256:'+'a'*64, 'head_sha':'b'*40},
                    dict(policy['migration_acceptance_evidence'], artifact_digest='sha256:invalid'),
                    dict(policy['migration_acceptance_evidence'], head_sha='bad')):
        policy['migration_acceptance_evidence'] = invalid
        assert decide_trigger({}, current, policy=policy, acceptance=acceptance)['action'] == 'blocked'


def test_conservative_workflow_unknown_mode_does_not_dereference_strict_evidence():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / '.github/workflows/stage15-conservative-dispatch.yml').read_text()
    marker = "run_id:policy.migration_acceptance_evidence.run_id"
    assert workflow.count("if (policy.acceptance_mode === 'strict') {") == 3
    assert workflow.index("if (policy.acceptance_mode === 'strict') {", workflow.index('The artifact must be produced')) < workflow.index(marker)
    assert "if (policy.acceptance_mode !== 'validation_only') {" not in workflow


def test_strict_acceptance_producer_cannot_issue_unverified_success_artifact():
    root = Path(__file__).resolve().parents[1]
    producer = (root / '.github/workflows/stage15-strict-migration-acceptance.yml').read_text()
    assert 'workflow_dispatch:' in producer
    assert 'full_scale_semantic_equivalence_proved' in producer
    assert 'live_rollback_verified' in producer
    assert 'enabled_mode_e2e_verified' in producer
    assert 'independent evidence content and provenance verification producer not implemented' in producer
    assert 'name: stage15-strict-readiness-blocked-' in producer
    assert "'acceptance_artifact_issued':False" in producer
    assert "'status':'blocked'" in producer
    assert 'Enforce fail-closed strict acceptance' in producer
    assert 'exit 1' in producer
    assert 'name: stage15-strict-acceptance-' not in producer

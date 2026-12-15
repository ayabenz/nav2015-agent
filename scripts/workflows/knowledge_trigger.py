"""Pure lifecycle trigger decisions; dispatch requires accepted migration evidence."""
from __future__ import annotations
from knowledge_lifecycle import identity


def decide_trigger(previous, current, *, policy, active_runs=(), acceptance=None):
    required={'source','source_object','analyzer','candidate_semantic','search_index','depgraph_index'}
    if not required.issubset(current) or any(not current[k] for k in required):
        raise ValueError('missing current input identities')
    snapshot=identity(current)
    changed=sorted(k for k in current if previous.get(k)!=current[k])
    if not changed:return {'action':'noop','reason':'unchanged_inputs','snapshot':snapshot}
    # Validation-only acceptance permits planning, not implicit reuse or deployment.
    if policy.get('acceptance_mode') == 'validation_only':
        operational = policy.get('operational_acceptance', {})
        if (operational.get('status') == 'passed' and operational.get('generation')
                and operational.get('artifact_digest') and policy.get('unknown_compatibility_action') == 'full_rebuild'):
            if policy.get('automatic_production_rebuild') is True and policy.get('conservative_dispatch_verified') is True:
                operational_receipt = identity(operational)
                if any(r.get('snapshot') == snapshot and r.get('scope') == 'production_generation'
                       and r.get('acceptance_receipt') == operational_receipt
                       and r.get('status') in ('queued','in_progress','completed')
                       and (r.get('status') != 'completed' or r.get('conclusion') == 'success') for r in active_runs):
                    return {'action':'deduplicate','reason':'exact_snapshot_already_active_or_verified','snapshot':snapshot}
                return {'action':'dispatch','workflow':'python-tests.yml','snapshot':snapshot,'changed':changed,
                        'inputs':{'advance_analysis':'true','full_suite':'false'},
                        'required_build_mode':'full_if_compatibility_unproved','maximum_attempts_per_failure_class':3}
            return {'action':'blocked','reason':'conservative_dispatch_not_enabled',
                    'snapshot':snapshot,'changed':changed,'required_build_mode':'full_if_compatibility_unproved'}
    receipt=policy.get('migration_acceptance_receipt')
    if (policy.get('automatic_production_rebuild') is not True or not receipt or not acceptance
            or identity(acceptance)!=receipt or acceptance.get('status')!='passed'
            or not all(acceptance.get(k) is True for k in (
                'baseline_preserved','selective_full_equivalence','authenticated_remote_generation',
                'rollback_verified','failure_recovery_verified'))):
        return {'action':'blocked','reason':'migration_acceptance_incomplete','snapshot':snapshot,'changed':changed}
    # Deduplication is a production-only claim and cannot bypass the migration gate.
    # A validation workflow receipt is not evidence of a production generation.
    if any(r.get('snapshot') == snapshot
           and r.get('scope') == 'production_generation'
           and r.get('acceptance_receipt') == receipt
           and r.get('status') in ('queued', 'in_progress', 'completed')
           and (r.get('status') != 'completed' or r.get('conclusion') == 'success')
           for r in active_runs):
        return {'action':'deduplicate','reason':'exact_snapshot_already_active_or_verified','snapshot':snapshot}
    return {'action':'dispatch','workflow':'python-tests.yml','snapshot':snapshot,'changed':changed,
            'inputs':{'advance_analysis':'true'},'maximum_attempts_per_failure_class':3}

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
    # Operational validation-only acceptance never authorizes automatic dispatch.
    # Reuse and production promotion require independently accepted migration evidence.
    if policy.get('acceptance_mode') != 'strict':
        return {'action':'blocked','reason':'conservative_dispatch_not_enabled',
                'snapshot':snapshot,'changed':changed,
                'required_build_mode':'full_if_compatibility_unproved'}
    receipt=policy.get('migration_acceptance_receipt')
    evidence=policy.get('migration_acceptance_evidence')
    evidence_present=(isinstance(evidence,dict)
        and type(evidence.get('run_id')) is int and evidence['run_id'] > 0
        and type(evidence.get('artifact_id')) is int and evidence['artifact_id'] > 0
        and isinstance(evidence.get('artifact_digest'),str)
        and len(evidence['artifact_digest']) == 71
        and evidence['artifact_digest'].startswith('sha256:')
        and all(c in '0123456789abcdef' for c in evidence['artifact_digest'][7:])
        and isinstance(evidence.get('head_sha'),str)
        and len(evidence['head_sha']) == 40
        and all(c in '0123456789abcdef' for c in evidence['head_sha']))
    if (policy.get('automatic_production_rebuild') is not True
            or policy.get('conservative_dispatch_verified') is not True
            or not evidence_present or not receipt or not acceptance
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

"""Read-only lifecycle audit and deterministic build planning.

Legacy producer contracts are imported unchanged. This orchestration module is
outside analyzer inputs; it never rewrites historical candidate provenance.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from verify_inventory_fingerprint import (calculate_fingerprint, calculate_source_fingerprint,
    calculate_analyzer_fingerprint, calculate_source_object_fingerprint,
    calculate_discovery_index_fingerprint, SOURCE_PATHS, SOURCE_OBJECT_PATHS)
from inventory_utils import (compute_candidate_semantic_fingerprint,
    assess_candidate_source_impact, changed_source_labels, source_archive_member_hashes,
    candidate_policy_requires_extension)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def identity(value):
    return digest(json.dumps(value, sort_keys=True, separators=(',', ':')).encode())


def safe_file(root, relative):
    path = Path(relative)
    if path.is_absolute() or '..' in path.parts or not path.parts:
        raise ValueError('unsafe artifact path')
    result = (Path(root) / path).resolve()
    if not result.is_relative_to(Path(root).resolve()):
        raise ValueError('artifact escapes root')
    return result


def current_identities():
    return {
        'global': calculate_fingerprint(), 'source': calculate_source_fingerprint(),
        'analyzer': calculate_analyzer_fingerprint(),
        'source_object': calculate_source_object_fingerprint(),
        'candidate_semantic': compute_candidate_semantic_fingerprint(),
        'search_index': calculate_discovery_index_fingerprint('search'),
        'depgraph_index': calculate_discovery_index_fingerprint('depgraph'),
    }


def audit_baseline(root=ROOT):
    """Verify persisted bytes, recording compatibility separately from integrity."""
    root = Path(root)
    base = root / 'reports/datascrip/business_process'
    manifest = json.loads((base / 'candidate_manifest.json').read_text())
    summary = json.loads((base / 'candidate_inventory_summary.json').read_text())
    if manifest['analysis_fingerprint'] != summary['analysis_fingerprint']:
        raise ValueError('candidate manifest/summary identity mismatch')
    rows = summary['candidates']
    rows = rows if isinstance(rows, list) else list(rows.values())
    if {r['object'] for r in rows} != set(manifest['candidates']):
        raise ValueError('candidate inventory membership mismatch')
    reports = {}
    for row in rows:
        key = row['object']
        record = manifest['candidates'][key]
        path = safe_file(base, row['report'])
        actual = digest(path.read_bytes())
        if actual != record.get('report_sha256') or record.get('status') not in ('completed', 'completed_with_gaps'):
            raise ValueError('candidate integrity failure: ' + key)
        reports[key] = {'path': row['report'], 'sha256': actual,
                        'source_sha': record.get('source_sha'),
                        'analysis_fingerprint': record.get('analysis_fingerprint'),
                        'semantic_fingerprint': record.get('semantic_fingerprint'),
                        'dependency_proof_present': bool(record.get('dependency_snapshot'))}
    identities = current_identities()
    paths = set(SOURCE_PATHS + SOURCE_OBJECT_PATHS)
    paths.update(str(p.relative_to(root)) for p in (root / '.github/workflows').glob('*.yml'))
    paths.update(str(p.relative_to(root)) for p in base.glob('*manifest*.json'))
    paths.update(str(p.relative_to(root)) for p in (root / 'src/nav_ai/analysis').glob('*.py'))
    paths.update(['pyproject.toml', 'reports/datascrip/runtime_validation/stage14/verification-receipt.json',
                  'reports/datascrip/business_process/candidate_inventory_summary.json',
                  'reports/datascrip/business_process/reconstruction_state.json',
                  'data/depgraph/datascrip/depgraph.db', 'data/depgraph/datascrip/depgraph_manifest.json'])
    files = {p: digest((root / p).read_bytes()) for p in sorted(paths)}
    return {'schema_version': 1, 'commit_sha': subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),
            'current_identities': identities, 'files': files, 'candidates': reports,
            'candidate_count': len(reports), 'historical_global': manifest['global_analysis_fingerprint'],
            'historical_analysis': manifest['analysis_fingerprint'],
            'historical_compatibility': 'unproved_requires_individual_manifest_and_payload_validation',
            'runtime_verified': False}


def candidate_plan(previous, current_ids, old_members, new_members, *, semantic_fingerprint,
                   artifact_root, run_policy, impact=None):
    """Plan only: callers must bind the catalog/graphs/member hashes to a snapshot.

    Missing evidence is a rebuild (unknown reason), never permission to reuse.
    Preserve original records as lineage rather than changing their fingerprints.
    """
    ids = list(current_ids)
    if len(ids) != len(set(ids)) or any(not isinstance(k, str) or not k for k in ids):
        raise ValueError('invalid/duplicate candidate IDs')
    if (not isinstance(previous, dict) or any(not isinstance(k, str) or not isinstance(v, dict) for k, v in previous.items())
            or not isinstance(old_members, dict) or not isinstance(new_members, dict)
            or any(not isinstance(k, str) or not isinstance(v, str) for members in (old_members, new_members) for k, v in members.items())
            or not isinstance(run_policy, dict)
            or type(run_policy.get('requested_max_depth')) is not int or run_policy['requested_max_depth'] < 0
            or type(run_policy.get('max_nodes')) is not int or run_policy['max_nodes'] < 1):
        raise ValueError('invalid lifecycle planning inputs')
    # Bind the decision receipt to the exact prior state, source members, policy and impact.
    # The absolute artifact directory is not an identity: payload digests are in previous.
    input_snapshot = identity({'previous':previous, 'current_ids':sorted(ids),
        'old_members':old_members, 'new_members':new_members,
        'semantic_fingerprint':semantic_fingerprint, 'run_policy':run_policy, 'impact':impact})
    changed = changed_source_labels(old_members, new_members)
    structural_change = set(old_members) != set(new_members)
    # A malformed or incomplete graph-impact receipt must never authorize reuse.
    proven_impact = (isinstance(impact, dict)
                     and impact.get('requires_full_analysis') is False
                     and isinstance(impact.get('affected_current_objects'), list)
                     and all(isinstance(v, str) and v for v in impact['affected_current_objects']))
    full_fallback = not proven_impact
    affected = {v.casefold() for v in impact['affected_current_objects']} if proven_impact else set()
    decisions = []
    for key in sorted(set(ids) | set(previous)):
        record = previous.get(key)
        reason, action = 'new_candidate', 'rebuild'
        if key not in ids:
            action, reason = 'retire', 'removed_from_current_catalog'
        elif record:
            try:
                if record.get('status') not in ('completed', 'completed_with_gaps'):
                    raise ValueError('nonterminal_candidate')
                required = record.get('files')
                if not isinstance(required, dict) or not required:
                    raise ValueError('missing_payload_digests')
                for path, expected in required.items():
                    if digest(safe_file(artifact_root, path).read_bytes()) != expected:
                        raise ValueError('corrupt_payload')
                if not semantic_fingerprint or record.get('semantic_fingerprint') != semantic_fingerprint:
                    raise ValueError('unproved_analyzer_compatibility')
                policy = record.get('run_policy')
                if not isinstance(policy, dict) or not all(type(policy.get(k)) is int for k in ('requested_max_depth','max_nodes')):
                    raise ValueError('unknown_run_policy')
                if candidate_policy_requires_extension(policy,
                    requested_depth=run_policy['requested_max_depth'], requested_nodes=run_policy['max_nodes'],
                    prior_truncated=record.get('trace_truncated')):
                    raise ValueError('trace_budget_extension')
                if full_fallback:
                    raise ValueError('unproved_graph_impact')
                if structural_change:
                    # Existing archive compatibility contract is deliberately conservative.
                    raise ValueError('unproved_archive_membership_change')
                if key.casefold() in affected:
                    raise ValueError('transitive_dependency_changed')
                snapshot = record.get('dependency_snapshot')
                if not isinstance(snapshot, dict):
                    raise ValueError('missing_dependency_snapshot')
                if snapshot.get('candidate_id') != key:
                    raise ValueError('dependency_identity_mismatch')
                proof = assess_candidate_source_impact(snapshot, changed)
                if not proof['reusable']:
                    raise ValueError(proof['reason'])
                action, reason = 'reuse', proof['reason']
            except (ValueError, OSError, TypeError, KeyError, AttributeError) as exc:
                reason = str(exc) if isinstance(exc, ValueError) else 'missing_or_invalid_payload'
        decisions.append({'candidate_id':key,'action':action,'reason':reason,
                          'original_provenance':record if action == 'reuse' else None})
    counts = Counter(row['action'] for row in decisions)
    return {'schema_version':1,'input_snapshot_sha256':input_snapshot,'decisions':decisions,
            'counts':{k:counts[k] for k in ('reuse','rebuild','retire')},
            'unknown_count':sum(r['reason'].startswith(('unproved','unknown','missing','incomplete')) for r in decisions),
            'changed_source_labels':sorted(changed),'full_fallback':full_fallback or structural_change,
            'runtime_verified':False}



def verify_plan(plan, spec):
    """Fail closed before executing a persisted plan against changed inputs.

    Recompute the entire decision receipt, not only the snapshot identifier:
    this also catches modified actions, altered provenance, and changed payloads.
    """
    if not isinstance(plan, dict) or not isinstance(spec, dict):
        raise ValueError('invalid lifecycle plan verification inputs')
    expected = candidate_plan(**spec)
    if (not isinstance(plan.get('input_snapshot_sha256'), str)
            or plan.get('input_snapshot_sha256') != expected['input_snapshot_sha256']):
        raise ValueError('stale lifecycle plan input snapshot')
    if plan != expected:
        raise ValueError('lifecycle plan decisions or payload evidence changed')
    return {'status': 'verified', 'input_snapshot_sha256': expected['input_snapshot_sha256'],
            'counts': expected['counts']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['audit', 'plan', 'verify-plan'])
    p.add_argument('--input', type=Path)
    p.add_argument('--output', required=True, type=Path)
    a = p.parse_args()
    if a.command == 'audit':
        result = audit_baseline()
    elif a.command == 'verify-plan':
        if not a.input:
            p.error('verify-plan requires --input with plan and spec')
        payload = json.loads(a.input.read_text())
        result = verify_plan(payload['plan'], payload['spec'])
    else:
        spec = json.loads(a.input.read_text())
        result = candidate_plan(**spec)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'output':str(a.output),'sha256':digest(a.output.read_bytes()),
                      'counts':result.get('counts'), 'candidate_count':result.get('candidate_count')}))


if __name__ == '__main__':
    main()

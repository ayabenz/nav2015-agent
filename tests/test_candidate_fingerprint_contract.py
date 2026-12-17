from pathlib import Path
from inspect import signature
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "workflows"))

from inventory_utils import (  # noqa: E402
    candidate_run_policy,
    candidate_policy_requires_extension,
    compute_analysis_fingerprint,
    compute_candidate_semantic_fingerprint,
    compute_legacy_analysis_fingerprint,
)


def test_dependency_snapshot_reports_real_incomplete_reasons_without_authorizing_reuse():
    from inventory_utils import build_candidate_dependency_snapshot, assess_candidate_source_impact

    fallback = build_candidate_dependency_snapshot({}, "Codeunit 103")
    assert "missing_traversal_checkpoint" in fallback["coverage"]["incomplete_reasons"]
    assert fallback["coverage"]["static_call_graph_complete"] is False
    assert assess_candidate_source_impact(fallback, {"Codeunit103.txt"})["reusable"] is False

    partial = build_candidate_dependency_snapshot({
        "procedures": [{
            "object_node": "Codeunit 12",
            "source": {"status": "resolved", "source_label": "Codeunit12.txt"},
        }],
        "table_dependencies": [],
        "traversal_checkpoint": {"frontier": ["Codeunit 12.DoWork"]},
        "table_dependency_coverage_complete": True,
        "truncated": False,
        "unresolved_call_targets": [],
        "object_dispatch_targets": [],
    }, "Codeunit 12")
    assert partial["coverage"]["incomplete_reasons"] == ["unfinished_call_frontier"]
    assert assess_candidate_source_impact(partial, {"Unrelated.txt"})["reusable"] is False


def test_consolidated_dependency_uses_active_registry_zip_not_artifact_id():
    from publish_consolidated_candidate_manifests import dependency_metadata

    def snapshot(label):
        return {
            "schema_version": 2,
            "candidate_id": "Codeunit 12",
            "objects": ["Codeunit 12"],
            "source_labels": {"Codeunit 12": [label]},
            "call_edges": [],
            "coverage": {
                "schema_version": 3,
                "frontier_count": 0,
                "source_resolution_complete": True,
                "static_call_graph_complete": True,
            },
        }

    # Artifact ID ordering is not a trustworthy active-generation selector.
    manifests = {
        "999": {"candidate_id": "Codeunit 12", "zip_sha256": "a" * 64,
                "dependency_snapshot": snapshot("stale.txt")},
        "100": {"candidate_id": "Codeunit 12", "zip_sha256": "b" * 64,
                "dependency_snapshot": snapshot("Codeunit12.txt")},
    }
    registry = {"Codeunit 12": {"zip_sha256": "b" * 64}}
    result = dependency_metadata(manifests, registry)
    assert result["Codeunit 12"]["source_labels"] == {"Codeunit 12": ["Codeunit12.txt"]}
    assert result["Codeunit 12"]["coverage_complete"] is True

    import pytest
    with pytest.raises(ValueError, match="active ZIP digest"):
        dependency_metadata(manifests, {"Codeunit 12": {"zip_sha256": "c" * 64}})


def test_recovery_baseline_requires_same_source_archive_git_blob(monkeypatch):
    import subprocess
    from dependency_coverage_recovery import same_immutable_source_archive

    old, new = "a" * 40, "b" * 40
    monkeypatch.setattr(subprocess, "run", lambda *args, **kwargs: SimpleResult(0))
    monkeypatch.setattr(subprocess, "check_output",
                        lambda cmd, **kwargs: "same-blob-identity\n")
    assert same_immutable_source_archive(old, new)

    monkeypatch.setattr(
        subprocess, "check_output",
        lambda cmd, **kwargs: "old-blob\n" if cmd[2].startswith(old) else "new-blob\n"
    )
    assert not same_immutable_source_archive(old, new)


class SimpleResult:
    def __init__(self, returncode):
        self.returncode = returncode


def test_coverage_recovery_selects_frontier_before_unknown_and_keeps_baseline_selection_only(tmp_path, monkeypatch):
    import json
    from types import SimpleNamespace
    from dependency_coverage_recovery import select

    monkeypatch.chdir(tmp_path)
    (tmp_path / "global-analysis").mkdir()
    (tmp_path / "previous-generation").mkdir()
    fp = "f" * 64
    sha = "a" * 40
    catalog = {"candidates": [{"object": "Codeunit 103"}, {"object": "Codeunit 12"}]}
    catalog_bytes = json.dumps(catalog).encode()
    (tmp_path / "global-analysis/candidate_catalog.json").write_bytes(catalog_bytes)
    (tmp_path / "global-analysis/manifest.json").write_text(json.dumps({
        "schema_version": 3, "complete": True, "global_analysis_fingerprint": fp,
        "source_commit_sha": sha,
        "files": {"candidate_catalog.json": __import__("hashlib").sha256(catalog_bytes).hexdigest()},
    }))
    old = "b" * 64
    snapshots = {
        "Codeunit 103": {
            "candidate_id": "Codeunit 103", "coverage": {"frontier_count": None},
        },
        "Codeunit 12": {
            "candidate_id": "Codeunit 12", "coverage": {
                "frontier_count": 5, "object_dispatch_target_count": 0,
            },
        },
    }
    manifests = {}
    metadata = {}
    for index, (cid, snapshot) in enumerate(snapshots.items()):
        manifest = {"candidate_id": cid, "dependency_snapshot": snapshot}
        manifests[str(index + 1)] = manifest
        payload = json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode()
        metadata[cid] = {
            "coverage_complete": False,
            "snapshot_sha256": __import__("hashlib").sha256(payload).hexdigest(),
        }
    (tmp_path / "previous-generation/consolidated-candidate-manifest.json").write_text(
        json.dumps({
            "schema_version": 1,
            "manifests": manifests,
            "dependency_metadata": {
                "schema_version": 1,
                "source_sha": sha,
                "global_analysis_fingerprint": old,
                "candidates": metadata,
            },
        })
    )
    output = tmp_path / "output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    select(SimpleNamespace(fingerprint=fp, candidate_ids="", max_candidates=1))
    receipt = json.loads((tmp_path / "coverage-selection.json").read_text())
    assert receipt["candidate_ids"] == ["Codeunit 12"]
    assert receipt["baseline_global_analysis_fingerprint"] == old
    assert receipt["baseline_role"] == "selection_only_never_cross_analyzer_reuse_proof"


def test_semantic_fingerprint_is_independent_of_depth_and_node_policy():
    shallow_policy = candidate_run_policy(max_depth=2, max_nodes=500)
    deep_policy = candidate_run_policy(max_depth=5, max_nodes=5000)

    assert shallow_policy != deep_policy
    # Run policy is intentionally not an input to semantic identity.
    assert list(signature(compute_candidate_semantic_fingerprint).parameters) == []
    assert shallow_policy["requested_max_depth"] != deep_policy["requested_max_depth"]

    from inventory_utils import compute_candidate_trace_identity
    assert compute_candidate_trace_identity("source-a") != compute_candidate_trace_identity("source-b")


def test_legacy_fingerprint_remains_byte_for_byte_compatible():
    global_fingerprint = "b" * 64

    first = compute_legacy_analysis_fingerprint(global_fingerprint)
    second = compute_legacy_analysis_fingerprint(global_fingerprint)

    assert first == second
    assert len(first) == 64
    assert first != compute_analysis_fingerprint(global_fingerprint)


def test_run_policy_rejects_invalid_limits():
    import pytest

    with pytest.raises(ValueError, match="max_depth"):
        candidate_run_policy(max_depth=-1, max_nodes=500)

    with pytest.raises(ValueError, match="max_nodes"):
        candidate_run_policy(max_depth=2, max_nodes=0)


def test_candidate_extension_detects_depth_and_node_budget_increases():
    prior = {"requested_max_depth": 2, "max_nodes": 500}

    assert candidate_policy_requires_extension(
        prior, requested_depth=5, requested_nodes=500
    )
    assert candidate_policy_requires_extension(
        prior, requested_depth=2, requested_nodes=1000,
        prior_truncated=True,
    )
    assert not candidate_policy_requires_extension(
        prior, requested_depth=2, requested_nodes=1000,
        prior_truncated=False,
    )
    assert candidate_policy_requires_extension(
        prior, requested_depth=2, requested_nodes=1000,
        prior_truncated=None,
    )
    assert not candidate_policy_requires_extension(
        prior, requested_depth=2, requested_nodes=500
    )

    # Legacy artifacts have a known depth-2 / 500-node policy but no checkpoint.
    assert candidate_policy_requires_extension(
        {}, requested_depth=3, requested_nodes=500,
        legacy_completed_only=True,
    )
    assert not candidate_policy_requires_extension(
        {}, requested_depth=2, requested_nodes=500,
        legacy_completed_only=True,
    )


def test_candidate_planner_rejects_unbacked_reuse_ids():
    import pytest
    from plan_candidate_matrix import validate_reuse_index
    verified = {'candidate_id':'Codeunit 1', 'result_artifact_id':11,
                'manifest_artifact_id':12, 'zip_sha256':'a'*64,
                'source_compatibility_proof':None}
    validate_reuse_index({'Codeunit 1'}, {'Codeunit 1': verified})
    for changed in ({**verified, 'candidate_id':'Codeunit 2'},
                    {**verified, 'result_artifact_id':None},
                    {**verified, 'zip_sha256':'invalid'},
                    {**verified, 'source_compatibility_proof':{'candidate_id':'Codeunit 1'}}):
        with pytest.raises(ValueError):
            validate_reuse_index({'Codeunit 1'}, {'Codeunit 1':changed})
    with pytest.raises(ValueError, match='index and verified IDs disagree'):
        validate_reuse_index({'Codeunit 1'}, {})
    with pytest.raises(ValueError, match='Invalid reusable'):
        validate_reuse_index({'Codeunit 1'}, [])


def test_cross_revision_reuse_proof_is_bound_to_pinned_source():
    import pytest
    import hashlib
    import json
    from plan_candidate_matrix import validate_reuse_index
    snapshot = {'candidate_id': 'Codeunit 1'}
    digest = hashlib.sha256(json.dumps(snapshot, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    record = {'dependency_snapshot': snapshot, 'candidate_id':'Codeunit 1', 'result_artifact_id':11,
              'manifest_artifact_id':12, 'zip_sha256':'a'*64,
              'semantic_fingerprint':'semantic-v1', 'source_commit_sha':'a'*40,
              'source_compatibility_proof':{
                  'candidate_id':'Codeunit 1',
                  'schema_version':1,
                  'previous_source_commit_sha':'a'*40,
                  'dependency_snapshot_sha256':digest,
                  'proof':'unchanged_candidate_source_dependencies',
                  'semantic_fingerprint':'semantic-v1',
                  'current_source_commit_sha':'b'*40,
                  'changed_source_labels':[]}}
    validate_reuse_index({'Codeunit 1'}, {'Codeunit 1':record}, 'b'*40)
    with pytest.raises(ValueError, match='cross-revision'):
        validate_reuse_index({'Codeunit 1'}, {'Codeunit 1':record}, 'c'*40)


def test_candidate_reuse_rejects_unlisted_index_records():
    import pytest
    from plan_candidate_matrix import validate_reuse_index
    with pytest.raises(ValueError, match='index and verified IDs disagree'):
        validate_reuse_index(set(), {'Page 1': {'candidate_id': 'Page 1'}})


def test_cross_revision_reuse_rejects_incomplete_dependency_evidence():
    import pytest
    import hashlib
    import json
    snapshot = {'candidate_id': 'Page 1'}
    digest = hashlib.sha256(json.dumps(snapshot, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    from plan_candidate_matrix import validate_reuse_index
    proof = {'schema_version': 1, 'candidate_id': 'Page 1',
             'previous_source_commit_sha': 'a' * 40,
             'current_source_commit_sha': 'b' * 40,
             'dependency_snapshot_sha256': digest,
             'semantic_fingerprint': 'semantic',
             'changed_source_labels': [],
             'proof': 'unchanged_candidate_source_dependencies'}
    record = {'dependency_snapshot': snapshot, 'candidate_id': 'Page 1', 'result_artifact_id': 11,
              'manifest_artifact_id': 12, 'zip_sha256': 'd' * 64,
              'semantic_fingerprint': 'semantic', 'source_commit_sha': 'a' * 40, 'source_compatibility_proof': proof}
    validate_reuse_index({'Page 1'}, {'Page 1': record}, 'b' * 40)
    for missing in ('schema_version', 'previous_source_commit_sha',
                    'dependency_snapshot_sha256'):
        broken = {**record, 'source_compatibility_proof': {
            k: v for k, v in proof.items() if k != missing}}
        with pytest.raises(ValueError, match='cross-revision'):
            validate_reuse_index({'Page 1'}, {'Page 1': broken}, 'b' * 40)


def test_cross_revision_reuse_rejects_tampered_dependency_snapshot():
    import hashlib
    import json
    import pytest
    from plan_candidate_matrix import validate_reuse_index
    snapshot = {'candidate_id': 'Page 1', 'objects': ['Page 1']}
    digest = hashlib.sha256(json.dumps(snapshot, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    record = {'candidate_id': 'Page 1', 'result_artifact_id': 11,
              'manifest_artifact_id': 12, 'zip_sha256': 'd' * 64,
              'semantic_fingerprint': 'semantic', 'dependency_snapshot': snapshot,
              'source_commit_sha': 'a' * 40, 'source_compatibility_proof': {
                  'schema_version': 1, 'candidate_id': 'Page 1',
                  'previous_source_commit_sha': 'a' * 40,
                  'current_source_commit_sha': 'b' * 40,
                  'dependency_snapshot_sha256': digest,
                  'semantic_fingerprint': 'semantic', 'changed_source_labels': [],
                  'proof': 'unchanged_candidate_source_dependencies'}}
    validate_reuse_index({'Page 1'}, {'Page 1': record}, 'b' * 40)
    tampered = {**record, 'dependency_snapshot': {'candidate_id': 'Page 1', 'objects': ['Page 2']}}
    with pytest.raises(ValueError, match='cross-revision'):
        validate_reuse_index({'Page 1'}, {'Page 1': tampered}, 'b' * 40)


def test_manifest_history_selection_preserves_older_fallback_and_bounds():
    from validate_reusable_manifests import select_manifest_history
    artifacts = [
        {'name': 'candidate-manifest-Page_1', 'id': i}
        for i in (5, 4, 3, 2, 1)
    ] + [{'name': 'candidate-manifest-Page_2', 'id': 9},
         {'name': 'candidate-result-Page_1', 'id': 10}]
    selected = select_manifest_history(artifacts, {'Page_1': 'Page 1', 'Page_2': 'Page 2'}, 3)
    assert [a['id'] for a in selected] == [5, 4, 3, 9]
    assert [a['id'] for a in select_manifest_history(artifacts, {'Page_1': 'Page 1'}, 1)] == [5]
    import pytest
    with pytest.raises(ValueError, match='positive'):
        select_manifest_history(artifacts, {'Page_1': 'Page 1'}, 0)


def test_manifest_history_retries_rejected_newer_until_verified():
    from validate_reusable_manifests import should_validate_manifest
    assert should_validate_manifest('Page 1', {})
    assert should_validate_manifest('Page 1', {'Page 2': {'candidate_id': 'Page 2'}})
    assert not should_validate_manifest('Page 1', {'Page 1': {'candidate_id': 'Page 1'}})
    assert not should_validate_manifest(None, {})


def test_manifest_history_limit_rejects_invalid_configuration():
    import pytest
    from validate_reusable_manifests import manifest_history_limit
    assert manifest_history_limit('1') == 1
    assert manifest_history_limit('3') == 3
    assert manifest_history_limit('5') == 5
    for invalid in ('0', '6', '-1', 'abc', '', None):
        with pytest.raises(ValueError, match='MANIFEST_HISTORY_PER_CANDIDATE'):
            manifest_history_limit(invalid)


def test_discovery_receipt_contract_is_emitted_and_uploaded():
    validator = (ROOT / 'scripts/workflows/validate_reusable_manifests.py').read_text()
    workflow = (ROOT / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text()
    for field in ('selected_manifest_count', 'checked_manifest_count',
                  'rejected_manifest_count', 'validated_candidate_count',
                  'manifest_history_per_candidate', 'rejections'):
        assert f'"{field}"' in validator
    assert 'Path("candidate-discovery-receipt.json").write_text(' in validator
    assert 'name: candidate-discovery-receipt-${{ github.run_id }}' in workflow
    assert 'path: candidate-discovery-receipt.json' in workflow
    assert 'retention-days: 30' in workflow


def test_discovery_receipt_accounting_rejects_inconsistent_evidence():
    import pytest
    from validate_reusable_manifests import build_discovery_receipt
    selected = [{'id': 1}, {'id': 2}, {'id': 3}]
    rejected = [{'candidate_id': 'Page 1', 'reason': 'invalid'}]
    receipt = build_discovery_receipt(selected, 2, 1, {'Page 2': {}},
                                      {'Page 1', 'Page 2'}, 3, rejected)
    assert receipt['checked_manifest_count'] == 2
    assert receipt['validated_candidates'] == ['Page 2']
    with pytest.raises(ValueError, match='counts'):
        build_discovery_receipt(selected, 3, 1, {'Page 2': {}},
                                {'Page 1', 'Page 2'}, 3, rejected)
    with pytest.raises(ValueError, match='counts'):
        build_discovery_receipt(selected, 2, 1, {'Page 2': {}},
                                {'Page 1', 'Page 2'}, 3, [])


def test_discovery_receipt_counts_rejected_newer_and_accepted_older():
    from validate_reusable_manifests import build_discovery_receipt
    receipt = build_discovery_receipt(
        [{'id': 12}, {'id': 11}], 2, 1,
        {'Page 1': {'manifest_artifact_id': 11}}, {'Page 1'}, 3,
        [{'candidate_id': 'Page 1', 'manifest_artifact_id': 12,
          'reason_type': 'ValueError', 'reason': 'incompatible'}],
    )
    assert receipt['checked_manifest_count'] == 2
    assert receipt['rejected_manifest_count'] == 1
    assert receipt['validated_candidate_count'] == 1
    assert receipt['requested_candidate_count'] == 1


def test_reuse_validator_checks_catalog_identity_before_artifact_download():
    import inspect
    import validate_reusable_manifests
    source = inspect.getsource(validate_reusable_manifests.main)
    assert 'validate_candidate_catalog(candidates)' in source
    assert source.index('validate_candidate_catalog(candidates)') < source.index('download_artifacts_parallel(')


def test_reuse_scan_rejects_unknown_requested_candidate_before_artifact_lookup():
    import inspect
    import validate_reusable_manifests
    source = inspect.getsource(validate_reusable_manifests.main)
    assert 'requested.issubset(catalog_ids)' in source
    assert source.index('requested.issubset(catalog_ids)') < source.index('existing_candidate_artifacts.json')


def test_lazy_manifest_history_downloads_only_unresolved_candidates():
    from validate_reusable_manifests import manifest_history_batch
    histories = {
        "Page 1": [{"id": 11}, {"id": 12}, {"id": 13}],
        "Page 2": [{"id": 21}, {"id": 22}, {"id": 23}],
        "Page 3": [{"id": 31}],
    }
    assert [a["id"] for a in manifest_history_batch(histories, {}, 0)] == [11, 21, 31]
    # Page 1 and Page 3 validated in round 0; Page 2's latest is rejected.
    validated = {"Page 1": {}, "Page 3": {}}
    assert [a["id"] for a in manifest_history_batch(histories, validated, 1)] == [22]
    assert [a["id"] for a in manifest_history_batch(histories, {**validated, "Page 2": {}}, 2)] == []
    assert [a["id"] for a in manifest_history_batch(histories, validated, 2)] == [23]
    import pytest
    with pytest.raises(ValueError, match="depth"):
        manifest_history_batch(histories, {}, -1)


def test_lazy_manifest_discovery_receipt_reports_avoided_downloads():
    validator = (ROOT / "scripts/workflows/validate_reusable_manifests.py").read_text()
    assert 'manifest_history_batch(history_by_candidate, valid, history_depth)' in validator
    assert 'receipt["download_requested_manifest_count"] = downloaded_manifest_count' in validator
    assert 'receipt["avoided_historical_download_count"] = len(newest_manifests) - downloaded_manifest_count' in validator


def test_manifest_discovery_receipt_records_elapsed_and_round_timings():
    validator = (ROOT / "scripts/workflows/validate_reusable_manifests.py").read_text()
    assert 'discovery_started_at = time.monotonic()' in validator
    assert 'round_started_at = time.monotonic()' in validator
    assert 'receipt["discovery_elapsed_seconds"]' in validator
    assert 'receipt["history_download_rounds"]' in validator
    assert '"download_seconds": round(time.monotonic() - round_started_at, 3)' in validator


def test_manifest_discovery_routes_changed_revision_to_cross_revision_proof():
    import pytest
    from validate_reusable_manifests import require_exact_source_or_cross_revision_proof

    fingerprint = "f" * 64
    original = "a" * 40
    current = "b" * 40
    manifest = {"global_analysis_fingerprint": fingerprint, "source_commit_sha": original}

    assert require_exact_source_or_cross_revision_proof(manifest, fingerprint, original)
    assert not require_exact_source_or_cross_revision_proof(manifest, fingerprint, current)
    assert not require_exact_source_or_cross_revision_proof(
        manifest, "e" * 64, current
    )


def test_identical_source_cross_revision_allows_incomplete_trace(monkeypatch):
    import pytest
    import validate_reusable_manifests as validator
    old, new = 'a'*40, 'b'*40
    hashes = {'codeunit/Codeunit1.txt': 'c'*64}
    monkeypatch.setattr(validator, '_source_hashes_for_commit', lambda sha, cache: hashes)
    manifest = {'candidate_id': 'Codeunit 1', 'source_commit_sha': old,
                'semantic_fingerprint_contract_version': 2, 'semantic_fingerprint': 'semantic',
                'global_analysis_fingerprint': 'd'*64, 'analysis_fingerprint': 'e'*64,
                'dependency_snapshot': {'schema_version': 2, 'candidate_id': 'Codeunit 1',
                                        'coverage': {'frontier_count': 1}}}
    proof = validator._cross_revision_proof(manifest, 'Codeunit 1', new, hashes, {}, 'semantic')
    assert proof['source_equivalence'] == 'all_archive_members_identical'
    assert proof['changed_source_labels'] == []
    with pytest.raises(ValueError, match='incomplete_dependency_coverage'):
        validator._cross_revision_proof(manifest, 'Codeunit 1', new,
                                        {'codeunit/Codeunit1.txt': 'f'*64}, {}, 'semantic')
    with pytest.raises(ValueError, match='semantic fingerprint'):
        validator._cross_revision_proof(manifest, 'Codeunit 1', new, hashes, {}, 'different')

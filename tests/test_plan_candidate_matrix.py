from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

from scripts.workflows.inventory_utils import compute_analysis_fingerprint, compute_candidate_semantic_fingerprint


def test_plan_candidate_matrix_accepts_zero_pending_candidates(tmp_path: Path):
    repository = Path(__file__).resolve().parents[1]
    work = tmp_path

    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    subprocess.run(
        ["git", "config", "user.email", "nav-agent-tests@example.invalid"],
        cwd=work,
        check=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "NAV Agent Tests"],
        cwd=work,
        check=True,
    )
    (work / "source.txt").write_text("fixture\n")
    subprocess.run(["git", "add", "source.txt"], cwd=work, check=True)
    subprocess.run(
        ["git", "commit", "-qm", "fixture source"],
        cwd=work,
        check=True,
    )
    source_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=work, text=True
    ).strip()

    fingerprint = "a" * 64
    global_dir = work / "global-analysis"
    global_dir.mkdir()
    required_files = (
        "candidate_catalog.json",
        "call_graph_index.json",
        "entrypoints.json",
        "entrypoint_bodies.json",
        "entrypoint_call_mapping.json",
        "extended_entrypoints.json",
        "invocation_graph.json",
        "invocation_coverage.json",
        "object_entrypoint_coverage.json",
        "entrypoint_traces.json",
    )
    file_hashes = {}
    for name in required_files:
        payload = (
            json.dumps({"candidates": [{"object": "Page 1"}]})
            if name == "candidate_catalog.json"
            else "{}"
        )
        (global_dir / name).write_text(payload)
        file_hashes[name] = hashlib.sha256(payload.encode()).hexdigest()

    (global_dir / "manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 3,
                "complete": True,
                "source_fingerprint": fingerprint,
                "source_commit_sha": source_sha,
                "files": file_hashes,
            }
        )
    )

    candidate_dir = work / "reports/datascrip/business_process/candidates"
    candidate_dir.mkdir(parents=True)
    (candidate_dir / "Page_1.md").write_text("Already completed candidate\n")
    state = {
        "global_analysis_fingerprint": fingerprint,
        "candidates": {
            "Page 1": {
                "status": "completed",
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": compute_analysis_fingerprint(fingerprint),
            }
        },
    }
    state_path = work / "reports/datascrip/business_process/candidate_manifest.json"
    state_path.write_text(json.dumps(state))

    (work / "validated_candidate_artifact_ids.json").write_text(json.dumps(["Page 1"]))
    (work / "validated_candidate_artifacts.json").write_text(json.dumps({
        "Page 1": {
            "candidate_id": "Page 1",
            "manifest_artifact_id": 101,
            "result_artifact_id": 102,
            "zip_sha256": "b" * 64,
            "source_compatibility_proof": None,
            "source_commit_sha": source_sha,
            "run_policy": {"requested_max_depth": 2, "max_nodes": 500},
        }
    }))
    output_path = work / "github-output.txt"
    env = os.environ.copy()
    env.update(
        {
            "EXPECTED_GLOBAL_FINGERPRINT": fingerprint,
            "SKIP_COMPLETED_CANDIDATE": "true",
            "MAX_CANDIDATE_PER_SHARD": "25",
            "REQUESTED_CANDIDATE_IDS": "",
            "GITHUB_OUTPUT": str(output_path),
        }
    )
    result = subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/plan_candidate_matrix.py")],
        cwd=work,
        env=env,
        text=True,
        capture_output=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    outputs = dict(
        line.split("=", 1) for line in output_path.read_text().splitlines()
    )
    assert json.loads(outputs["matrix"]) == {"include": []}
    assert outputs["candidate_count"] == "1"
    assert outputs["pending_count"] == "0"
    assert outputs["source_sha"] == source_sha
    assert "No pending candidates" in result.stdout
    receipt = json.loads((work / "candidate-lifecycle-plan.json").read_text())
    assert receipt["counts"] == {"reuse": 1, "rebuild": 0, "retire": 0}
    assert receipt["source_commit_sha"] == source_sha
    assert receipt["catalog_sha256"] == file_hashes["candidate_catalog.json"]
    assert receipt["decisions"][0]["candidate_id"] == "Page 1"
    assert receipt["payload_verification"] == "required_before_aggregation"
    snapshot = receipt["input_snapshot"]
    assert snapshot["source_commit_sha"] == source_sha
    assert snapshot["catalog_sha256"] == file_hashes["candidate_catalog.json"]
    assert snapshot["selected_candidate_ids"] == ["Page 1"]
    assert snapshot["skip_completed"] is True
    assert receipt["input_snapshot_sha256"] == hashlib.sha256(
        json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def test_plan_candidate_matrix_rebuilds_when_reuse_index_is_empty(tmp_path: Path):
    repository = Path(__file__).resolve().parents[1]
    work = tmp_path

    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    subprocess.run(
        ["git", "config", "user.email", "nav-agent-tests@example.invalid"],
        cwd=work,
        check=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "NAV Agent Tests"],
        cwd=work,
        check=True,
    )
    (work / "source.txt").write_text("fixture\n")
    subprocess.run(["git", "add", "source.txt"], cwd=work, check=True)
    subprocess.run(
        ["git", "commit", "-qm", "fixture source"],
        cwd=work,
        check=True,
    )
    source_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=work, text=True
    ).strip()

    fingerprint = "a" * 64
    global_dir = work / "global-analysis"
    global_dir.mkdir()
    required_files = (
        "candidate_catalog.json",
        "call_graph_index.json",
        "entrypoints.json",
        "entrypoint_bodies.json",
        "entrypoint_call_mapping.json",
        "extended_entrypoints.json",
        "invocation_graph.json",
        "invocation_coverage.json",
        "object_entrypoint_coverage.json",
        "entrypoint_traces.json",
    )
    file_hashes = {}
    for name in required_files:
        payload = (
            json.dumps({"candidates": [{"object": "Page 1"}]})
            if name == "candidate_catalog.json"
            else "{}"
        )
        (global_dir / name).write_text(payload)
        file_hashes[name] = hashlib.sha256(payload.encode()).hexdigest()

    (global_dir / "manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 3,
                "complete": True,
                "source_fingerprint": fingerprint,
                "source_commit_sha": source_sha,
                "files": file_hashes,
            }
        )
    )

    candidate_dir = work / "reports/datascrip/business_process/candidates"
    candidate_dir.mkdir(parents=True)
    (candidate_dir / "Page_1.md").write_text("Already completed candidate\n")
    state = {
        "global_analysis_fingerprint": fingerprint,
        "candidates": {
            "Page 1": {
                "status": "completed",
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": compute_analysis_fingerprint(fingerprint),
            }
        },
    }
    state_path = work / "reports/datascrip/business_process/candidate_manifest.json"
    state_path.write_text(json.dumps(state))

    (work / "validated_candidate_artifact_ids.json").write_text(json.dumps([]))
    (work / "validated_candidate_artifacts.json").write_text("{}")
    output_path = work / "github-output.txt"
    env = os.environ.copy()
    env.update(
        {
            "EXPECTED_GLOBAL_FINGERPRINT": fingerprint,
            "SKIP_COMPLETED_CANDIDATE": "true",
            "MAX_CANDIDATE_PER_SHARD": "25",
            "REQUESTED_CANDIDATE_IDS": "",
            "GITHUB_OUTPUT": str(output_path),
        }
    )
    result = subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/plan_candidate_matrix.py")],
        cwd=work,
        env=env,
        text=True,
        capture_output=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    outputs = dict(
        line.split("=", 1) for line in output_path.read_text().splitlines()
    )
    assert len(json.loads(outputs["matrix"])["include"]) == 1
    assert outputs["candidate_count"] == "1"
    assert outputs["pending_count"] == "1"
    assert outputs["source_sha"] == source_sha
    assert "Pending candidates scheduled: 1" in result.stdout
    receipt = json.loads((work / "candidate-lifecycle-plan.json").read_text())
    assert receipt["counts"] == {"reuse": 0, "rebuild": 1, "retire": 0}
    assert receipt["source_commit_sha"] == source_sha
    assert receipt["catalog_sha256"] == file_hashes["candidate_catalog.json"]
    assert receipt["decisions"][0]["candidate_id"] == "Page 1"
    assert receipt["payload_verification"] == "required_before_aggregation"
    assert receipt["decisions"][0]["action"] == "rebuild"
    # A changed reuse decision must produce a different pinned planning snapshot.
    assert receipt["input_snapshot_sha256"] != hashlib.sha256(
        json.dumps({
            **receipt["input_snapshot"],
            "validated_reuse_index_sha256": "0" * 64,
        }, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def test_plan_candidate_matrix_selective_rebuild_mixed_verified_artifacts(tmp_path: Path):
    repository = Path(__file__).resolve().parents[1]
    work = tmp_path

    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    subprocess.run(
        ["git", "config", "user.email", "nav-agent-tests@example.invalid"],
        cwd=work,
        check=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "NAV Agent Tests"],
        cwd=work,
        check=True,
    )
    (work / "source.txt").write_text("fixture\n")
    subprocess.run(["git", "add", "source.txt"], cwd=work, check=True)
    subprocess.run(
        ["git", "commit", "-qm", "fixture source"],
        cwd=work,
        check=True,
    )
    source_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=work, text=True
    ).strip()

    fingerprint = "a" * 64
    global_dir = work / "global-analysis"
    global_dir.mkdir()
    required_files = (
        "candidate_catalog.json",
        "call_graph_index.json",
        "entrypoints.json",
        "entrypoint_bodies.json",
        "entrypoint_call_mapping.json",
        "extended_entrypoints.json",
        "invocation_graph.json",
        "invocation_coverage.json",
        "object_entrypoint_coverage.json",
        "entrypoint_traces.json",
    )
    file_hashes = {}
    for name in required_files:
        payload = (
            json.dumps({"candidates": [{"object": "Page 1"}, {"object": "Page 2"}]})
            if name == "candidate_catalog.json"
            else "{}"
        )
        (global_dir / name).write_text(payload)
        file_hashes[name] = hashlib.sha256(payload.encode()).hexdigest()

    (global_dir / "manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 3,
                "complete": True,
                "source_fingerprint": fingerprint,
                "source_commit_sha": source_sha,
                "files": file_hashes,
            }
        )
    )

    candidate_dir = work / "reports/datascrip/business_process/candidates"
    candidate_dir.mkdir(parents=True)
    (candidate_dir / "Page_1.md").write_text("Already completed candidate\n")
    state = {
        "global_analysis_fingerprint": fingerprint,
        "candidates": {
            "Page 1": {
                "status": "completed",
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": compute_analysis_fingerprint(fingerprint),
            }
        },
    }
    state_path = work / "reports/datascrip/business_process/candidate_manifest.json"
    state_path.write_text(json.dumps(state))

    (work / "validated_candidate_artifact_ids.json").write_text(json.dumps(["Page 1"]))
    (work / "validated_candidate_artifacts.json").write_text(json.dumps({
        "Page 1": {
            "candidate_id": "Page 1",
            "manifest_artifact_id": 101,
            "result_artifact_id": 102,
            "zip_sha256": "b" * 64,
            "source_compatibility_proof": None,
            "source_commit_sha": source_sha,
            "run_policy": {"requested_max_depth": 2, "max_nodes": 500},
        }
    }))
    output_path = work / "github-output.txt"
    env = os.environ.copy()
    env.update(
        {
            "EXPECTED_GLOBAL_FINGERPRINT": fingerprint,
            "SKIP_COMPLETED_CANDIDATE": "true",
            "MAX_CANDIDATE_PER_SHARD": "25",
            "REQUESTED_CANDIDATE_IDS": "",
            "GITHUB_OUTPUT": str(output_path),
        }
    )
    result = subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/plan_candidate_matrix.py")],
        cwd=work,
        env=env,
        text=True,
        capture_output=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    outputs = dict(
        line.split("=", 1) for line in output_path.read_text().splitlines()
    )
    shards = json.loads(outputs["matrix"])["include"]
    assert len(shards) == 1
    assert shards[0]["shard_candidate_count"] == 1
    assert [item["candidate_id"] for item in shards[0]["candidates"]] == ["Page 2"]
    assert json.loads(outputs["pending_candidate_ids"]) == ["Page 2"]
    assert outputs["candidate_count"] == "2"
    assert outputs["pending_count"] == "1"
    assert outputs["source_sha"] == source_sha
    assert "Pending candidates scheduled: 1" in result.stdout
    receipt = json.loads((work / "candidate-lifecycle-plan.json").read_text())
    assert receipt["counts"] == {"reuse": 1, "rebuild": 1, "retire": 0}
    assert receipt["source_commit_sha"] == source_sha
    assert receipt["catalog_sha256"] == file_hashes["candidate_catalog.json"]
    assert receipt["decisions"][0]["candidate_id"] == "Page 1"
    assert receipt["payload_verification"] == "required_before_aggregation"
    assert {d["candidate_id"]: d["action"] for d in receipt["decisions"]} == {"Page 1": "reuse", "Page 2": "rebuild"}

    # Compare the selective plan with a full fallback using the same source/catalog.
    # Both paths must cover precisely the same candidate universe.
    (work / "validated_candidate_artifact_ids.json").write_text("[]")
    (work / "validated_candidate_artifacts.json").write_text("{}")
    fallback_output = work / "github-output-full.txt"
    env["GITHUB_OUTPUT"] = str(fallback_output)
    fallback = subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/plan_candidate_matrix.py")],
        cwd=work, env=env, text=True, capture_output=True,
    )
    assert fallback.returncode == 0, fallback.stdout + fallback.stderr
    fallback_outputs = dict(line.split("=", 1) for line in fallback_output.read_text().splitlines())
    full_ids = {
        item["candidate_id"]
        for shard in json.loads(fallback_outputs["matrix"])["include"]
        for item in shard["candidates"]
    }
    selective_reused = {d["candidate_id"] for d in receipt["decisions"] if d["action"] == "reuse"}
    selective_rebuilt = {d["candidate_id"] for d in receipt["decisions"] if d["action"] == "rebuild"}
    assert full_ids == selective_reused | selective_rebuilt == {"Page 1", "Page 2"}
    assert selective_reused.isdisjoint(selective_rebuilt)
    assert fallback_outputs["pending_count"] == "2"
    full_receipt = json.loads((work / "candidate-lifecycle-plan.json").read_text())
    assert full_receipt["counts"] == {"reuse": 0, "rebuild": 2, "retire": 0}
    assert full_receipt["catalog_sha256"] == receipt["catalog_sha256"]
    assert full_receipt["source_commit_sha"] == receipt["source_commit_sha"]


def test_lifecycle_plan_reconciliation_accepts_selective_and_zero_work():
    from plan_candidate_matrix import validate_lifecycle_decisions
    decisions = [
        {'candidate_id': 'Page 1', 'action': 'reuse'},
        {'candidate_id': 'Page 2', 'action': 'rebuild'},
        {'candidate_id': 'Page 3', 'action': 'retire'},
    ]
    validate_lifecycle_decisions(decisions, ['Page 1', 'Page 2'], ['Page 3'], 1, 1)
    validate_lifecycle_decisions([{'candidate_id': 'Page 1', 'action': 'reuse'}],
                                 ['Page 1'], [], 1, 0)
    validate_lifecycle_decisions([{'candidate_id': 'Page 1', 'action': 'rebuild'}],
                                 ['Page 1'], [], 0, 1)


def test_lifecycle_plan_reconciliation_rejects_missing_duplicate_or_wrong_counts():
    import pytest
    from plan_candidate_matrix import validate_lifecycle_decisions
    cases = [
        ([{'candidate_id': 'Page 1', 'action': 'reuse'}], ['Page 1', 'Page 2'], [], 1, 0),
        ([{'candidate_id': 'Page 1', 'action': 'reuse'}], ['Page 1'], [], 0, 1),
        ([{'candidate_id': 'Page 1', 'action': 'reuse'},
          {'candidate_id': 'Page 1', 'action': 'rebuild'}], ['Page 1'], [], 1, 1),
        ([{'candidate_id': 'Page 1', 'action': 'unknown'}], ['Page 1'], [], 0, 1),
        ([{'candidate_id': 'Page 1', 'action': 'retire'}], ['Page 1'], [], 0, 0),
    ]
    for decisions, selected, retired, reuse, rebuild in cases:
        with pytest.raises(ValueError, match='lifecycle plan'):
            validate_lifecycle_decisions(decisions, selected, retired, reuse, rebuild)


def test_lifecycle_plan_reconciliation_rejects_overlapping_or_malformed_selection():
    import pytest
    from plan_candidate_matrix import validate_lifecycle_decisions
    for decisions, selected, retired in [
        ([None], ['Page 1'], []),
        ([{'candidate_id': 'Page 1', 'action': 'reuse'}], ['Page 1', 'Page 1'], []),
        ([{'candidate_id': 'Page 1', 'action': 'reuse'},
          {'candidate_id': 'Page 2', 'action': 'retire'}], ['Page 1', 'Page 2'], ['Page 2']),
        ([{'candidate_id': 'Page 1', 'action': 'reuse'},
          {'candidate_id': '', 'action': 'retire'}], ['Page 1'], ['']),
    ]:
        with pytest.raises(ValueError, match='Candidate lifecycle plan'):
            validate_lifecycle_decisions(decisions, selected, retired, 1, 0)


def test_candidate_catalog_rejects_duplicate_ids_and_slug_collisions():
    import pytest
    from plan_candidate_matrix import validate_candidate_catalog
    assert validate_candidate_catalog([{'object': 'Page 1'}, {'object': 'Page 2'}]) == ['Page 1', 'Page 2']
    for catalog in ([], [{}], [None], [{'object': ''}],
                    [{'object': 'Page 1'}, {'object': 'Page 1'}],
                    [{'object': 'Page 1'}, {'object': 'Page_1'}],
                    [{'object': 'Page 1'}, {'object': 'page 1'}]):
        with pytest.raises(ValueError, match='Candidate catalog'):
            validate_candidate_catalog(catalog)


def test_candidate_sharding_rejects_matrix_over_256_before_allocation():
    import pytest
    from plan_candidate_matrix import balanced_candidate_groups
    with pytest.raises(ValueError, match="256 GitHub Actions matrix shards"):
        balanced_candidate_groups(list(range(257)), max_per_shard=1)
    assert len(balanced_candidate_groups(list(range(256)), max_per_shard=1)) == 256


def test_checkpoint_eligibility_rejects_boolean_or_negative_counters():
    import inspect
    import plan_candidate_matrix
    source = inspect.getsource(plan_candidate_matrix.main)
    assert 'type(validated.get("completed_depth")) is int' in source
    assert 'validated["completed_depth"] >= -1' in source
    assert 'type(validated.get("visited_node_count")) is int' in source
    assert 'validated["visited_node_count"] >= 0' in source


def test_planner_checks_candidate_state_shape_before_reuse():
    import inspect
    import plan_candidate_matrix
    source = inspect.getsource(plan_candidate_matrix.main)
    assert 'not isinstance(state, dict)' in source
    assert 'not isinstance(state.get("candidates", {}), dict)' in source
    assert source.index('not isinstance(state, dict)') < source.index('records = state.get("candidates"')


def test_planner_rejects_non_object_per_candidate_state():
    import inspect
    import plan_candidate_matrix
    source = inspect.getsource(plan_candidate_matrix.main)
    assert 'if not isinstance(record, dict):' in source
    assert source.index('if not isinstance(record, dict):') < source.index('record.get("status")')


def test_planner_validates_reuse_policy_before_depth_extension():
    import inspect
    import plan_candidate_matrix
    source = inspect.getsource(plan_candidate_matrix.main)
    assert 'if not isinstance(prior_policy, dict):' in source
    assert source.index('if not isinstance(prior_policy, dict):') < source.index('prior_depth = prior_policy.get(')

def test_plan_candidate_matrix_resumes_valid_depth_extension(tmp_path: Path):
    repository = Path(__file__).resolve().parents[1]
    work = tmp_path

    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    subprocess.run(
        ["git", "config", "user.email", "nav-agent-tests@example.invalid"],
        cwd=work,
        check=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "NAV Agent Tests"],
        cwd=work,
        check=True,
    )
    (work / "source.txt").write_text("fixture\n")
    subprocess.run(["git", "add", "source.txt"], cwd=work, check=True)
    subprocess.run(
        ["git", "commit", "-qm", "fixture source"],
        cwd=work,
        check=True,
    )
    source_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=work, text=True
    ).strip()

    fingerprint = "a" * 64
    global_dir = work / "global-analysis"
    global_dir.mkdir()
    required_files = (
        "candidate_catalog.json",
        "call_graph_index.json",
        "entrypoints.json",
        "entrypoint_bodies.json",
        "entrypoint_call_mapping.json",
        "extended_entrypoints.json",
        "invocation_graph.json",
        "invocation_coverage.json",
        "object_entrypoint_coverage.json",
        "entrypoint_traces.json",
    )
    file_hashes = {}
    for name in required_files:
        payload = (
            json.dumps({"candidates": [{"object": "Page 1"}, {"object": "Page 2"}]})
            if name == "candidate_catalog.json"
            else "{}"
        )
        (global_dir / name).write_text(payload)
        file_hashes[name] = hashlib.sha256(payload.encode()).hexdigest()

    (global_dir / "manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 3,
                "complete": True,
                "source_fingerprint": fingerprint,
                "source_commit_sha": source_sha,
                "files": file_hashes,
            }
        )
    )

    candidate_dir = work / "reports/datascrip/business_process/candidates"
    candidate_dir.mkdir(parents=True)
    (candidate_dir / "Page_1.md").write_text("Already completed candidate\n")
    state = {
        "global_analysis_fingerprint": fingerprint,
        "candidates": {
            "Page 1": {
                "status": "completed",
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": compute_analysis_fingerprint(fingerprint),
            }
        },
    }
    state_path = work / "reports/datascrip/business_process/candidate_manifest.json"
    state_path.write_text(json.dumps(state))

    (work / "validated_candidate_artifact_ids.json").write_text(json.dumps(["Page 1"]))
    (work / "validated_candidate_artifacts.json").write_text(json.dumps({
        "Page 1": {
            "candidate_id": "Page 1",
            "manifest_artifact_id": 101,
            "result_artifact_id": 102,
            "zip_sha256": "b" * 64,
            "source_compatibility_proof": None,
            "source_commit_sha": source_sha,
            "run_policy": {"requested_max_depth": 2, "max_nodes": 500},
            "checkpoint_schema_version": 1,
            "checkpoint_file": "checkpoints/Page_1.json",
            "semantic_fingerprint": compute_candidate_semantic_fingerprint(),
            "completed_depth": 2,
            "visited_node_count": 400,
        }
    }))
    output_path = work / "github-output.txt"
    env = os.environ.copy()
    env.update(
        {
            "EXPECTED_GLOBAL_FINGERPRINT": fingerprint,
            "SKIP_COMPLETED_CANDIDATE": "true",
            "CANDIDATE_MAX_NODES": "1000",
            "MAX_CANDIDATE_PER_SHARD": "25",
            "REQUESTED_CANDIDATE_IDS": "",
            "GITHUB_OUTPUT": str(output_path),
        }
    )
    result = subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/plan_candidate_matrix.py")],
        cwd=work,
        env=env,
        text=True,
        capture_output=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    outputs = dict(
        line.split("=", 1) for line in output_path.read_text().splitlines()
    )
    shards = json.loads(outputs["matrix"])["include"]
    assert outputs["pending_count"] == "2"
    scheduled = [item for shard in shards for item in shard["candidates"]]
    assert {item["candidate_id"] for item in scheduled} == {"Page 1", "Page 2"}
    assert next(item for item in scheduled if item["candidate_id"] == "Page 1")["resume_checkpoint"] is True
    receipt = json.loads((work / "candidate-lifecycle-plan.json").read_text())
    assert receipt["counts"] == {"reuse": 0, "rebuild": 2, "retire": 0}
    assert next(item for item in receipt["decisions"] if item["candidate_id"] == "Page 1")["reason"] == "trace_budget_extension"



def test_plan_candidate_matrix_rebuilds_without_resuming_invalid_checkpoint(tmp_path: Path):
    repository = Path(__file__).resolve().parents[1]
    work = tmp_path

    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    subprocess.run(
        ["git", "config", "user.email", "nav-agent-tests@example.invalid"],
        cwd=work,
        check=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "NAV Agent Tests"],
        cwd=work,
        check=True,
    )
    (work / "source.txt").write_text("fixture\n")
    subprocess.run(["git", "add", "source.txt"], cwd=work, check=True)
    subprocess.run(
        ["git", "commit", "-qm", "fixture source"],
        cwd=work,
        check=True,
    )
    source_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=work, text=True
    ).strip()

    fingerprint = "a" * 64
    global_dir = work / "global-analysis"
    global_dir.mkdir()
    required_files = (
        "candidate_catalog.json",
        "call_graph_index.json",
        "entrypoints.json",
        "entrypoint_bodies.json",
        "entrypoint_call_mapping.json",
        "extended_entrypoints.json",
        "invocation_graph.json",
        "invocation_coverage.json",
        "object_entrypoint_coverage.json",
        "entrypoint_traces.json",
    )
    file_hashes = {}
    for name in required_files:
        payload = (
            json.dumps({"candidates": [{"object": "Page 1"}, {"object": "Page 2"}]})
            if name == "candidate_catalog.json"
            else "{}"
        )
        (global_dir / name).write_text(payload)
        file_hashes[name] = hashlib.sha256(payload.encode()).hexdigest()

    (global_dir / "manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 3,
                "complete": True,
                "source_fingerprint": fingerprint,
                "source_commit_sha": source_sha,
                "files": file_hashes,
            }
        )
    )

    candidate_dir = work / "reports/datascrip/business_process/candidates"
    candidate_dir.mkdir(parents=True)
    (candidate_dir / "Page_1.md").write_text("Already completed candidate\n")
    state = {
        "global_analysis_fingerprint": fingerprint,
        "candidates": {
            "Page 1": {
                "status": "completed",
                "global_analysis_fingerprint": fingerprint,
                "analysis_fingerprint": compute_analysis_fingerprint(fingerprint),
            }
        },
    }
    state_path = work / "reports/datascrip/business_process/candidate_manifest.json"
    state_path.write_text(json.dumps(state))

    (work / "validated_candidate_artifact_ids.json").write_text(json.dumps(["Page 1"]))
    (work / "validated_candidate_artifacts.json").write_text(json.dumps({
        "Page 1": {
            "candidate_id": "Page 1",
            "manifest_artifact_id": 101,
            "result_artifact_id": 102,
            "zip_sha256": "b" * 64,
            "source_compatibility_proof": None,
            "source_commit_sha": source_sha,
            "run_policy": {"requested_max_depth": 2, "max_nodes": 500},
            "checkpoint_schema_version": 1,
            "checkpoint_file": "checkpoints/Page_1.json",
            "semantic_fingerprint": compute_candidate_semantic_fingerprint(),
            "completed_depth": 2,
            "visited_node_count": -1,
        }
    }))
    output_path = work / "github-output.txt"
    env = os.environ.copy()
    env.update(
        {
            "EXPECTED_GLOBAL_FINGERPRINT": fingerprint,
            "SKIP_COMPLETED_CANDIDATE": "true",
            "CANDIDATE_MAX_NODES": "1000",
            "MAX_CANDIDATE_PER_SHARD": "25",
            "REQUESTED_CANDIDATE_IDS": "",
            "GITHUB_OUTPUT": str(output_path),
        }
    )
    result = subprocess.run(
        [sys.executable, str(repository / "scripts/workflows/plan_candidate_matrix.py")],
        cwd=work,
        env=env,
        text=True,
        capture_output=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    outputs = dict(
        line.split("=", 1) for line in output_path.read_text().splitlines()
    )
    shards = json.loads(outputs["matrix"])["include"]
    assert outputs["pending_count"] == "2"
    scheduled = [item for shard in shards for item in shard["candidates"]]
    assert {item["candidate_id"] for item in scheduled} == {"Page 1", "Page 2"}
    assert next(item for item in scheduled if item["candidate_id"] == "Page 1")["resume_checkpoint"] is False
    receipt = json.loads((work / "candidate-lifecycle-plan.json").read_text())
    assert receipt["counts"] == {"reuse": 0, "rebuild": 2, "retire": 0}
    assert next(item for item in receipt["decisions"] if item["candidate_id"] == "Page 1")["reason"] == "trace_budget_extension"




def test_reuse_index_requires_exact_revision_without_cross_revision_proof():
    import pytest
    from plan_candidate_matrix import validate_reuse_index
    candidate = "Page 1"
    record = {
        "candidate_id": candidate,
        "manifest_artifact_id": 101,
        "result_artifact_id": 102,
        "zip_sha256": "b" * 64,
        "source_commit_sha": "a" * 40,
        "source_compatibility_proof": None,
    }
    validate_reuse_index({candidate}, {candidate: record}, "a" * 40)
    with pytest.raises(ValueError, match="source revision mismatch"):
        validate_reuse_index({candidate}, {candidate: record}, "c" * 40)
    with pytest.raises(ValueError, match="source revision mismatch"):
        validate_reuse_index({candidate}, {candidate: {k: v for k, v in record.items() if k != "source_commit_sha"}}, "a" * 40)


def test_reuse_index_binds_cross_revision_proof_to_artifact_source():
    import hashlib
    import pytest
    from plan_candidate_matrix import validate_reuse_index
    candidate = "Page 1"
    snapshot = {"objects": [], "call_edges": [], "source_labels": {}}
    digest = hashlib.sha256(json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    proof = {
        "schema_version": 1, "candidate_id": candidate,
        "proof": "unchanged_candidate_source_dependencies",
        "semantic_fingerprint": "semantic",
        "previous_source_commit_sha": "a" * 40,
        "current_source_commit_sha": "b" * 40,
        "dependency_snapshot_sha256": digest,
        "changed_source_labels": [],
    }
    record = {
        "candidate_id": candidate, "manifest_artifact_id": 101,
        "result_artifact_id": 102, "zip_sha256": "c" * 64,
        "source_commit_sha": "a" * 40,
        "semantic_fingerprint": "semantic", "dependency_snapshot": snapshot,
        "source_compatibility_proof": proof,
    }
    validate_reuse_index({candidate}, {candidate: record}, "b" * 40)
    with pytest.raises(ValueError, match="cross-revision proof"):
        validate_reuse_index({candidate}, {candidate: {**record, "source_commit_sha": "d" * 40}}, "b" * 40)


def test_hardened_parallel_sharding_preserves_exact_candidate_coverage():
    from plan_candidate_matrix import balanced_candidate_groups
    pending = [{"candidate_id": f"Page {i}"} for i in range(240)]
    groups = balanced_candidate_groups(pending, max_per_shard=25, parallel_workers=24)
    assert len(groups) == 24
    assert [candidate for group in groups for candidate in group] == pending
    assert all(1 <= len(group) <= 25 for group in groups)
    assert len(balanced_candidate_groups(pending[:3], max_per_shard=25)) == 3


def test_hardened_parallel_runtime_avoids_recompressing_candidate_zips():
    from pathlib import Path
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text()
    assert "compressionLevel: 0" in workflow
    assert "max-parallel: 24" in workflow


def test_dedicated_codeunit_80_and_90_shards_cover_785_without_duplicates():
    from plan_candidate_matrix import dedicated_candidate_groups

    pending = [
        {"candidate_id": candidate_id, "index": index}
        for index, candidate_id in enumerate(
            ["Codeunit 80", "Codeunit 90"] + [f"Page {i}" for i in range(783)]
        )
    ]
    weight = lambda item: 1000 if item["candidate_id"].startswith("Codeunit") else item["index"] + 1
    assignments, dedicated = dedicated_candidate_groups(pending, 25, weight)
    assert dedicated == 2
    assert len(assignments) == 32
    assert [batch["priority_candidate_id"] for batch in assignments[:2]] == [
        "Codeunit 80", "Codeunit 90"
    ]
    assert [[item["candidate_id"] for item in batch["candidates"]]
            for batch in assignments[:2]] == [["Codeunit 80"], ["Codeunit 90"]]
    assert [len(batch["follow_up_candidates"]) for batch in assignments[:2]] == [25, 25]
    assert all(not batch["priority_candidate_id"] and not batch["follow_up_candidates"]
               and 1 <= len(batch["candidates"]) <= 25
               for batch in assignments[2:])
    ids = [
        item["candidate_id"] for batch in assignments
        for item in batch["candidates"] + batch["follow_up_candidates"]
    ]
    assert len(ids) == len(set(ids)) == 785
    assert set(ids) == {item["candidate_id"] for item in pending}


def test_dedicated_shards_support_targeted_and_single_candidate_runs():
    from plan_candidate_matrix import dedicated_candidate_groups

    weight = lambda item: 100
    for ids in ([], ["Page 1", "Page 2"], ["Codeunit 80"],
                ["Codeunit 90", "Page 1", "Page 2"],
                ["Codeunit 80", "Codeunit 90"]):
        pending = [{"candidate_id": value, "index": index} for index, value in enumerate(ids)]
        assignments, dedicated = dedicated_candidate_groups(pending, 25, weight)
        assert dedicated == sum(value in ids for value in ("Codeunit 80", "Codeunit 90"))
        flattened = [
            item["candidate_id"] for batch in assignments
            for item in batch["candidates"] + batch["follow_up_candidates"]
        ]
        assert sorted(flattened) == sorted(ids)
        assert all(len(batch["candidates"]) <= 25
                   and len(batch["follow_up_candidates"]) <= 25
                   and (not batch["follow_up_candidates"] or batch["priority_candidate_id"])
                   for batch in assignments)

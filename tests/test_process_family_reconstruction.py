import hashlib
import importlib.util
import json
from pathlib import Path

import pytest


SCRIPT = Path(__file__).parents[1] / "scripts" / "workflows" / "build_process_family_reconstruction.py"
SPEC = importlib.util.spec_from_file_location("process_family_reconstruction", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


def write_json(directory, name, payload):
    path = directory / name
    path.write_text(json.dumps(payload), encoding="utf-8")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fixture(tmp_path):
    global_dir = tmp_path / "global"
    global_dir.mkdir()
    candidate = {
        "object": "Page 50000",
        "name": "Loan",
        "score": 100,
        "reachable_procedure_count": 4,
        "table_ids": ["Table 50063"],
        "tables": [{"table": "Table 50063", "name": "Loan Entry"}],
        "domain_classification": {
            "primary_domain": "transfer",
            "confidence": "moderate_heuristic",
            "operational_profile": {"role_hint": "posting_or_transaction_candidate"},
        },
    }
    files = {
        "candidate_catalog.json": {"candidates": [candidate]},
        "invocation_coverage.json": {
            "root_count": 2, "untraversed_root_count": 1,
            "edge_count": 4, "unresolved_count": 1,
        },
        "object_entrypoint_coverage.json": {
            "object_count": 10, "objects_with_entrypoint_evidence": 8,
            "objects_without_indexed_entrypoint_evidence": 2, "coverage_ratio": 0.8,
        },
    }
    checksums = {name: write_json(global_dir, name, value) for name, value in files.items()}
    write_json(global_dir, "manifest.json", {
        "complete": True, "source_commit_sha": "abc123",
        "global_analysis_fingerprint": "global-fp",
        "summary": {"candidate_count": 1}, "files": checksums,
    })
    summary = tmp_path / "candidate-summary.json"
    summary.write_text(json.dumps({
        "source_sha": "abc123", "global_analysis_fingerprint": "global-fp",
        "analysis_fingerprint": "analysis-fp", "total_candidate_count": 1,
        "completed_candidate_count": 1, "remaining_candidate_count": 0,
    }), encoding="utf-8")
    return global_dir, summary


def test_build_groups_candidate_and_preserves_runtime_limits(tmp_path):
    global_dir, summary = fixture(tmp_path)
    result = MODULE.build(global_dir, summary)
    assert result["candidate_count"] == 1
    assert result["families"][0]["domain"] == "transfer"
    assert result["families"][0]["candidate_anchors"][0]["object"] == "Page 50000"
    assert result["invocation_coverage"]["traversed_root_count"] == 1
    assert result["runtime_evaluated"] is False


def test_build_rejects_source_sha_mismatch(tmp_path):
    global_dir, summary = fixture(tmp_path)
    data = json.loads(summary.read_text())
    data["source_sha"] = "wrong"
    summary.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="source SHA"):
        MODULE.build(global_dir, summary)

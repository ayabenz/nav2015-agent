from __future__ import annotations

import json

from nav_ai.candidate_results import get_candidate_result, list_candidate_results
from nav_ai.agent_contract import call_tool, list_tools


def _candidate_store(tmp_path):
    root = tmp_path / "business_process"
    reports = root / "candidates"
    reports.mkdir(parents=True)
    (reports / "Codeunit_80.md").write_text("# Candidate: Codeunit 80\n\nEvidence.", encoding="utf-8")
    manifest = {
        "schema_version": 1,
        "global_analysis_fingerprint": "global-abc",
        "analysis_fingerprint": "analysis-def",
        "source_sha": "source-123",
        "total_candidate_count": 2,
        "completed_candidate_count": 1,
        "remaining_candidate_count": 1,
        "last_updated_run_id": "run-42",
        "candidates": {
            "Codeunit 80": {
                "candidate_id": "Codeunit 80",
                "candidate_index": 4,
                "status": "completed",
                "trace_status": "generated",
                "procedure_count": 12,
                "truncated": False,
                "candidate_type": "Codeunit",
                "candidate_name": "Sales-Post",
                "origin": "MODIFIED_STANDARD",
                "domain": "sales",
                "analysis_kind": "call_graph",
                "evidence_class": "source_dependency_evidence",
                "global_analysis_fingerprint": "global-abc",
                "analysis_fingerprint": "analysis-def",
                "completed_run_id": "run-42",
                "source_sha": "source-123",
                "report": "candidates/Codeunit_80.md",
            }
        },
    }
    (root / "candidate_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    return root


def test_list_candidate_results_reads_manifest_without_reanalysis(tmp_path):
    root = _candidate_store(tmp_path)
    result = list_candidate_results(root)
    assert result["candidate_count_in_manifest"] == 1
    assert result["completed_candidate_count"] == 1
    assert result["remaining_candidate_count"] == 1
    assert result["global_analysis_fingerprint"] == "global-abc"
    assert result["candidates"][0]["report_available"] is True
    assert result["candidates"][0]["analysis_kind"] == "call_graph"
    assert result["candidates"][0]["evidence_class"] == "source_dependency_evidence"
    assert result["read_only"] is True


def test_get_candidate_result_returns_persisted_report_and_provenance(tmp_path):
    root = _candidate_store(tmp_path)
    result = get_candidate_result("codeunit 80", root)
    assert result["candidate_id"] == "Codeunit 80"
    assert result["report_status"] == "available"
    assert "# Candidate: Codeunit 80" in result["report_markdown"]
    assert result["global_analysis_fingerprint"] == "global-abc"
    assert result["source_sha"] == "source-123"
    assert result["analysis_kind"] == "call_graph"
    assert result["candidate_type"] == "Codeunit"
    assert result["domain"] == "sales"
    assert result["read_only"] is True


def test_candidate_result_contract_exposes_two_additive_tools(tmp_path):
    root = _candidate_store(tmp_path)
    tools = {item["name"] for item in list_tools()}
    assert {"list_candidate_results", "get_candidate_result"} <= tools

    listed = call_tool("list_candidate_results", {"results_dir": str(root)})
    assert listed["status"] == "success"
    assert listed["contract_version"] == "1.1.0"
    assert listed["result"]["candidate_count_in_manifest"] == 1

    detail = call_tool("get_candidate_result", {
        "candidate_id": "Codeunit 80", "results_dir": str(root)
    })
    assert detail["status"] == "success"
    assert detail["result"]["report_status"] == "available"


def test_candidate_result_missing_manifest_has_stable_error(tmp_path):
    result = call_tool("list_candidate_results", {"results_dir": str(tmp_path / "missing")})
    assert result["status"] == "error"
    assert result["result"] is None
    assert result["error"]["code"] == "CANDIDATE_RESULT_UNAVAILABLE"


def test_candidate_report_path_traversal_is_not_read(tmp_path):
    root = _candidate_store(tmp_path)
    manifest_path = root / "candidate_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["candidates"]["Codeunit 80"]["report"] = "../outside.md"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    result = get_candidate_result("Codeunit 80", root)
    assert result["report_status"] == "missing"
    assert result["report_markdown"] is None


def test_candidate_list_supports_pagination_and_evidence_filters(tmp_path):
    root = _candidate_store(tmp_path)
    manifest_path = root / "candidate_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for number in range(81, 85):
        candidate_id = f"Codeunit {number}"
        manifest["candidates"][candidate_id] = {
            "candidate_id": candidate_id, "status": "completed", "trace_status": "generated",
            "global_analysis_fingerprint": "global-abc", "analysis_fingerprint": "analysis-def",
            "candidate_type": "Codeunit",
            "analysis_kind": "object_structure" if number == 84 else "call_graph",
            "evidence_class": "structural_source_evidence" if number == 84 else "source_dependency_evidence",
            "domain": "sales" if number < 84 else "purchase",
            "report": "candidates/Codeunit_80.md",
        }
    manifest["total_candidate_count"] = 6
    manifest["completed_candidate_count"] = 5
    manifest["remaining_candidate_count"] = 1
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    page = list_candidate_results(root, limit=2, offset=1, analysis_kind="call_graph")
    assert page["matched_candidate_count"] == 4
    assert page["returned_candidate_count"] == 2
    assert page["next_offset"] == 3
    assert page["has_more"] is True
    assert all(item["analysis_kind"] == "call_graph" for item in page["candidates"])
    filtered = list_candidate_results(root, candidate_type="codeunit", domain="sales")
    assert filtered["matched_candidate_count"] == 4


def test_candidate_manifest_rejects_inconsistent_coverage_and_fingerprints(tmp_path):
    import pytest
    from nav_ai.candidate_results import CandidateResultError
    root = _candidate_store(tmp_path)
    path = root / "candidate_manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest["completed_candidate_count"] = 0
    manifest["remaining_candidate_count"] = 2
    path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(CandidateResultError, match="completed count mismatch"):
        list_candidate_results(root)
    manifest["completed_candidate_count"] = 1
    manifest["remaining_candidate_count"] = 1
    manifest["candidates"]["Codeunit 80"]["global_analysis_fingerprint"] = "wrong"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(CandidateResultError, match="fingerprint mismatch"):
        list_candidate_results(root)


def test_candidate_list_rejects_invalid_pagination(tmp_path):
    import pytest
    from nav_ai.candidate_results import CandidateResultError
    root = _candidate_store(tmp_path)
    with pytest.raises(CandidateResultError, match="limit"):
        list_candidate_results(root, limit=0)
    with pytest.raises(CandidateResultError, match="offset"):
        list_candidate_results(root, offset=-1)


def test_large_candidate_report_can_be_paged_without_loading_entire_file(tmp_path):
    root = _candidate_store(tmp_path)
    path = root / "candidates" / "Codeunit_80.md"
    path.write_text("A" * 1100 + "é" + "B" * 1_000_000, encoding="utf-8")
    legacy = get_candidate_result("Codeunit 80", root)
    assert legacy["report_status"] == "too_large"
    assert legacy["report_markdown"] is None

    first = call_tool("get_candidate_result", {
        "candidate_id": "Codeunit 80", "results_dir": str(root),
        "report_offset": 0, "report_max_bytes": 1101,
    })
    assert first["status"] == "success"
    page = first["result"]
    assert page["report_status"] == "excerpt"
    assert page["report_markdown"] == "A" * 1100
    assert page["report_next_offset"] == 1100
    assert page["report_has_more"] is True
    second = call_tool("get_candidate_result", {
        "candidate_id": "Codeunit 80", "results_dir": str(root),
        "report_offset": page["report_next_offset"], "report_max_bytes": 1000,
    })
    assert second["status"] == "success"
    assert second["result"]["report_markdown"].startswith("é")
    assert second["result"]["report_next_offset"] > page["report_next_offset"]


def test_candidate_report_paging_rejects_invalid_boundaries_and_limits(tmp_path):
    root = _candidate_store(tmp_path)
    path = root / "candidates" / "Codeunit_80.md"
    path.write_text("A" * 1001 + "é" + "B" * 2000, encoding="utf-8")
    for offset, budget in [(1002, 1000), (-1, 1000), (0, 999), (0, 16001)]:
        result = call_tool("get_candidate_result", {
            "candidate_id": "Codeunit 80", "results_dir": str(root),
            "report_offset": offset, "report_max_bytes": budget,
        })
        assert result["status"] == "error"
    direct = get_candidate_result("Codeunit 80", root, report_offset=0, report_max_bytes=1000)
    assert len(direct["report_markdown"].encode("utf-8")) == 1000

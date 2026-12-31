from __future__ import annotations

from nav_ai.grounded_response import build_grounded_response


def test_grounded_response_cites_exact_source_file_and_line_range():
    result = build_grounded_response({
        "tool_name": "lookup_nav_procedure_metadata",
        "status": "answered",
        "result": {
            "status": "answered",
            "intent": "procedure_detail",
            "target": "Codeunit 80.PostItemJnlLine",
            "answer": "Detail prosedur tersedia.",
            "evidence": {
                "node": "Codeunit 80.PostItemJnlLine",
                "source_file": "Codeunit_80.txt",
                "line": 100,
                "line_end": 180,
                "source_citation": "Codeunit_80.txt:100-180",
                "source_snippet": "100: PROCEDURE PostItemJnlLine()",
            },
            "evidence_basis": "indexed NAV source metadata",
            "runtime_executed": False,
            "limitations": ["Static evidence only."],
        },
    })

    assert result["status"] == "grounded"
    assert result["answer"] == "Detail prosedur tersedia."
    assert result["citations"] == [{
        "kind": "source",
        "identity": "Codeunit 80.PostItemJnlLine",
        "location": "Codeunit_80.txt:100-180",
        "evidence_type": None,
        "id": "E1",
    }]
    assert result["runtime_executed"] is False
    assert any("bukan bukti eksekusi runtime" in item for item in result["limitations"])


def test_grounded_response_cites_static_graph_nodes_without_inventing_source_lines():
    result = build_grounded_response({
        "tool_name": "find_nav_direct_callers",
        "status": "answered",
        "result": {
            "status": "answered",
            "intent": "direct_callers",
            "target": "Codeunit 80",
            "answer": "1 pemanggil langsung.",
            "evidence": [{"node": "Codeunit 50081.Receive", "edge_kind": "CALL"}],
            "runtime_executed": False,
        },
    })

    assert result["status"] == "grounded"
    assert result["citations"][0]["kind"] == "static_index"
    assert result["citations"][0]["identity"] == "Codeunit 50081.Receive"
    assert result["citations"][0]["location"] is None


def test_grounded_response_fails_closed_when_evidence_is_empty():
    result = build_grounded_response({
        "tool_name": "find_nav_direct_callers",
        "status": "answered",
        "result": {
            "status": "answered",
            "answer": "0 pemanggil langsung terindeks.",
            "evidence": [],
            "runtime_executed": False,
        },
    })

    assert result["status"] == "insufficient_evidence"
    assert result["citations"] == []
    assert "tidak akan menyimpulkan" in result["answer"]


def test_grounded_response_preserves_clarification_state():
    result = build_grounded_response({
        "tool_name": "search_nav_source_symbols",
        "status": "needs_clarification",
        "result": {
            "status": "needs_clarification",
            "answer": "Sebutkan nama objek atau kata kunci.",
            "evidence": [],
            "runtime_executed": False,
        },
    })

    assert result["status"] == "needs_clarification"
    assert result["answer"] == "Sebutkan nama objek atau kata kunci."


def test_grounded_response_normalizes_tool_errors_without_claims():
    result = build_grounded_response({
        "tool_name": "lookup_nav_object_metadata",
        "status": "error",
        "error": {"code": "NAV_ANALYSIS_ERROR", "message": "Index missing."},
        "result": None,
    })

    assert result["status"] == "error"
    assert result["citations"] == []
    assert "Index missing." in result["limitations"][0]


def test_candidate_report_response_cites_persisted_report_and_fingerprint():
    result = build_grounded_response({
        "tool_name": "read_candidate_analysis_report",
        "status": "success",
        "result": {
            "candidate_id": "Codeunit 80",
            "status": "completed",
            "trace_status": "generated",
            "procedure_count": 12,
            "truncated": False,
            "report_status": "available",
            "report_path": "candidates/Codeunit_80.md",
            "report_markdown": "# Candidate: Codeunit 80",
            "global_analysis_fingerprint": "global-abc",
            "analysis_fingerprint": "analysis-def",
            "source_sha": "source-123",
            "completed_run_id": "run-42",
        },
    })

    assert result["status"] == "grounded"
    assert result["citations"][0]["location"] == "candidates/Codeunit_80.md"
    assert result["provenance"]["source_sha"] == "source-123"
    assert result["runtime_executed"] is False


def test_incomplete_candidate_result_is_not_presented_as_complete():
    result = build_grounded_response({
        "tool_name": "read_candidate_analysis_report",
        "status": "success",
        "result": {
            "candidate_id": "Codeunit 80",
            "status": "in_progress",
            "procedure_count": 4,
            "truncated": True,
            "report_status": "missing",
            "report_path": None,
            "report_markdown": None,
        },
    })

    assert result["status"] == "grounded_with_gaps"
    assert "belum dapat dianggap lengkap" in result["answer"]
    assert len(result["limitations"]) == 2


def test_candidate_manifest_response_reports_remaining_candidates():
    result = build_grounded_response({
        "tool_name": "list_candidate_analysis_reports",
        "status": "success",
        "result": {
            "candidate_count_in_manifest": 2,
            "completed_candidate_count": 1,
            "remaining_candidate_count": 1,
            "candidates": [
                {"candidate_id": "Codeunit 80", "status": "completed", "truncated": False},
                {"candidate_id": "Codeunit 90", "status": "in_progress", "truncated": False},
            ],
        },
    })

    assert result["status"] == "grounded_with_gaps"
    assert result["citations"][0]["location"] == "candidate_manifest.json"
    assert "1 remaining" in result["answer"]


def test_nested_evidence_is_deduplicated():
    result = build_grounded_response({
        "tool_name": "search_nav_source_symbols",
        "status": "answered",
        "result": {
            "status": "answered",
            "answer": "Symbol ditemukan.",
            "evidence": [
                {"node": "Codeunit 80.PostItemJnlLine", "source_citation": "Codeunit_80.txt:100-180"},
                {"node": "Codeunit 80.PostItemJnlLine", "source_citation": "Codeunit_80.txt:100-180"},
            ],
            "runtime_executed": False,
        },
    })

    assert len(result["citations"]) == 1

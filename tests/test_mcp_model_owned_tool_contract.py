"""Focused regression: AI may chain NAV source tools without backend orchestration.

All assertions are about interface interoperability and original-source spans,
not synthetic business-answer quality or a supposedly complete NAV investigation.
"""
from __future__ import annotations

from nav_ai.agent import _target
from nav_ai.agent_contract import call_tool
from nav_ai.source_audit import read_nav_procedure_cal_source
from .test_source_audit import _data


def test_canonical_entrypoint_id_survives_router_and_original_source(tmp_path):
    directory = _data(tmp_path)
    for compact in ("Codeunit80.@OnRun", "Codeunit 80.@OnRun"):
        assert _target(f"Jelaskan {compact}") == "Codeunit 80.@OnRun"
        read = call_tool("read_nav_procedure_cal_source", {
            "company": "demo", "target": compact, "data_dir": str(directory),
        })
        assert read["status"] == "success"
        assert "MESSAGE('run')" in read["result"]["source"]

        metadata = call_tool("lookup_nav_procedure_metadata", {
            "company": "demo", "target": compact, "data_dir": str(directory),
        })
        assert metadata["status"] == "answered"
        assert metadata["result"]["intent"] == "procedure_detail"
        assert metadata["result"]["evidence"]["source_sha256"] == read["result"]["source_sha256"]
        assert metadata["result"]["evidence"]["source_file"] == read["result"]["source_file"]
        assert metadata["result"]["evidence"]["graph_procedure_row_verified"] is False

        conditions = call_tool("analyze_nav_procedure_conditions", {
            "company": "demo", "target": compact, "data_dir": str(directory),
        })
        assert conditions["status"] == "answered"
        assert conditions["result"]["evidence"]["source_sha256"] == read["result"]["source_sha256"]
        assert conditions["result"]["evidence"]["runtime_evaluated"] is False


def test_source_entrypoint_does_not_invent_a_missing_trigger(tmp_path):
    directory = _data(tmp_path)
    metadata = call_tool("lookup_nav_procedure_metadata", {
        "company": "demo", "target": "Codeunit80.@OnDelete",
        "data_dir": str(directory),
    })
    assert metadata["status"] == "error"
    assert metadata["error"]["code"] == "NAV_SOURCE_UNAVAILABLE"


def test_entrypoint_identity_accepts_page_action_selector_syntax():
    assert _target("Jelaskan Page42.@Action:17") == "Page 42.@Action:17"


def test_reading_original_source_keeps_sha_and_untruncated_lines(tmp_path):
    directory = _data(tmp_path)
    entry = read_nav_procedure_cal_source("demo", "Codeunit 80.@OnRun", directory)
    assert entry["source_sha256"]
    assert entry["source_citation"].startswith("AllObjects.txt:")
    assert entry["truncated"] is False

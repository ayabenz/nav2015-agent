"""Source-neutral integration: actual MCP condition tool must use Record scopes.

Fixtures are synthetic contracts, not held-out NAV business answers.
"""
from pathlib import Path

from nav_ai.agent import _condition_evidence


def _fake_source(*, with_table=True):
    source = (
        "PROCEDURE Run@1(VAR Header@2 : Record 90301);\n"
        "BEGIN\n"
        "  WITH Header DO BEGIN\n"
        '    IF "Status" = "Status"::Released THEN\n'
        "      Header.MODIFY;\n"
        "  END;\n"
        "END;"
    )
    rows = source.splitlines()
    item = {
        "parsed": {
            "object": {"type": "Codeunit", "id": 90201, "name": "Source Scope"},
            "procedures": [{
                "name": "Run", "line_start": 1, "line_end": len(rows),
                "raw": source,
            }],
        },
        "source_file": "original-nav.txt",
        "source_sha256": "c" * 64,
        "object_line_start": 1,
        "object_text": "OBJECT Codeunit 90201 Source Scope { CODE { " + source + " } }",
    }
    table = {
        "object_text": (
            "OBJECT Table 90301 Journal Header\n"
            "{\n"
            "  FIELDS\n"
            "  {\n"
            "    { 1 ; ; Status ; Option ; OptionString=Open,Released }\n"
            "  }\n"
            "}\n"
        ),
        "source_file": "original-table.txt",
    }

    def resolve(_base, _company, target):
        if target == "Codeunit 90201.Run":
            return item
        if target == "Table 90301" and with_table:
            return table
        raise ValueError("Source unavailable")
    return resolve


def _condition_node(result):
    scope = result["control_flow"]["nodes"][0]["children"][0]
    guarded = scope["children"][0]["children"][0]
    return scope, guarded


def test_real_condition_tool_binds_with_receiver_to_procedure_record(monkeypatch):
    monkeypatch.setattr("nav_ai.source_audit._resolve_object", _fake_source())
    result = _condition_evidence(None, Path("."), "example", "Codeunit 90201.Run")
    scope, guarded = _condition_node(result)
    assert scope["with_record"] == "Header"
    assert scope["with_record_resolution"]["status"] == "source_declared_record"
    assert scope["with_record_resolution"]["table_id"] == 90301
    assert result["control_flow"]["record_symbol_resolution"]["table_metadata_loaded"] == 1
    fields = guarded["condition_resolution"]["field_references"]
    assert fields and fields[0]["variable"] == "Header"
    assert fields[0]["field_id"] == 1
    assert result["runtime_evaluated"] is False
    assert result["assignment_flow_analysis"]["record_mutation_candidate_count"] == 1
    chain = result["static_causal_evidence"]
    assert chain["analysis"] == "bounded_original_source_static_causal_hypotheses"
    assert any(item["possible_effect"]["operation"] == "MODIFY"
               and item["claim_status"] == "Conditional"
               and item["cause"][0]["condition"].startswith('"Status"')
               and item["causal_runtime_verified"] is False
               for item in chain["chains"])
    assert chain["source_sha256"] == "c" * 64


def test_missing_table_source_abstains_on_field_details(monkeypatch):
    monkeypatch.setattr("nav_ai.source_audit._resolve_object",
                        _fake_source(with_table=False))
    result = _condition_evidence(None, Path("."), "example", "Codeunit 90201.Run")
    scope, guarded = _condition_node(result)
    assert scope["with_record_resolution"]["table_id"] == 90301
    assert guarded["condition_resolution"]["field_references"] == []
    assert result["control_flow"]["record_symbol_resolution"]["unresolved_table_ids"] == [90301]
    assert result["runtime_evaluated"] is False

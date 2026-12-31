"""P0 generic static Record.field dynamic dispatch lineage, no NAV ID mapping."""
from __future__ import annotations

from pathlib import Path

from nav_ai.analysis.dynamic_dispatch import resolve_runtime_record_field_origin
from nav_ai.analysis.interprocedural import _object
from nav_ai import mcp_recursive

CALLER = """OBJECT Codeunit 74501 Task
{
  PROPERTIES
  {
    TableNo=74502;
  }
  CODE
  {
    VAR
      Selected@1000 : Record 74502;
    PROCEDURE Run@1();
    BEGIN
      CODEUNIT.RUN(Selected."Object ID to Run");
      CODEUNIT.RUN(Rec."Object ID to Run");
      CODEUNIT.RUN("Object ID to Run");
      CODEUNIT.RUN(Selected.OtherField);
      CODEUNIT.RUN(Selected.Foo + 1);
    END;
  }
}"""
TABLE = """OBJECT Table 74502 Tasks
{
  FIELDS
  {
    { 19 ; ; Object ID to Run ; Integer }
    { 25 ; ; OtherField ; Integer }
  }
}"""


def _original(text, name):
    parsed, block = _object(text, name)
    return {
        "parsed": parsed, "object_text": block, "source_file": name,
        "source_sha256": "a" * 64, "object_line_start": 1,
    }


def _table(name):
    assert name == "Table 74502"
    return _original(TABLE, "original-table.txt")


def test_p0_qualified_record_and_rec_field_have_original_table_provenance():
    src = _original(CALLER, "original-caller.txt")
    procedure = src["parsed"]["procedures"][0]
    line = procedure["line_start"] + 2
    for expression, receiver in (
        ('Selected."Object ID to Run"', "Selected"),
        ('Rec."Object ID to Run"', "Rec"),
        ('"Object ID to Run"', "implicit_Rec"),
        ("Selected.OtherField", "Selected"),
    ):
        result = resolve_runtime_record_field_origin(
            src, expression, line, _table)
        assert result["status"] == "Possible", (expression, result)
        assert result["record_receiver"] == receiver
        assert result["source_sha256"] == "a" * 64
        assert result["runtime_value_known"] is False
        assert result["runtime_dispatch_verified"] is False
    assert resolve_runtime_record_field_origin(
        src, 'Selected."Object ID to Run"', line, _table)["field_id"] == 19


def test_p0_complex_expression_and_bare_variable_fail_closed():
    src = _original(CALLER, "original-caller.txt")
    line = src["parsed"]["procedures"][0]["line_start"] + 2
    for expression in ("Selected.Foo + 1", "SelectedID",
                       '"Not An Original Field"', "UnknownRec.SomeField"):
        result = resolve_runtime_record_field_origin(
            src, expression, line, _table)
        assert result["status"] == "Unknown"
        assert result["runtime_dispatch_verified"] is False
        assert result["runtime_value_known"] is False


def test_p0_recursive_dynamic_dispatch_links_qualified_record_field(monkeypatch, tmp_path):
    originals = {
        "Codeunit 74501": _original(CALLER, "original-caller.txt"),
        "Table 74502": _original(TABLE, "original-table.txt"),
    }
    monkeypatch.setattr(mcp_recursive, "_resolve_object",
                        lambda path, company, target: originals[target])
    report = mcp_recursive._bounded_original_dynamic_dispatch(
        "example", tmp_path, "Codeunit 74501.Run", [])
    assert report["candidate_count"] >= 3
    candidates = report["candidates"]
    source_bound = [
        x for x in candidates
        if isinstance(x.get("runtime_record_field_origin"), dict)]
    assert len(source_bound) >= 3
    assert all(x["runtime_record_field_origin"]["source_sha256"] == "a" * 64
               for x in source_bound)
    assert all(x["candidate_executed"] is False for x in candidates)
    assert report["indirect_calls_executed_verified"] is False

from pathlib import Path

import pytest

from nav_ai import source_audit


def _fixture(text, *, trigger_line=3, end_line=7):
    return {
        "object_text": text, "object_line_start": 1, "object_line_end": len(text.splitlines()),
        "parsed": {"object": {"type": "Codeunit", "id": 80}, "procedures": [],
                   "triggers": [{"name": "OnRun", "line": trigger_line,
                                 "section": "PROPERTIES"}],
                   "sections": {"PROPERTIES": {"line_end": end_line}}},
        "source_file": "codeunit/Codeunit80.txt",
        "source_sha256": "a" * 64, "source_encoding": "cp1252",
    }


def test_onrun_original_source_trigger_is_cited(monkeypatch):
    source = "OBJECT Codeunit 80\n  PROPERTIES\n  OnRun=BEGIN\n    IF True THEN BEGIN\n      Work;\n    END;\n  END;\n"
    monkeypatch.setattr(source_audit, "_resolve_object", lambda *a: _fixture(source))
    result = source_audit.get_procedure_source("datascrip", "Codeunit 80.OnRun", Path("data"))
    assert result["source_scope"] == "trigger_body_static"
    assert result["line_start"] == 3 and result["line_end"] == 7
    assert result["source_citation"] == "codeunit/Codeunit80.txt:3-7"
    assert result["runtime_executed"] is False


def test_onrun_no_balanced_body_stays_truncated(monkeypatch):
    source = "OBJECT Codeunit 80\n  PROPERTIES\n  OnRun=BEGIN\n    Work;\n    MoreWork;\n"
    monkeypatch.setattr(source_audit, "_resolve_object",
                        lambda *a: _fixture(source, end_line=5))
    result = source_audit.get_procedure_source("datascrip", "Codeunit 80.OnRun", Path("data"))
    assert result["source_scope"] == "bounded_trigger_excerpt"
    assert result["truncated"] is True
    assert result["next_line"] == 6


def test_unknown_procedure_still_fails_closed(monkeypatch):
    monkeypatch.setattr(source_audit, "_resolve_object",
                        lambda *a: _fixture("OBJECT Codeunit 80\n  PROPERTIES\n  OnRun=BEGIN\n  END;\n",
                                            end_line=4))
    with pytest.raises(ValueError, match="Expected one procedure or trigger"):
        source_audit.get_procedure_source("datascrip", "Codeunit 80.Missing", Path("data"))

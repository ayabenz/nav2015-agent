from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

from nav_ai.source_audit import audit_object, get_object_source, get_procedure_source


_SOURCE = """OBJECT Codeunit 80 Sales-Post
{
  OBJECT-PROPERTIES
  {
    Date=01/01/25;
  }
  PROPERTIES
  {
    OnRun=BEGIN
      MESSAGE('run');
    END;
  }
  CODE
  {
    VAR
      SalesHeader : Record 36;
    PROCEDURE PostItemJnlLine(DocumentNo : Code[20]) : Boolean
    BEGIN
      IF DocumentNo <> '' THEN
        MESSAGE('posting');
      EXIT(TRUE);
    END;
  }
}
"""


def _data(root: Path, zipped: bool = False) -> Path:
    source_dir = root / "input" / "demo"
    source_dir.mkdir(parents=True)
    raw = (_SOURCE + "// Penerimaan Barang é\n").encode("cp1252")
    if zipped:
        with zipfile.ZipFile(source_dir / "export.zip", "w") as archive:
            archive.writestr("objects/AllObjects.txt", raw)
    else:
        (source_dir / "AllObjects.txt").write_bytes(raw)
    return root


def test_get_object_source_preserves_absolute_line_numbers_and_hash(tmp_path):
    result = get_object_source("demo", "Codeunit 80", _data(tmp_path), start_line=13, end_line=18)
    assert result["object"]["name"] == "Sales-Post"
    assert result["line_start"] == 13
    assert result["source_sha256"]
    assert "13:   CODE" in result["source"]
    assert result["truncated"] is False


def test_get_procedure_source_returns_signature_and_source_citation(tmp_path):
    result = get_procedure_source("demo", "Codeunit 80.PostItemJnlLine", _data(tmp_path))
    assert result["procedure"]["name"] == "PostItemJnlLine"
    assert "DocumentNo : Code[20]" in result["procedure"]["signature"]
    assert "MESSAGE('posting')" in result["source"]
    assert result["source_citation"].startswith("AllObjects.txt:")


def test_audit_object_reports_source_structure_and_counts(tmp_path):
    result = audit_object("demo", "Codeunit 80", _data(tmp_path))
    assert result["identity"]["name"] == "Sales-Post"
    assert result["counts"]["procedures"] == 1
    assert result["counts"]["variables"] == 1
    assert result["procedures"][0]["name"] == "PostItemJnlLine"
    assert result["dependencies"][0]["object_type"] == "Table"
    assert result["dependencies"][0]["object_id"] == 36
    assert result["runtime_executed"] is False


def test_source_reader_supports_cp1252_inside_zip(tmp_path):
    result = get_object_source("demo", "Codeunit 80", _data(tmp_path, zipped=True))
    assert result["source_file"] == "export.zip!/objects/AllObjects.txt"
    assert result["source_encoding"] == "cp1252"
    assert result["object"]["name"] == "Sales-Post"
    assert result["source_sha256"]


def test_source_reader_rejects_procedure_target_for_object_audit(tmp_path):
    with pytest.raises(ValueError):
        audit_object("demo", "Codeunit 80.PostItemJnlLine", _data(tmp_path))

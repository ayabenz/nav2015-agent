from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

from nav_ai.source_audit import inspect_nav_object_structure, read_nav_object_cal_source, read_nav_procedure_cal_source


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
    result = read_nav_object_cal_source("demo", "Codeunit 80", _data(tmp_path), start_line=13, end_line=18)
    assert result["object"]["name"] == "Sales-Post"
    assert result["line_start"] == 13
    assert result["source_sha256"]
    assert "13:   CODE" in result["source"]
    assert result["truncated"] is False


def test_get_procedure_source_returns_signature_and_source_citation(tmp_path):
    result = read_nav_procedure_cal_source("demo", "Codeunit 80.PostItemJnlLine", _data(tmp_path))
    assert result["procedure"]["name"] == "PostItemJnlLine"
    assert "DocumentNo : Code[20]" in result["procedure"]["signature"]
    assert "MESSAGE('posting')" in result["source"]
    assert result["source_citation"].startswith("AllObjects.txt:")


def test_audit_object_reports_source_structure_and_counts(tmp_path):
    result = inspect_nav_object_structure("demo", "Codeunit 80", _data(tmp_path))
    assert result["identity"]["name"] == "Sales-Post"
    assert result["counts"]["procedures"] == 1
    assert result["counts"]["variables"] == 1
    assert result["procedures"][0]["name"] == "PostItemJnlLine"
    assert result["dependencies"][0]["object_type"] == "Table"
    assert result["dependencies"][0]["object_id"] == 36
    assert result["runtime_executed"] is False


def test_source_reader_supports_cp1252_inside_zip(tmp_path):
    result = read_nav_object_cal_source("demo", "Codeunit 80", _data(tmp_path, zipped=True))
    assert result["source_file"] == "export.zip!/objects/AllObjects.txt"
    assert result["source_encoding"] == "cp1252"
    assert result["object"]["name"] == "Sales-Post"
    assert result["source_sha256"]


def test_source_reader_rejects_procedure_target_for_object_audit(tmp_path):
    with pytest.raises(ValueError):
        inspect_nav_object_structure("demo", "Codeunit 80.PostItemJnlLine", _data(tmp_path))


def test_export_header_index_reuses_scan_and_preserves_multi_object_provenance(tmp_path):
    from nav_ai.source_audit import _export_header_index
    import hashlib

    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    second = _SOURCE.replace("Codeunit 80 Sales-Post", "Codeunit 81 Sales-Post-Second")
    payload = (_SOURCE + second).encode("utf-8")
    with zipfile.ZipFile(root / "export.zip", "w") as archive:
        archive.writestr("arbitrary/multi.txt", payload)
        archive.writestr("unrelated.txt", _SOURCE.replace("Codeunit 80", "Codeunit 82"))
    before = _export_header_index.cache_info()
    first = read_nav_object_cal_source("demo", "Codeunit 80", tmp_path)
    other = read_nav_object_cal_source("demo", "Codeunit 81", tmp_path)
    after = _export_header_index.cache_info()
    assert after.misses - before.misses == 1
    assert after.hits - before.hits == 1
    assert first["source_sha256"] == other["source_sha256"] == hashlib.sha256(payload).hexdigest()
    assert other["object_line_start"] == len(_SOURCE.splitlines()) + 1
    (root / "duplicate.txt").write_text(second.replace("Sales-Post-Second", "Conflicting"), encoding="utf-8")
    with pytest.raises(ValueError, match="ambiguous"):
        read_nav_object_cal_source("demo", "Codeunit 81", tmp_path)


def test_get_onrun_entrypoint_source_returns_original_absolute_lines_and_hash(tmp_path):
    result = read_nav_procedure_cal_source(
        "demo", "Codeunit80.@OnRun", _data(tmp_path))
    assert result["procedure"]["name"] == "@OnRun"
    assert result["entrypoint"]["trigger"] == "OnRun"
    assert "MESSAGE('run')" in result["source"]
    assert result["source_sha256"]
    assert result["source_citation"].startswith("AllObjects.txt:")
    assert result["runtime_executed"] is False


def test_get_page_action_entrypoint_source_resolves_action_id(tmp_path):
    data_dir = _data(tmp_path)
    source = data_dir / "input" / "demo" / "AllObjects.txt"
    with source.open("a", encoding="utf-8") as handle:
        handle.write(
            "\nOBJECT Page 42 Demo Page\n"
            "  ACTIONS\n"
            "    { 7 ; ;Action;\n"
            "      Name=Release;\n"
            "      OnAction=BEGIN\n"
            "        CODEUNIT.RUN(80);\n"
            "      END;\n"
            "    }\n"
        )
    result = read_nav_procedure_cal_source("demo", "Page42.@Action:7", data_dir)
    assert result["procedure"]["name"] == "@Action:7"
    assert result["entrypoint"]["entry_kind"] == "page_action_body"
    assert result["entrypoint"]["action_id"] == 7
    assert "CODEUNIT.RUN(80)" in result["source"]
    assert result["runtime_executed"] is False

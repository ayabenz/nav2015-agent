from pathlib import Path
import zipfile

import pytest

from nav_ai.deep_analysis import analyze_procedure_source
from nav_ai.source_audit import read_nav_procedure_cal_source

SOURCE = """OBJECT Codeunit 80 Sales-Post
{
  CODE
  {
    PROCEDURE PostLine@1(Flag@2 : Boolean);
    VAR
      Amount@3 : Decimal;
    BEGIN
      IF Flag THEN
        Amount := 10
      ELSE
        Amount := 20;
    END;
  }
}
"""


@pytest.mark.parametrize("zipped", [False, True])
def test_source_backed_analysis_without_indexes(tmp_path: Path, zipped: bool):
    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    if zipped:
        with zipfile.ZipFile(root / "datascrip.zip", "w") as archive:
            archive.writestr("codeunit/Codeunit80.txt", SOURCE.encode("cp1252"))
    else:
        folder = root / "codeunit"
        folder.mkdir()
        (folder / "Codeunit80.txt").write_text(SOURCE)
    target = "Codeunit 80.PostLine"
    result = analyze_procedure_source("demo", target, tmp_path)
    source = read_nav_procedure_cal_source("demo", target, tmp_path)
    assert result["source"]["sha256"] == source["source_sha256"]
    assert result["source"]["citation"] == source["source_citation"]
    assert result["control_flow"]["nodes"]
    assert result["assignment_flow_analysis"]
    assert result["runtime_executed"] is False
    assert result["source"]["line_start"] == 5
    assert result["source"]["line_end"] == 14
    with pytest.raises(ValueError):
        analyze_procedure_source("demo", "Codeunit 80.Missing", tmp_path)


def test_object_source_pagination(tmp_path):
    from nav_ai.source_audit import read_nav_object_cal_source
    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    prefix = "OBJECT Codeunit 79 Other\n{\n}\n"
    (root / "AllObjects.txt").write_text(prefix + SOURCE)
    full = read_nav_object_cal_source("demo", "Codeunit 80", tmp_path)
    page = read_nav_object_cal_source("demo", "Codeunit 80", tmp_path, max_chars=100)
    assert page["truncated"]
    assert len(page["source"]) <= 100
    assert page["line_start"] == 4
    pages = [page["source"]]
    while page["truncated"]:
        next_relative = page["next_line"] - page["object_line_start"] + 1
        assert next_relative > page["object_relative_line_start"]
        page = read_nav_object_cal_source("demo", "Codeunit 80", tmp_path,
                                 start_line=next_relative, max_chars=100)
        assert page["source_sha256"] == full["source_sha256"]
        pages.append(page["source"])
    assert "\n".join(pages) == full["source"]


def test_ambiguous_source_rejected(tmp_path):
    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    (root / "first.txt").write_text(SOURCE)
    (root / "second.txt").write_text(SOURCE.replace("Amount := 10", "Amount := 11"))
    with pytest.raises(ValueError, match="ambiguous"):
        analyze_procedure_source("demo", "Codeunit 80.PostLine", tmp_path)


def test_oversized_source_line_fails_closed():
    from nav_ai.source_audit import _bounded_lines
    with pytest.raises(ValueError, match="exceeds max_chars"):
        _bounded_lines("X" * 200, 1, 1, 100)

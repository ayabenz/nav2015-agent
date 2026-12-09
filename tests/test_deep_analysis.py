from pathlib import Path
import zipfile

import pytest

from nav_ai.deep_analysis import analyze_procedure_source
from nav_ai.source_audit import get_procedure_source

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
    source = get_procedure_source("demo", target, tmp_path)
    assert result["source"]["sha256"] == source["source_sha256"]
    assert result["source"]["citation"] == source["source_citation"]
    assert result["control_flow"]["nodes"]
    assert result["assignment_flow_analysis"]
    assert result["runtime_executed"] is False
    assert result["source"]["line_start"] == 5
    assert result["source"]["line_end"] == 14
    with pytest.raises(ValueError):
        analyze_procedure_source("demo", "Codeunit 80.Missing", tmp_path)

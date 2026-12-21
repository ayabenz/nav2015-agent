"""Novel object-level entrypoint discovery tests, no known NAV object IDs."""
from zipfile import ZipFile

from nav_ai.entrypoint_investigation import discover_entrypoint_paths


def test_unseen_entrypoint_is_reachable_without_named_procedure(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    source = """OBJECT Codeunit 87394 ReturnInventory Adjustment Posting
{
  PROPERTIES
  {
    OnRun=VAR
            Something@1000 : Record 27;
          BEGIN
            VerifyAdjustment(Rec);
          END;
  }
  CODE
  {
    LOCAL PROCEDURE VerifyAdjustment@1(Line : Record 99);
    BEGIN
      IF Line.Quantity = 0 THEN
        ERROR('Zero quantity');
      ApplyInventory(Line);
    END;
    LOCAL PROCEDURE ApplyInventory@2(Line : Record 99);
    BEGIN
      Line.TESTFIELD("Location Code");
    END;
  }
}
"""
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit87394.txt", source)
        z.writestr("codeunit/Codeunit87395.txt", """OBJECT Codeunit 87395 Some Unrelated Process
{
 PROPERTIES
 {
  OnRun=BEGIN
   MESSAGE('Other');
  END;
 }
}
""")
    r = discover_entrypoint_paths(
        "Kapan posting adjustment inventory return gagal?", data_dir=str(tmp_path))
    assert r["status"] == "success"
    assert r["no_question_object_mapping"]
    candidate = next(x for x in r["paths"] if x["path"].endswith("87394.txt"))
    nodes = candidate["investigated"]
    assert any(x["symbol"] == "OnRun" for x in nodes)
    assert any(x["symbol"] == "VerifyAdjustment" for x in nodes)
    assert any(x["symbol"] == "ApplyInventory" for x in nodes)
    assert any("ERROR" in e["source"]
               for x in nodes for e in x["effects"])
    assert all(x["citation"].startswith("datascrip.zip!/") for x in nodes)
    assert r["runtime_verified"] is False
    assert r["complete_cfg_verified"] is False


def test_absence_of_original_source_fails_closed(tmp_path):
    r = discover_entrypoint_paths("Posting adjustment inventory", data_dir=str(tmp_path))
    assert r["status"] == "source_unavailable"
    assert r["paths"] == []

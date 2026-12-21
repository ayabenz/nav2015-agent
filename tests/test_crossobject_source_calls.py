"""Independent generic inter-object procedure and RUN resolution tests."""
from zipfile import ZipFile

from nav_ai.crossobject_source_calls import expand_typed_codeunit_calls
from nav_ai.entrypoint_investigation import discover_entrypoint_paths


def test_unseen_typed_codeunit_call_and_onrun_resolution(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    caller = """OBJECT Codeunit 88950 Courier-Post
{
 PROPERTIES
 {
   OnRun=BEGIN
     CourierChecker.CheckCourier(Rec);
     CourierPoster.RUN(Rec);
   END;
 }
 CODE
 {
   VAR
     CourierChecker@1 : Codeunit 88951;
     CourierPoster@2 : Codeunit 88952;
 }
}
"""
    checker = """OBJECT Codeunit 88951 Courier Validator
{
 CODE
 {
   PROCEDURE CheckCourier@4(Courier : Record 99);
   BEGIN
     IF Courier."Posting Date" = 0D THEN
       FIELDERROR("Posting Date");
   END;
 }
}
"""
    poster = """OBJECT Codeunit 88952 Courier Insert
{
 PROPERTIES
 {
   OnRun=BEGIN
     TESTFIELD("Document No.");
   END;
 }
}
"""
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit88950.txt", caller)
        z.writestr("codeunit/Codeunit88951.txt", checker)
        z.writestr("codeunit/Codeunit88952.txt", poster)
    result = discover_entrypoint_paths(
        "Kapan posting courier menolak Posting Date?",
        data_dir=str(tmp_path))
    traced = expand_typed_codeunit_calls(
        "Kapan posting courier menolak Posting Date?",
        data_dir=str(tmp_path),
        entrypoint_paths=result["paths"])
    assert traced["status"] == "success"
    pairs = {(r["target_path"], r["target_procedure"])
             for r in traced["targets"]}
    assert ("codeunit/Codeunit88951.txt", "CheckCourier") in pairs
    assert ("codeunit/Codeunit88952.txt", "OnRun") in pairs
    check = next(r for r in traced["targets"] if r["target_procedure"] == "CheckCourier")
    assert any("FIELDERROR" in o["text"] for o in check["observations"])
    assert any("Posting Date" in o["text"] for o in check["observations"])
    assert check["cfg_path_verified"] is False
    assert traced["complete_causal_path_verified"] is False


def test_ambiguous_variable_scope_cannot_invent_target(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit88960.txt", """OBJECT Codeunit 88960 Freight-Post
{
 PROPERTIES
 {
   OnRun=BEGIN
     Checker.Check(Rec);
   END;
 }
 CODE
 {
   VAR
     Checker@1 : Codeunit 88961;
   PROCEDURE Other@1();
   VAR
     Checker@2 : Codeunit 88962;
   BEGIN
   END;
 }
}
""")
    paths = discover_entrypoint_paths(
        "When does freight posting fail?", data_dir=str(tmp_path))
    r = expand_typed_codeunit_calls(
        "When does freight posting fail?", entrypoint_paths=paths["paths"],
        data_dir=str(tmp_path))
    assert r["status"] == "no_resolvable_crossobject_calls"
    assert r["targets"] == []

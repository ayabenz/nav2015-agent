"""C/AL native RUN dispatch test contracts; source evidence is not execution."""
from nav_ai.analysis.dynamic_dispatch import discover_dynamic_dispatch


def scan(src, **opts):
    return discover_dynamic_dispatch(
        src, source_file="original/nav.txt", source_sha256="a" * 64,
        **opts)


def test_direct_literal_run_and_dynamic_expression_remain_distinct():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    PROCEDURE Dispatch@1(SelectedID@2 : Integer);
    BEGIN
      CODEUNIT.RUN(62001);
      CODEUNIT.RUN(SelectedID);
      REPORT.RUN(62002);
    END;
  }
}"""
    got = scan(src, target_procedure="Dispatch")
    assert got["total_call_sites"] == 3
    literal, dynamic, report = got["call_sites"]
    assert literal["candidate_object"] == "Codeunit 62001"
    assert literal["resolution"] == "literal_object_id"
    assert dynamic["resolution"] == "dynamic_expression_unresolved"
    assert dynamic["candidate_object"] is None
    assert report["candidate_object"] == "Report 62002"
    assert all(x["runtime_evaluated"] is False and
               x["target_invocation_verified"] is False
               for x in got["call_sites"])


def test_lexically_typed_codeunit_run_never_uses_different_procedure_local():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 62001;
    PROCEDURE First@2();
    BEGIN
      Worker.RUN;
    END;
    PROCEDURE Second@3();
    VAR
      Worker@4 : Codeunit 62002;
    BEGIN
      Worker.RUN;
    END;
  }
}"""
    first = scan(src, target_procedure="First")["call_sites"]
    second = scan(src, target_procedure="Second")["call_sites"]
    assert len(first) == len(second) == 1
    assert first[0]["candidate_object"] == "Codeunit 62001"
    assert second[0]["candidate_object"] == "Codeunit 62002"


def test_comment_and_string_do_not_create_dynamic_dispatch():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    PROCEDURE First@2();
    BEGIN
      // CODEUNIT.RUN(62001);
      Message('CODEUNIT.RUN(62001)');
      CODEUNIT.RUN(62002);
    END;
  }
}"""
    found = scan(src)["call_sites"]
    assert len(found) == 1
    assert found[0]["candidate_object"] == "Codeunit 62002"


def test_name_reference_is_not_guessed_to_id():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    PROCEDURE First@2();
    BEGIN
      CODEUNIT.RUN(CODEUNIT::"Unknown Server Routine");
    END;
  }
}"""
    item = scan(src)["call_sites"][0]
    assert item["candidate_object"] is None
    assert item["named_object_reference"] == "Unknown Server Routine"
    assert item["resolution"] == "source_named_object_reference"


def test_cross_procedure_dispatch_scan_does_not_infer_target_scope():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    PROCEDURE First@2();
    BEGIN
      CODEUNIT.RUN(62001);
    END;
    PROCEDURE Second@3();
    BEGIN
      CODEUNIT.RUN(62002);
    END;
  }
}"""
    got = scan(src, target_procedure="Second")
    assert [s["candidate_object"] for s in got["call_sites"]] == ["Codeunit 62002"]
    assert scan(src, target_procedure="Missing")["status"] == "unresolved_procedure_identity"


def test_variable_target_has_source_assignment_candidates_not_verified_dispatch():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    PROCEDURE First@2(ID@3 : Integer);
    BEGIN
      IF DoEarly THEN
        ID := 62001
      ELSE
        ID := 62002;
      CODEUNIT.RUN(ID);
    END;
  }
}"""
    # Assignment parsing is deliberately conservative: without top-level
    # statement evidence there is no guarantee that both branches are found.
    site = scan(src)["call_sites"][0]
    assert site["candidate_object"] is None
    assert site["id_assignment_origin"]["reaching_definition_verified"] is False
    assert site["id_assignment_origin"]["branch_feasibility_verified"] is False


def test_top_level_source_id_assignment_is_candidate_not_runtime_target():
    src = """OBJECT Codeunit 62000 Caller
{
  CODE
  {
    PROCEDURE First@2(ID@3 : Integer);
    BEGIN
      ID := 62001;
      CODEUNIT.RUN(ID);
    END;
  }
}"""
    site = scan(src)["call_sites"][0]
    origin = site["id_assignment_origin"]
    assert site["candidate_object"] is None
    assert origin["possible_objects"] == ["Codeunit 62001"]
    assert origin["reaching_definition_verified"] is False
    assert origin["branch_feasibility_verified"] is False


def test_object_onrun_dynamic_codeunit_run_keeps_unresolved_data_origin():
    src = """OBJECT Codeunit 62000 Job Runner
{
  PROPERTIES
  {
    TableNo=472;
    OnRun=BEGIN
            IF HasPermission THEN
              CODEUNIT.RUN("Object ID to Run",Rec);
          END;
  }
  CODE
  {
    PROCEDURE NotTheTrigger@1();
    BEGIN
      CODEUNIT.RUN(62002);
    END;
  }
}"""
    got = scan(src, target_procedure="@OnRun")
    assert got["status"] == "static_candidates"
    assert len(got["call_sites"]) == 1
    site = got["call_sites"][0]
    assert site["caller"] == "Codeunit 62000.@OnRun"
    assert site["candidate_object"] is None
    assert site["resolution"] == "dynamic_expression_unresolved"
    assert site["runtime_evaluated"] is False


def test_report_execute_and_print_are_indirect_report_dispatch_not_codeunit():
    src = """OBJECT Codeunit 62000 Job Runner
{
  CODE
  {
    PROCEDURE PrintBatch@1(SelectedReport@2 : Integer);
    BEGIN
      REPORT.EXECUTE(SelectedReport);
      REPORT.PRINT(62003);
      CODEUNIT.PRINT(62004);
    END;
  }
}"""
    sites = scan(src, target_procedure="PrintBatch")["call_sites"]
    assert len(sites) == 2
    assert sites[0]["candidate_object"] is None
    assert sites[1]["candidate_object"] == "Report 62003"


def test_typed_codeunit_execute_is_not_misclassified_as_native_report_dispatch():
    src = """OBJECT Codeunit 62000 Client
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 62001;
      Document@2 : Record 81;
    PROCEDURE Start@3();
    BEGIN
      Worker.Execute(Document);
      Worker.Run;
      REPORT.EXECUTE(62002);
    END;
  }
}"""
    items = scan(src, target_procedure="Start")["call_sites"]
    assert len(items) == 2
    assert {(site["dispatch_operation"], site["candidate_object"])
            for site in items} == {
        ("RUN", "Codeunit 62001"),
        ("EXECUTE", "Report 62002"),
    }
    assert all(x["runtime_evaluated"] is False for x in items)


def test_typed_page_print_does_not_invent_report_dispatch():
    src = """OBJECT Codeunit 62000 Client
{
  CODE
  {
    VAR
      Screen@1 : Page 42;
    PROCEDURE Start@2();
    BEGIN
      Screen.Print;
      Screen.RunModal;
    END;
  }
}"""
    items = scan(src, target_procedure="Start")["call_sites"]
    assert len(items) == 1
    assert items[0]["candidate_object"] == "Page 42"
    assert items[0]["dispatch_operation"] == "RUNMODAL"

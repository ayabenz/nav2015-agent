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


def test_p1_cfg_branch_assignment_alternatives_keep_runtime_unknown():
    src = """OBJECT Codeunit 62200 Dispatch
{
  CODE
  {
    PROCEDURE Decide@1(Selected@2 : Integer);
    BEGIN
      IF Eligible THEN
        Selected := 62201
      ELSE
        Selected := 62202;
      CODEUNIT.RUN(Selected);
    END;
  }
}"""
    site = scan(src)["call_sites"][0]
    origin = site["id_assignment_origin"]
    assert set(origin["possible_objects"]) == {"Codeunit 62201", "Codeunit 62202"}
    assert any(path["guards"] for path in origin["assignment_paths"])
    assert origin["reaching_definition_verified"] is False
    assert origin["branch_feasibility_verified"] is False
    assert site["candidate_object"] is None


def test_p3_caller_condition_provenance_is_not_runtime_execution():
    src = """OBJECT Codeunit 62210 Dispatch
{
  CODE
  {
    PROCEDURE Start@1();
    BEGIN
      IF Enabled THEN BEGIN
        CODEUNIT.RUN(62211);
      END;
    END;
  }
}"""
    item = scan(src)["call_sites"][0]
    assert item["caller_cfg_guard_status"] == "static_guard_paths"
    assert item["caller_cfg_guards"][0][0]["if"] == "Enabled"
    assert item["caller_cfg_guards"][0][0]["outcome"] is True
    assert item["caller_execution_verified"] is False


def test_p0_named_object_resolver_requires_unique_original_source(tmp_path):
    from nav_ai.source_audit import _resolve_named_object
    directory = tmp_path / "input" / "sample"
    directory.mkdir(parents=True)
    (directory / "original.txt").write_text(
        "OBJECT Codeunit 62211 Unique Runner\n{\n}\n"
        "OBJECT Codeunit 62212 Duplicate Runner\n{\n}\n"
        "OBJECT Codeunit 62213 Duplicate Runner\n{\n}\n",
        encoding="utf-8",
    )
    exact = _resolve_named_object(tmp_path, "sample", "codeunit", "Unique Runner")
    assert exact["status"] == "unique_original_source_name"
    assert exact["candidate"] == "Codeunit 62211"
    assert len(exact["source_sha256"]) == 64
    ambiguous = _resolve_named_object(tmp_path, "sample", "codeunit", "Duplicate Runner")
    assert ambiguous["status"] == "ambiguous_name"
    assert ambiguous["candidate"] is None
    missing = _resolve_named_object(tmp_path, "sample", "report", "Unique Runner")
    assert missing["status"] == "name_not_found"


def test_p3_recursive_dispatch_links_caller_guard_to_target_source_without_execution(
    monkeypatch, tmp_path,
):
    from nav_ai import mcp_recursive
    from nav_ai.analysis import entrypoint_bodies, record_trigger_lineage

    caller = """OBJECT Codeunit 62210 Dispatch
{
  CODE
  {
    PROCEDURE Start@1();
    BEGIN
      IF Enabled THEN
        CODEUNIT.RUN(62211);
    END;
  }
}"""
    target = """OBJECT Codeunit 62211 Worker
{
  PROPERTIES
  {
    OnRun=BEGIN
            ERROR('source');
          END;
  }
  CODE
  {
  }
}"""
    def source(_data_dir, _company, identity):
        assert identity in {"Codeunit 62210", "Codeunit 62211"}
        is_target = identity.endswith("62211")
        return {
            "object_text": target if is_target else caller,
            "source_file": "worker.txt" if is_target else "caller.txt",
            "source_sha256": ("b" if is_target else "a") * 64,
        }

    monkeypatch.setattr(mcp_recursive, "_resolve_object", source)
    monkeypatch.setattr(entrypoint_bodies, "discover_entrypoint_bodies",
                        lambda **_kwargs: {"entries": [{
                            "trigger": "OnRun",
                            "entry_kind": "object_trigger_body",
                            "entry_id": "Codeunit 62211.@OnRun",
                        }]})
    monkeypatch.setattr(record_trigger_lineage, "_possible_trigger_body_effects",
                        lambda *_args: [{"operation": "ERROR", "status": "Possible"}])
    found = mcp_recursive._bounded_original_dynamic_dispatch(
        "sample", tmp_path, "Codeunit 62210.Start", [],
    )
    assert found["candidate_count"] == 1
    result = found["candidates"][0]
    lineage = result["conditional_dispatch_effect_lineage"]
    assert lineage["caller_guard_paths"][0][0]["if"] == "Enabled"
    assert lineage["caller_source_sha256"] == "a" * 64
    assert lineage["target_source_sha256"] == "b" * 64
    assert lineage["status"] == "Possible"
    assert lineage["joint_path_feasibility_verified"] is False
    assert lineage["effect_execution_verified"] is False
    assert result["candidate_onrun_possible_effects"][0]["operation"] == "ERROR"
    assert result["candidate_executed"] is False

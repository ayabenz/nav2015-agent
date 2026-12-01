import sqlite3

from nav_ai.entrypoint_extended import discover_extended_entrypoints


def _graph():
    graph = sqlite3.connect(":memory:")
    graph.execute("CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT)")
    graph.execute("CREATE TABLE procedures(node TEXT PRIMARY KEY, object_node TEXT, name TEXT)")
    graph.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
    graph.execute("CREATE TABLE table_usage(src TEXT, src_origin TEXT, table_node TEXT, table_name TEXT, usage TEXT, count INT, new_vs_original INT, src_object TEXT)")
    graph.executemany("INSERT INTO objects VALUES(?,?,?,?)", [
        ("Codeunit 50001", "Codeunit", 50001, "Worker"),
        ("Codeunit 50002", "Codeunit", 50002, "Subscriber"),
        ("Codeunit 50003", "Codeunit", 50003, "Caller"),
        ("Codeunit 50004", "Codeunit", 50004, "WorkerTwo"),
        ("Table 50010", "Table", 50010, "Demo"),
    ])
    graph.executemany("INSERT INTO procedures VALUES(?,?,?)", [
        ("Codeunit 50001.DoWork", "Codeunit 50001", "DoWork"),
        ("Codeunit 50001.OnAfterPost", "Codeunit 50001", "OnAfterPost"),
        ("Codeunit 50003.RaiseEvent", "Codeunit 50003", "RaiseEvent"),
        ("Codeunit 50004.Execute", "Codeunit 50004", "Execute"),
        ("Table 50010.OpenFlow", "Table 50010", "OpenFlow"),
        ("Table 50010.ClosedFlow", "Table 50010", "ClosedFlow"),
    ])
    graph.execute("INSERT INTO edges VALUES(?,?,?)", ("Codeunit 50003.RaiseEvent", "Codeunit 50001.OnAfterPost", "CALL"))
    graph.executemany("INSERT INTO table_usage VALUES(?,?,?,?,?,?,?,?)", [
        ("Table 50010.OpenFlow", "CUSTOM", "Table 36", "Sales Header", "WRITE", 1, 1, "Table 50010"),
        ("Table 50010.ClosedFlow", "CUSTOM", "Table 37", "Sales Line", "READ", 2, 2, "Table 50010"),
    ])
    return graph


def test_resolves_typed_codeunit_variable_method_call(tmp_path):
    source = tmp_path / "typed.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    assert result["typed_variable_calls"][0]["target_procedure"] == "Codeunit 50001.DoWork"


def test_finds_event_subscriber_declaration(tmp_path):
    source = tmp_path / "subscriber.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    [EventSubscriber(ObjectType::Codeunit, Codeunit::50001, 'OnAfterPost', '', false, false)]
    LOCAL PROCEDURE HandleEvent()
    BEGIN
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    assert result["event_subscribers"][0]["event_name"] == "OnAfterPost"
    assert result["event_subscribers"][0]["event_object_id"] == 50001


def test_extracts_individual_table_field_onvalidate(tmp_path):
    source = tmp_path / "table.txt"
    source.write_text("""OBJECT Table 50010 Demo
  FIELDS
    { 1 ;   ;Status;Option ; OptionString=Open,Released; OnValidate=BEGIN
                         IF Rec.Status = Rec.Status::Open THEN
                           OpenFlow;
                         ELSE
                           ClosedFlow;
                       END;
    }
  CODE
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    trigger = result["table_field_triggers"][0]
    assert trigger["field_id"] == 1
    assert trigger["field_name"] == "Status"
    assert trigger["trigger"] == "OnValidate"
    assert isinstance(trigger["control_flow"], dict)
    assert isinstance(trigger["branch_effects"], list)
    assert trigger["table_field_metadata"]["data_type"] == "Option"
    assert trigger["table_field_metadata"]["option_values"] == ["Open", "Released"]
    qualified_status = next(ref for ref in trigger["condition_field_references"] if ref["variable"] == "Rec")
    assert qualified_status["resolution"] == "resolved"
    assert trigger["condition_option_members"][0]["resolution"] == "resolved"
    assert trigger["condition_option_members"][0]["option"] == "Open"
    branches = {item["branch"]: item for item in trigger["branch_call_mapping"]}
    assert branches["THEN"]["direct_targets"][0]["target"] == "Table 50010.OpenFlow"
    assert branches["ELSE"]["direct_targets"][0]["target"] == "Table 50010.ClosedFlow"
    assert branches["THEN"]["downstream_table_usage"][0]["table_node"] == "Table 36"
    assert branches["ELSE"]["downstream_table_usage"][0]["table_node"] == "Table 37"



def test_maps_job_queue_configuration_snapshot_without_claiming_execution():
    from nav_ai.entrypoint_extended import map_job_queue_snapshot

    result = map_job_queue_snapshot({
        "snapshot_at": "2026-11-27T10:00:00+07:00",
        "company": "PT DATASCRIP",
        "entries": [{
            "Entry No.": "JOB-001", "Object Type to Run": "Codeunit", "Object ID to Run": 50001,
            "Status": "Ready", "Parameter String": "sensitive-value",
            "Recurring Job": True,
        }],
    }, _graph())
    entry = result["entries"][0]
    assert entry["target_object"] == "Codeunit 50001"
    assert entry["parameter_string_present"] is True
    assert "sensitive-value" not in str(result)
    assert entry["runtime_executed"] is False



def test_resolves_typed_variables_from_nonfinal_procedure_scope(tmp_path):
    source = tmp_path / "scoped.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE First()
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;

    LOCAL PROCEDURE Second()
    VAR
      Another : Codeunit 50002;
    BEGIN
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    assert any(item["method"] == "DoWork" and item["target_procedure"] == "Codeunit 50001.DoWork"
               for item in result["typed_variable_calls"])



def test_links_event_subscriber_to_publisher_declaration(tmp_path):
    publisher = tmp_path / "publisher.txt"
    publisher.write_text("""OBJECT Codeunit 50001 Worker
  CODE
    [IntegrationEvent(false, false)]
    LOCAL PROCEDURE OnAfterPost()
    BEGIN
    END;
""", encoding="utf-8")
    subscriber = tmp_path / "subscriber.txt"
    subscriber.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    [EventSubscriber(ObjectType::Codeunit, Codeunit::50001, 'OnAfterPost', '', false, false)]
    LOCAL PROCEDURE HandleEvent()
    BEGIN
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(publisher), str(subscriber)], _graph())
    event = result["event_subscribers"][0]
    assert event["subscriber_procedure"] == "HandleEvent"
    assert event["publisher_declaration_found"] is True
    assert event["publisher_matches"][0]["publisher_object"] == "Codeunit 50001"
    assert event["publisher_invocation_proven"] is False
    assert event["publisher_matches"][0]["static_callers"] == ["Codeunit 50003.RaiseEvent"]



def test_dynamic_run_with_conflicting_assignments_stays_unresolved(tmp_path):
    source = tmp_path / "dynamic.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    VAR
      RunID : Integer;
    BEGIN
      RunID := 50001;
      IF UseOther THEN
        RunID := 50002;
      CODEUNIT.RUN(RunID);
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    assert result["dynamic_run_targets"][0]["resolved_target"] is None
    assert result["dynamic_run_targets"][0]["resolution_evidence"] == "unresolved_dynamic_run"


def test_resolves_named_codeunit_run_target(tmp_path):
    source = tmp_path / "named_run.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    BEGIN
      CODEUNIT.RUN(CODEUNIT::"Worker");
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    assert result["dynamic_run_targets"][0]["resolved_target"] == "Codeunit 50001"



def test_conflicting_typed_variable_names_resolve_within_each_procedure_scope(tmp_path):
    source = tmp_path / "ambiguous_scopes.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE First()
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;

    LOCAL PROCEDURE Second()
    VAR
      Worker : Codeunit 50002;
    BEGIN
      Worker.DoWork;
    END;

    LOCAL PROCEDURE Third()
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    resolved = {item["caller_scope"]: item["target_object"] for item in result["typed_variable_calls"]}
    assert resolved == {
        "First": "Codeunit 50001",
        "Second": "Codeunit 50002",
        "Third": "Codeunit 50001",
    }



def test_same_typed_receiver_name_resolves_independently_per_procedure_scope(tmp_path):
    source = tmp_path / "scoped_receivers.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE First()
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;

    LOCAL PROCEDURE Second()
    VAR
      Worker : Codeunit 50004;
    BEGIN
      Worker.Execute;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    resolved = {
        item["caller_scope"]: item["target_procedure"]
        for item in result["typed_variable_calls"]
    }
    assert resolved == {
        "First": "Codeunit 50001.DoWork",
        "Second": "Codeunit 50004.Execute",
    }


def test_dynamic_run_literal_assignments_are_isolated_per_procedure(tmp_path):
    source = tmp_path / "scoped_runs.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE First()
    VAR
      RunID : Integer;
    BEGIN
      RunID := 50001;
      CODEUNIT.RUN(RunID);
    END;

    LOCAL PROCEDURE Second()
    VAR
      RunID : Integer;
    BEGIN
      RunID := 50002;
      CODEUNIT.RUN(RunID);
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    assert [item["resolved_target"] for item in result["dynamic_run_targets"]] == [
        "Codeunit 50001", "Codeunit 50002"
    ]



def test_extracts_multiline_table_field_trigger_property(tmp_path):
    source = tmp_path / "multiline_table.txt"
    source.write_text("""OBJECT Table 50011 MultiLine
  FIELDS
    { 1 ;   ;Lookup Code;Code[20]
      OnLookup=
      BEGIN
        MESSAGE('lookup');
      END;
    }
  CODE
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)])
    trigger = result["table_field_triggers"][0]
    assert trigger["trigger"] == "OnLookup"
    assert "MESSAGE('lookup');" in trigger["body"]
    assert trigger["line_end"] >= trigger["line_start"]



def test_resolves_dynamic_run_through_unambiguous_numeric_aliases(tmp_path):
    source = tmp_path / "run_alias.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE RunWorker()
    VAR
      RunID : Integer;
      TargetID : Integer;
    BEGIN
      TargetID := 50001;
      RunID := TargetID;
      CODEUNIT.RUN(RunID);
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    run = result["dynamic_run_targets"][0]
    assert run["resolved_target"] == "Codeunit 50001"
    assert run["resolution_evidence"] == "constant_or_assigned_numeric_run_target"



def test_field_trigger_extraction_keeps_statements_after_nested_case_end(tmp_path):
    source = tmp_path / "nested_case.txt"
    source.write_text("""OBJECT Table 50012 NestedCase
  FIELDS
    { 1 ;   ;Status;Option ;
      OnValidate=BEGIN
        CASE Rec.Status OF
          Rec.Status::Open: OpenFlow;
        END;
        ClosedFlow;
      END;
    }
  CODE
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], _graph())
    trigger = result["table_field_triggers"][0]
    assert "ClosedFlow;" in trigger["body"]
    assert trigger["line_end"] >= trigger["line_start"]


def test_classifies_typed_page_api_method_separately_from_page_dispatch(tmp_path):
    graph = _graph()
    graph.execute("INSERT INTO objects VALUES(?,?,?,?)",
                  ("Page 50005", "Page", 50005, "Lookup Page"))
    source = tmp_path / "typed_page_methods.txt"
    source.write_text("""OBJECT Codeunit 50003 Caller
  CODE
    VAR
      LookupPage : Page 50005;
    BEGIN
      LookupPage.SETTABLEVIEW;
      LookupPage.RUNMODAL;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    by_method = {item["method"]: item for item in result["typed_variable_calls"]}
    assert by_method["SETTABLEVIEW"]["resolution"] == "typed_object_builtin_method"
    assert by_method["SETTABLEVIEW"]["method_semantics"] == "platform_api"
    assert by_method["RUNMODAL"]["resolution"] == "typed_object_builtin_method"
    assert by_method["RUNMODAL"]["method_semantics"] == "object_dispatch"


def test_extracts_table_field_trigger_var_block_and_full_body(tmp_path):
    source = tmp_path / "trigger_var_block.txt"
    source.write_text("""OBJECT Table 50013 TriggerVarBlock
  FIELDS
    { 1 ;   ;Requester;Code[50]
      OnValidate=VAR
        LocalCode : Code[20];
        LocalFlag : Boolean;
      BEGIN
        IF LocalFlag THEN
          MESSAGE(LocalCode);
        ELSE
          ERROR('invalid');
      END;
    }
    { 2 ;   ;Status;Option ;
      OnLookup=BEGIN
        MESSAGE('second field');
      END;
    }
  CODE
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)])
    triggers = result["table_field_triggers"]
    assert len(triggers) == 2
    validate = next(item for item in triggers if item["trigger"] == "OnValidate")
    lookup = next(item for item in triggers if item["trigger"] == "OnLookup")
    assert "LocalCode : Code[20];" in validate["body"]
    assert "LocalFlag : Boolean;" in validate["body"]
    assert "MESSAGE(LocalCode);" in validate["body"]
    assert "ERROR('invalid');" in validate["body"]
    assert "second field" not in validate["body"]
    assert "second field" in lookup["body"]
    assert validate["control_flow"]["nodes"]
    assert validate["line_end"] > validate["line_start"]


def test_query_column_member_is_resolved_only_when_present_in_query_elements(tmp_path):
    graph = _graph()
    graph.execute("INSERT INTO objects VALUES(?,?,?,?)",
                  ("Query 50006", "Query", 50006, "Inventory Query"))
    source = tmp_path / "query_member.txt"
    source.write_text("""OBJECT Query 50006 Inventory Query
  ELEMENTS
    { 1 ; ; Item_No ; Column ; DataItem=ItemLedgerEntry; SourceExpr="Item No." }
  CODE

OBJECT Codeunit 50003 Caller
  CODE
    VAR
      InventoryQuery : Query 50006;
    BEGIN
      InventoryQuery.Item_No;
      InventoryQuery.Unknown_Member;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    by_method = {item["method"]: item for item in result["typed_variable_calls"]}
    assert by_method["Item_No"]["resolution"] == "typed_query_column_reference"
    assert by_method["Item_No"]["method_semantics"] == "query_column_reference"
    assert by_method["Item_No"]["target_procedure"] is None
    assert by_method["Unknown_Member"]["resolution"] == "typed_query_member_unverified"
    assert by_method["Unknown_Member"]["method_semantics"] == "query_member_reference_unverified"


def test_dynamic_run_balances_nested_calls_and_quoted_parentheses(tmp_path):
    graph = _graph()
    graph.execute("INSERT INTO objects VALUES(?,?,?,?)",
                  ("Codeunit 50070", "Codeunit", 50070, "Sales-Disc. (Yes/No)"))
    graph.execute("INSERT INTO objects VALUES(?,?,?,?)",
                  ("Page 50071", "Page", 50071, "Chart of Accounts (G/L)"))
    graph.execute("INSERT INTO objects VALUES(?,?,?,?)",
                  ("Page 50072", "Page", 50072, "Routing"))
    graph.execute("INSERT INTO objects VALUES(?,?,?,?)",
                  ("Page 50073", "Page", 50073, "PageID"))
    source = tmp_path / "balanced_runs.txt"
    source.write_text("""OBJECT Codeunit 50080 Caller
  CODE
    BEGIN
      CODEUNIT.RUN(CODEUNIT::"Sales-Disc. (Yes/No)");
      PAGE.RUN(PAGE::"Chart of Accounts (G/L)");
      PAGE.RUN(PAGE::Routing);
      PAGE.RUN(PageID);
      PAGE.RUN(0, Rec);
      PAGE.RUN(0);
      REPORT.RUN(GetReportID(UserID, Usage));
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    by_expression = {item["expression"]: item for item in result["dynamic_run_targets"]}
    assert by_expression['CODEUNIT::"Sales-Disc. (Yes/No)"']["resolved_target"] == "Codeunit 50070"
    assert by_expression['PAGE::"Chart of Accounts (G/L)"']["resolved_target"] == "Page 50071"
    assert by_expression["PAGE::Routing"]["resolved_target"] == "Page 50072"
    assert by_expression["PageID"]["resolved_target"] is None
    page_zero = [item for item in result["dynamic_run_targets"] if item["resolved_target"] == "Page 0"]
    assert len(page_zero) == 2
    assert sorted(item["argument_count"] for item in page_zero) == [1, 2]
    assert sorted(item["arguments"] for item in page_zero) == [["0"], ["0", "Rec"]]
    nested = by_expression["GetReportID(UserID, Usage)"]
    assert nested["resolved_target"] is None
    assert nested["arguments"] == ["GetReportID(UserID, Usage)"]
    assert nested["argument_count"] == 1
    assert nested["caller_object"] == "Codeunit 50080"
    assert nested["line"] is not None


def test_typed_call_line_number_reports_actual_source_line(tmp_path):
    graph = sqlite3.connect(":memory:")
    graph.execute("CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT)")
    graph.execute("CREATE TABLE procedures(node TEXT PRIMARY KEY, object_node TEXT, name TEXT)")
    graph.executemany("INSERT INTO objects VALUES(?,?,?,?)", [("Codeunit 50001", "Codeunit", 50001, "Worker")])
    graph.executemany("INSERT INTO procedures VALUES(?,?,?)", [("Codeunit 50001.DoWork", "Codeunit 50001", "DoWork")])
    source = tmp_path / "typed_line.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    assert len(result["typed_variable_calls"]) == 1
    assert result["typed_variable_calls"][0]["line"] == 6


def test_typed_call_line_number_across_multiple_procedures(tmp_path):
    graph = sqlite3.connect(":memory:")
    graph.execute("CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT)")
    graph.execute("CREATE TABLE procedures(node TEXT PRIMARY KEY, object_node TEXT, name TEXT)")
    graph.executemany("INSERT INTO objects VALUES(?,?,?,?)", [("Codeunit 50001", "Codeunit", 50001, "Worker")])
    graph.executemany("INSERT INTO procedures VALUES(?,?,?)", [("Codeunit 50001.DoWork", "Codeunit 50001", "DoWork")])
    source = tmp_path / "typed_multi_line.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE First()
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;

    LOCAL PROCEDURE Second()
    VAR
      Worker : Codeunit 50001;
    BEGIN
      Worker.DoWork;
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    by_scope = {item["caller_scope"]: item["line"] for item in result["typed_variable_calls"]}
    assert by_scope == {"First": 7, "Second": 14}


def test_dynamic_run_line_number_reports_actual_source_line(tmp_path):
    graph = sqlite3.connect(":memory:")
    graph.execute("CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT)")
    graph.executemany("INSERT INTO objects VALUES(?,?,?,?)", [("Codeunit 50001", "Codeunit", 50001, "Worker")])
    source = tmp_path / "run_line.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    BEGIN
      Worker := 50001;
      CODEUNIT.RUN(Worker);
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    assert len(result["dynamic_run_targets"]) == 1
    assert result["dynamic_run_targets"][0]["line"] == 5


def test_dynamic_run_line_number_across_multiple_procedures(tmp_path):
    graph = sqlite3.connect(":memory:")
    graph.execute("CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INTEGER, name TEXT)")
    graph.executemany("INSERT INTO objects VALUES(?,?,?,?)", [("Codeunit 50001", "Codeunit", 50001, "Worker")])
    source = tmp_path / "run_multi_line.txt"
    source.write_text("""OBJECT Codeunit 50002 Subscriber
  CODE
    LOCAL PROCEDURE First()
    VAR
      RunID : Integer;
    BEGIN
      RunID := 50001;
      CODEUNIT.RUN(RunID);
    END;

    LOCAL PROCEDURE Second()
    VAR
      RunID : Integer;
    BEGIN
      RunID := 50001;
      CODEUNIT.RUN(RunID);
    END;
""", encoding="utf-8")
    result = discover_extended_entrypoints([str(source)], graph)
    by_scope = {item["caller_scope"]: item["line"] for item in result["dynamic_run_targets"]}
    assert by_scope == {"First": 8, "Second": 16}

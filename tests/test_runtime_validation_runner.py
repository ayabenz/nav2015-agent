from scripts.validate_extended_entrypoints import build_validation_summary, decide_inventory_dispatch


def test_build_validation_summary_separates_static_evidence_from_runtime_execution():
    source_objects = [
        {"node": "Page 42"},
        {"node": "Codeunit 80"},
        {"node": "Table 36"},
    ]
    extracted = {
        "typed_variable_calls": [
            {"target_procedure": "Codeunit 80.Post", "method_semantics": "procedure_call"},
            {"target_procedure": None, "resolution": "typed_object_builtin_method", "method_semantics": "platform_api",
             "target_object": "Page 42"},
            {"target_procedure": None, "resolution": "typed_object_resolved_procedure_unresolved",
             "method_semantics": "unresolved_procedure", "target_object": "Missing Page 1"},
            {"target_procedure": None, "resolution": "typed_query_member_unverified",
             "method_semantics": "query_member_reference_unverified", "target_object": "Query 7150"},
        ],
        "dynamic_run_targets": [
            {"resolved_target": "Codeunit 80", "target_indexed": True},
            {"run_kind": "Page", "resolved_target": "Page 0", "target_indexed": False,
             "argument_count": 2},
            {"resolved_target": None, "target_indexed": None},
        ],
        "event_subscribers": [
            {"publisher_declaration_found": True},
            {"publisher_declaration_found": False},
        ],
        "event_publishers": [{"event_name": "OnBeforePost"}],
        "job_queue_evidence": [
            {"kind": "standard_job_queue_entry_table"},
            {"kind": "job_queue_source_consumer_candidate"},
        ],
        "table_field_triggers": [
            {"field_id": 1, "field_name": "Status", "line_start": 10, "line_end": 20,
             "control_flow": {}, "branch_call_mapping": [], "trigger": "OnValidate"},
            {"field_id": 2, "field_name": "Blocked", "line_start": 21, "line_end": 30,
             "control_flow": {}, "branch_call_mapping": [{"entry_id": "Table 36.Field[2].OnValidate.IF.THEN"}],
             "trigger": "OnValidate"},
        ],
        "semantics": {"limitations": ["static-only"]},
    }
    result = build_validation_summary(
        source_objects,
        {"Page 42", "Codeunit 80", "Table 36", "Report 50000"},
        extracted,
        {"event_subscriber_attributes": 0, "event_publisher_attributes": 0},
    )
    assert result["source_object_count"] == 3
    assert result["graph_objects_missing_from_source"] == ["report 50000"]
    assert result["features"]["typed_codeunit_and_object_variable_calls"]["resolved_procedure_count"] == 1
    assert result["features"]["typed_codeunit_and_object_variable_calls"]["builtin_method_count"] == 1
    assert result["features"]["typed_codeunit_and_object_variable_calls"]["platform_api_method_count"] == 1
    assert result["features"]["typed_codeunit_and_object_variable_calls"]["unresolved_procedure_count"] == 1
    assert result["features"]["typed_codeunit_and_object_variable_calls"]["query_member_unverified_count"] == 1
    assert result["features"]["dynamic_run"]["unresolved_count"] == 1
    assert result["features"]["dynamic_run"]["zero_id_target_count"] == 1
    assert result["features"]["dynamic_run"]["page_zero_special_dispatch_count"] == 1
    assert result["features"]["dynamic_run"]["page_zero_with_record_argument_count"] == 1
    assert result["features"]["dynamic_run"]["page_zero_without_record_argument_count"] == 0
    assert result["features"]["dynamic_run"]["resolved_but_not_indexed_count"] == 0
    assert result["features"]["event_subscriber"]["matched_subscriber_count"] == 1
    assert result["features"]["job_queue"]["standard_job_queue_table_present"] is True
    assert result["features"]["individual_table_field_triggers"]["with_branch_mapping"] == 1
    assert result["features"]["event_subscriber"]["status"] == "observed"
    assert result["semantics"]["nav_runtime_executed"] is False
    assert result["semantics"]["runtime_invocation_proven"] is False



def test_event_marker_audit_distinguishes_absent_constructs_from_extraction_mismatch():
    source_objects = [{"node": "Codeunit 80"}]
    no_events = {
        "typed_variable_calls": [], "dynamic_run_targets": [],
        "event_subscribers": [], "event_publishers": [],
        "job_queue_evidence": [], "table_field_triggers": [],
    }
    absent = build_validation_summary(
        source_objects, {"Codeunit 80"}, no_events,
        {"event_subscriber_attributes": 0, "event_publisher_attributes": 0},
    )
    mismatch = build_validation_summary(
        source_objects, {"Codeunit 80"}, no_events,
        {"event_subscriber_attributes": 2, "event_publisher_attributes": 1},
    )
    assert absent["features"]["event_subscriber"]["status"] == "no_matching_source_constructs"
    assert mismatch["features"]["event_subscriber"]["status"] == "extraction_mismatch"


def test_decide_inventory_dispatch_dispatches_when_clear():
    assert decide_inventory_dispatch(blocked=False, complete=False, active_runs=0) == "dispatch"


def test_decide_inventory_dispatch_skips_when_blocked():
    assert decide_inventory_dispatch(blocked=True, complete=False, active_runs=0) == "skip_blocked"


def test_decide_inventory_dispatch_skips_when_complete():
    assert decide_inventory_dispatch(blocked=False, complete=True, active_runs=0) == "skip_complete"


def test_decide_inventory_dispatch_skips_when_active_run_exists():
    assert decide_inventory_dispatch(blocked=False, complete=False, active_runs=1) == "skip_active"


def test_decide_inventory_dispatch_blocked_takes_precedence_over_complete():
    assert decide_inventory_dispatch(blocked=True, complete=True, active_runs=0) == "skip_blocked"


def test_decide_inventory_dispatch_never_raises_and_returns_valid_decision():
    valid = {"dispatch", "skip_blocked", "skip_complete", "skip_active"}
    for blocked in (False, True):
        for complete in (False, True):
            for active_runs in (0, 1, 3):
                decision = decide_inventory_dispatch(blocked=blocked, complete=complete, active_runs=active_runs)
                assert decision in valid
                if blocked:
                    assert decision == "skip_blocked"
                elif complete:
                    assert decision == "skip_complete"
                elif active_runs > 0:
                    assert decision == "skip_active"
                else:
                    assert decision == "dispatch"

from scripts.validate_extended_entrypoints import build_validation_summary


def test_build_validation_summary_separates_static_evidence_from_runtime_execution():
    source_objects = [
        {"node": "Page 42"},
        {"node": "Codeunit 80"},
        {"node": "Table 36"},
    ]
    extracted = {
        "typed_variable_calls": [
            {"target_procedure": "Codeunit 80.Post"},
            {"target_procedure": None},
        ],
        "dynamic_run_targets": [
            {"resolved_target": "Codeunit 80", "target_indexed": True},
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
    assert result["features"]["dynamic_run"]["unresolved_count"] == 1
    assert result["features"]["event_subscriber"]["matched_subscriber_count"] == 1
    assert result["features"]["job_queue"]["standard_job_queue_table_present"] is True
    assert result["features"]["individual_table_field_triggers"]["with_branch_mapping"] == 1
    assert result["features"]["event_subscriber"]["status"] == "no_matching_source_constructs"
    assert result["semantics"]["nav_runtime_executed"] is False
    assert result["semantics"]["runtime_invocation_proven"] is False

"""Original C/AL Table trigger evidence; no assumption of successful execution."""
from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.record_trigger_lineage import attach_record_trigger_lineage


SOURCE = """OBJECT Table 90301 Synthetic Journal
{
  FIELDS
  {
    { 1 ; ; Status ; Code20 }
  }
  CODE
  {
    OnModify()
    BEGIN
      IF Status = 'Blocked' THEN
        ERROR('Blocked');
    END;

    OnDelete()
    BEGIN
      MESSAGE('Deleting');
    END;
  }
}"""


def _events(cal):
    return analyze_assignment_flow(
        analyze_control_flow(cal)["nodes"], "caller.txt")["events"]


def _link(cal, *, source=True):
    originals = ({90301: {"source_file": "table90301.txt",
                          "source_sha256": "f" * 64,
                          "object_text": SOURCE}} if source else {})
    events = _events(cal)
    report = attach_record_trigger_lineage(
        events, {"journal": 90301}, originals)
    candidate = next(x for x in events
                     if x["kind"] == "record_mutation_candidate")
    return candidate["record_trigger_lineage"], report


def test_modify_true_links_original_table_onmodify_as_possible_source():
    linked, report = _link("Journal.MODIFY(TRUE);")
    assert linked["trigger"] == "OnModify"
    assert linked["trigger_request"] == "explicit_true"
    assert linked["trigger_may_run"] is True
    assert linked["table_trigger_source_verified"] is True
    assert linked["candidate"]["entry_id"] == "Table 90301.OnModify"
    assert linked["candidate"]["source_sha256"] == "f" * 64
    assert linked["candidate"]["source_file"] == "table90301.txt"
    assert linked["candidate"]["line_start"] > 0
    assert linked["candidate"]["runtime_invoked"] is False
    assert linked["trigger_code_execution_verified"] is False
    trigger_body = linked["trigger_body_possible_effects"]
    assert trigger_body["status"] == "source_attested_static_body"
    assert trigger_body["source_line_attested"] is True
    assert trigger_body["source_sha256"] == "f" * 64
    assert trigger_body["possible_effect_count"] == 1
    error = trigger_body["effects"][0]
    assert error["possible_effect"]["kind"] == "terminal_statement"
    assert error["cause"][0]["condition"] == "Status = 'Blocked'"
    assert error["claim_status"] == "Conditional"
    assert trigger_body["trigger_code_execution_verified"] is False
    assert report["source_attested_trigger_candidates"] == 1


def test_modify_false_and_default_do_not_claim_trigger_execution():
    for cal in ("Journal.MODIFY;", "Journal.MODIFY(FALSE);",
                "Journal.DELETEALL(FALSE);"):
        linked, report = _link(cal)
        assert linked["status"] == "disabled_by_static_runtrigger_flag"
        assert linked["candidate"] is None
        assert linked["trigger_may_run"] is False
        assert linked["trigger_code_execution_verified"] is False
        assert report["source_attested_trigger_candidates"] == 0


def test_dynamic_boolean_retains_potential_but_not_proven_trigger_execution():
    linked, report = _link("Journal.MODIFY(ShouldRun);")
    assert linked["status"] == "source_attested_conditional_on_runtrigger"
    assert linked["trigger_may_run"] is None
    assert linked["candidate"]["entry_id"] == "Table 90301.OnModify"
    assert report["trigger_effects_semantically_verified"] is False


def test_original_table_missing_fails_closed_for_trigger_provenance():
    linked, report = _link("Journal.MODIFY(TRUE);", source=False)
    assert linked["status"] == "record_type_or_original_table_source_unavailable"
    assert linked["candidate"] is None
    assert linked["table_trigger_source_verified"] is False
    assert report["unresolved_trigger_candidates"] == 1


def test_field_validate_does_not_invent_table_level_onvalidate_source():
    linked, report = _link('Journal.VALIDATE("Status",CodeValue);')
    assert linked["trigger"] == "OnValidate"
    assert linked["candidate"] is None
    assert linked["status"] == "field_onvalidate_declaration_not_attested"
    assert report["unresolved_trigger_candidates"] == 1


def test_source_trigger_attestation_budget_is_disclosed():
    events = _events("Journal.MODIFY(TRUE);\nJournal.DELETE(TRUE);")
    originals = {90301: {"source_file": "table90301.txt",
                         "source_sha256": "f" * 64, "object_text": SOURCE}}
    report = attach_record_trigger_lineage(
        events, {"journal": 90301}, originals, max_attestations=1)
    assert report["truncated"] is True
    assert report["source_attested_trigger_candidates"] == 1
    assert any(e.get("record_trigger_lineage", {}).get("status") ==
               "trigger_attestation_budget_exhausted" for e in events)


def test_field_validate_attests_exact_original_table_field_trigger_line():
    source = SOURCE.replace(
        "{ 1 ; ; Status ; Code20 }",
        "{ 1 ; ; Status ; Code20 ;OnValidate=BEGIN\n"
        "      ERROR('Invalid status');\n"
        "    END; }",
    )
    originals = {90301: {
        "source_file": "table90301.txt",
        "source_sha256": "e" * 64,
        "object_text": source,
        "object_line_start": 200,
    }}
    events = _events('Journal.VALIDATE("Status",CodeValue);')
    report = attach_record_trigger_lineage(
        events, {"journal": 90301}, originals)
    event = next(e for e in events if e["kind"] == "record_mutation_candidate")
    linked = event["record_trigger_lineage"]
    assert linked["status"] == "source_attested_potential_field_validation"
    assert linked["table_trigger_source_verified"] is True
    assert linked["field"]["id"] == 1
    assert linked["candidate"]["entry_id"] == "Table 90301.Field[1].OnValidate"
    assert linked["candidate"]["source_sha256"] == "e" * 64
    assert linked["candidate"]["line_start"] >= 200
    assert linked["candidate"]["body_extracted"] is False
    assert linked["trigger_code_execution_verified"] is False
    assert report["source_attested_trigger_candidates"] == 1


def test_missing_field_onvalidate_declaration_is_not_a_claim_of_no_validation():
    linked, report = _link('Journal.VALIDATE("Status",CodeValue);')
    assert linked["status"] == "field_onvalidate_declaration_not_attested"
    assert linked["field"]["id"] == 1
    assert linked["table_trigger_source_verified"] is False
    assert report["unresolved_trigger_candidates"] == 1

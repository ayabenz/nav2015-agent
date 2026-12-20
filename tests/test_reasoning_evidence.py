"""Domain-independent reasoning negative controls (no hardcoded WMS answer set)."""
from nav_ai.reasoning_evidence import observe_statement, plan_intent, reason_evidence


def _evidence(lines, path="codeunit/Codeunit782.txt", procedure="InspectTransfer"):
    return [{
        "verified": True, "path": path, "line": 2,
        "procedure": procedure, "source_sha256": "f" * 64,
        "context": [{"line": i+1, "statement": line} for i, line in enumerate(lines)],
    }]


def test_enumeration_targets_values_not_object_names():
    plan = plan_intent("Gudang mana saja yang sudah memakai sistem WMS",
                       ["location", "warehouse"])
    assert plan["question_type"] == "enumeration"
    assert plan["runtime_state_required"] is True
    assert "candidate_value" in plan["evidence_requirements"]
    assert "membership_proof" in plan["evidence_requirements"]
    assert plan["complete_without_runtime"] is False


def test_reverse_and_forward_reasoning_same_contract_for_any_domain():
    reverse = plan_intent("Mengapa approval Purchase Order ditolak?")
    forward = plan_intent("Apa dampak perubahan customer credit limit?")
    assert reverse["direction"] == "reverse"
    assert "incoming_calls" in reverse["evidence_requirements"]
    assert forward["direction"] == "forward"
    assert "outgoing_calls" in forward["evidence_requirements"]


def test_literals_assignments_options_and_exclusion_polarity():
    assignment = observe_statement("LocationCode := 'ABC-01';")
    assert assignment["assignment"]["target"] == "LocationCode"
    assert assignment["assignment"]["direct_literal"] is True
    assert assignment["values"][0]["value"] == "ABC-01"
    exclusion = observe_statement("Location.SETFILTER(\"Code\",'<>ABC&<>XYZ');")
    assert exclusion["values"][0]["polarity"] == "exclusion"
    assert exclusion["values"][0]["field_membership_proven"] is False
    option = observe_statement("IF SalesHeader.Status = SalesHeader.Status::Released THEN")
    assert option["condition_present"] is True
    assert option["options"] == [{"reference": "SalesHeader.Status", "option": "Released"}]


def test_literals_in_comments_and_printed_strings_do_not_become_entity_values():
    assert observe_statement("// LocationCode := 'XYZ';")["values"] == []
    assert observe_statement("MESSAGE('LocationCode := ''XYZ'';');")["values"] == []


def test_rank_values_and_local_assignment_provenance_without_runtime_claims():
    evidence = _evidence([
        "PROCEDURE InspectTransfer()",
        "LocationCode := 'RG-17';",
        "IF TransferLine.LocationCode = LocationCode THEN",
        "  TransferLine.VALIDATE(LocationCode,LocationCode);",
        "TransferLine.SETFILTER(LocationCode,'<>EXCLUDED');",
    ])
    result = reason_evidence("Daftar location code pada transfer", evidence,
                             ["location", "transfer"])
    assert result["status"] == "evidence_found"
    assert any(x["value"] == "RG-17" for x in result["candidate_values"])
    assert any(x["polarity"] == "exclusion" for x in result["candidate_values"])
    assert result["entity_membership_verified"] is False
    assert result["answer_complete"] is False
    assert result["runtime_verified"] is False
    assert all(v["business_entity_confirmed"] is False for v in result["candidate_values"])


def test_no_evidence_never_claims_answer():
    result = reason_evidence("List customer segments", [])
    assert result["status"] == "no_relevant_facts"
    assert result["facts"] == []
    assert result["answer_complete"] is False


def test_entity_alignment_excludes_unrelated_status_text_from_location_values():
    evidence = _evidence([
        "PROCEDURE InspectLocationStatus()",
        "LocationCode := 'HUB-01';",
        "IF SalesHeader.Status = 'Blocked' THEN",
        "  ERROR('Order blocked');",
    ])
    result = reason_evidence("Daftar location code", evidence, ["location"])
    vals = {v["value"]: v for v in result["candidate_values"]}
    assert vals["HUB-01"]["entity_field_aligned"] is True
    assert vals["Blocked"]["entity_field_aligned"] is False
    from nav_ai.evidence_synthesis import synthesize_evidence
    answer = synthesize_evidence(result)
    assert any(c.get("value") == "HUB-01" for c in answer["claims"])
    assert not any(c.get("value") == "Blocked" for c in answer["claims"])


def test_option_and_numeric_constant_are_source_values_not_runtime_membership():
    evidence = _evidence([
        "PROCEDURE ValidateShippingStatus()",
        "MaxQuantity := 10;",
        "IF ShippingStatus = ShippingStatus::Released THEN",
        "  EXIT(TRUE);",
    ])
    result = reason_evidence("daftar shipping status quantity", evidence,
                             ["shipping", "quantity", "status"])
    values = {v["value"]: v for v in result["candidate_values"]}
    assert values["10"]["kind"] == "number"
    assert values["Released"]["kind"] == "option"
    assert all(v["business_entity_confirmed"] is False for v in values.values())

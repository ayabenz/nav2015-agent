from nav_ai.record_lookup_lineage import annotate_record_lookup_lineage


def test_links_target_setrange_to_explicit_source_record_field():
    analysis = {"lookups": [{
        "record_variable": "Customer", "line": 20, "path_conditions": [],
        "active_filters": [{
            "operation": "SETRANGE", "field": "No.",
            "arguments": ['SalesHeader."Sell-to Customer No."'], "line": 18,
        }],
    }]}
    annotate_record_lookup_lineage(analysis, {"customer": 18, "salesheader": 36})
    lineage = analysis["lookups"][0]["field_to_field_lineage"]
    assert len(lineage) == 1
    assert lineage[0]["target_table_id"] == 18
    assert lineage[0]["target_field"] == "No."
    assert lineage[0]["source_table_id"] == 36
    assert lineage[0]["source_field"] == "Sell-to Customer No."
    assert lineage[0]["status"] == "explicit_field_reference"


def test_links_exact_single_placeholder_setfilter():
    analysis = {"lookups": [{
        "record_variable": "Customer", "line": 20, "active_filters": [{
            "operation": "SETFILTER", "field": "No.",
            "arguments": ["'%1'", 'SalesHeader."Sell-to Customer No."'],
        }],
    }]}
    annotate_record_lookup_lineage(analysis, {"Customer": 18, "SalesHeader": 36})
    assert analysis["lookups"][0]["field_to_field_lineage"][0]["source_field"] == "Sell-to Customer No."


def test_does_not_guess_literal_or_complex_filter_relationships():
    analysis = {"lookups": [{
        "record_variable": "Customer", "line": 20, "active_filters": [
            {"operation": "SETRANGE", "field": "No.", "arguments": ["CustomerNo"]},
            {"operation": "SETRANGE", "field": "No.", "arguments": ["GetCustomerNo()"]},
            {"operation": "SETFILTER", "field": "No.", "arguments": ["'%1|%2'", "CustomerNo", "OtherNo"]},
        ],
    }]}
    annotate_record_lookup_lineage(analysis, {"Customer": 18})
    assert analysis["lookups"][0]["field_to_field_lineage"] == []
    assert analysis["lookups"][0]["lookup_lineage_status"] == "no_proven_field_reference"


def test_ignores_undeclared_source_and_self_reference():
    analysis = {"lookups": [{
        "record_variable": "Customer", "line": 20, "active_filters": [
            {"operation": "SETRANGE", "field": "No.", "arguments": ['Unknown."No."']},
            {"operation": "SETRANGE", "field": "Name", "arguments": ['Customer."Name"']},
        ],
    }]}
    annotate_record_lookup_lineage(analysis, {"Customer": 18})
    assert analysis["lookups"][0]["field_to_field_lineage"] == []


def test_resolves_local_alias_to_explicit_source_record_field():
    analysis = {"lookups": [{
        "record_variable": "Customer", "line": 24, "active_filters": [{
            "operation": "SETRANGE", "field": "No.", "arguments": ["CustomerNo"],
            "argument_value_resolution": [{
                "status": "partially_resolved",
                "assignment": {"expression": 'SalesHeader."Sell-to Customer No."', "line": 20},
                "upstream": {
                    "status": "symbolic_expression",
                    "expression": 'SalesHeader."Sell-to Customer No."',
                },
                "evaluated": False,
            }],
        }],
    }]}
    annotate_record_lookup_lineage(analysis, {"Customer": 18, "SalesHeader": 36})
    lineage = analysis["lookups"][0]["field_to_field_lineage"]
    assert len(lineage) == 1
    assert lineage[0]["source_variable"] == "SalesHeader"
    assert lineage[0]["source_field"] == "Sell-to Customer No."


def test_builds_lookup_where_from_source_snapshot_values():
    from nav_ai.record_lookup_lineage import build_lookup_where_from_snapshot

    lookup = {"field_to_field_lineage": [{
        "target_variable": "Customer", "target_table_id": 18, "target_field": "No.",
        "source_variable": "SalesHeader", "source_field": "Sell-to Customer No.",
    }]}
    result = build_lookup_where_from_snapshot(
        lookup, {"SalesHeader": {"Sell-to Customer No.": "C-001"}}
    )
    assert result["status"] == "ready_for_select"
    assert result["where"] == {"No.": "C-001"}
    assert result["runtime_evaluated"] is False


def test_lookup_where_remains_unknown_when_source_record_or_field_is_missing():
    from nav_ai.record_lookup_lineage import build_lookup_where_from_snapshot

    lookup = {"field_to_field_lineage": [{
        "target_variable": "Customer", "target_field": "No.",
        "source_variable": "SalesHeader", "source_field": "Sell-to Customer No.",
    }]}
    assert build_lookup_where_from_snapshot(lookup, {})["status"] == "missing_source_record"
    assert build_lookup_where_from_snapshot(
        lookup, {"SalesHeader": {"No.": "C-001"}}
    )["status"] == "missing_source_field_value"
    assert build_lookup_where_from_snapshot(
        lookup, {"SalesHeader": {"Sell-to Customer No.": None}}
    )["status"] == "missing_source_field_value"


def test_lookup_where_rejects_conflicting_values_for_same_target_field():
    from nav_ai.record_lookup_lineage import build_lookup_where_from_snapshot

    lookup = {"field_to_field_lineage": [
        {"target_variable": "Customer", "target_field": "No.",
         "source_variable": "SalesHeader", "source_field": "Sell-to Customer No."},
        {"target_variable": "Customer", "target_field": "No.",
         "source_variable": "InvoiceHeader", "source_field": "Bill-to Customer No."},
    ]}
    result = build_lookup_where_from_snapshot(lookup, {
        "SalesHeader": {"Sell-to Customer No.": "C-001"},
        "InvoiceHeader": {"Bill-to Customer No.": "C-002"},
    })
    assert result["status"] == "ambiguous_conflicting_values"
    assert result["where"] == {}

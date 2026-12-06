from nav_ai.analysis.record_lookup_lineage import annotate_record_lookup_lineage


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
    from nav_ai.analysis.record_lookup_lineage import build_lookup_where_from_snapshot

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
    from nav_ai.analysis.record_lookup_lineage import build_lookup_where_from_snapshot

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
    from nav_ai.analysis.record_lookup_lineage import build_lookup_where_from_snapshot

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


def test_remaps_record_lookup_lineage_through_direct_var_arguments():
    from nav_ai.analysis.record_lookup_lineage import remap_record_lookup_lineage_through_call

    binding = {"call_sites": [{
        "caller_object": "Codeunit 50080",
        "source_file": "caller.txt",
        "line": 42,
        "evidence": "direct_static_call_syntax",
        "arguments": [
            {"parameter": "Customer", "argument": "Cust", "binding_kind": "record_variable",
             "type_match": True, "argument_record_type": "Table 18"},
            {"parameter": "SalesHeader", "argument": "SalesHdr", "binding_kind": "record_variable",
             "type_match": True, "argument_record_type": "Table 36"},
        ],
    }]}
    lookups = [{
        "record_variable": "Customer",
        "field_to_field_lineage": [{
            "target_variable": "Customer", "target_table_id": 18,
            "target_field": "No.", "source_variable": "SalesHeader",
            "source_table_id": 36, "source_field": "Sell-to Customer No.",
        }],
    }]
    mapped = remap_record_lookup_lineage_through_call(lookups, binding)
    assert len(mapped) == 1
    assert mapped[0]["record_variable"] == "Cust"
    lineage = mapped[0]["field_to_field_lineage"][0]
    assert lineage["target_variable"] == "Cust"
    assert lineage["source_variable"] == "SalesHdr"
    assert mapped[0]["call_site"]["line"] == 42
    assert mapped[0]["runtime_evaluated"] is False
    assert lookups[0]["record_variable"] == "Customer"


def test_does_not_remap_record_expression_or_type_mismatch():
    from nav_ai.analysis.record_lookup_lineage import remap_record_lookup_lineage_through_call

    binding = {"call_sites": [{
        "line": 12,
        "arguments": [
            {"parameter": "Customer", "argument": "GetCustomer()", "binding_kind": "symbolic_expression",
             "type_match": "unresolved"},
            {"parameter": "SalesHeader", "argument": "OtherHeader", "binding_kind": "record_variable",
             "type_match": False},
        ],
    }]}
    lookups = [{
        "record_variable": "Customer",
        "field_to_field_lineage": [{
            "target_variable": "Customer", "target_field": "No.",
            "source_variable": "SalesHeader", "source_field": "Sell-to Customer No.",
        }],
    }]
    mapped = remap_record_lookup_lineage_through_call(lookups, binding)
    assert mapped[0]["record_variable"] == "Customer"
    assert mapped[0]["field_to_field_lineage"][0]["source_variable"] == "SalesHeader"


def test_composes_direct_call_binding_with_callee_lookup_lineage():
    from nav_ai.analysis.record_lookup_lineage import analyze_interprocedural_record_lookup_lineage

    caller = """OBJECT Codeunit 50080 Caller
    {
      CODE
      {
        VAR
          CU : Codeunit 50107;
          Cust : Record 18;
          SalesHdr : Record 36;
        BEGIN
          CU.ProcessCustomer(Cust, SalesHdr);
        END;
      }
    }"""
    callee = """OBJECT Codeunit 50107 Customer Lookup
    {
      CODE
      {
        PROCEDURE ProcessCustomer@1(VAR Customer@1000 : Record 18; SalesHeader@1001 : Record 36);
        BEGIN
          Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.");
        END;
      }
    }"""
    analysis = {"lookups": [{
        "record_variable": "Customer",
        "line": 12,
        "field_to_field_lineage": [{
            "target_variable": "Customer", "target_table_id": 18,
            "target_field": "No.", "source_variable": "SalesHeader",
            "source_table_id": 36, "source_field": "Sell-to Customer No.",
        }],
    }]}
    result = analyze_interprocedural_record_lookup_lineage(
        caller, callee, "ProcessCustomer", analysis, "caller.txt", "callee.txt"
    )
    assert result["call_site_count"] == 1
    assert result["propagated_lookup_count"] == 1
    propagated = result["propagated_lookups"][0]
    assert propagated["record_variable"] == "Cust"
    lineage = propagated["field_to_field_lineage"][0]
    assert lineage["target_variable"] == "Cust"
    assert lineage["source_variable"] == "SalesHdr"
    assert propagated["call_site"]["line"] > 0
    assert result["runtime_evaluated"] is False


def test_interprocedural_lookup_lineage_keeps_separate_callsite_alternatives():
    from nav_ai.analysis.record_lookup_lineage import analyze_interprocedural_record_lookup_lineage

    caller = """OBJECT Codeunit 50080 Caller
    {
      CODE
      {
        VAR
          CU : Codeunit 50107;
          CustA : Record 18;
          CustB : Record 18;
          SalesHdr : Record 36;
        BEGIN
          CU.ProcessCustomer(CustA, SalesHdr);
          CU.ProcessCustomer(CustB, SalesHdr);
        END;
      }
    }"""
    callee = """OBJECT Codeunit 50107 Customer Lookup
    {
      CODE
      {
        PROCEDURE ProcessCustomer@1(VAR Customer@1000 : Record 18; SalesHeader@1001 : Record 36);
        BEGIN
          Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.");
        END;
      }
    }"""
    analysis = {"lookups": [{
        "record_variable": "Customer",
        "field_to_field_lineage": [{
            "target_variable": "Customer", "target_field": "No.",
            "source_variable": "SalesHeader", "source_field": "Sell-to Customer No.",
        }],
    }]}
    result = analyze_interprocedural_record_lookup_lineage(
        caller, callee, "ProcessCustomer", analysis
    )
    assert [x["record_variable"] for x in result["propagated_lookups"]] == ["CustA", "CustB"]
    assert len({x["call_site"]["line"] for x in result["propagated_lookups"]}) == 2



def test_graph_lookup_select_plan_uses_only_supplied_caller_snapshot():
    from nav_ai.analysis.record_lookup_lineage import build_graph_lookup_select_plans

    analysis = {
        "edges": [{
            "graph_caller": "Codeunit 50081.RunIt",
            "graph_callee": "Codeunit 50107.ProcessCustomer",
            "caller_lookup_effect_map": {
                "42": [{
                    "operation": "FINDFIRST",
                    "record_variable": "Cust",
                    "call_site_line": 42,
                    "callee_line": 17,
                    "field_to_field_lineage": [{
                        "target_variable": "Cust",
                        "target_table_id": 18,
                        "target_field": "No.",
                        "source_variable": "SalesHdr",
                        "source_table_id": 36,
                        "source_field": "Sell-to Customer No.",
                    }],
                }]
            },
        }]
    }
    result = build_graph_lookup_select_plans(
        analysis, {"SalesHdr": {"Sell-to Customer No.": "C-100"}}
    )
    assert result["plan_count"] == 1
    plan = result["plans"][0]
    assert plan["target_variable"] == "Cust"
    assert plan["target_table_id"] == 18
    assert plan["where"] == {"No.": "C-100"}
    assert plan["status"] == "ready_for_select"
    assert plan["result"] == "unknown_static"
    assert plan["runtime_evaluated"] is False


def test_graph_lookup_select_plan_keeps_missing_snapshot_value_unresolved():
    from nav_ai.analysis.record_lookup_lineage import build_graph_lookup_select_plans

    analysis = {
        "edges": [{
            "caller_lookup_effect_map": {
                "8": [{
                    "operation": "FINDFIRST",
                    "record_variable": "Cust",
                    "field_to_field_lineage": [{
                        "target_variable": "Cust",
                        "target_table_id": 18,
                        "target_field": "No.",
                        "source_variable": "SalesHdr",
                        "source_field": "Sell-to Customer No.",
                    }],
                }]
            }
        }]
    }
    result = build_graph_lookup_select_plans(analysis, {"SalesHdr": {}})
    assert result["plan_count"] == 0
    assert result["unresolved_count"] == 1
    assert result["unresolved"][0]["status"] == "missing_source_field_value"
    assert result["unresolved"][0]["where"] == {}

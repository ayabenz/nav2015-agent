from nav_ai.analysis.interprocedural import (analyze_direct_call_bindings, build_caller_var_effect_map,
                                    annotate_callsite_boolean_branches)

CALLEE = """OBJECT Codeunit 50107 Block Stocktake
{
  CODE
  {
    PROCEDURE BlockStocktakeSalesHeader@1(SalesHeader@1003 : Record 36;CreateWhseShipment@1000 : Boolean);
    BEGIN
      IF SalesHeader."No." <> '' THEN;
    END;
  }
}"""

CALLER = """OBJECT Codeunit 50081 Sales-Post (Y/N) Ship
{
  PROPERTIES
  {
    TableNo=36;
    OnRun=VAR
            CUBlockStocktake@1000 : Codeunit 50107;
          BEGIN
            CUBlockStocktake.BlockStocktakeSalesHeader(Rec, FALSE);
          END;
  }
  CODE
  {
  }
}"""


def test_direct_call_binds_record_rec_and_boolean_argument():
    result = analyze_direct_call_bindings(
        CALLER, CALLEE, "BlockStocktakeSalesHeader", "caller.txt", "callee.txt"
    )
    assert len(result["call_sites"]) == 1
    args = result["call_sites"][0]["arguments"]
    assert args[0]["parameter"] == "SalesHeader"
    assert args[0]["argument"] == "Rec"
    assert args[0]["argument_record_type"] == "Table 36"
    assert args[0]["type_match"] is True
    assert args[1]["argument"] == "FALSE"
    assert args[1]["type_match"] == "compatible_literal"
    assert args[1]["by_reference"] is False


def test_ignores_commented_call_sites():
    caller = CALLER.replace(
        "CUBlockStocktake.BlockStocktakeSalesHeader(Rec, FALSE);",
        "// CUBlockStocktake.BlockStocktakeSalesHeader(Rec, FALSE);"
    )
    result = analyze_direct_call_bindings(
        caller, CALLEE, "BlockStocktakeSalesHeader", "caller.txt", "callee.txt"
    )
    assert result["call_sites"] == []


def test_does_not_bind_same_named_method_on_wrong_codeunit():
    caller = CALLER.replace(
        "CUBlockStocktake@1000 : Codeunit 50107;",
        "CUBlockStocktake@1000 : Codeunit 80;"
    )
    result = analyze_direct_call_bindings(
        caller, CALLEE, "BlockStocktakeSalesHeader", "caller.txt", "callee.txt"
    )
    assert result["call_sites"] == []



def test_maps_only_unconditional_var_mutations_to_caller_state():
    binding = {
        "call_sites": [{
            "line": 12,
            "var_parameter_effects": [{
                "parameter": "SalesHeader",
                "caller_argument": "Rec",
                "mutations": [
                    {"target": "SalesHeader.Status", "expression": "Status::Released",
                     "line": 8, "source_file": "callee.txt", "path": []},
                    {"target": "SalesHeader.Blocked", "expression": "TRUE",
                     "line": 10, "source_file": "callee.txt",
                     "path": [{"if": "DoBlock", "outcome": True}]},
                ],
            }],
        }],
    }
    mapped = build_caller_var_effect_map(binding)
    assert len(mapped[12]) == 1
    assert mapped[12][0]["target"] == "Rec.Status"
    assert mapped[12][0]["mapping"] == "var_record_field_argument"


def test_does_not_map_complex_var_argument_expression():
    binding = {
        "call_sites": [{
            "line": 4,
            "var_parameter_effects": [{
                "parameter": "Status",
                "caller_argument": "GetStatus()",
                "mutations": [{"target": "Status", "expression": "'Released'", "path": []}],
            }],
        }],
    }
    assert build_caller_var_effect_map(binding) == {}



def test_boolean_literal_call_specializes_matching_if_branch():
    nodes = [{
        "type": "if",
        "condition": "CreateWhseShipment",
        "true_branch": {"type": "statement", "source": "CreateShipment;"},
        "false_branch": {"type": "statement", "source": "NormalShip;"},
    }]
    binding = {
        "call_sites": [{
            "caller_object": "Codeunit 50081",
            "source_file": "caller.txt",
            "line": 14,
            "arguments": [{
                "parameter": "CreateWhseShipment",
                "formal_type": "Boolean",
                "argument": "FALSE",
                "type_match": "compatible_literal",
            }],
        }],
    }
    annotate_callsite_boolean_branches(nodes, binding)
    annotation = nodes[0]["call_site_specializations"][0]
    assert annotation["compatible_if_outcome"] is False
    assert annotation["incompatible_if_outcome"] is True
    assert annotation["actual_argument"] == "FALSE"
    assert annotation["runtime_evaluated"] is False


def test_boolean_specialization_does_not_guess_complex_condition():
    nodes = [{"type": "if", "condition": "CreateWhseShipment OR IsPreview"}]
    binding = {"call_sites": [{
        "arguments": [{
            "parameter": "CreateWhseShipment", "formal_type": "Boolean",
            "argument": "FALSE", "type_match": "compatible_literal",
        }],
    }]}
    annotate_callsite_boolean_branches(nodes, binding)
    assert "call_site_specializations" not in nodes[0]



def test_datascrip_style_false_argument_selects_else_path():
    callee = CALLEE.replace(
        "IF SalesHeader.",
        "IF CreateWhseShipment THEN CreateShipment;\\n      IF SalesHeader.",
    )
    binding = analyze_direct_call_bindings(CALLER, callee, "BlockStocktakeSalesHeader")
    nodes = [{"type": "if", "condition": "CreateWhseShipment"}]
    annotate_callsite_boolean_branches(nodes, binding)
    annotation = nodes[0]["call_site_specializations"][0]
    assert annotation["actual_argument"] == "FALSE"
    assert annotation["compatible_if_outcome"] is False


def test_discovers_direct_bindings_from_dependency_graph_and_source_catalog():
    import sqlite3

    from nav_ai.analysis.interprocedural import discover_direct_call_bindings_from_graph

    caller = """OBJECT Codeunit 50081 Caller
    {
      CODE
      {
        PROCEDURE RunIt@1();
        VAR
          CU@1000 : Codeunit 50107;
          Cust@1001 : Record 18;
          SalesHdr@1002 : Record 36;
        BEGIN
          CU.ProcessCustomer(Cust, SalesHdr);
        END;
      }
    }"""
    callee = """OBJECT Codeunit 50107 Customer Lookup
    {
      CODE
      {
        PROCEDURE ProcessCustomer@1(VAR Customer@1000 : Record 18; VAR SalesHeader@1001 : Record 36);
        BEGIN
          Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.");
          Customer.FINDFIRST;
        END;
      }
    }"""
    graph = sqlite3.connect(":memory:")
    graph.executescript("""
        CREATE TABLE procedures(node TEXT, object_node TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO procedures VALUES
          ('Codeunit 50081.RunIt', 'Codeunit 50081'),
          ('Codeunit 50107.ProcessCustomer', 'Codeunit 50107');
        INSERT INTO edges VALUES
          ('Codeunit 50081.RunIt', 'Codeunit 50107.ProcessCustomer', 'CALL');
    """)
    catalog = {
        ("codeunit", 50081): [{
            "raw_block": caller, "source_path": "caller.txt", "source_label": "caller.txt",
        }],
        ("codeunit", 50107): [{
            "raw_block": callee, "source_path": "callee.txt", "source_label": "callee.txt",
        }],
    }

    result = discover_direct_call_bindings_from_graph(
        graph, catalog, "Codeunit 50081", max_depth=2
    )
    assert result["resolved_call_edge_count"] == 1
    edge = result["call_edges"][0]
    assert edge["graph_caller"] == "Codeunit 50081.RunIt"
    assert edge["graph_callee"] == "Codeunit 50107.ProcessCustomer"
    assert len(edge["call_sites"]) == 1
    args = edge["call_sites"][0]["arguments"]
    assert [item["argument"] for item in args] == ["Cust", "SalesHdr"]
    assert [item["type_match"] for item in args] == [True, True]
    assert edge["runtime_evaluated"] is False
    assert result["filter_analysis"]["analysis"] == "bounded_interprocedural_record_filter_effect_composition"
    assert result["filter_analysis"]["analyzed_edge_count"] == 1, result["filter_analysis"]
    filter_edge = result["filter_analysis"]["edges"][0]
    assert filter_edge["status"] == "analyzed"
    assert filter_edge["caller_filter_effect_map"]
    propagated = next(iter(filter_edge["caller_filter_effect_map"].values()))
    assert propagated[0]["record_variable"] == "Cust"
    assert propagated[0]["field"] == "No."
    assert propagated[0]["runtime_evaluated"] is False
    lookup_effects = filter_edge["caller_lookup_effect_map"]
    assert lookup_effects
    lookup = next(iter(lookup_effects.values()))[0]
    assert lookup["record_variable"] == "Cust"
    assert lookup["operation"] == "FINDFIRST"
    assert lookup["active_filters"][0]["field"] == "No."
    assert lookup["field_to_field_lineage"][0]["source_variable"] == "SalesHdr"
    assert lookup["field_to_field_lineage"][0]["source_field"] == "Sell-to Customer No."
    assert lookup["field_to_field_lineage"][0]["target_variable"] == "Cust"
    assert lookup["result"] == "unknown_static"
    assert lookup["runtime_evaluated"] is False
    assert result["runtime_evaluated"] is False


def test_graph_call_binding_keeps_unresolved_source_edges_explicit():
    import sqlite3

    from nav_ai.analysis.interprocedural import discover_direct_call_bindings_from_graph

    graph = sqlite3.connect(":memory:")
    graph.executescript("""
        CREATE TABLE procedures(node TEXT, object_node TEXT);
        CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT);
        INSERT INTO procedures VALUES ('Codeunit 50081.RunIt', 'Codeunit 50081');
        INSERT INTO edges VALUES
          ('Codeunit 50081.RunIt', 'Codeunit 50107.ProcessCustomer', 'CALL');
    """)
    result = discover_direct_call_bindings_from_graph(
        graph, {}, "Codeunit 50081.RunIt"
    )
    assert result["resolved_call_edge_count"] == 0
    assert result["unresolved_edges"][0]["status"] == "missing_or_ambiguous_source"
    assert result["runtime_evaluated"] is False


def test_direct_call_binds_same_object_unqualified_procedure_call():
    source = """OBJECT Codeunit 50090 Same Object
    {
      CODE
      {
        VAR
          Header@1 : Record 36;

        PROCEDURE Run@2();
        BEGIN
          UpdateHeader(Header, TRUE);
          GetLocation;
        END;

        PROCEDURE UpdateHeader@3(VAR SalesHeader@4 : Record 36;DoUpdate@5 : Boolean);
        BEGIN
          SalesHeader.SETRANGE("No.", '1000');
        END;

        PROCEDURE GetLocation@6();
        BEGIN
        END;
      }
    }"""
    result = analyze_direct_call_bindings(
        source, source, "UpdateHeader", "same.txt", "same.txt"
    )
    assert len(result["call_sites"]) == 1
    site = result["call_sites"][0]
    assert site["evidence"] == "same_object_unqualified_call_syntax"
    assert site["receiver"] is None
    assert [arg["argument"] for arg in site["arguments"]] == ["Header", "TRUE"]
    assert site["arguments"][0]["argument_record_type"] == "Table 36"
    assert site["arguments"][1]["type_match"] == "compatible_literal"
    no_arg = analyze_direct_call_bindings(
        source, source, "GetLocation", "same.txt", "same.txt"
    )
    assert len(no_arg["call_sites"]) == 1
    assert no_arg["call_sites"][0]["arguments"] == []
    assert no_arg["call_sites"][0]["evidence"] == "same_object_unqualified_call_syntax"


def test_unqualified_call_is_not_bound_across_different_objects():
    caller = """OBJECT Codeunit 50090 Caller
    {
      CODE
      {
        PROCEDURE Run@1();
        BEGIN
          UpdateHeader(Header, TRUE);
        END;
      }
    }"""
    callee = """OBJECT Codeunit 50091 Callee
    {
      CODE
      {
        PROCEDURE UpdateHeader@1(VAR Header@2 : Record 36;DoUpdate@3 : Boolean);
        BEGIN
        END;
      }
    }"""
    result = analyze_direct_call_bindings(
        caller, callee, "UpdateHeader", "caller.txt", "callee.txt"
    )
    assert result["call_sites"] == []


def test_direct_call_binds_qualified_no_argument_procedure_without_parentheses():
    caller = """OBJECT Codeunit 50092 Caller
    {
      CODE
      {
        VAR
          DimMgt@1 : Codeunit 50093;

        PROCEDURE Run@2();
        BEGIN
          ERROR(DimMgt.GetDimCombErr);
        END;
      }
    }"""
    callee = """OBJECT Codeunit 50093 Dimension Management
    {
      CODE
      {
        PROCEDURE GetDimCombErr@1() : Text[250];
        BEGIN
          EXIT('blocked');
        END;
      }
    }"""
    result = analyze_direct_call_bindings(
        caller, callee, "GetDimCombErr", "caller.txt", "callee.txt"
    )
    assert len(result["call_sites"]) == 1
    assert result["call_sites"][0]["receiver"] == "DimMgt"
    assert result["call_sites"][0]["arguments"] == []


def test_wrong_call_arity_is_explicitly_unresolved_for_var_propagation():
    caller = """OBJECT Codeunit 52010 Caller
{
  CODE
  {
    VAR
      Mutator@1 : Codeunit 52011;
      Header@2 : Record 36;
    PROCEDURE Invoke@3();
    BEGIN
      Mutator.Update(Header, TRUE, FALSE);
    END;
  }
}"""
    callee = """OBJECT Codeunit 52011 Callee
{
  CODE
  {
    PROCEDURE Update@1(VAR Header@2 : Record 36;Flag@3 : Boolean);
    BEGIN
      IF Flag THEN
        Header.Status := Header.Status::Released;
    END;
  }
}"""
    result = analyze_direct_call_bindings(caller, callee, "Update")
    assert len(result["call_sites"]) == 1
    assert result["call_sites"][0]["argument_count_valid"] is False
    from nav_ai.analysis.interprocedural import build_caller_var_effect_map
    result["call_sites"][0]["var_parameter_effects"] = [{
        "parameter": "Header", "caller_argument": "Header",
        "mutations": [{"target": "Header.Status", "expression": "Status::Released",
                       "path": []}]
    }]
    assert build_caller_var_effect_map(result) == {}


def test_exact_record_var_signature_preserves_binding_not_runtime_certainty():
    caller = """OBJECT Codeunit 52012 Caller
{
  CODE
  {
    VAR
      Mutator@1 : Codeunit 52013;
      Header@2 : Record 36;
    PROCEDURE Invoke@3();
    BEGIN
      Mutator.Update(Header);
    END;
  }
}"""
    callee = """OBJECT Codeunit 52013 Callee
{
  CODE
  {
    PROCEDURE Update@1(VAR Header@2 : Record 36);
    BEGIN
      Header.Status := Header.Status::Released;
    END;
  }
}"""
    result = analyze_direct_call_bindings(caller, callee, "Update")
    sites = result["call_sites"]
    assert len(sites) == 1
    assert sites[0]["argument_count_valid"] is True
    assert sites[0]["arguments"][0]["type_match"] is True
    assert sites[0]["runtime_evaluated"] is False


def test_graph_join_exposes_source_bound_var_lineage_and_possible_record_writes():
    import sqlite3
    from nav_ai.analysis.interprocedural import discover_direct_call_bindings_from_graph

    caller = """OBJECT Codeunit 52020 Caller
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 52021;
      Journal@2 : Record 81;
    PROCEDURE Invoke@3();
    BEGIN
      Worker.Apply(Journal);
    END;
  }
}"""
    callee = """OBJECT Codeunit 52021 Worker
{
  CODE
  {
    PROCEDURE Apply@1(VAR Journal@2 : Record 81);
    BEGIN
      Journal."Document No." := 'Next';
      Journal.MODIFY;
    END;
  }
}"""
    graph = sqlite3.connect(":memory:")
    graph.executescript("""
        CREATE TABLE procedures(node TEXT,object_node TEXT);
        CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT);
        INSERT INTO procedures VALUES
          ('Codeunit 52020.Invoke','Codeunit 52020'),
          ('Codeunit 52021.Apply','Codeunit 52021');
        INSERT INTO edges VALUES
          ('Codeunit 52020.Invoke','Codeunit 52021.Apply','CALL');
    """)
    catalog = {
        ("codeunit", 52020): [{"raw_block": caller, "source_path": "caller.txt"}],
        ("codeunit", 52021): [{"raw_block": callee, "source_path": "callee.txt"}],
    }
    answer = discover_direct_call_bindings_from_graph(
        graph, catalog, "Codeunit 52020.Invoke", max_depth=1)
    assert answer["resolved_call_edge_count"] == 1
    joined = answer["call_edges"][0]["source_bound_var_effects"]
    assert joined["status"] == "static_candidates"
    assert joined["causal_claim_verified"] is False
    candidates = [v for values in joined["mapped_effects"].values() for v in values]
    assert len(candidates) == 1
    assert candidates[0]["target"] == 'Journal."Document No."'
    assert candidates[0]["runtime_evaluated"] is False
    writes = joined["potential_record_operations"]
    assert len(writes) == 1
    assert writes[0]["operation"] == "MODIFY"
    assert writes[0]["caller_argument"] == "Journal"
    assert writes[0]["database_write_verified"] is False
    assert writes[0]["runtime_executed"] is False


def test_call_binding_uses_active_procedure_codeunit_scope_not_other_local():
    caller = """OBJECT Codeunit 61000 Caller
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 61001;
      Header@2 : Record 81;
    PROCEDURE First@3();
    BEGIN
      Worker.Apply(Header);
    END;
    PROCEDURE Second@4();
    VAR
      Worker@5 : Codeunit 61002;
    BEGIN
      Worker.Apply(Header);
    END;
  }
}"""
    callee = """OBJECT Codeunit 61001 Worker
{
  CODE
  {
    PROCEDURE Apply@1(VAR Header@2 : Record 81);
    BEGIN
      Header."Posting Date" := TODAY;
    END;
  }
}"""
    result = analyze_direct_call_bindings(caller, callee, "Apply")
    assert len(result["call_sites"]) == 1
    assert result["call_sites"][0]["arguments"][0]["type_match"] is True


def test_call_binding_never_borrows_formal_record_type_from_other_procedure():
    caller = """OBJECT Codeunit 61000 Caller
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 61001;
    PROCEDURE First@2(Header@3 : Record 81);
    BEGIN
      Worker.Apply(Header);
    END;
    PROCEDURE Second@4(Header@5 : Record 36);
    BEGIN
      Worker.Apply(Header);
    END;
  }
}"""
    callee = """OBJECT Codeunit 61001 Worker
{
  CODE
  {
    PROCEDURE Apply@1(VAR Journal@2 : Record 81);
    BEGIN
      Journal."Posting Date" := TODAY;
    END;
  }
}"""
    result = analyze_direct_call_bindings(caller, callee, "Apply")
    assert len(result["call_sites"]) == 2
    sites = sorted(result["call_sites"], key=lambda site: site["line"])
    assert sites[0]["arguments"][0]["type_match"] is True
    assert sites[1]["arguments"][0]["argument_record_type"] == "Table 36"
    assert sites[1]["arguments"][0]["type_match"] is False


def test_nonrecord_local_shadows_global_record_in_call_arguments():
    caller = """OBJECT Codeunit 61000 Caller
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 61001;
      Header@2 : Record 81;
    PROCEDURE First@3();
    VAR
      Header@4 : Boolean;
    BEGIN
      Worker.Apply(Header);
    END;
  }
}"""
    callee = """OBJECT Codeunit 61001 Worker
{
  CODE
  {
    PROCEDURE Apply@1(VAR Journal@2 : Record 81);
    BEGIN
    END;
  }
}"""
    site = analyze_direct_call_bindings(caller, callee, "Apply")["call_sites"][0]
    assert site["arguments"][0]["argument_record_type"] is None
    assert site["arguments"][0]["type_match"] != True

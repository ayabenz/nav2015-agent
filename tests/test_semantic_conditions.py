from nav_ai.analysis.semantic_conditions import (
    parse_record_variables, parse_table_metadata, resolve_condition,
    describe_normalized_condition, enrich_control_flow,
    resolve_assignment, enrich_assignment_flow,
)


TABLE = """OBJECT Table 50063 Setting Blocked Stocktake
{
  FIELDS
  {
    { 5 ; ; Start Date ; DateTime }
    { 7 ; ; Jenis Transaksi ; Option ; OptionString=IN,OUT,ALL }
    { 11 ; ; Block Type ; Option ; OptionCaptionML=ENU=Item,Product Group,Item Category;
                                  OptionString=Item,Product Group,Item Category }
  }
}
"""


def test_table_metadata_reads_field_ids_and_option_values():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    assert table["fields"]["start date"]["id"] == 5
    assert table["fields"]["jenis transaksi"]["option_values"] == ["IN", "OUT", "ALL"]
    assert table["fields"]["block type"]["option_values"] == ["Item", "Product Group", "Item Category"]


def test_record_variable_and_option_resolution():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    variables = parse_record_variables("tblStocktake@1002 : Record 50063;")
    result = resolve_condition(
        'tblStocktake."Block Type" = tblStocktake."Block Type"::"Block Type"::"Item Category"',
        variables, {50063: table},
    )
    assert result["field_references"][0]["resolution"] == "resolved"
    assert result["field_references"][0]["field_id"] == 11
    assert result["option_members"][0]["resolution"] == "resolved"


def test_missing_table_and_field_are_not_guessed():
    variables = parse_record_variables("tblStocktake : Record 50063;")
    result = resolve_condition('tblStocktake."Unknown Field" <> \'\'', variables, {})
    assert result["field_references"][0]["resolution"] == "unresolved"
    assert result["field_references"][0]["reason"] == "table_metadata_not_found"



def test_condition_explanation_resolves_field_and_option_without_evaluating():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    variables = parse_record_variables("tblStocktake@1002 : Record 50063;")
    node = {
        "type": "if",
        "condition": 'tblStocktake."Block Type" = tblStocktake."Block Type"::"Block Type"::"Item Category"',
        "true_branch": None,
        "false_branch": None,
    }
    enrich_control_flow(node, variables, {50063: table})
    explanation = node["condition_explanation"]
    assert explanation["type"] == "comparison"
    assert explanation["left"]["kind"] == "field_reference"
    assert explanation["left"]["field_id"] == 11
    assert explanation["right"]["kind"] == "option_member"
    assert explanation["right"]["option"] == "Item Category"
    assert explanation["right"]["resolution"] == "resolved"
    assert explanation["evaluated"] is False


def test_condition_explanation_keeps_unknown_operands_explicit():
    result = describe_normalized_condition(
        {"type": "comparison", "operator": "=", "left": "R.UnknownField", "right": "42"},
        parse_record_variables("R : Record 50063;"),
        {},
    )
    assert result["left"]["kind"] == "field_reference"
    assert result["left"]["resolution"] == "unresolved"
    assert result["right"]["kind"] == "numeric_literal"
    assert result["evaluated"] is False



def test_temporary_record_variable_declarations_are_resolved():
    variables = parse_record_variables(
        'TempDimBuf1@1000000000 : TEMPORARY Record 360;\n'
        '"Temp Dimension Buffer" : TEMPORARY Record 360;'
    )
    assert variables == {"tempdimbuf1": 360, "temp dimension buffer": 360}


def test_record_parameter_declarations_are_resolved():
    variables = parse_record_variables(
        'PROCEDURE CheckHeader@1(SalesHeader@1003 : Record 36; CreateWhseShipment : Boolean);'
    )
    assert variables == {"salesheader": 36}



def test_assignment_resolution_maps_record_field_and_option_value():
    table = parse_table_metadata(
        """OBJECT Table 36 Sales Header
{
  FIELDS
  {
    { 1 ; ; Status ; Option }
    {
      OptionString=Open,Released;
    }
  }
}""",
        "Table36.txt",
    )
    variables = {"header": 36}
    result = resolve_assignment(
        "Header.Status", "Header.Status::Released", variables, {36: table}
    )
    assert result["target_resolution"]["resolution"] == "resolved"
    assert result["target_resolution"]["field_id"] == 1
    assert result["value_resolution"]["kind"] == "option_member"
    assert result["value_resolution"]["option"] == "Released"
    assert result["value_resolution"]["resolution"] == "resolved"
    assert result["evaluated"] is False


def test_assignment_resolution_does_not_guess_unknown_option_or_field():
    table = parse_table_metadata(
        """OBJECT Table 36 Sales Header
{
  FIELDS
  {
    { 1 ; ; Status ; Option }
    {
      OptionString=Open,Released;
    }
  }
}""",
        "Table36.txt",
    )
    result = resolve_assignment(
        "Header.Status", "Header.Status::Posted", {"header": 36}, {36: table}
    )
    assert result["target_resolution"]["resolution"] == "resolved"
    assert result["value_resolution"]["resolution"] == "unverified"
    missing = resolve_assignment(
        "Header.Unknown", "Header.Unknown::Posted", {"header": 36}, {36: table}
    )
    assert missing["target_resolution"]["resolution"] == "unresolved"


def test_assignment_flow_enriches_interprocedural_context_with_option_metadata():
    table = parse_table_metadata(
        """OBJECT Table 36 Sales Header
{
  FIELDS
  {
    { 1 ; ; Status ; Option }
    {
      OptionString=Open,Released;
    }
  }
}""",
        "Table36.txt",
    )
    flow = {
        "events": [{
            "kind": "interprocedural_var_mutation",
            "target": "Header.Status",
            "expression": "Header.Status::Released",
        }]
    }
    nodes = [{
        "type": "if",
        "assignment_context": {
            "alternatives": [{
                "known_assignments": [{
                    "target": "Header.Status",
                    "expression": "Header.Status::Released",
                }]
            }]
        }
    }]
    enrich_assignment_flow(flow, nodes, {"header": 36}, {36: table})
    assert flow["events"][0]["semantic_assignment"]["value_resolution"]["resolution"] == "resolved"
    known = nodes[0]["assignment_context"]["alternatives"][0]["known_assignments"][0]
    assert known["semantic_assignment"]["target_resolution"]["field_id"] == 1


def test_table_metadata_reads_optionstring_from_separate_field_property_block():
    table = parse_table_metadata(
        """OBJECT Table 36 Sales Header
{
  FIELDS
  {
    { 1 ; ; Status ; Option }
    {
      OptionString=Open,Released;
    }
  }
}""",
        "Table36.txt",
    )
    assert table["fields"]["status"]["option_values"] == ["Open", "Released"]


def test_condition_resolution_does_not_mistake_record_methods_for_fields():
    variables = parse_record_variables(
        "PeriodFormMgt : Record 359; p2b_header : Record 50013;"
    )
    result = resolve_condition(
        "NOT PeriodFormMgt.FindDate('+',Calendar,ItemPeriodLength) OR p2b_header.COUNT > 0",
        variables, {},
    )
    assert result["field_references"] == []


def test_source_table_property_is_parsed():
    from nav_ai.analysis.semantic_conditions import parse_source_table_id

    assert parse_source_table_id(
        "OBJECT Page 50063 Test\n{ PROPERTIES { SourceTable=Table50063; } }"
    ) == 50063
    assert parse_source_table_id("OBJECT Codeunit 50000 Test { CODE { } }") is None


def test_unqualified_current_record_field_and_option_use_source_table_metadata():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    result = resolve_condition(
        '"Jenis Transaksi" = "Jenis Transaksi"::IN',
        {}, {50063: table}, default_table_id=50063,
    )
    field = result["field_references"][0]
    assert field["variable"] == "Rec"
    assert field["table_id"] == 50063
    assert field["field"] == "Jenis Transaksi"
    assert field["implicit_source_table"] is True
    option = result["option_members"][0]
    assert option["option"] == "IN"
    assert option["resolution"] == "resolved"
    assert option["allowed_values"] == ["IN", "OUT", "ALL"]


def test_unqualified_current_record_field_is_not_guessed_without_source_table():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    result = resolve_condition('"Jenis Transaksi" = \'IN\'', {}, {50063: table})
    assert result["field_references"] == []


def test_unqualified_dotted_field_is_not_misparsed_as_record_variable_access():
    table = parse_table_metadata(
        """OBJECT Table 36 Sales Header
{
  FIELDS
  {
    { 1 ; ; Gen. Bus. Posting Group ; Code10 }
  }
}""",
        "Table36.txt",
    )
    result = resolve_condition(
        '"Gen. Bus. Posting Group" = \'ATK-MGM\'', {}, {36: table},
        default_table_id=36,
    )
    assert len(result["field_references"]) == 1
    field = result["field_references"][0]
    assert field["variable"] == "Rec"
    assert field["field"] == "Gen. Bus. Posting Group"
    assert field["resolution"] == "resolved"


def test_field_value_condition_explanation_resolves_more_than_128_fields():
    field_lines = "\n".join(
        f"    {{ {index}; ; Field{index}; Integer }}"
        for index in range(130)
    )
    table_source = (
        "OBJECT Table 50063 Large Condition Table\n{\n  FIELDS\n  {\n"
        + field_lines
        + "\n  }\n}\n"
    )
    table = parse_table_metadata(table_source, "Table_50063.txt")
    variables = parse_record_variables("R : Record 50063;")
    expression = " OR ".join(
        f"R.Field{index} = {index}" for index in range(130)
    )
    node = {
        "type": "if",
        "condition": expression,
        "true_branch": None,
        "false_branch": None,
    }

    enrich_control_flow(node, variables, {50063: table})
    explanation = node["condition_explanation"]

    assert explanation["type"] == "boolean"
    assert explanation["operator"] == "OR"
    assert len(explanation["operands"]) == 130
    assert all(
        operand["left"]["kind"] == "field_reference"
        and operand["left"]["resolution"] == "resolved"
        and operand["right"]["kind"] == "numeric_literal"
        for operand in explanation["operands"]
    )
    assert explanation["evaluated"] is False


def test_with_scoped_implicit_field_resolves_to_declared_record_not_rec():
    from nav_ai.analysis.control_flow import analyze_control_flow
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    variables = parse_record_variables("Header : Record 50063;")
    nodes = analyze_control_flow(
        'WITH Header DO BEGIN\n'
        '  IF "Block Type" = "Block Type"::"Item Category" THEN\n'
        '    Header.MODIFY;\n'
        'END;'
    )["nodes"]
    enrich_control_flow(nodes, variables, {50063: table})
    with_node = nodes[0]
    assert with_node["with_record_resolution"]["status"] == "source_declared_record"
    assert with_node["with_record_resolution"]["table_id"] == 50063
    guarded = with_node["children"][0]["children"][0]
    fields = guarded["condition_resolution"]["field_references"]
    assert fields[0]["variable"] == "Header"
    assert fields[0]["field_id"] == 11
    assert fields[0]["implicit_with_receiver"] is True
    assert guarded["condition_explanation"]["left"]["variable"] == "Header"


def test_undeclared_with_receiver_does_not_inherit_wrong_implicit_source_table():
    from nav_ai.analysis.control_flow import analyze_control_flow
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    nodes = analyze_control_flow(
        'WITH UnknownRecord DO IF "Block Type" = 1 THEN Process;'
    )["nodes"]
    enrich_control_flow(nodes, {}, {50063: table}, default_table_id=50063)
    with_node = nodes[0]
    assert with_node["with_record_resolution"]["status"] == "unresolved"
    nested = with_node["children"][0]
    assert nested["condition_resolution"]["field_references"] == []
    assert with_node["with_record_resolved"] is False


def test_record_global_scope_resolved_without_other_procedure_local_leakage():
    from nav_ai.analysis.semantic_conditions import resolve_record_variable_scope
    parsed = {
        "variables": [
            {"name": "Journal", "data_type": "Record 81", "line": 6},
            {"name": "Other", "data_type": "Record 36", "line": 8},
            {"name": "ForeignLocal", "data_type": "Record 27", "line": 75},
        ],
        "procedures": [
            {"name": "Apply", "line_start": 30},
            {"name": "Unrelated", "line_start": 65},
        ],
    }
    procedure = {
        "name": "Apply",
        "line_start": 30,
        "parameters": [{"name": "Doc", "data_type": "Record 110"}],
    }
    result = resolve_record_variable_scope(
        parsed, procedure,
        "PROCEDURE Apply@1(VAR Doc@2 : Record 110);\n"
        "VAR\n"
        "  Local@3 : Record 83;\n",
    )
    assert result["records"] == {
        "journal": 81, "other": 36, "doc": 110, "local": 83}
    assert "foreignlocal" not in result["records"]
    assert result["global_records_resolved"] == 2
    assert result["runtime_values_verified"] is False


def test_local_nonrecord_and_local_record_both_shadow_global_record_type():
    from nav_ai.analysis.semantic_conditions import resolve_record_variable_scope
    parsed = {
        "variables": [
            {"name": "Header", "data_type": "Record 36", "line": 4},
            {"name": "Journal", "data_type": "Record 81", "line": 5},
        ],
        "procedures": [{"name": "Apply", "line_start": 20}],
    }
    current = {"name": "Apply", "line_start": 20, "parameters": [
        {"name": "Header", "data_type": "Boolean"}]}
    result = resolve_record_variable_scope(
        parsed, current,
        "PROCEDURE Apply(Header@1 : Boolean);\n"
        "VAR\n"
        "  Journal@2 : Record 83;\n",
    )
    assert result["records"] == {"journal": 83}
    assert result["shadowed_record_globals"] == ["header", "journal"]
    assert "header" not in result["records"]


def test_unrelated_procedure_signature_never_supplies_current_record_scope():
    from nav_ai.analysis.semantic_conditions import resolve_record_variable_scope
    parsed = {
        "variables": [{"name": "LateHeader", "data_type": "Record 36", "line": 100}],
        "procedures": [{"name": "First", "line_start": 12},
                       {"name": "Second", "line_start": 80}],
    }
    result = resolve_record_variable_scope(
        parsed, parsed["procedures"][0],
        "PROCEDURE First@1();\nBEGIN",
    )
    assert result["records"] == {}

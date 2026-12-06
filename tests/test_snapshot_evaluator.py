from nav_ai.analysis.condition_expression import normalize_condition_expression
from nav_ai.analysis.semantic_conditions import parse_record_variables, parse_table_metadata
from nav_ai.analysis.snapshot_evaluator import evaluate_condition_snapshot


TABLE = """OBJECT Table 50063 Setting Blocked Stocktake
{
  FIELDS
  {
    { 7 ; ; Jenis Transaksi ; Option ; OptionString=IN,OUT,ALL }
    { 11 ; ; Block Type ; Option ; OptionString=Item,Product Group,Item Category }
    { 12 ; ; Item Category Code ; Code20 }
    { 13 ; ; Blocked ; Boolean }
  }
}
"""


def _context():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    variables = parse_record_variables("tblStocktake : Record 50063;")
    return variables, {50063: table}


def test_evaluates_option_field_from_sql_style_ordinal_snapshot():
    variables, tables = _context()
    condition = normalize_condition_expression(
        'tblStocktake."Jenis Transaksi" = tblStocktake."Jenis Transaksi"::ALL'
    )
    result = evaluate_condition_snapshot(
        condition, {"tblStocktake": {"Jenis Transaksi": 2}}, variables, tables
    )
    assert result["result"] is True
    assert result["status"] == "evaluated_from_supplied_snapshot"
    assert result["runtime_evaluated"] is False


def test_evaluates_nested_boolean_condition_from_explicit_snapshot():
    variables, tables = _context()
    condition = normalize_condition_expression(
        '(tblStocktake."Block Type" = tblStocktake."Block Type"::"Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> \'\')'
    )
    result = evaluate_condition_snapshot(
        condition,
        {"tblStocktake": {"Block Type": 2, "Item Category Code": "ELEC"}},
        variables, tables,
    )
    assert result["result"] is True


def test_missing_snapshot_field_returns_indeterminate_not_false():
    variables, tables = _context()
    condition = normalize_condition_expression('tblStocktake."Item Category Code" <> \'\'')
    result = evaluate_condition_snapshot(condition, {"tblStocktake": {}}, variables, tables)
    assert result["result"] is None
    assert result["status"] == "indeterminate"
    assert "snapshot_field_missing:tblStocktake.Item Category Code" in result["missing_or_unsupported"]


def test_missing_table_metadata_does_not_turn_option_mismatch_into_false():
    variables = parse_record_variables("tblStocktake : Record 50063;")
    condition = normalize_condition_expression(
        'tblStocktake."Jenis Transaksi" = tblStocktake."Jenis Transaksi"::ALL'
    )
    result = evaluate_condition_snapshot(
        condition, {"tblStocktake": {"Jenis Transaksi": 2}}, variables, {}
    )
    assert result["result"] is None
    assert result["status"] == "indeterminate"
    assert any(reason.startswith("field_metadata_unresolved:")
               for reason in result["missing_or_unsupported"])


def test_boolean_field_is_evaluated_without_python_bool_integer_coercion():
    variables, tables = _context()
    condition = normalize_condition_expression('tblStocktake.Blocked = FALSE')
    result = evaluate_condition_snapshot(
        condition, {"tblStocktake": {"Blocked": False}}, variables, tables
    )
    assert result["result"] is True


def test_cross_type_comparison_is_indeterminate_not_false():
    variables, tables = _context()
    condition = normalize_condition_expression('tblStocktake."Item Category Code" = 123')
    result = evaluate_condition_snapshot(
        condition, {"tblStocktake": {"Item Category Code": "123"}}, variables, tables
    )
    assert result["result"] is None
    assert "incompatible_value_types:str:int" in result["missing_or_unsupported"]


def test_explanation_reports_each_comparison_and_combined_boolean_result():
    variables, tables = _context()
    condition = normalize_condition_expression(
        '(tblStocktake.Blocked = FALSE) AND (tblStocktake."Item Category Code" <> \'\')'
    )
    result = evaluate_condition_snapshot(
        condition,
        {"tblStocktake": {"Blocked": False, "Item Category Code": "ELEC"}},
        variables, tables,
    )
    comparisons = [item for item in result["explanation"] if item["kind"] == "comparison"]
    assert [item["result"] for item in comparisons] == [True, True]
    assert any(item["kind"] == "boolean" and item["result"] is True
               for item in result["explanation"])


def test_evaluates_unqualified_page_field_and_option_from_rec_snapshot():
    variables, tables = _context()
    condition = normalize_condition_expression(
        '"Jenis Transaksi" = "Jenis Transaksi"::ALL'
    )
    result = evaluate_condition_snapshot(
        condition, {"Rec": {"Jenis Transaksi": 2}},
        variables, tables, default_table_id=50063,
    )
    assert result["result"] is True
    assert result["status"] == "evaluated_from_supplied_snapshot"


def test_unqualified_page_field_without_rec_snapshot_is_indeterminate():
    variables, tables = _context()
    condition = normalize_condition_expression('"Jenis Transaksi" = \'ALL\'')
    result = evaluate_condition_snapshot(
        condition, {}, variables, tables, default_table_id=50063,
    )
    assert result["result"] is None
    assert "snapshot_record_missing:Rec" in result["missing_or_unsupported"]

def test_evaluates_conditions_across_multiple_record_snapshots():
    customer_table = """OBJECT Table 18 Customer
    {
      FIELDS
      {
        { 1 ; ; No. ; Code20 }
        { 2 ; ; Blocked ; Boolean }
      }
    }
    """
    from nav_ai.analysis.semantic_conditions import parse_table_metadata
    customer = parse_table_metadata(customer_table, "Table_18.txt")
    variables = parse_record_variables("Customer : Record 18; tblStocktake : Record 50063;")
    condition = normalize_condition_expression(
        '(Customer.Blocked = FALSE) AND (tblStocktake.Blocked = FALSE)'
    )
    result = evaluate_condition_snapshot(
        condition,
        {"Customer": {"Blocked": False}, "tblStocktake": {"Blocked": False}},
        variables, {18: customer, 50063: _context()[1][50063]},
    )
    assert result["result"] is True



def test_control_flow_snapshot_selects_then_branch_and_reports_source_effect():
 from nav_ai.analysis.snapshot_evaluator import evaluate_control_flow_snapshot
 variables, tables = _context()
 nodes=[{
  "type":"if",
  "normalized_condition":normalize_condition_expression("tblStocktake.Blocked = TRUE"),
  "true_branch":[{"type":"statement","source":"tblStocktake.MODIFY;","line_start":10,"line_end":10}],
  "false_branch":[{"type":"statement","source":"MESSAGE('not blocked');","line_start":11,"line_end":11}],
 }]
 result=evaluate_control_flow_snapshot(
  nodes,{"tblStocktake":{"Blocked":True}},variables,tables
 )
 evaluation=nodes[0]["snapshot_evaluation"]
 assert evaluation["selected_branch"]=="THEN"
 assert evaluation["result"] is True
 assert evaluation["branch_effects"][0]["action"]=="record_write"
 assert evaluation["branch_effects"][0]["runtime_executed"] is False
 assert result is nodes


def test_control_flow_snapshot_keeps_missing_values_unknown_and_both_branches_possible():
 from nav_ai.analysis.snapshot_evaluator import evaluate_control_flow_snapshot
 variables, tables = _context()
 nodes=[{
  "type":"if",
  "normalized_condition":normalize_condition_expression("tblStocktake.Blocked = TRUE"),
  "true_branch":[{"type":"statement","source":"ERROR('blocked');","line_start":10,"line_end":10}],
  "false_branch":[{"type":"statement","source":"MESSAGE('allowed');","line_start":11,"line_end":11}],
 }]
 evaluate_control_flow_snapshot(nodes,{"tblStocktake":{}},variables,tables)
 evaluation=nodes[0]["snapshot_evaluation"]
 assert evaluation["selected_branch"]=="UNKNOWN"
 assert evaluation["result"] is None
 assert {item["certainty"] for item in evaluation["branch_effects"]}=={
  "possible_true_branch","possible_false_branch"
 }
 assert all(item["runtime_executed"] is False for item in evaluation["branch_effects"])

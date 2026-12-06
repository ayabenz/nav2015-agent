from decimal import Decimal
from nav_ai.analysis.semantic_conditions import parse_table_metadata
from nav_ai.analysis.sql_snapshot import build_select_query, extract_record_snapshot, parse_where_arguments
TABLE="""OBJECT Table 50063 Setting Blocked Stocktake
{
 FIELDS
 {
  { 1 ; ; Primary Key ; Code20 }
  { 2 ; ; No. ; Code20 }
  { 7 ; ; Jenis Transaksi ; Option ; OptionString=IN,OUT,ALL }
  { 12 ; ; Item Category Code ; Code20 }
  { 13 ; ; Blocked ; Boolean }
  { 14 ; ; Amount ; Decimal }
 }
}
"""
class FakeCursor:
 def __init__(self,rows): self.rows=rows; self.query=None; self.parameters=None; self.closed=False
 def execute(self,query,parameters): self.query=query; self.parameters=parameters
 def fetchmany(self,count): return self.rows[:count]
 def close(self): self.closed=True
class FakeConnection:
 def __init__(self,rows): self.fake_cursor=FakeCursor(rows)
 def cursor(self): return self.fake_cursor
def metadata(): return parse_table_metadata(TABLE,"Table_50063.txt")
def test_query_uses_quoted_identifiers_and_parameterized_values():
 query,params,fields=build_select_query("dbo","PT DATASCRIP$Setting Blocked Stocktake",metadata(),["Blocked","Item Category Code"],{"Primary Key":"STK-01"})
 assert query=="SELECT [Blocked], [Item Category Code] FROM [dbo].[PT DATASCRIP$Setting Blocked Stocktake] WHERE [Primary Key] = ?"
 assert params==["STK-01"] and fields==["Blocked","Item Category Code"]
 assert "STK-01" not in query
def test_rejects_unknown_fields_and_control_characters():
 try: build_select_query("dbo","T",metadata(),["Unknown"],{"Primary Key":"1"})
 except ValueError as exc: assert "Field not found" in str(exc)
 else: raise AssertionError("unknown field accepted")
 try: build_select_query("dbo\nDROP","T",metadata(),["Blocked"],{"Primary Key":"1"})
 except ValueError as exc: assert "Unsafe SQL identifier" in str(exc)
 else: raise AssertionError("control character accepted")
def test_supports_dotted_nav_field_names_and_escapes_identifiers():
 query,params,_=build_select_query("dbo","T",metadata(),["No."],{"No.":"A-1"})
 assert "SELECT [No.] FROM [dbo].[T] WHERE [No.] = ?" == query
 assert params == ["A-1"]
 escaped,_,_=build_select_query("dbo","T]x",metadata(),["No."],{"No.":"A"})
 assert "FROM [dbo].[T]]x]" in escaped
def test_extracts_exactly_one_row_into_rec_snapshot():
 conn=FakeConnection([(False,"ELEC")])
 result=extract_record_snapshot(conn,"dbo","T",metadata(),["Blocked","Item Category Code"],{"Primary Key":"STK-01"})
 assert result["Rec"]=={"Blocked":False,"Item Category Code":"ELEC"}
 assert result["_snapshot_metadata"]["runtime_evaluated"] is False and conn.fake_cursor.closed
def test_rejects_zero_or_multiple_rows():
 args=("dbo","T",metadata(),["Blocked"],{"Primary Key":"1"})
 for rows,expected in [([],"No SQL record"), ([(False,),(True,)],"multiple records")]:
  try: extract_record_snapshot(FakeConnection(rows),*args)
  except ValueError as exc: assert expected in str(exc)
  else: raise AssertionError("unexpected row cardinality accepted")
def test_where_parser_preserves_equals_and_rejects_duplicates():
 assert parse_where_arguments(["Primary Key=A=B","Blocked=false"])=={"Primary Key":"A=B","Blocked":"false"}
 try: parse_where_arguments(["No.=1","no.=2"])
 except ValueError as exc: assert "Duplicate" in str(exc)
 else: raise AssertionError("duplicate filters accepted")

def test_discovers_current_record_fields_from_page_if_and_case_predicates():
 from nav_ai.analysis.sql_snapshot import discover_source_table_fields
 page = """OBJECT Page 50054 Test Page
{
  PROPERTIES
  {
   SourceTable=Table50063;
  }
  CODE
  {
  OnOpenPage()
  BEGIN
   IF "Jenis Transaksi" = "Jenis Transaksi"::ALL THEN
    MESSAGE('all');
   IF "Blocked" THEN
    MESSAGE('blocked');
   CASE "Item Category Code" OF
    'ELEC': MESSAGE('category');
   END;
  END;
 }
}
"""
 assert discover_source_table_fields(page, "Page_50054.txt", metadata()) == [
  "Jenis Transaksi", "Blocked", "Item Category Code"
 ]

def test_normalizes_sql_decimal_values_as_json_numbers():
 result=extract_record_snapshot(
  FakeConnection([(Decimal("1250.75"),)]),"dbo","T",metadata(),
  ["Amount"],{"Primary Key":"A"},
 )
 assert result["Rec"]["Amount"] == 1250.75


def test_discovers_explicit_record_variable_fields_and_table_ids():
 from nav_ai.analysis.sql_snapshot import discover_condition_record_fields
 customer_table = """OBJECT Table 18 Customer
 {
  FIELDS
  {
   { 1 ; ; No. ; Code20 }
   { 2 ; ; Blocked ; Boolean }
  }
 }
 """
 customer_metadata = parse_table_metadata(customer_table, "Table_18.txt")
 page = """OBJECT Page 50054 Test Page
 {
  PROPERTIES
  {
   SourceTable=Table50063;
  }
  CODE
  {
  OnOpenPage()
  BEGIN
   IF Customer.Blocked THEN
    ERROR('blocked');
   IF Customer."No." = 'C-001' THEN
    MESSAGE('customer');
   IF "Blocked" THEN
    MESSAGE('source record');
  END;
  VAR
  {
   Customer : Record 18;
  }
  }
 }
 }
 """
 found = discover_condition_record_fields(
  page, "Page_50054.txt", {50063: metadata(), 18: customer_metadata}
 )
 assert found["Customer"]["table_id"] == 18
 assert found["Customer"]["fields"] == ["Blocked", "No."]
 assert found["Rec"]["table_id"] == 50063
 assert found["Rec"]["fields"] == ["Blocked"]


def test_parses_explicit_record_sql_table_and_where_mappings():
 from nav_ai.analysis.sql_snapshot import parse_record_sql_table_arguments, parse_record_where_arguments
 assert parse_record_sql_table_arguments(["Customer=PT DATASCRIP$Customer"]) == {
  "customer": "PT DATASCRIP$Customer"
 }
 assert parse_record_where_arguments([
  "Customer.No.=C-001", "Item.No.=1000", "Customer.Name=A=B"
 ]) == {
  "customer": {"No.": "C-001", "Name": "A=B"},
  "item": {"No.": "1000"},
 }


def test_discovers_record_fields_required_only_by_lookup_lineage():
 from nav_ai.analysis.sql_snapshot import discover_condition_record_fields
 customer_table = """OBJECT Table 18 Customer
 {
  FIELDS
  {
   { 1 ; ; No. ; Code20 }
   { 2 ; ; Blocked ; Boolean }
  }
 }
 """
 sales_header_table = """OBJECT Table 36 Sales Header
 {
  FIELDS
  {
   { 1 ; ; No. ; Code20 }
   { 2 ; ; Sell-to Customer No. ; Code20 }
  }
 }
 """
 customer_metadata = parse_table_metadata(customer_table, "Table_18.txt")
 sales_header_metadata = parse_table_metadata(sales_header_table, "Table_36.txt")
 page = """OBJECT Page 50054 Test Page
 {
  PROPERTIES
  {
   SourceTable=Table50063;
  }
  CODE
  {
  OnOpenPage()
  BEGIN
   Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.");
   IF Customer.FINDFIRST THEN
    IF Customer.Blocked THEN
     ERROR('blocked');
  END;
  VAR
  {
   Customer : Record 18;
   SalesHeader : Record 36;
  }
  }
 }
 }
 """
 found = discover_condition_record_fields(
  page, "Page_50054.txt",
  {50063: metadata(), 18: customer_metadata, 36: sales_header_metadata}
 )
 assert found["Customer"]["fields"] == ["Blocked"]
 assert found["SalesHeader"]["table_id"] == 36
 assert found["SalesHeader"]["fields"] == ["Sell-to Customer No."]
 assert len(found["Customer"]["lookup_paths"]) == 1
 lineage = found["Customer"]["lookup_paths"][0]["field_to_field_lineage"][0]
 assert lineage["source_variable"] == "SalesHeader"
 assert lineage["source_field"] == "Sell-to Customer No."



def test_discovers_composite_get_primary_key_lineage():
 from nav_ai.analysis.sql_snapshot import discover_condition_record_fields
 customer = """OBJECT Table 18 Customer
 {
  FIELDS
  {
   { 1 ; ; No. ; Code20 }
   { 2 ; ; Location Code ; Code10 }
   { 3 ; ; Blocked ; Boolean }
  }
  KEYS
  {
   { ;Primary Key;No.,Location Code;Clustered=Yes }
  }
 }
 """
 source_table = """OBJECT Table 36 Sales Header
 {
  FIELDS
  {
   { 1 ; ; Sell-to Customer No. ; Code20 }
   { 2 ; ; Sell-to Location Code ; Code10 }
  }
 }
 """
 page = """OBJECT Page 50054 Test Page
 {
  PROPERTIES { SourceTable=Table36; }
  CODE
  {
  OnOpenPage()
  BEGIN
   IF Customer.GET(SalesHeader."Sell-to Customer No.", SalesHeader."Sell-to Location Code") THEN
    IF Customer.Blocked THEN ERROR('blocked');
  END;
  VAR
  {
   Customer : Record 18;
   SalesHeader : Record 36;
  }
  }
 }
 }
 """
 from nav_ai.analysis.semantic_conditions import parse_table_metadata
 found = discover_condition_record_fields(
  page, "Page_50054.txt",
  {
   18: parse_table_metadata(customer, "Table_18.txt"),
   36: parse_table_metadata(source_table, "Table_36.txt"),
  }
 )
 assert found["Customer"]["fields"] == ["Blocked"]
 assert found["SalesHeader"]["fields"] == [
  "Sell-to Customer No.", "Sell-to Location Code"
 ]
 lineage = found["Customer"]["lookup_paths"][0]["field_to_field_lineage"]
 assert [(x["target_field"], x["source_field"]) for x in lineage] == [
  ("No.", "Sell-to Customer No."),
  ("Location Code", "Sell-to Location Code"),
 ]



def test_discovers_two_hop_record_lookup_lineage():
 from nav_ai.analysis.sql_snapshot import discover_condition_record_fields
 from nav_ai.analysis.semantic_conditions import parse_table_metadata

 customer = """OBJECT Table 18 Customer
 {
  FIELDS
  {
   { 1 ; ; No. ; Code20 }
   { 2 ; ; Primary Contact No. ; Code20 }
   { 3 ; ; Blocked ; Boolean }
  }
  KEYS
  {
   { ;Primary Key;No.;Clustered=Yes }
  }
 }
 """
 contact = """OBJECT Table 5050 Contact
 {
  FIELDS
  {
   { 1 ; ; No. ; Code20 }
   { 2 ; ; Blocked ; Boolean }
  }
 }
 """
 sales_header = """OBJECT Table 36 Sales Header
 {
  FIELDS
  {
   { 1 ; ; Sell-to Customer No. ; Code20 }
  }
 }
 """
 page = """OBJECT Page 50054 Test Page
 {
  PROPERTIES { SourceTable=Table36; }
  CODE
  {
  OnOpenPage()
  BEGIN
   IF Customer.GET(SalesHeader."Sell-to Customer No.") THEN
    IF Customer.Blocked THEN ERROR('customer blocked');
   Contact.SETRANGE("No.", Customer."Primary Contact No.");
   IF Contact.FINDFIRST THEN
    IF Contact.Blocked THEN ERROR('contact blocked');
  END;
  VAR
  {
   Customer : Record 18;
   Contact : Record 5050;
   SalesHeader : Record 36;
  }
  }
 }
 }
 """
 tables = {
  18: parse_table_metadata(customer, "Table_18.txt"),
  5050: parse_table_metadata(contact, "Table_5050.txt"),
  36: parse_table_metadata(sales_header, "Table_36.txt"),
 }
 found = discover_condition_record_fields(page, "Page_50054.txt", tables)

 assert found["SalesHeader"]["fields"] == ["Sell-to Customer No."]
 assert found["Customer"]["fields"] == ["Blocked", "Primary Contact No."]
 assert found["Contact"]["fields"] == ["Blocked"]

 customer_lineage = found["Customer"]["lookup_paths"][0]["field_to_field_lineage"]
 assert [(x["target_field"], x["source_variable"], x["source_field"])
         for x in customer_lineage] == [
  ("No.", "SalesHeader", "Sell-to Customer No.")
 ]
 contact_lineage = found["Contact"]["lookup_paths"][0]["field_to_field_lineage"]
 assert [(x["target_field"], x["source_variable"], x["source_field"])
         for x in contact_lineage] == [
  ("No.", "Customer", "Primary Contact No.")
 ]
 assert all(not x["runtime_evaluated"] for x in customer_lineage + contact_lineage)



def test_extracts_graph_lookup_snapshot_with_caller_record_key():
 from nav_ai.analysis.sql_snapshot import extract_graph_lookup_snapshot

 plan = {
  "status": "ready_for_select",
  "target_variable": "Cust",
  "target_table_id": 50063,
  "where": {"Primary Key": "C-100"},
 }
 result = extract_graph_lookup_snapshot(
  FakeConnection([(True,)]), plan, "dbo", "PT DATASCRIP$Setting Blocked Stocktake",
  metadata(), ["Blocked"],
 )
 assert result["Cust"] == {"Blocked": True}
 assert result["_snapshot_metadata"]["where_fields"] == ["Primary Key"]


def test_rejects_graph_lookup_snapshot_table_metadata_mismatch():
 from nav_ai.analysis.sql_snapshot import extract_graph_lookup_snapshot

 plan = {
  "status": "ready_for_select",
  "target_variable": "Cust",
  "target_table_id": 18,
  "where": {"Primary Key": "C-100"},
 }
 try:
  extract_graph_lookup_snapshot(
   FakeConnection([(True,)]), plan, "dbo", "T", metadata(), ["Blocked"]
  )
 except ValueError as exc:
  assert "metadata mismatch" in str(exc)
 else:
  raise AssertionError("mismatched target Table metadata accepted")



def test_multi_hop_graph_lookup_chain_uses_prior_exact_row_snapshot():
 from nav_ai.analysis.sql_snapshot import extract_graph_lookup_chain

 class QueuedCursor:
  def __init__(self, rows): self.rows=rows; self.query=None; self.parameters=None; self.closed=False
  def execute(self, query, parameters): self.query=query; self.parameters=parameters
  def fetchmany(self, count): return self.rows[:count]
  def close(self): self.closed=True
 class QueuedConnection:
  def __init__(self, batches): self.batches=list(batches); self.cursors=[]
  def cursor(self):
   cursor=QueuedCursor(self.batches.pop(0))
   self.cursors.append(cursor)
   return cursor

 table=metadata()
 connection=QueuedConnection([[("C-001",)],[(True,)]])
 analysis={"edges":[
  {"graph_caller":"Codeunit 50081.RunIt","graph_callee":"Codeunit 50107.ProcessCustomer",
   "caller_lookup_effect_map":{"10":[{
    "operation":"FINDFIRST","record_variable":"Cust","call_site_line":10,"callee_line":20,
    "field_to_field_lineage":[{
     "target_variable":"Cust","target_table_id":18,"target_field":"No.",
     "source_variable":"SalesHdr","source_field":"Sell-to Customer No."
    }]
   }]}},
  {"graph_caller":"Codeunit 50107.ProcessCustomer","graph_callee":"Codeunit 50108.CheckStocktake",
   "caller_lookup_effect_map":{"30":[{
    "operation":"GET","record_variable":"StocktakeRule","call_site_line":30,"callee_line":40,
    "field_to_field_lineage":[{
     "target_variable":"StocktakeRule","target_table_id":50063,"target_field":"Primary Key",
     "source_variable":"Cust","source_field":"No."
    }]
   }]}}
 ]}
 customer_table=parse_table_metadata(
  """OBJECT Table 18 Customer
  {
   FIELDS
   {
    { 1 ; ; No. ; Code20 }
   }
  }
  """, "Table_18.txt"
 )
 customer_config={"schema":"dbo","sql_table":"PT DATASCRIP$Customer",
                  "table_metadata":customer_table,"field_names":["No."]}
 stocktake_config={"schema":"dbo","sql_table":"PT DATASCRIP$Setting Blocked Stocktake",
                   "table_metadata":table,"field_names":["Blocked"]}
 result=extract_graph_lookup_chain(
  connection,analysis,{"SalesHdr":{"Sell-to Customer No.":"C-001"}},
  {18:customer_config,50063:stocktake_config},max_hops=4
 )
 assert result["query_count"]==2
 assert result["hop_count"]==2
 assert result["snapshots"]["Cust"]=={"No.":"C-001"}
 assert result["snapshots"]["StocktakeRule"]=={"Blocked":True}
 assert result["executed"][0]["hop"]==1
 assert result["executed"][1]["hop"]==2
 assert connection.cursors[0].parameters==["C-001"]
 assert connection.cursors[1].parameters==["C-001"]
 assert result["runtime_evaluated"] is False


def test_multi_hop_chain_rejects_record_variable_snapshot_collision():
 from nav_ai.analysis.sql_snapshot import extract_graph_lookup_chain

 analysis={"edges":[{
  "caller_lookup_effect_map":{"10":[{
   "operation":"FINDFIRST","record_variable":"Cust","call_site_line":10,
   "field_to_field_lineage":[{
    "target_variable":"Cust","target_table_id":50063,"target_field":"No.",
    "source_variable":"SalesHdr","source_field":"Sell-to Customer No."
   }]
  }]}
 }]}
 result=extract_graph_lookup_chain(
  FakeConnection([("C-002",)]),analysis,
  {"SalesHdr":{"Sell-to Customer No.":"C-001"},"Cust":{"No.":"EXISTING"}},
  {50063:{"schema":"dbo","sql_table":"T","table_metadata":metadata(),"field_names":["No."]}}
 )
 assert result["query_count"]==0
 assert result["failures"][0]["status"]=="record_variable_collision"
 assert result["snapshots"]["Cust"]=={"No.":"EXISTING"}

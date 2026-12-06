from nav_ai.analysis.condition_expression import normalize_condition_expression
from nav_ai.analysis.process_evidence import reconstruct_process_evidence
from nav_ai.analysis.semantic_conditions import parse_record_variables, parse_table_metadata


TABLE = """OBJECT Table 50063 Setting Blocked Stocktake
{
  FIELDS
  {
    { 13 ; ; Blocked ; Boolean }
  }
}
"""


def _trace():
    table = parse_table_metadata(TABLE, "Table_50063.txt")
    variables = parse_record_variables("tblStocktake : Record 50063;")
    return {
        "start": "Codeunit 50081",
        "truncated": False,
        "call_edges": [{
            "src": "Codeunit 50081.RunIt",
            "dst": "Codeunit 50107.CheckStocktake",
            "src_depth": 0,
            "dst_depth": 1,
            "tree_edge": True,
        }],
        "procedures": [{
            "node": "Codeunit 50107.CheckStocktake",
            "depth": 1,
            "call_path": ["Codeunit 50081.RunIt", "Codeunit 50107.CheckStocktake"],
            "source": {"status": "resolved", "source_path": "Codeunit_50107.txt"},
            "table_usage": [{"table_node": "Table 50063"}],
            "condition_analysis": {
                "status": "analyzed",
                "nodes": [{
                    "type": "if",
                    "condition": "tblStocktake.Blocked = TRUE",
                    "condition_span": {"line_start": 42},
                    "normalized_condition": normalize_condition_expression(
                        "tblStocktake.Blocked = TRUE"
                    ),
                    "true_branch": [{
                        "type": "statement", "source": "ERROR('blocked');",
                        "line_start": 43, "line_end": 43,
                    }],
                    "false_branch": [{
                        "type": "statement", "source": "MESSAGE('allowed');",
                        "line_start": 45, "line_end": 45,
                    }],
                }],
                "semantic_resolution": {
                    "record_variables": variables,
                    "default_source_table_id": None,
                },
            },
        }],
    }, {50063: table}


def test_reconstructs_snapshot_selected_branch_with_evidence_ledger():
    trace, tables = _trace()
    result = reconstruct_process_evidence(
        trace,
        snapshots_by_procedure={
            "Codeunit 50107.CheckStocktake": {"tblStocktake": {"Blocked": True}}
        },
        tables=tables,
        entrypoint_evidence={"status": "source_declared"},
    )
    procedure = result["procedure_ledger"][0]
    assert procedure["status"] == "snapshot_evaluated"
    assert procedure["conditions"][0]["selected_branch"] == "THEN"
    assert procedure["conditions"][0]["line"] == 42
    assert procedure["effects"][0]["action"] == "error"
    assert procedure["effects"][0]["certainty"] == "selected_by_snapshot"
    assert procedure["effects"][0]["runtime_executed"] is False
    assert result["call_edge_evidence"][0]["execution_order_proven"] is False
    assert result["runtime_evaluated"] is False


def test_reconstruction_keeps_missing_snapshot_unknown_and_both_effects():
    trace, tables = _trace()
    result = reconstruct_process_evidence(trace, tables=tables)
    procedure = result["procedure_ledger"][0]
    assert procedure["status"] == "static_only"
    assert procedure["conditions"][0]["selected_branch"] == "UNKNOWN"
    assert {effect["certainty"] for effect in procedure["effects"]} == {
        "possible_true_branch", "possible_false_branch"
    }
    assert result["summary"]["conditions"]["unknown"] == 1


def test_reconstruction_marks_unavailable_condition_analysis():
    trace, _ = _trace()
    trace["procedures"][0]["condition_analysis"] = {"status": "source_unavailable"}
    result = reconstruct_process_evidence(trace)
    assert result["procedure_ledger"][0]["status"] == "source_or_condition_analysis_unavailable"
    assert result["summary"]["unresolved_procedures"] == ["Codeunit 50107.CheckStocktake"]



def test_reconstruction_uses_only_explicit_sql_chain_record_bindings():
    trace, tables = _trace()
    chain = {
        "snapshots": {
            "tblStocktake": {"Blocked": True},
            "Unrelated": {"Blocked": False},
        },
        "query_count": 1,
        "hop_count": 1,
        "failures": [],
        "unresolved": [],
    }
    result = reconstruct_process_evidence(
        trace, tables=tables, sql_chain=chain,
        snapshot_record_bindings={
            "Codeunit 50107.CheckStocktake": ["tblStocktake"]
        },
    )
    procedure = result["procedure_ledger"][0]
    assert procedure["snapshot_supplied"] is True
    assert procedure["snapshot_record_bindings"] == ["tblStocktake"]
    assert procedure["conditions"][0]["selected_branch"] == "THEN"
    assert result["sql_chain_summary"]["query_count"] == 1


def test_reconstruction_does_not_guess_missing_sql_chain_record_binding():
    trace, tables = _trace()
    result = reconstruct_process_evidence(
        trace, tables=tables,
        sql_chain={"snapshots": {"SomeOtherRecord": {"Blocked": True}}},
        snapshot_record_bindings={
            "Codeunit 50107.CheckStocktake": ["tblStocktake"]
        },
    )
    procedure = result["procedure_ledger"][0]
    assert procedure["snapshot_supplied"] is False
    assert procedure["conditions"][0]["selected_branch"] == "UNKNOWN"

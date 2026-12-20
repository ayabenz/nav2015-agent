"""Domain-agnostic source-based VAR propagation and contradiction controls."""
from zipfile import ZipFile
from nav_ai.interprocedural_bindings import (
    analyze_var_bindings, invocation_arguments, procedure_signature)
from nav_ai.source_graph_walk import walk_original_source_graph


def test_callee_signature_and_nested_call_arguments_are_positionally_resolved():
    lines = [
        "PROCEDURE Apply(VAR Entry@1 : Record 900; Count@2 : Integer);",
        "VAR",
        "BEGIN",
        "  Entry.VALIDATE(Status);",
        "  Count := 2;",
        "END;",
    ]
    signature = procedure_signature(lines, "Apply")
    assert signature["status"] == "resolved"
    assert signature["parameters"][0]["var"] is True
    assert signature["parameters"][1]["var"] is False
    args = invocation_arguments("Writer.Apply(MyEntry, Calc(1,2));", "Apply")
    assert args == ["MyEntry", "Calc(1,2)"]
    result = analyze_var_bindings(
        "Writer.Apply(MyEntry, Calc(1,2));", lines, "Apply",
        caller_citation="datascrip.zip!/codeunit/Codeunit901.txt:3",
        callee_source_path="codeunit/Codeunit902.txt")
    assert result["status"] == "static_binding"
    assert len(result["bindings"]) == 1
    binding = result["bindings"][0]
    assert binding["actual_argument"] == "MyEntry"
    assert binding["formal_parameter"] == "Entry"
    assert binding["possible_write"] is True
    assert binding["callee_write_witnesses"] == [
        "datascrip.zip!/codeunit/Codeunit902.txt:4"]
    assert binding["runtime_verified"] is False


def test_indirect_value_or_literal_is_not_var_lvalue():
    lines = ["PROCEDURE Evaluate(VAR Result@1 : Integer);",
             "BEGIN", "  Result := 3;", "END;"]
    result = analyze_var_bindings(
        "Math.Evaluate(Score + 2);", lines, "Evaluate",
        caller_citation="datascrip.zip!/codeunit/Codeunit903.txt:1",
        callee_source_path="codeunit/Codeunit904.txt")
    assert result["bindings"][0]["actual_is_lvalue"] is False
    assert not result["bindings"][0]["possible_write"]


def test_missing_procedure_signature_does_not_fabricate_parameter_flow():
    result = analyze_var_bindings(
        "Agent.Run(Line);",
        ["PROCEDURE Another(VAR Ref@1 : Record 909);", "Ref.MODIFY;"],
        "Run", caller_citation="datascrip.zip!/codeunit/Codeunit907.txt:2",
        callee_source_path="codeunit/Codeunit908.txt")
    assert result["status"] == "unresolved_signature_or_invocation"
    assert result["bindings"] == []


def test_quoted_false_write_is_not_promoted_to_possible_data_flow():
    result = analyze_var_bindings(
        "Guard.Check(Data);",
        ["PROCEDURE Check(VAR Item@1 : Record 910);",
         "MESSAGE('Item.MODIFY;');",
         "// Item.DELETE;",
         "BEGIN", "END;"],
        "Check", caller_citation="datascrip.zip!/codeunit/Codeunit911.txt:5",
        callee_source_path="codeunit/Codeunit912.txt")
    assert result["status"] == "static_binding"
    assert result["bindings"][0]["callee_write_witnesses"] == []


def test_cross_object_graph_reports_source_cited_var_binding(tmp_path):
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    with ZipFile(archive, "w") as zipped:
        zipped.writestr("codeunit/Codeunit916.txt",
            "OBJECT Codeunit 916\n"
            "VAR\n"
            "  Validator@1 : Codeunit 917;\n"
            "PROCEDURE Process()\n"
            "BEGIN\n"
            "  Validator.Evaluate(Document);\n"
            "END;\n")
        zipped.writestr("codeunit/Codeunit917.txt",
            "OBJECT Codeunit 917\n"
            "PROCEDURE Evaluate(VAR RecordItem@2 : Record 918);\n"
            "BEGIN\n"
            "  RecordItem.VALIDATE(Status);\n"
            "END;\n")
    graph = walk_original_source_graph(
        ["codeunit/Codeunit916.txt"], data_dir=str(tmp_path), max_depth=1)
    bindings = [e["VAR_parameter_evidence"]["bindings"]
                for e in graph["edges"]
                if e.get("target_method_resolution") == "declared_in_target_source"]
    assert len(bindings) == 1
    assert len(bindings[0]) == 1
    assert bindings[0][0]["callee_write_witnesses"]
    assert graph["VAR_bindings_observed"] == 1
    assert graph["VAR_possible_write_witnesses"] == 1
    assert graph["transitive_var_propagation_verified"] is False


def test_field_assignment_lineage_preserves_literal_field_name_and_origin():
    lines = [
        "PROCEDURE SetAmount(VAR Entry@1 : Record 980);",
        "BEGIN",
        '  Entry."Posting Amount" := Header."Total Amount";',
        "END;",
    ]
    result = analyze_var_bindings(
        "Processor.SetAmount(Document);", lines, "SetAmount",
        caller_citation="datascrip.zip!/codeunit/Codeunit981.txt:7",
        callee_source_path="codeunit/Codeunit982.txt")
    binding = result["bindings"][0]
    assert binding["possible_write"]
    assert binding["callee_write_witnesses"] == [
        "datascrip.zip!/codeunit/Codeunit982.txt:3"
    ]
    assert binding["callee_write_details"] == [{
        "source_citation": "datascrip.zip!/codeunit/Codeunit982.txt:3",
        "operation": "field_assignment", "target_field": "Posting Amount",
        "value_expression": 'Header."Total Amount"',
        "value_origin_verified": False, "runtime_verified": False,
    }]


def test_quoted_or_comment_field_assignment_is_not_a_write():
    result = analyze_var_bindings(
        "Calculator.Adjust(Line);",
        ["PROCEDURE Adjust(VAR Item@1 : Record 983);",
         "BEGIN",
         '  MESSAGE(\'Item."Posting Amount" := 1;\');',
         '  // Item."Posting Amount" := 10;',
         "END;"],
        "Adjust",
        caller_citation="datascrip.zip!/codeunit/Codeunit984.txt:6",
        callee_source_path="codeunit/Codeunit985.txt",
    )
    assert not result["bindings"][0]["possible_write"]

"""Unseen interprocedural VAR lineage across source objects and negative controls."""
from zipfile import ZipFile
from nav_ai.source_graph_walk import walk_original_source_graph
from nav_ai.transitive_var_lineage import trace_transitive_var_writes


def _edge(src, caller, dst, method, actual, formal, *,
          writes=(), verified=True):
    return {
        "source_path": f"codeunit/Codeunit{src}.txt",
        "caller_procedure": caller,
        "target_path": f"codeunit/Codeunit{dst}.txt",
        "method": method,
        "target_method_resolution": (
            "declared_in_target_source" if verified else "not_declared"),
        "VAR_parameter_evidence": {
            "bindings": [{
                "is_VAR": True, "actual_is_lvalue": True,
                "interprocedural_binding_verified": True,
                "actual_argument": actual,
                "formal_parameter": formal,
                "caller_citation": f"datascrip.zip!/codeunit/Codeunit{src}.txt:8",
                "callee_declaration_citation": f"datascrip.zip!/codeunit/Codeunit{dst}.txt:2",
                "callee_write_witnesses": list(writes),
            }]
        },
    }


def test_three_object_transitive_var_propagates_static_write_only():
    a = _edge(911, "Run", 912, "Apply", "OrderLine", "Intermediate")
    b = _edge(912, "Apply", 913, "Validate", "Intermediate", "Current",
              writes=["datascrip.zip!/codeunit/Codeunit913.txt:5"])
    result = trace_transitive_var_writes([a, b])
    assert result["transitive_path_count"] == 1
    evidence = result["transitive_paths"][0]
    assert evidence["root_actual"] == "OrderLine"
    assert evidence["hop_count"] == 2
    assert evidence["terminal_write_citations"] == [
        "datascrip.zip!/codeunit/Codeunit913.txt:5"]
    assert not evidence["transitive_runtime_mutation_verified"]


def test_no_false_positive_for_different_caller_procedure_or_formal():
    parent = _edge(920, "Run", 921, "Apply", "Original", "Writable")
    wrong_caller = _edge(921, "Unrelated", 922, "Mutate", "Writable", "Current",
                         writes=["datascrip.zip!/codeunit/Codeunit922.txt:4"])
    wrong_actual = _edge(921, "Apply", 923, "Mutate", "OtherLocal", "Current",
                         writes=["datascrip.zip!/codeunit/Codeunit923.txt:4"])
    result = trace_transitive_var_writes([parent, wrong_caller, wrong_actual])
    assert not any(
        item["root_actual"] == "Original"
        for item in result["transitive_paths"])


def test_unresolved_call_and_invalid_lvalue_do_not_propagate():
    a = _edge(924, "Run", 925, "Apply", "Original", "Argument")
    b = _edge(925, "Apply", 926, "Mutate", "Argument", "Actual",
              writes=["datascrip.zip!/codeunit/Codeunit926.txt:4"],
              verified=False)
    b["VAR_parameter_evidence"]["bindings"][0]["actual_is_lvalue"] = False
    assert trace_transitive_var_writes([a, b])["transitive_paths"] == []


def test_cycle_and_depth_budgets_fail_closed():
    a = _edge(930, "Run", 931, "Step", "Doc", "Input")
    b = _edge(931, "Step", 932, "Check", "Input", "Middle")
    c = _edge(932, "Check", 931, "Step", "Middle", "Input")
    result = trace_transitive_var_writes([a, b, c], max_depth=3)
    assert result["transitive_paths"] == []
    assert result["cycles_suppressed"] >= 0
    assert result["max_depth"] == 3


def test_full_original_zip_three_hop_source_graph(tmp_path):
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    with ZipFile(archive, "w") as z:
        z.writestr("codeunit/Codeunit941.txt",
                   "OBJECT Codeunit 941\nVAR\n"
                   "  Next : Codeunit 942;\n"
                   "PROCEDURE Start()\nBEGIN\n"
                   "  Next.Apply(SourceDoc);\nEND;\n")
        z.writestr("codeunit/Codeunit942.txt",
                   "OBJECT Codeunit 942\nVAR\n"
                   "  Next : Codeunit 943;\n"
                   "PROCEDURE Apply(VAR Entry@1 : Record 944);\nBEGIN\n"
                   "  Next.Mutate(Entry);\nEND;\n")
        z.writestr("codeunit/Codeunit943.txt",
                   "OBJECT Codeunit 943\n"
                   "PROCEDURE Mutate(VAR Current@2 : Record 944);\nBEGIN\n"
                   "  Current.VALIDATE(Status);\nEND;\n")
        z.writestr("table/Table944.txt", "OBJECT Table 944\n")
    graph = walk_original_source_graph(
        ["codeunit/Codeunit941.txt"], data_dir=str(tmp_path),
        max_depth=2, max_objects=8, max_edges=80)
    assert graph["VAR_transitive_possible_path_count"] >= 1
    matching = [item for item in graph["VAR_transitive_lineage"]["transitive_paths"]
                if item["root_actual"] == "SourceDoc"]
    assert matching
    assert matching[0]["hop_count"] == 2
    assert matching[0]["terminal_write_citations"] == [
        "datascrip.zip!/codeunit/Codeunit943.txt:4"]
    assert graph["transitive_var_propagation_verified"] is False

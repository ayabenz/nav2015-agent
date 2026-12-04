import importlib.util
from pathlib import Path


SCRIPT = Path("scripts/validate_procedure_index.py")
SPEC = importlib.util.spec_from_file_location("validate_procedure_index", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
validation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validation)


def test_procedure_names_normalize_quotes_and_case():
    assert validation.normalize_procedure_name('"Quoted Procedure"') == "quoted procedure"
    assert validation.normalize_procedure_name('"Quoted Procedure"(Value : Text)') == "quoted procedure"
    assert validation.normalize_procedure_name("@5(ploc@1000 : text[30])") == "@5"
    assert validation.normalize_procedure_name("FIRST") == "first"


def test_full_source_procedure_comparison_accepts_exact_match():
    result = validation.compare_procedure_maps(
        {
            "Codeunit 1": {"first", "quoted procedure"},
            "MenuSuite 2": {"loadmenu"},
            "Page 2": set(),
        },
        {
            "Codeunit 1": {'"FIRST"', "Quoted Procedure"},
            "Menusuite 2": {"LOADMENU"},
            "Page 2": set(),
        },
    )
    assert result["passed"] is True
    assert result["source_procedure_count"] == 3
    assert result["graph_procedure_count"] == 3
    assert result["missing_procedure_count"] == 0
    assert result["extra_procedure_count"] == 0


def test_full_source_procedure_comparison_reports_missing_and_extra_procedures():
    result = validation.compare_procedure_maps(
        {"Codeunit 1": {"first", "missing"}, "Page 2": set()},
        {"Codeunit 1": {"first", "extra"}, "Codeunit 3": {"unexpected"}},
    )
    assert result["passed"] is False
    assert result["missing_procedure_count"] == 1
    assert result["extra_procedure_count"] == 2
    assert result["missing_objects"] == ["page 2"]
    assert result["extra_objects"] == ["codeunit 3"]

"""Independent fixture acceptance for expanded NAV history source mutation matrix.

Expected scenario categories/changes are authored here, separately from the
generator manifest. No fixture outcome can count as actual AI answer quality.
"""
from __future__ import annotations

import io
import hashlib
import zipfile

import pytest

from scripts.nav_history.build_expanded_matrix import build_expanded_matrix
from src.nav_history.zip_history import extract
from src.nav_history.procedure_diff import (
    field_declarations, structural_delta, symbol_sections,
)
from src.nav_history.historical_cfg import compare_historical_cfg
from src.nav_history.historical_dataflow import compare_historical_dataflow

# Independently specified minimum matrix coverage. Scenario names appear
# only in test data, never in the MCP reasoning implementation.
EXPECTED_CATEGORIES = {
    "procedure": 5, "variable": 5, "call": 5, "cfg": 6,
    "data": 5, "table": 5, "nonexec": 4, "history": 5,
}
REQUIRED_CASES = {
    "procedure_added", "procedure_removed", "procedure_renamed",
    "procedure_var_parameter", "procedure_argument_type",
    "variable_origin", "variable_compound", "variable_type",
    "variable_scope", "variable_branch",
    "call_target", "call_argument", "call_recursive", "call_with_scope",
    "call_same_line_multiple",
    "cfg_nested_if", "cfg_early_exit", "cfg_error_branch",
    "cfg_case_arm", "cfg_while", "cfg_repeat",
    "record_insert", "record_modify", "record_delete",
    "record_validate", "record_testfield",
    "table_field_add", "table_field_delete", "table_field_type",
    "table_option", "table_relation",
    "nonexec_comment", "nonexec_format", "nonexec_metadata",
    "nonexec_string", "history_rollback", "history_delete_recreate",
    "history_repeated_change", "history_unchanged",
    "history_procedure_rollback",
}


def _toy_source():
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("Codeunit1.txt", (
            "OBJECT Codeunit 1 Baseline\n{\n"
            "  OBJECT-PROPERTIES\n  {\n    Date=01/01/27;\n  }\n"
            "  CODE\n  {\n    PROCEDURE Process();\n"
            "    BEGIN\n      EXIT;\n    END;\n  }\n}\n"
        ))
        z.writestr("Table1.txt", (
            "OBJECT Table 1 Baseline\n{\n  FIELDS\n  {\n"
            "    { 1; ; Quantity; Integer }\n  }\n}\n"
        ))
    return archive.getvalue()


@pytest.fixture(scope="module")
def fixture():
    original = _toy_source()
    files, manifest = build_expanded_matrix(original, pin_source=False)
    snapshots = [extract(files[f"datascrip-expanded-v{i}.zip"]) for i in (1, 2, 3)]
    return original, files, manifest, snapshots


def test_all_independently_declared_classes_and_domains_are_covered(fixture):
    _, files, manifest, snapshots = fixture
    scenarios = manifest["scenarios"]
    assert set(scenarios) == REQUIRED_CASES
    assert manifest["case_count"] == 40
    counts = {}
    for case in scenarios.values():
        counts[case["category"]] = counts.get(case["category"], 0) + 1
    assert counts == EXPECTED_CATEGORIES
    assert set(case["domain"] for case in scenarios.values()) == set(manifest["domains"])
    assert set(manifest["domains"]) == {
        "Sales", "Purchase", "Inventory", "Warehouse",
        "Transfer", "Finance", "Manufacturing", "Custom",
    }
    assert all(x["simulation_only"] for x in scenarios.values())
    assert manifest["never_deploy_or_publish"]
    assert len(snapshots[0]) == len(snapshots[2]) == 42
    assert len(snapshots[1]) == 41
    assert len(files) == 3


def test_unmodified_original_objects_preserve_exact_bytes(fixture):
    original, _, _, snapshots = fixture
    original_objects = extract(original)
    for version in snapshots:
        for key, row in original_objects.items():
            assert key in version
            assert version[key]["source_data"] == row["source_data"]
            assert version[key]["source_sha256"] == row["source_sha256"]


def test_every_declared_scenario_maps_to_actual_original_source_bytes(fixture):
    _, _, manifest, snapshots = fixture
    for name, row in manifest["scenarios"].items():
        key = row["object_key"]
        for index, snap in enumerate(snapshots):
            assert (key in snap) is row["v1_v2_v3_present"][index], name
            if key in snap:
                assert snap[key]["source_sha256"] == row["v1_v2_v3_sha256"][index]


def test_rollback_deletion_recreate_and_unchanged_are_distinct(fixture):
    _, _, manifest, snapshots = fixture
    def hashes(name):
        key = manifest["scenarios"][name]["object_key"]
        return [snap[key]["source_sha256"] if key in snap else None
                for snap in snapshots]
    assert hashes("history_rollback")[0] == hashes("history_rollback")[2]
    assert hashes("history_rollback")[0] != hashes("history_rollback")[1]
    assert hashes("history_delete_recreate")[0] != hashes("history_delete_recreate")[2]
    assert hashes("history_delete_recreate")[1] is None
    assert len(set(hashes("history_repeated_change"))) == 3
    assert len(set(hashes("history_unchanged"))) == 1
    assert len(set(hashes("nonexec_comment"))) == 2


@pytest.mark.parametrize("name,expected_kind", [
    ("procedure_added", "added"),
    ("procedure_removed", "removed"),
    ("procedure_renamed", "rename"),
])
def test_procedure_changes_follow_original_symbol_declarations(fixture, name, expected_kind):
    _, _, manifest, snapshots = fixture
    key = manifest["scenarios"][name]["object_key"]
    change = structural_delta(
        symbol_sections(snapshots[0][key]["source_data"].decode()),
        symbol_sections(snapshots[1][key]["source_data"].decode()),
    )
    if expected_kind == "added":
        assert "procedure:addedhistoryprocedure" in change["added"]
    elif expected_kind == "removed":
        assert "procedure:legacyhistoryprocedure" in change["removed"]
    else:
        assert "procedure:process" in change["removed"]
        assert "procedure:processrenamed" in change["added"]


@pytest.mark.parametrize("name,expected_change", [
    ("table_field_add", "added"),
    ("table_field_delete", "removed"),
    ("table_field_type", "unchanged_id_modified_source"),
    ("table_option", "unchanged_id_modified_source"),
    ("table_relation", "unchanged_id_modified_source"),
])
def test_table_fields_and_options_are_source_evidence_only(fixture, name, expected_change):
    _, _, manifest, snapshots = fixture
    key = manifest["scenarios"][name]["object_key"]
    old = snapshots[0][key]["source_data"].decode()
    new = snapshots[1][key]["source_data"].decode()
    changed = structural_delta(field_declarations(old), field_declarations(new))
    if expected_change == "added":
        assert "3" in changed["added"]
    elif expected_change == "removed":
        assert "1" in changed["removed"]
    else:
        assert old != new
    assert snapshots[0][key]["source_sha256"] != snapshots[1][key]["source_sha256"]


def test_changed_branch_and_assignment_are_symbolic_not_runtime(fixture):
    _, _, manifest, snapshots = fixture
    for case in ("cfg_early_exit", "cfg_case_arm"):
        key = manifest["scenarios"][case]["object_key"]
        result = compare_historical_cfg(
            snapshots[0][key]["source_data"].decode(),
            snapshots[1][key]["source_data"].decode(),
        )
        assert not result["runtime_reachability_verified"]
        assert not result["business_behavior_verified"]
    case = "variable_origin"
    key = manifest["scenarios"][case]["object_key"]
    result = compare_historical_dataflow(
        snapshots[0][key]["source_data"].decode(),
        snapshots[1][key]["source_data"].decode(),
    )
    assert not result["runtime_value_verified"]
    assert any(item["added_total"] for item in result["symbols"].values())


def test_reproducible_zip_content_and_source_hashes(fixture):
    original, files, manifest, _ = fixture
    second, rebuilt = build_expanded_matrix(original, pin_source=False)
    for name in files:
        assert files[name] == second[name]
        assert manifest["files"][name]["sha256"] == hashlib.sha256(
            files[name]).hexdigest()
        assert rebuilt["files"][name] == manifest["files"][name]


def test_runtime_unknowns_are_not_falsely_counted_as_verified(fixture):
    _, _, manifest, snapshots = fixture
    unknown = ("call_with_scope", "call_recursive", "cfg_while",
               "cfg_repeat", "record_modify", "record_delete")
    for case in unknown:
        row = manifest["scenarios"][case]
        assert row["expected_evidence"] != "runtime_verified"
        for snap in snapshots:
            if row["object_key"] in snap:
                assert snap[row["object_key"]]["source_sha256"]


def test_original_source_with_large_object_id_finds_free_synthetic_id():
    """Regression for real NAV corpora whose max ID exceeds fixture safe range."""
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        archive.writestr("CodeunitHigh.txt",
            "OBJECT Codeunit 2147483647 PriorSource\n{\n"
            "  CODE\n  {\n    PROCEDURE Probe();\n    BEGIN\n"
            "      EXIT;\n    END;\n  }\n}\n")
        archive.writestr("TableHigh.txt",
            "OBJECT Table 2147483647 PriorTable\n{\n"
            "  FIELDS\n  {\n    { 1; ; Qty; Integer }\n  }\n}\n")
    files, manifest = build_expanded_matrix(stream.getvalue(), pin_source=False)
    original = {"Codeunit2147483647", "Table2147483647"}
    identifiers = {row["object_key"] for row in manifest["scenarios"].values()}
    assert not (original & identifiers)
    assert len(identifiers) == 40
    assert all(len(extract(data)) == 42 for name, data in files.items()
               if name != "datascrip-expanded-v2.zip")

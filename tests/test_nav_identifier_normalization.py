"""Universal NAV identifier syntax normalization, independent of domain.

The tests intentionally separate syntax compatibility from source-backed
existence and semantic correctness. No business-question mappings.
"""
from __future__ import annotations

import pytest

from nav_ai.agent_contract import (
    _RESOLVABLE_TARGET_TOOLS,
    _resolve_named_target,
    _validate,
    call_tool,
    ToolContractError,
)
from nav_ai.object_resolver import canonical_nav_identity


@pytest.mark.parametrize(("submitted", "canonical"), [
    ("Table291", "Table 291"),
    ("table 291", "Table 291"),
    ("TABLE 00291", "Table 291"),
    ("Codeunit80.Post", "Codeunit 80.Post"),
    ("Codeunit 80 . Post", "Codeunit 80.Post"),
    ("Page42.Release", "Page 42.Release"),
    ("Report50000.Run", "Report 50000.Run"),
    ("XMLport5.Export", "XMLport 5.Export"),
    ("MenuSuite 10", "MenuSuite 10"),
    ("Form23", "Form 23"),
    ("Dataport 3", "Dataport 3"),
])
def test_generic_canonical_identity_variants(submitted, canonical):
    assert canonical_nav_identity(submitted) == canonical
    assert canonical_nav_identity(canonical) == canonical


@pytest.mark.parametrize("malformed", [
    "Table", "Table A", "Codeunit80..Post", "Page-42", "Table291;DELETE",
    "Table291\nDELETE", "../Table291", "Sales Header", "Table 291.X Y",
])
def test_noncanonical_names_never_invent_identity(malformed):
    assert canonical_nav_identity(malformed) is None


@pytest.mark.parametrize("name", sorted(_RESOLVABLE_TARGET_TOOLS))
def test_every_nav_target_tool_uses_shared_normalizer_without_index(name):
    if name in {"read_nav_procedure_cal_source", "lookup_nav_procedure_metadata", "analyze_nav_procedure_conditions"}:
        submitted, canonical = "Codeunit80.Post", "Codeunit 80.Post"
    elif name == "find_nav_table_references":
        submitted, canonical = "Table291", "Table 291"
    else:
        submitted, canonical = "Codeunit80", "Codeunit 80"
    field = "query" if name == "search_nav_object_source_previews" else "target"
    original = {"company": "demo", field: submitted, "data_dir": "/nonexistent/nav"}
    resolved = _resolve_named_target(name, original)
    assert resolved[field] == canonical, name
    assert original[field] == submitted, "resolver must not mutate caller arguments"
    validated = _validate(name, resolved)
    assert validated[field] == canonical, name


def test_shared_source_reader_returns_identical_provenance_for_compact_spelling(tmp_path):
    from .test_source_audit import _data
    data_dir = _data(tmp_path)
    for name, compact, spaced in (
        ("read_nav_object_cal_source", "Codeunit80", "Codeunit 80"),
        ("inspect_nav_object_structure", "Codeunit80", "Codeunit 80"),
        ("read_nav_procedure_cal_source", "Codeunit80.PostItemJnlLine", "Codeunit 80.PostItemJnlLine"),
    ):
        common = {"company": "demo", "data_dir": str(data_dir)}
        actual = call_tool(name, {**common, "target": compact})
        expected = call_tool(name, {**common, "target": spaced})
        assert actual["status"] == expected["status"] == "success", (name, actual.get("error"))
        assert actual["result"] == expected["result"], name


def test_ordinary_business_name_still_requires_source_backed_resolution(tmp_path):
    # No search.db: unknown semantic identity must fail closed.
    with pytest.raises(ToolContractError):
        _resolve_named_target("read_nav_object_cal_source", {
            "company": "demo", "target": "Shipment Header",
            "data_dir": str(tmp_path),
        })


def test_object_procedure_kind_guards_still_apply():
    with pytest.raises(ToolContractError, match="without a procedure"):
        _validate("read_nav_object_cal_source", {"company": "demo", "target": "Codeunit80.Post"})
    with pytest.raises(ToolContractError, match="requires an object.procedure"):
        _validate("read_nav_procedure_cal_source", {"company": "demo", "target": "Codeunit80"})
    with pytest.raises(ToolContractError, match="requires a Table"):
        _validate("find_nav_table_references", {"company": "demo", "target": "Codeunit80"})

"""The sealed-image verifier must consume the pinned MCP SDK Python model.

The private Docker build used to fail after all original NAV evidence was
verified because CallToolResult.isError is the JSON alias, not the Python
attribute. This tests the generic transport contract, not NAV object IDs.
"""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import pytest


def _module():
    root = Path(__file__).resolve().parents[1]
    file = root / "scripts" / "workflows" / "verify_private_mcp_runtime.py"
    spec = importlib.util.spec_from_file_location("private_mcp_runtime_verify", file)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_pinned_mcp_sdk_snake_case_error_attribute():
    from mcp.types import CallToolResult, TextContent

    data = {"status": "ok", "result": {"source_sha256": "a" * 64}}
    result = CallToolResult(
        content=[TextContent(type="text", text=json.dumps(data))],
        isError=False,
    )
    assert result.is_error is False
    assert _module().payload(result) == data


def test_real_mcp_tool_error_is_rejected():
    from mcp.types import CallToolResult, TextContent

    result = CallToolResult(
        content=[TextContent(type="text", text="missing source")],
        isError=True,
    )
    with pytest.raises(AssertionError, match="isError=true"):
        _module().payload(result)


def test_structured_result_is_consumed_before_text_fallback():
    result = SimpleNamespace(
        is_error=False,
        structured_content={"status": "ok", "count": 4},
        content=[],
    )
    assert _module().payload(result)["count"] == 4



def test_fts_probe_reads_actual_index_tokens_not_just_regex_substrings():
    import sqlite3

    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE symbols(id INTEGER PRIMARY KEY,candidate_id TEXT,name TEXT,context TEXT);
    CREATE TABLE fields(candidate_id TEXT,member_count INTEGER);
    CREATE VIRTUAL TABLE symbols_fts USING fts5(name,context);
    INSERT INTO symbols VALUES(1,'synthetic-candidate','Post_Operation','Posting Date');
    INSERT INTO fields VALUES('synthetic-candidate',1);
    INSERT INTO symbols_fts(rowid,name,context)
      VALUES(1,'Post_Operation','Posting Date');
    """)
    candidate, term = _module().choose_real_fts_probe(db)
    assert candidate == "synthetic-candidate"
    assert term in {"Post_Operation", "Posting", "Date"}
    # The selected term must really match the same indexed symbol row.
    assert db.execute(
        "SELECT 1 FROM symbols_fts WHERE symbols_fts MATCH ? AND rowid=1",
        ('"' + term + '"',),
    ).fetchone()


def test_fts_probe_rejects_candidate_without_readable_native_records():
    import sqlite3

    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE symbols(id INTEGER PRIMARY KEY,candidate_id TEXT,name TEXT,context TEXT);
    CREATE TABLE fields(candidate_id TEXT,member_count INTEGER);
    CREATE VIRTUAL TABLE symbols_fts USING fts5(name,context);
    INSERT INTO symbols VALUES(1,'empty','Posting','');
    INSERT INTO fields VALUES('empty',0);
    INSERT INTO symbols_fts(rowid,name,context) VALUES(1,'Posting','');
    """)
    with pytest.raises(AssertionError, match="No FTS-consistent"):
        _module().choose_real_fts_probe(db)


def test_mcp_child_inherits_native_catalog_and_generation_environment(monkeypatch):
    """A private image subprocess must see the same immutable evidence paths."""
    monkeypatch.setenv("NAV_CANDIDATE_CATALOG_DIR", "/app/knowledge/native-candidates")
    monkeypatch.setenv("NAV_KB_GENERATION_RECEIPT", "/app/generation-receipt.json")
    env = _module().mcp_child_environment()
    assert env["NAV_CANDIDATE_CATALOG_DIR"] == "/app/knowledge/native-candidates"
    assert env["NAV_KB_GENERATION_RECEIPT"] == "/app/generation-receipt.json"


def test_negative_native_storage_probe_overrides_only_catalog(monkeypatch):
    """Negative control must not erase unrelated model/source settings."""
    monkeypatch.setenv("NAV_CANDIDATE_CATALOG_DIR", "/app/knowledge/native-candidates")
    monkeypatch.setenv("HF_HUB_OFFLINE", "1")
    env = _module().mcp_child_environment(
        {"NAV_CANDIDATE_CATALOG_DIR": "/tmp/not-present"}
    )
    assert env["NAV_CANDIDATE_CATALOG_DIR"] == "/tmp/not-present"
    assert env["HF_HUB_OFFLINE"] == "1"
    assert _module().mcp_child_environment()["NAV_CANDIDATE_CATALOG_DIR"] == "/app/knowledge/native-candidates"


def test_runtime_stdio_parameter_is_executable_assignment():
    """Catch malformed comments swallowing subprocess setup before Docker build."""
    import ast
    import inspect

    tree = ast.parse(inspect.getsource(_module().run))
    assignments = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)]
    assert any(
        any(isinstance(target, ast.Name) and target.id == "params" for target in node.targets)
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Name)
        and node.value.func.id == "StdioServerParameters"
        for node in assignments
    ), "Runtime verifier must instantiate MCP stdio params before using them"

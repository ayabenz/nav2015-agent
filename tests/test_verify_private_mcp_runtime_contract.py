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


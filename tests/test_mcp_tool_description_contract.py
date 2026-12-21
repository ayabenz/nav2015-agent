"""P0 static MCP tool-advertisement contract; no NAV dataset required.

The AI remains responsible for selecting tools and deciding when to continue
investigation. Do not allow server tool descriptions to impose a global route.
"""
import ast
from pathlib import Path
import re


SERVER = Path(__file__).resolve().parents[1] / "src/nav_ai/mcp_server.py"


def advertised_tools():
    tree = ast.parse(SERVER.read_text(encoding="utf-8"))
    create = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                  and node.name == "create_server")
    tools = {}
    for node in create.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if not any(isinstance(dec, ast.Call)
                   and isinstance(dec.func, ast.Name)
                   and dec.func.id == "tool" for dec in node.decorator_list):
            continue
        tools[node.name] = (ast.get_docstring(node), node)
    return tools


def test_all_registered_tools_have_independent_descriptions():
    tools = advertised_tools()
    # 31 previously exposed plus 8 native candidate-knowledge tools.
    assert len(tools) == 39, sorted(tools)
    for name, (description, node) in tools.items():
        assert description and len(description) >= 45, name
        assert all(param.arg != "investigation_id" for param in node.args.args), (
            "P0 must not change tool calling schema")


def test_no_competing_start_first_or_required_orchestrator_directives():
    forbidden = (
        r"\bFIRST\s+for\b",
        r"\bSTART\s+here\b",
        r"\bBEFORE\s+(?:source|trac)",
        r"\bprefer\s+orchestrate_business_process\b",
        r"\buse\s+discover_business_process\s+first\b",
        r"\bmust\s+(?:first|always)\s+(?:call|use)\b",
    )
    for name, (description, _) in advertised_tools().items():
        for pattern in forbidden:
            assert not re.search(pattern, description, re.IGNORECASE), (
                name, pattern, description)


def test_composite_helper_is_optional_and_semantic_gate_is_not_legacy_gate():
    tools = advertised_tools()
    orchestration = tools["orchestrate_business_process"][0].casefold()
    assert "optional" in orchestration
    assert "not a mandatory entry point" in orchestration
    assert "answer_contract.answer_semantically_verified" in orchestration
    assert "answer_gate.ready" in orchestration
    assert "not verified semantic correctness" in orchestration
    assert "caller/callee" in orchestration
    for name in ("search_symbols", "discover_business_process",
                 "get_object_details", "trace_process_recursive"):
        description = tools[name][0].casefold()
        assert "source" in description or "evidence" in description


def test_original_source_and_graph_tools_remain_independently_available():
    tools = advertised_tools()
    for name in ("search_symbols", "search_object_source", "audit_object",
                 "get_object_source", "get_procedure_source",
                 "find_callers", "find_callees", "trace_process",
                 "trace_process_recursive", "explain_condition",
                 "get_table_usage", "analyze_impact", "get_procedure_details"):
        assert name in tools
        assert "orchestrate_business_process" not in tools[name][0], name


def test_traced_tool_registration_requires_structured_mapping_output():
    """MCP v2 must not silently nest public result fields under result."""
    tree = ast.parse(SERVER.read_text(encoding="utf-8"))
    create = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                  and node.name == "create_server")
    register = next(node for node in ast.walk(create)
                    if isinstance(node, ast.FunctionDef) and node.name == "register")
    source = ast.get_source_segment(SERVER.read_text(encoding="utf-8"), register)
    assert '"structured_output": True' in source
    assert "trace_tool(" in source

"""Model-visible MCP public tool names and caller migration contract.

The old names must not survive as aliases or executable callsites.
"""
import ast
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = runpy.run_path(str(ROOT / "scripts/workflows/rename_mcp_public_tools.py"))
RENAMES = MIGRATION["RENAMES"]
UNCHANGED = MIGRATION["UNCHANGED"]


def test_all_model_visible_tools_use_only_descriptive_names():
    tree = ast.parse((ROOT / "src/nav_ai/mcp_server.py").read_text())
    creator = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                   and node.name == "create_server")
    advertised, hidden = [], []
    for node in creator.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        tool_dec = [d for d in node.decorator_list
                    if isinstance(d, ast.Call)
                    and isinstance(d.func, ast.Name)
                    and d.func.id == "tool"]
        if not tool_dec:
            continue
        is_hidden = any(kw.arg == "expose" and isinstance(kw.value, ast.Constant)
                        and kw.value.value is False
                        for kw in tool_dec[0].keywords)
        (hidden if is_hidden else advertised).append(node.name)
    assert len(advertised) == 25
    assert len(hidden) == 17
    assert len(set(advertised)) == 25
    from nav_ai.mcp_server import HIDDEN_BPR_DEPENDENT_TOOLS, HIDDEN_MODEL_INTERNAL_TOOLS
    all_names = set(RENAMES.values()) | UNCHANGED | {
        'assess_nav_evidence_sufficiency', 'analyze_nav_semantic_claims',
        'retrieve_nav_source_body_evidence',
    }
    assert set(hidden) == HIDDEN_BPR_DEPENDENT_TOOLS | HIDDEN_MODEL_INTERNAL_TOOLS
    assert set(advertised) == all_names - set(hidden)
    assert not set(RENAMES).intersection(advertised)
    assert "orchestrate_business_process" in hidden


def test_public_dispatch_and_documentation_use_new_names():
    from nav_ai.agent_contract import list_tools
    names = {entry["name"] for entry in list_tools()}
    assert not names.intersection(RENAMES)
    assert len(names) == 19
    description = (ROOT / "MCP_TOOLS.md").read_text()
    for new in RENAMES.values():
        assert new in description
    for old in RENAMES:
        assert not any(line.startswith("### ") and old in line
                       for line in description.splitlines())


def test_all_internal_callers_migrated_without_legacy_aliases():
    MIGRATION["verify"]()

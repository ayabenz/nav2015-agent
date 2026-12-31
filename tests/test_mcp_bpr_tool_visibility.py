"""Regression contracts for selectively hiding BPR tools without deleting them.

Tests inspect server declarations and the MCP registration wrapper; real
stdio/authenticated tools/list must be validated independently.
"""
import ast
from pathlib import Path

SERVER = Path(__file__).resolve().parents[1] / "src/nav_ai/mcp_server.py"

HIDDEN_BPR = {
    "search_reconstruction_sections",
    "search_business_knowledge",
    "retrieve_business_evidence",
    "list_reconstruction_artifacts",
    "get_reconstruction_artifact",
    "get_analysis_coverage",
    "get_business_process_reconstruction",
    "orchestrate_business_process",
}
ANALYSIS = {
    "discover_nav_entrypoint_candidates",
    "analyze_nav_entrypoint_call_graph",
}


def _registry():
    source = SERVER.read_text(encoding="utf-8")
    tree = ast.parse(source)
    create = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                  and node.name == "create_server")
    registered, hidden = set(), set()
    for function in create.body:
        if not isinstance(function, ast.FunctionDef):
            continue
        deco = next((d for d in function.decorator_list
                     if isinstance(d, ast.Call) and isinstance(d.func, ast.Name)
                     and d.func.id == "tool"), None)
        if deco is None:
            continue
        visibility = [k for k in deco.keywords if k.arg == "expose"]
        if visibility:
            assert len(visibility) == 1 and isinstance(visibility[0].value, ast.Constant)
            assert visibility[0].value.value is False
            hidden.add(function.name)
        else:
            registered.add(function.name)
    return source, create, registered, hidden


def test_hidden_bpr_retrieval_remains_defined_but_not_registered():
    source, create, visible, hidden = _registry()
    from nav_ai.mcp_server import HIDDEN_MODEL_INTERNAL_TOOLS
    assert hidden == HIDDEN_BPR | HIDDEN_MODEL_INTERNAL_TOOLS
    assert len(visible) == 25
    assert len(visible | hidden) == 42
    assert ANALYSIS.issubset(visible)
    assert "HIDDEN_BPR_DEPENDENT_TOOLS = frozenset" in source


def test_hidden_only_disables_model_exposure_not_backend_implementation():
    source, create, visible, hidden = _registry()
    register = next(node for node in ast.walk(create)
                    if isinstance(node, ast.FunctionDef) and node.name == "register")
    body = ast.get_source_segment(source, register)
    assert "if not expose:" in body
    assert "return function" in body
    assert "server.tool(**options)(snapshot.tool(function) if snapshot else function)" in body
    for name in HIDDEN_BPR:
        fn = next(node for node in create.body if isinstance(node, ast.FunctionDef)
                  and node.name == name)
        assert any(isinstance(n, ast.Return) for n in ast.walk(fn)), name
    assert not (HIDDEN_BPR & visible)


def test_discovery_graph_analysis_and_composite_are_distinct_capabilities():
    discovery = Path(__file__).resolve().parents[1] / "src/nav_ai/business_discovery.py"
    graph = Path(__file__).resolve().parents[1] / "src/nav_ai/business_process_analysis.py"
    composite = Path(__file__).resolve().parents[1] / "src/nav_ai/business_process_orchestrator.py"
    d = discovery.read_text(encoding="utf-8")
    g = graph.read_text(encoding="utf-8")
    c = composite.read_text(encoding="utf-8")
    assert "def discover_nav_entrypoint_candidates(" in d
    assert "def analyze_indexed_roots(" in g
    assert "discovery = discover_nav_entrypoint_candidates(company, query" in g
    assert "retrieve_business_evidence(query, results_dir" in c
    assert '"discover_nav_entrypoint_candidates"' in c
    assert '"analyze_nav_entrypoint_call_graph"' in c


def test_no_external_tool_or_client_is_required_to_read_hidden_bpr():
    # Internal registry and helper modules remain available for controlled
    # backend tests even though MCP tools/list cannot advertise them.
    for module in ("reconstruction_search.py", "reconstruction_registry.py",
                   "reconstruction_retrieval.py", "evidence_provenance.py"):
        assert (SERVER.parent / module).is_file(), module


def test_generation_build_verifies_public_source_tools_without_hidden_bpr_calls():
    """A hidden MCP endpoint must not break immutable image generation."""
    verifier = Path(__file__).resolve().parents[1] / (
        "scripts/workflows/build_knowledge_generation.py")
    source = verifier.read_text(encoding="utf-8")
    tree = ast.parse(source)
    function = next(n for n in tree.body if isinstance(n, ast.FunctionDef)
                    and n.name == "verify_local_generation")
    verify_source = ast.get_source_segment(source, function)
    for name in HIDDEN_BPR:
        assert "('" + name + "'," not in verify_source, name
    for name in ("describe_datascrip_source_inventory", "search_nav_source_symbols",
                 "discover_nav_entrypoint_candidates", "analyze_nav_entrypoint_call_graph"):
        assert "('" + name + "'," in verify_source, name
    assert "MCP generation mismatch" in verify_source
    assert "mixed MCP response generation" in verify_source

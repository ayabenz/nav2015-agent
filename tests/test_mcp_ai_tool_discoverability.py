"""Model-independent MCP cold-start discoverability contracts.

This validates advertised capability descriptions, not real-model semantic
accuracy; external untouched model trials are scored separately.
"""
import ast
import importlib.util
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "src/nav_ai/mcp_server.py"
README = ROOT / "MCP_TOOLS.md"
CONTEXT = ROOT / "src/nav_ai/datascrip_context.py"
EVALUATOR = ROOT / "scripts/workflows/evaluate_mcp_cold_start.py"


def _descriptions():
    tree = ast.parse(SERVER.read_text(encoding="utf-8"))
    create = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                  and node.name == "create_server")
    entries = {}
    for node in create.body:
        if isinstance(node, ast.FunctionDef) and any(
                isinstance(d, ast.Call) and isinstance(d.func, ast.Name)
                and d.func.id == "tool" for d in node.decorator_list):
            entries[node.name] = (ast.get_docstring(node), node)
    return entries


def test_every_mcp_tool_explains_when_contrast_inputs_outputs_and_proof_limits():
    tools = _descriptions()
    assert len(tools) == 41, sorted(tools)
    for name, (description, _) in tools.items():
        assert all(x in description for x in (
            "Use when:", "Contrast:", "Inputs:", "Returns:", "Evidence boundary:"
        )), name
        assert len(description) > 180, name
        assert not re.search(r"\b(?:FIRST\s+for|START\s+here)\b", description, re.I), name


def test_source_vs_metadata_paired_tools_have_explicit_bidirectional_distinction():
    descriptions = {n: x[0] for n, x in _descriptions().items()}
    for a, b in (("lookup_nav_procedure_metadata", "read_nav_procedure_cal_source"),
                 ("lookup_nav_object_metadata", "read_nav_object_cal_source"),
                 ("find_nav_direct_callers", "find_nav_direct_callees")):
        assert b in descriptions[a]
        assert a in descriptions[b]
    assert "exact executable body" in descriptions["lookup_nav_procedure_metadata"]
    assert "original C/AL" in descriptions["read_nav_procedure_cal_source"]


def test_internal_candidate_term_not_misrepresented_as_nav_entity():
    descriptions = _descriptions()
    # Entrypoint hypotheses are not persisted analysis-candidate records.
    candidate_tools = [n for n in descriptions
                       if "candidate" in n and "entrypoint" not in n]
    assert len(candidate_tools) >= 10
    for name in candidate_tools:
        desc = descriptions[name][0].lower()
        assert "terminology: candidate means an internal persisted nav source-analysis unit" in desc, name
        assert "never a built-in nav business object" in desc, name
    assert "ranked entrypoint candidate" in descriptions["discover_nav_entrypoint_candidates"][0]


def test_internal_backend_paths_are_optional_not_business_values():
    for name, (description, node) in _descriptions().items():
        args = [arg.arg for arg in node.args.args]
        if "data_dir" in args:
            assert "data_dir is an optional server-side source/index root" in description, name
            assert "clients normally omit it" in description, name
    src = (ROOT / "src/nav_ai/agent_contract.py").read_text(encoding="utf-8")
    assert 'default": "data"' in src
    assert "Advanced local backend setting" in src
    snapshot = (ROOT / "src/nav_ai/knowledge_snapshot.py").read_text(encoding="utf-8")
    assert "path override would mix knowledge generations" in snapshot


def test_model_vocabulary_is_available_as_optional_context_without_forced_routing():
    src = CONTEXT.read_text(encoding="utf-8")
    for term in ("analysis_candidate", "candidate_id", "evidence_sha256",
                 "native_candidate_sqlite", "cfg", "knowledge_generation"):
        assert '"' + term + '"' in src
    assert "FIRST call" not in src
    assert "No first tool or orchestration helper is mandatory" in src


def test_human_docs_match_every_live_tool_description():
    docs = README.read_text(encoding="utf-8")
    descriptions = _descriptions()
    for name, (doc, _) in descriptions.items():
        needle = re.compile(
            r"### \d+\. `" + re.escape(name)
            + r"`\n\n\*\*Visibilitas MCP:\*\* (.*?)\n\n"
            + r"\*\*Deskripsi resmi dari docstring:\*\* (.*?)\n\n\*\*Signature:",
            re.S)
        match = needle.search(docs)
        assert match, name
        assert match.group(2) == doc, name
        expected_visibility = "Hidden" if name in {
            "search_reconstruction_sections", "search_business_knowledge",
            "retrieve_business_evidence", "list_reconstruction_artifacts",
            "get_reconstruction_artifact", "get_analysis_coverage",
            "get_business_process_reconstruction",
            "orchestrate_business_process",
        } else "Exposed"
        assert match.group(1).startswith(expected_visibility), name
    assert "### Apakah `data_dir` diperlukan?" in docs


def test_evaluator_covers_all_registered_tools_without_business_question_mapping():
    spec = importlib.util.spec_from_file_location("cold_start", EVALUATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.ALL_TOOLS == set(_descriptions())
    assert len(module.VISIBLE_TOOLS) == 33
    assert len(module.HIDDEN_TOOLS) == 8
    assert module.VISIBLE_TOOLS.isdisjoint(module.HIDDEN_TOOLS)
    record = {
        "case_id": "unseen-external-case",
        "model": "fresh-model",
        "split": "holdout",
        "generation": "synthetic-generation",
        "expected_evidence_kinds": ["source_statements", "branch_conditions"],
        "tool_calls": [{"name": "read_nav_procedure_cal_source", "status": "success",
                        "event_id": "opaque"}],
        "semantic_score": 0.75,
        "unsupported_claims": 0,
        "answer_complete": False,
    }
    result = module.evaluate([record])["groups"][0]
    assert result["tool_family_coverage"] == 1.0
    assert result["independent_semantic_accuracy"] == 0.75
    assert result["complete_answer_rate"] == 0
    assert result["comparable_with_single_generation"]
    assert "question" not in inspect_module_source(module)

    # Hidden backend readers cannot be used as successful AI tool-selection
    # evidence, even when their internal implementations still exist.
    hidden = dict(record)
    hidden["expected_evidence_kinds"] = ["reconstruction"]
    hidden["tool_calls"] = [{"name": "search_business_knowledge", "status": "success"}]
    hidden_result = module.evaluate([hidden])["groups"][0]
    assert hidden_result["tool_family_coverage"] == 0
    assert hidden_result["unknown_tool_calls"] == 1


def inspect_module_source(module):
    # No mapping from concrete NAV business questions to expected tool names.
    return EVALUATOR.read_text(encoding="utf-8").split("def evaluate(", 1)[1].split(
        "def main(", 1)[0]

"""Scoped source-local development diagnostic tests; no data egress."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "scripts/workflows"
sys.path.insert(0, str(ROOT))
SPEC = importlib.util.spec_from_file_location(
    "gemini_real_mcp_evidence_diagnostics",
    ROOT / "gemini_real_mcp_evidence_diagnostics.py")
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


def test_staging_diagnostics_discover_procedure_dynamically_without_source_leak():
    seen = []
    def invoke(name, args, rid):
        seen.append((name, args))
        if name == "retrieve_nav_source_body_evidence":
            return {"matches": [
                {"identity": "Codeunit 99999.Secret", "source": "PRIVATE",
                 "source_line_independently_attested": True,
                 "next_tool_arguments": {
                     "analyze_nav_procedure_conditions": {
                         "company": "datascrip", "target": "Codeunit 99999.Secret"}}}],
                    "index_coverage": {"semantic_index_status": "ready"}}
        return {"status": "answered", "result": {"evidence": {"control_flow": {
            "nodes": [{"kind": "if", "private_source": "Secret"}]}}}}
    report = module.diagnose("why posting fails", 3, invoke)
    assert report["attested_source_hits"] == 1
    assert report["cfg_nodes_count"] == 1
    assert "PRIVATE" not in str(report)
    assert "Secret" not in str(report)
    assert seen[1][0] == "analyze_nav_procedure_conditions"
    assert seen[1][1]["target"] == "Codeunit 99999.Secret"
    assert report["answer_correctness_scored"] is False


def test_no_cfg_candidate_stays_unresolved_not_claimed_verified():
    def invoke(name, args, rid):
        return {"matches": [{"identity": "Codeunit 99999.Secret",
                             "source_line_independently_attested": False}]}
    report = module.diagnose("unseen query", 2, invoke)
    assert report["source_matches_count"] == 1
    assert report["attested_source_hits"] == 0
    assert report["cfg_status"] == "not_invoked_no_procedure_identity"
    assert report["runtime_verified"] is False

"""MCP stdio server exposing the stable NAV Agent tool contract."""
from __future__ import annotations

import json
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from .agent_contract import ToolContractError, call_tool
from .agent_tools import execute_agent_tool
from .agent_tools import list_specialized_agents as get_specialized_agents
from .investigation_trace import trace_tool

SERVER_NAME = "nav2015-agent"

def create_server() -> MCPServer:
    """Create the MCP server and register the NAV tools."""
    from .knowledge_snapshot import KnowledgeSnapshot
    snapshot = KnowledgeSnapshot.configured()
    server = MCPServer(SERVER_NAME)
    # Resolve once at server construction: deployment promotion replaces the server,
    # never individual paths inside a running evidence request.
    def tool(**options):
        def register(function):
            evidence_tool = snapshot.tool(function) if snapshot else function
            # Trace only observed tool execution, never AI decisions. Wrap
            # after snapshot binding so the event includes actual generation.
            # MCP SDK v2 can otherwise wrap dynamically traced mapping results
            # as {"result": ...}. Every NAV tool contract already returns a
            # mapping: register it explicitly as structured output so source
            # and knowledge-generation fields remain top-level.
            return server.tool(**{**options, "structured_output": True})(
                trace_tool(evidence_tool, tool_name=function.__name__))
        return register

    def invoke(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        try:
            return call_tool(name, arguments)
        except ToolContractError as exc:
            # Preserve MCP isError semantics for invalid parameters while giving
            # clients a machine-readable code and source-backed suggestions.
            raise ValueError(json.dumps(exc.as_error(), ensure_ascii=False)) from exc

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_datascrip_context() -> dict[str, Any]:
        """Describe the available Datascrip dataset, evidence indexes, candidate domains and provenance. Optional orientation tool; the AI may directly select any other appropriate MCP tool. Dataset readiness does not establish a business answer."""
        from .datascrip_context import get_datascrip_context as discover
        if snapshot:
            return discover(data_dir=str(snapshot.path('data')),
                            results_dir=str(snapshot.path('reports/datascrip/business_process')))
        return discover()

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_symbols(company: str, query: str, data_dir: str = "data") -> dict[str, Any]:
        """Look up indexed NAV object, field, variable and procedure symbols and source locations. Suitable for entity discovery; returned names are candidate identities, not verified causal or runtime effects. Continue with original source tools when evidence is insufficient."""
        return invoke("search_symbols", {"company": company, "query": query, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_reconstruction_sections(
        query: str,
        artifact_id: str = "datascrip:bpr:sales_order",
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 8,
        max_chars: int = 2400,
    ) -> dict[str, Any]:
        """Search bounded, digest-verified sections of an existing canonical reconstruction. Useful for locating historical process evidence; source snippets or report presence do not prove runtime behavior or answer completeness."""
        from .reconstruction_search import search_reconstruction_sections as search
        return search(query, artifact_id, results_dir, limit, max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_business_knowledge(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 8,
    ) -> dict[str, Any]:
        """Search available canonical process reconstructions by topic; optionally inspect matches with get_reconstruction_artifact. This is one retrieval option, not a mandatory first step; missing or partial reports should not prevent original-source investigation."""
        from .reconstruction_search import search_reconstructions
        return search_reconstructions(query, results_dir, limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def retrieve_business_evidence(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 3,
        max_chars: int = 2400,
    ) -> dict[str, Any]:
        """Retrieve bounded, checksum-verified canonical business evidence, source pointers and unresolved gaps, without tracing. This is optional supporting evidence; inspect original source or graph when the claim requires it."""
        from .reconstruction_retrieval import retrieve_business_evidence as retrieve
        return retrieve(query, results_dir, limit, max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def orchestrate_business_process(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        company: str | None = None,
        data_dir: str = "data",
        inspect_source: bool = True,
        max_steps: int = 8,
        max_source_reads: int = 2,
    ) -> dict[str, Any]:
        """Optional bounded composite investigation helper for NAV/Datascrip business questions. It combines available report, index, graph and C/AL source evidence but is NOT a mandatory entry point and does NOT control an AI client's subsequent tool selection. Inspect answer_contract.answer_semantically_verified and completeness: answer_gate.ready indicates only legacy mandatory evidence presence, not verified semantic correctness. Conditional findings, lexical matches, citations, CALL edges and provisional explanations do not prove execution, causal behavior or complete answers. When partial or unresolved, the AI may independently use search, source, CFG, data-flow and caller/callee tools; preserve source hashes, limits and unresolved gaps."""
        from .business_process_orchestrator import orchestrate_business_process as orchestrate
        result = orchestrate(query, results_dir, company, data_dir, inspect_source,
                             max_steps, max_source_reads)
        # Server-side guard: the MCP client must not infer completeness from
        # transport success or an optimistic model instruction.
        gate = result.get("answer_gate")
        if not isinstance(gate, dict) or gate.get("ready") is not True:
            result["answer_ready"] = False
            result["server_evidence_policy"] = "incomplete_evidence_fail_closed"
        else:
            result["server_evidence_policy"] = "mandatory_evidence_gate_passed"
        # Compact first-class contract for clients that skip nested manifests.
        requirements = result.get("evidence_requirements")
        if not isinstance(requirements, dict):
            requirements = {}
        consumption = result.get("evidence_consumption")
        if not isinstance(consumption, dict):
            consumption = {}
        ready = result["server_evidence_policy"] == "mandatory_evidence_gate_passed"
        legacy_contract = {
            "ready": ready,
            "presentation": "evidence_backed" if ready else "partial_evidence_only",
            "mandatory_unmet": gate.get("mandatory_unmet", []) if isinstance(gate, dict) else [],
            "next_actions": requirements.get("next_actions", []),
            "evidence_consumption": {
                key: {"status": value.get("status", "unknown")}
                if isinstance(value, dict) else {"status": "unknown"}
                for key, value in consumption.items()
            },
            "trace_executed": result.get("trace_executed"),
            "runtime_verified": False,
            "complete_process_coverage": result.get("coverage", {}).get("complete_process_coverage", False),
            "claims_semantically_verified": result.get("coverage", {}).get("claims_semantically_verified", 0),
            "evidence_completeness": result.get("evidence_completeness", "unresolved"),
            "readiness_scope": "mandatory_source_presence_not_full_semantic_or_runtime_proof",
            "graph_correlation_diagnostics": result.get("graph_correlation_diagnostics", {}),
        }
        # Do not overwrite the model-agnostic P6-P9 proof contract. The old
        # compact contract is still available for legacy integrations.
        proof_contract = result.get("answer_contract")
        if (isinstance(proof_contract, dict) and
                proof_contract.get("schema_version") == "aq-proof-v1"):
            result["legacy_answer_contract"] = legacy_contract
            result["answer_contract"] = {
                **legacy_contract, **proof_contract,
                "legacy_mandatory_evidence_ready": ready,
                "semantic_ready": (
                    proof_contract.get("answer_semantically_verified") is True
                    and proof_contract.get("completeness", {}).get(
                        "static_contract_complete") is True),
            }
        else:
            result["answer_contract"] = legacy_contract
        # Put the actionable contract first: clients often inspect only the
        # beginning of large orchestration responses. Preserve every field.
        return {"answer_contract": result.pop("answer_contract"), **result}

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_reconstruction_artifacts(
        results_dir: str = "reports/datascrip/business_process",
    ) -> dict[str, Any]:
        """List checksum-verified Datascrip business reconstruction artifacts and their provenance without tracing."""
        from .reconstruction_registry import list_reconstructions
        return list_reconstructions(results_dir)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_reconstruction_artifact(
        artifact_id: str,
        results_dir: str = "reports/datascrip/business_process",
        max_chars: int = 24000,
        offset: int = 0,
    ) -> dict[str, Any]:
        """Read a verified business reconstruction artifact by canonical ID with bounded pagination; static source evidence only."""
        from .reconstruction_registry import get_reconstruction_artifact as fetch
        return fetch(artifact_id, results_dir, max_chars, offset)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_analysis_coverage(
        process: str = "sales_order",
        results_dir: str = "reports/datascrip/business_process",
        max_citations: int = 200,
    ) -> dict[str, Any]:
        """Get bounded, checksum-verified source citation coverage for one canonical Datascrip process. This is source-static evidence, NOT graph reachability or NAV runtime execution."""
        from .process_reconstruction_reader import KNOWN_PROCESSES
        from .evidence_provenance import verify_source_citations
        if process not in KNOWN_PROCESSES:
            return {"status": "invalid_process", "available_processes": sorted(KNOWN_PROCESSES)}
        if type(max_citations) is not int or not 1 <= max_citations <= 200:
            return {"status": "invalid_limit", "max_citations_limit": 200}
        artifact_id = f"datascrip:bpr:{process}"
        result = verify_source_citations(artifact_id, results_dir, max_citations=max_citations)
        spans = result.get("citations", [])
        valid = sum(item.get("status") == "line_span_exists" for item in spans)
        return {
            "status": result["status"], "artifact_id": artifact_id,
            "checked": result.get("checked", 0),
            "total_citations": result.get("total_citations"),
            "verified_source_spans": valid,
            "unverified_source_spans": len(spans) - valid,
            "truncated": result.get("truncated"),
            "coverage_scope": "canonical_source_citation_spans_only",
            "source_statement_verified": False,
            "graph_reachability_verified": False,
            "runtime_verified": False,
        }

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_business_process_reconstruction(
        process: str = "sales_order",
        results_dir: str = "reports/datascrip/business_process",
        max_chars: int = 24000,
    ) -> dict[str, Any]:
        """Read an existing verified, persisted business-process reconstruction when a matching process exists. Optional static report evidence, not a required first step, full process coverage, or proof of runtime execution. An unavailable report is not evidence the behavior is absent."""
        from .reconstruction_registry import get_reconstruction_artifact as fetch
        from .process_reconstruction_reader import KNOWN_PROCESSES
        if process not in KNOWN_PROCESSES:
            return {'status': 'invalid_process', 'available_processes': sorted(KNOWN_PROCESSES)}
        return fetch(f'datascrip:bpr:{process}', results_dir, max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def discover_business_process(company: str, query: str, data_dir: str = "data",
                                  candidate_results_dir: str | None = None) -> dict[str, Any]:
        """Discover ranked possible NAV business-process entrypoints, graph references and source limitations from a natural-language query. Useful for unknown entities, but not a compulsory starting point; inspect original source to confirm relevance."""
        return invoke("discover_business_process", {"company": company, "query": query, "data_dir": data_dir,
                                                    **({"candidate_results_dir": candidate_results_dir} if candidate_results_dir else {})})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def analyze_business_process(company: str, query: str, data_dir: str = "data",
                                 max_depth: int = 3, max_nodes: int = 100,
                                 limit: int = 5) -> dict[str, Any]:
        """Analyze bounded static CALL flow and Table usage for candidate business entrypoints. The AI may use this directly or alongside independent source tools; no orchestrator is required. Graph edges are potential paths, not observed runtime execution."""
        return invoke("analyze_business_process", {"company": company, "query": query,
                                                   "data_dir": data_dir, "max_depth": max_depth,
                                                   "max_nodes": max_nodes, "limit": limit})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_object_details(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Inspect indexed NAV object identity and metadata by canonical target or indexed name. For unknown names, use any suitable symbol/source discovery tool; ambiguous names require source-backed disambiguation before causal claims."""
        return invoke("get_object_details", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_procedure_details(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Get indexed details and source evidence for one NAV procedure."""
        return invoke("get_procedure_details", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_object_source(company: str, target: str, data_dir: str = "data",
                         start_line: int = 1, end_line: int | None = None,
                         max_chars: int = 16000) -> dict[str, Any]:
        """Read original NAV object source. Requested lines are relative to the object; citations use absolute export lines."""
        arguments: dict[str, Any] = {"company": company, "target": target, "data_dir": data_dir,
                                     "start_line": start_line, "max_chars": max_chars}
        if end_line is not None:
            arguments["end_line"] = end_line
        return invoke("get_object_source", arguments)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_procedure_source(company: str, target: str, data_dir: str = "data",
                             max_chars: int = 16000) -> dict[str, Any]:
        """Read exact NAV procedure source, signature, line citation and source hash."""
        return invoke("get_procedure_source", {"company": company, "target": target,
                                                "data_dir": data_dir, "max_chars": max_chars})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def audit_object(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Audit NAV source structure, fields, keys, triggers, variables, procedures, declarations and source provenance."""
        return invoke("audit_object", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def find_callers(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find direct CALL edges into an object or procedure."""
        return invoke("find_callers", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def find_callees(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find direct CALL edges from an object or procedure."""
        return invoke("find_callees", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def analyze_impact(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find transitive callers affected by an object or procedure."""
        return invoke("analyze_impact", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_table_usage(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find indexed READ/WRITE usage for a NAV Table."""
        return invoke("get_table_usage", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def explain_condition(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Statically explain IF/ELSE/CASE structure for one procedure."""
        return invoke("explain_condition", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def trace_process(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Trace bounded static CALL paths from an object or procedure."""
        return invoke("trace_process", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def trace_process_recursive(company: str, target: str, data_dir: str = "data",
                                max_depth: int = 5, max_nodes: int = 5000,
                                analyze_conditions: bool = False, include_source: bool = False,
                                resolve_object_dispatch: bool = True,
                                reuse_checkpoint: bool = True, max_chars: int = 16000,
                                timeout_seconds: int = 60) -> dict[str, Any]:
        """Trace source-backed static CALL edges with bounded depth, nodes and time, and compatible checkpoint reuse. Requires a grounded object/procedure target; discover it using any suitable tool if unknown. Static reachability is not proof of executed branches or runtime behavior."""
        return invoke("trace_process_recursive", {
            "company": company, "target": target, "data_dir": data_dir,
            "max_depth": max_depth, "max_nodes": max_nodes,
            "analyze_conditions": analyze_conditions, "include_source": include_source,
            "resolve_object_dispatch": resolve_object_dispatch,
            "reuse_checkpoint": reuse_checkpoint, "max_chars": max_chars,
            "timeout_seconds": timeout_seconds})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_object_source(company: str, query: str, data_dir: str = "data",
                             limit: int = 10, offset: int = 0,
                             max_chars: int = 16000) -> dict[str, Any]:
        """Find canonical NAV source objects with bounded original source preview."""
        return invoke("search_object_source", {
            "company": company, "query": query, "data_dir": data_dir,
            "limit": limit, "offset": offset, "max_chars": max_chars})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_trace_status(company: str, target: str, data_dir: str = "data",
                         analyze_conditions: bool = False,
                         resolve_object_dispatch: bool = True) -> dict[str, Any]:
        """Inspect a compatible persistent recursive traversal checkpoint."""
        return invoke("get_trace_status", {
            "company": company, "target": target, "data_dir": data_dir,
            "analyze_conditions": analyze_conditions,
            "resolve_object_dispatch": resolve_object_dispatch})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_specialized_agents() -> dict[str, Any]:
        """List registered NAV specialist agents and their declared capabilities."""
        return get_specialized_agents()

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def run_code_intelligence(
        company: str, intent: str, query: str | None = None,
        target: str | None = None, data_dir: str = "data",
    ) -> dict[str, Any]:
        """Delegate NAV source-code questions to Agent 1 — Code Intelligence."""
        arguments: dict[str, Any] = {
            "company": company, "intent": intent, "data_dir": data_dir,
        }
        if query is not None:
            arguments["query"] = query
        if target is not None:
            arguments["target"] = target
        try:
            return execute_agent_tool("run_code_intelligence", arguments)
        except ValueError as exc:
            raise ValueError(str(exc)) from exc

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def investigate_nav_issue(
        company: str, issue: str, target: str, data_dir: str = "data",
    ) -> dict[str, Any]:
        """Delegate a reported NAV issue to Agent 3 — Debugging Agent."""
        try:
            return execute_agent_tool("investigate_nav_issue", {
                "company": company, "issue": issue, "target": target, "data_dir": data_dir,
            })
        except ValueError as exc:
            raise ValueError(str(exc)) from exc

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_candidate_results(
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 1000, offset: int = 0,
        candidate_type: str | None = None, status: str | None = None,
        analysis_kind: str | None = None, evidence_class: str | None = None,
        domain: str | None = None,
    ) -> dict[str, Any]:
        """List validated Candidate Results with pagination and evidence-aware filters."""
        arguments: dict[str, Any] = {"results_dir": results_dir, "limit": limit, "offset": offset}
        for key, value in {
            "candidate_type": candidate_type, "status": status,
            "analysis_kind": analysis_kind, "evidence_class": evidence_class, "domain": domain,
        }.items():
            if value is not None:
                arguments[key] = value
        return invoke("list_candidate_results", arguments)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_candidate_result(candidate_id: str, results_dir: str = "reports/datascrip/business_process") -> dict[str, Any]:
        """Read one persisted Candidate Result and its evidence report."""
        return invoke("get_candidate_result", {"candidate_id": candidate_id, "results_dir": results_dir})
    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_candidate_knowledge(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]:
        """Retrieve bounded static analysis evidence from the configured read-only knowledge index; not runtime proof."""
        from .candidate_knowledge import search_knowledge
        return search_knowledge(query, candidate_id=candidate_id, section=section, limit=limit)
    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_candidate_knowledge_sections(candidate_id: str, limit: int = 100) -> dict[str, Any]:
        """Enumerate ALL indexed evidence sections and record counts for a candidate; not limited to full-text matches."""
        from .candidate_knowledge import list_knowledge_sections
        return list_knowledge_sections(candidate_id, limit=limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_candidate_knowledge_evidence(candidate_id: str, evidence_sha256: str, offset: int = 0, max_chars: int = 16000) -> dict[str, Any]:
        """Retrieve immutable candidate evidence by exact digest, page by page, with checksum and source provenance."""
        from .candidate_knowledge import get_knowledge_evidence
        return get_knowledge_evidence(candidate_id, evidence_sha256, offset=offset, max_chars=max_chars)
    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_candidate_knowledge_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]:
        """Browse every indexed evidence digest in a section, including content not included in full-text search."""
        from .candidate_knowledge import list_knowledge_records
        return list_knowledge_records(candidate_id, section, offset=offset, limit=limit)
    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_native_candidate_catalog(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]:
        """Find procedures and cross-candidate relationships in the small global catalog."""
        from .native_candidate_catalog import search
        return search(query, candidate_id=candidate_id, section=section, limit=limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_native_candidate_sections(candidate_id: str) -> dict[str, Any]:
        """Enumerate ALL native SQLite fields and member counts, including fields not indexed in catalog."""
        from .native_candidate_catalog import sections
        return sections(candidate_id)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_native_candidate_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]:
        """Browse every member in the original native candidate SQLite without omitting any details."""
        from .native_candidate_catalog import records
        return records(candidate_id, section, offset=offset, limit=limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_native_candidate_evidence(candidate_id: str, section: str, ordinal: int, offset: int = 0, max_chars: int = 16000, expected_sha256: str | None = None) -> dict[str, Any]:
        """Read exact original evidence pages, bound to the candidate ZIP SHA-256 and native file hash."""
        from .native_candidate_catalog import evidence
        return evidence(candidate_id, section, ordinal, offset=offset, max_chars=max_chars, expected_sha256=expected_sha256)

    return server

def main() -> None:
    """Run the MCP server over stdio."""
    create_server().run(transport="stdio")

if __name__ == "__main__":
    main()

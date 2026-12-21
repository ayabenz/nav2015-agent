"""MCP stdio server exposing the stable NAV Agent tool contract."""
from __future__ import annotations

import json
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from .investigation_contract import INSTRUCTIONS
from .agent_contract import ToolContractError, call_tool
from .agent_tools import execute_agent_tool
from .agent_tools import list_specialized_agents as get_specialized_agents

SERVER_NAME = "nav2015-agent"

def create_server() -> MCPServer:
    """Create the MCP server and register the NAV tools."""
    from .knowledge_snapshot import KnowledgeSnapshot
    snapshot = KnowledgeSnapshot.configured()
    server = MCPServer(SERVER_NAME, instructions=INSTRUCTIONS)
    # Resolve once at server construction: deployment promotion replaces the server,
    # never individual paths inside a running evidence request.
    def tool(**options):
        def register(function):
            return server.tool(**options)(snapshot.tool(function) if snapshot else function)
        return register

    def invoke(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        try:
            return call_tool(name, arguments)
        except ToolContractError as exc:
            # Preserve MCP isError semantics for invalid parameters while giving
            # clients a machine-readable code and source-backed suggestions.
            raise ValueError(json.dumps(exc.as_error(), ensure_ascii=False)) from exc

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_investigation_contract() -> dict[str, Any]:
        """Read the provider-independent NAV investigation policy. Start with
        evidence, evaluate missing proofs, read original procedures and
        follow source graph as needed; never stop at first retrieval when
        business claims are still unsupported. This tool is read-only.
        """
        from .investigation_contract import get_investigation_contract as read
        return read()

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def investigate_nav_question(
        question: str, data_dir: str = "data", max_inspections: int = 3,
        offset: int = 0, expected_source_sha256: str | None = None,
    ) -> dict[str, Any]:
        """Preferred initial investigation for an unseen NAV question:
        retrieve relevant original source, actually read ranked procedures
        and return verified source witnesses, unresolved causal gaps and
        the next evidence action. Repeat by continuation if needed.
        Return partial, never claim causal correctness without CFG/dataflow proof.
        No business/object mapping or mandatory BPR.
        """
        from .adaptive_investigation import investigate_nav_question as run
        return run(question, data_dir=data_dir, max_inspections=max_inspections,
                   offset=offset, expected_source_sha256=expected_source_sha256)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_datascrip_context() -> dict[str, Any]:
        """Start here: discover PT DATASCRIP NAV 2015 dataset, indexed evidence, candidate domains, and how to query its objects."""
        from .datascrip_context import get_datascrip_context as discover
        if snapshot:
            return discover(data_dir=str(snapshot.path('data')),
                            results_dir=str(snapshot.path('reports/datascrip/business_process')))
        return discover()

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def retrieve_universal_evidence(
        query: str,
        data_dir: str = "data",
        limit: int = 12,
        max_hops: int = 2,
        max_candidates: int = 160,
        results_dir: str = "reports/datascrip/business_process",
        search_variants: list[str] | None = None,
    ) -> dict[str, Any]:
        """For unknown custom or standard objects: question-agnostic source retrieval with SHA-bound index, multi-hop
        lexical/structural search, optional LLM-generated query paraphrases (up to 3), original source line verification and explicit
        semantic-coverage limitations. Optional broad retrieval for NAV questions
        without known object IDs; AI may instead discover, inspect or navigate directly. Not runtime proof.
        """
        from .universal_retrieval import retrieve_universal_evidence as retrieve
        return retrieve(query, data_dir, limit, max_hops, max_candidates, results_dir, search_variants)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_nav_source_text(
        query: str, data_dir: str = "data", limit: int = 40,
    ) -> dict[str, Any]:
        """Find an exact text identifier anywhere in original C/AL objects,
        even if unindexed or absent from procedure symbol search. Returns
        source paths, absolute line citations and member hashes; use
        explore_nav_source for surrounding statements. Source-only search
        across all object families; never infers runtime values or answers.
        """
        from .original_source_text_search import search_original_source
        return search_original_source(
            query, str(__import__("pathlib").Path(data_dir) /
                       "input/datascrip/datascrip.zip"), max_matches=limit,
        )

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def inspect_nav_question(
        query: str, data_dir: str = "data", limit: int = 4,
        evidence_per_procedure: int = 12,
        search_variants: list[str] | None = None, offset: int = 0,
        expected_source_sha256: str | None = None,
    ) -> dict[str, Any]:
        """One MCP call retrieves a compact, cited original-source procedure
        evidence brief rather than whole codeunits or a large orchestration
        report. Search is generic, returns conditions/filters/returns and
        pagination with source-generation verification; AI may then inspect
        selected source. It never claims a runtime or exhaustive business answer.
        """
        from .source_evidence_brief import inspect_nav_question as inspect
        return inspect(
            query, data_dir=data_dir, limit=limit,
            evidence_per_procedure=evidence_per_procedure,
            search_variants=search_variants, offset=offset,
            expected_source_sha256=expected_source_sha256,
        )

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def discover_nav_objects(
        query: str, data_dir: str = "data", limit: int = 12,
        search_variants: list[str] | None = None,
        object_type: str | None = None,
    ) -> dict[str, Any]:
        """Find custom and standard NAV objects from natural-language behavior,
        field or procedure concepts. Returns compact cited candidate objects,
        not a business answer. Follow any candidate with explore_nav_source,
        find_callees, find_callers, or other source tools as needed.
        """
        from .source_object_discovery import discover_source_objects
        return discover_source_objects(
            query, data_dir=data_dir, limit=limit,
            search_variants=search_variants, object_type=object_type,
        )

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def navigate_nav_dependencies(
        path: str, data_dir: str = "data", max_depth: int = 1,
        max_objects: int = 12, max_edges: int = 80,
        ranking_query: str | None = None,
    ) -> dict[str, Any]:
        """Expand bounded source-backed CALL and object references from a source
        member path selected by the AI. Returns concise static graph evidence;
        choose which related object to inspect next. Not runtime execution proof.
        """
        from .source_dependency_browser import navigate_source_dependencies
        return navigate_source_dependencies(
            path, data_dir=data_dir, max_depth=max_depth,
            max_objects=max_objects, max_edges=max_edges,
            ranking_query=ranking_query,
        )

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def discover_entity_relations(
        table: str, company: str = "datascrip", data_dir: str = "data",
        query: str = "", offset: int = 0, limit: int = 12,
        with_source: bool = True,
    ) -> dict[str, Any]:
        """Reverse-discover objects/procedures that use any NAV Table, including
        custom code whose name is unrelated to the user's question. Paginate
        and inspect original source witnesses. Indexed relations are candidates,
        not proof of runtime behavior; AI chooses subsequent exploration.
        """
        from .entity_relation_discovery import discover_entity_relations as discover
        return discover(table, company=company, data_dir=data_dir,
                        query=query, offset=offset, limit=limit,
                        with_source=with_source)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def explore_nav_source(
        path: str, data_dir: str = "data", mode: str = "outline",
        start_line: int = 1, limit: int = 80, query: str = "",
        expected_sha256: str | None = None,
        context_before: int = 3, context_after: int = 5,
    ) -> dict[str, Any]:
        """Read original custom or standard NAV object source progressively.
        Choose the object from discovery results; use outline for procedure/section
        locations, find_context to get surrounding source with matches in one
        call, and read for exact cited lines.
        Continue with next_start_line. You decide which objects and procedures to
        follow. This tool never synthesizes business answers or asserts runtime execution.
        """
        from .source_explorer import explore_source_member
        return explore_source_member(
            path, data_dir=data_dir, mode=mode, start_line=start_line,
            limit=limit, query=query, expected_sha256=expected_sha256,
            context_before=context_before, context_after=context_after,
        )

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_symbols(company: str, query: str, data_dir: str = "data") -> dict[str, Any]:
        """Search indexed NAV symbols and source locations; use to find canonical object/procedure identities before tracing."""
        return invoke("search_symbols", {"company": company, "query": query, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_reconstruction_sections(
        query: str,
        artifact_id: str = "datascrip:bpr:sales_order",
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 8,
        max_chars: int = 2400,
    ) -> dict[str, Any]:
        """Find digest-verified report sections, line numbers, and bounded evidence for posting-order details before tracing."""
        from .reconstruction_search import search_reconstruction_sections as search
        return search(query, artifact_id, results_dir, limit, max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_business_knowledge(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 8,
    ) -> dict[str, Any]:
        """For known posting-order and business-flow questions, retrieve verified canonical reconstructions as supplementary evidence. Not a universal source search."""
        from .reconstruction_search import search_reconstructions
        return search_reconstructions(query, results_dir, limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def retrieve_business_evidence(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 3,
        max_chars: int = 2400,
    ) -> dict[str, Any]:
        """Retrieve canonical BPR evidence for matching business flows; use universal source evidence for arbitrary questions. Does not execute tracing."""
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
        continuation_cursor: str | None = None,
    ) -> dict[str, Any]:
        """Follow the adaptive investigation contract when evidence is incomplete. Optional bounded convenience orchestration for source retrieval, static graph candidates and cited partial observations; AI may explore with independent tools instead. BPR is not required. Legacy explicit continuation may read canonical reports. Use answer_gate.ready only for bounded source evidence; a complete process answer requires answer_gate.complete_answer_ready. If false, report missing CFG, semantic and runtime proof rather than claiming complete coverage. Read structured_evidence, evidence_source_status, claim_coverage_by_kind, claim_citations and evidence_fusion before answering; preserve artifact IDs, line citations, source provenance, continuation/partial flags and unresolved gaps; report missing/stale/conflicting evidence and distinguish excerpt-token correlation from semantic or runtime proof. Never infer ledger effects or executed branches from tokens alone. Recursive tracing is bounded and only for remaining relevant evidence gaps, never the default starting point."""
        # Default API must start from original source + typed graph discovery.
        # Legacy report pagination remains available only for explicit continuation.
        if (inspect_source and max_source_reads > 0
                and continuation_cursor is None
                and (company is None or
                     (isinstance(company, str) and company.casefold() == "datascrip"))):
            from .universal_orchestrator import orchestrate_unseen_question
            result = orchestrate_unseen_question(
                query, data_dir=data_dir, results_dir=results_dir,
                max_steps=max_steps, max_source_reads=max_source_reads,
            )
        else:
            from .business_process_orchestrator import orchestrate_business_process as orchestrate
            result = orchestrate(query, results_dir, company, data_dir, inspect_source,
                                 max_steps, max_source_reads, continuation_cursor)
        # Automatically continue partial original-source investigations inside
        # the default tool. Clients must not need a model-specific prompt or
        # several separate tool round-trips to discover a relevant validator.
        # Keep causal-source deductions explicitly conditional, never runtime proof.
        if (inspect_source and max_source_reads > 0 and continuation_cursor is None
                and result.get("complete_answer_ready") is not True
                and (company is None or
                     (isinstance(company, str) and company.casefold() == "datascrip"))):
            from .adaptive_investigation import investigate_nav_question as investigate
            deep = investigate(
                query, data_dir=data_dir,
                max_inspections=max(3, min(8, max_source_reads * 2)),
                expected_source_sha256=(result.get("original_source") or {}).get("source_sha256"),
            )
            draft = deep.get("answer") or {}
            if (deep.get("status") == "partial_source_evidence"
                    and draft.get("source_verified") is True
                    and draft.get("status") in ("conditional_source_explanation",
                                                "entrypoint_static_source_explanation")):
                original_answer = result.get("answer")
                if isinstance(original_answer, dict):
                    original_answer["initial_source_observations_text"] = original_answer.get("text", "")
                    original_answer["text"] = draft["text"]
                    original_answer["causal_source_explanation_status"] = draft["status"]
                    original_answer["semantically_complete"] = False
                    original_answer["complete_causal_path_verified"] = False
                result["causal_answer_draft"] = {
                    key: draft.get(key) for key in (
                        "status", "business_summary", "selected_procedure",
                        "selected_source_path", "selected_case_branch", "citations",
                        "source_verified", "complete_cfg_verified",
                        "complete_answer_ready", "runtime_verified",
                    )
                }
                result["investigation_progress"] = {
                    "source_reads": (deep.get("investigation") or {}).get("verified_source_reads"),
                    "causal_candidates": len((deep.get("investigation") or {}).get("causal_source_witnesses") or []),
                    "remaining_gaps": (deep.get("investigation") or {}).get("remaining_evidence_gaps", []),
                    "continuation": (deep.get("investigation") or {}).get("continuation"),
                    "semantic_accuracy_independently_measured": False,
                }
        # Surface actionable investigation gaps even when clients choose the
        # older orchestration tool. Tool success never implies answer completeness.
        from .investigation_contract import guidance_for_evidence
        result["adaptive_investigation"] = guidance_for_evidence(query, result)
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
        result["answer_contract"] = {
            "ready": ready,
            "presentation": "bounded_source_evidence" if ready else "partial_evidence_only",
            "complete_answer_ready": bool(ready and result.get("coverage", {}).get("complete_process_coverage")
                                          and result.get("coverage", {}).get("claims_semantically_verified", 0) > 0),
            "mandatory_unmet": gate.get("mandatory_unmet", []) if isinstance(gate, dict) else [],
            "next_actions": result["adaptive_investigation"]["next_actions"],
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
        # Put the actionable contract first: clients often inspect only the
        # beginning of large orchestration responses. Preserve every field.
        return {"answer_contract": result.pop("answer_contract"), **result}

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def generate_business_answer(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        data_dir: str = "data",
        max_pages: int = 3,
        max_steps_per_page: int = 8,
        max_source_reads: int = 2,
        max_claims: int = 12,
    ) -> dict[str, Any]:
        """Optional partial source observation draft using bounded original NAV retrieval and typed graph traversal; the model remains responsible for investigation and answer synthesis. BPR is not used by default.
        Full CFG and business-semantic correctness remain unverified.
        """
        from .universal_orchestrator import orchestrate_unseen_question
        evidence = orchestrate_unseen_question(
            query, results_dir=results_dir, data_dir=data_dir,
            max_steps=max_steps_per_page, max_source_reads=max_source_reads,
        )
        reply = evidence["answer"]
        return {
            "status": evidence["status"], "query": query,
            "answer": reply.get("text", ""),
            "claims": reply.get("claims", [])[:max_claims],
            "source_graph": evidence["source_graph"],
            "source_provenance": evidence["original_source"],
            "answer_ready": False, "complete_answer_ready": False,
            "quality": evidence["quality"], "runtime_verified": False,
            "bpr_dependency": False,
        }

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
        """Read optional archived source-backed business process reconstruction by explicit request; it is not the default answer path. Returns explicit unavailable/invalid status rather than silently tracing. Static evidence is not runtime proof."""
        from .reconstruction_registry import get_reconstruction_artifact as fetch
        from .process_reconstruction_reader import KNOWN_PROCESSES
        if process not in KNOWN_PROCESSES:
            return {'status': 'invalid_process', 'available_processes': sorted(KNOWN_PROCESSES)}
        return fetch(f'datascrip:bpr:{process}', results_dir, max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def discover_business_process(company: str, query: str, data_dir: str = "data",
                                  candidate_results_dir: str | None = None) -> dict[str, Any]:
        """Start here for WMS, posting, sales, inventory or unknown custom NAV business questions. Return ranked source-backed entrypoints, graph evidence and limitations before tracing."""
        return invoke("discover_business_process", {"company": company, "query": query, "data_dir": data_dir,
                                                    **({"candidate_results_dir": candidate_results_dir} if candidate_results_dir else {})})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def analyze_business_process(company: str, query: str, data_dir: str = "data",
                                 max_depth: int = 3, max_nodes: int = 100,
                                 limit: int = 5) -> dict[str, Any]:
        """Analyze bounded static CALL flow and table usage for source-backed business entrypoints. For business questions prefer source-first orchestrate_business_process; report evidence is optional. Never claim runtime execution."""
        return invoke("analyze_business_process", {"company": company, "query": query,
                                                   "data_dir": data_dir, "max_depth": max_depth,
                                                   "max_nodes": max_nodes, "limit": limit})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def inspect_wms_locations(company: str = "datascrip", data_dir: str = "data") -> dict[str, Any]:
        """For 'gudang mana saja yang memakai WMS': inspect Table14 configuration.
        
        NAV source does not contain current Location master rows. This tool
        never fabricates active warehouse codes or implies a live NAV connection.
        """
        from .wms_location_inventory import inspect_wms_locations as inspect
        location = str(snapshot.path("data")) if snapshot else data_dir
        return inspect(company=company, data_dir=location)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_object_details(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Get NAV object metadata by canonical identity; for unknown objects use source-first retrieval and symbol discovery. Ambiguous names require clarification."""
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
        if type(max_chars) is not int or not 1000 <= max_chars <= 16000:
            return {"status": "invalid_limit", "tool_name": "get_object_source",
                    "error": {"code": "INVALID_MAX_CHARS",
                              "message": "max_chars must be between 1000 and 16000.",
                              "retryable": False,
                              "remediation": "Use max_chars=16000 and start_line/end_line pagination."}}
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
        """Trace source-backed NAV CALL edges with depth/node/time budgets and checkpoint reuse. Use discover_business_process first for unknown business names; static evidence is not runtime execution."""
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

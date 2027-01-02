"""MCP stdio server exposing the stable NAV Agent tool contract."""
from __future__ import annotations

import json
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from .agent_contract import ToolContractError, call_tool
from .agent_tools import execute_agent_tool
from .agent_tools import list_nav_specialist_capabilities as get_specialized_agents

SERVER_NAME = "nav2015-agent"

# Retained for internal/regression use, but deliberately absent from
# tools/list so model clients are not steered toward static BPR reports.
# Change this visibility policy independently of their implementations.
HIDDEN_BPR_DEPENDENT_TOOLS = frozenset({
    "search_reconstruction_sections",
    "search_business_knowledge",
    "retrieve_business_evidence",
    "list_reconstruction_artifacts",
    "get_reconstruction_artifact",
    "get_analysis_coverage",
    "get_business_process_reconstruction",
    "orchestrate_business_process",  # Unconditionally reads BPR internally.
})

# These remain internal read-only capabilities. AI investigates with direct
# source/graph tools; historical knowledge-index endpoints must not appear as
# operational when the monolithic index is not configured on the server.
HIDDEN_MODEL_INTERNAL_TOOLS = frozenset({
    "list_nav_specialist_capabilities",
    "delegate_nav_source_analysis",
    "delegate_nav_issue_diagnosis",
    "trace_nav_bounded_call_paths",
    "inspect_nav_call_graph_checkpoint",
    "search_indexed_candidate_evidence",
    "list_indexed_candidate_sections",
    "read_indexed_candidate_evidence_by_digest",
    "list_indexed_candidate_records"
})

def create_server() -> MCPServer:
    """Create the MCP server and register the NAV tools."""
    from .knowledge_snapshot import KnowledgeSnapshot
    snapshot = KnowledgeSnapshot.configured()
    from .evidence_metadata import build_evidence_metadata
    server = MCPServer(SERVER_NAME)
    # Resolve once at server construction: deployment promotion replaces the server,
    # never individual paths inside a running evidence request.
    def tool(*, expose: bool = True, **options):
        def register(function):
            # Hidden retrieval functions remain defined/importable as backend
            # capabilities but are not registered in MCP tools/list or callable
            # as tools/call. No SDK schema, result shape or source logic changes.
            if not expose:
                if function.__name__ not in HIDDEN_BPR_DEPENDENT_TOOLS | HIDDEN_MODEL_INTERNAL_TOOLS:
                    raise ValueError("only approved internal MCP capabilities can be hidden")
                return function
            # Preserve SDK return-shape detection. Do not add a callback layer
            # between the SDK and its declared tool implementation.
            # Preserve SDK's existing callback and structured result shape.
            # KnowledgeSnapshot.tool instruments provenanced calls internally.
            return server.tool(**options)(snapshot.tool(function) if snapshot else function)
        return register

    def _bounded_tool_response(name: str, response: dict[str, Any], *,
                               offset: int, limit: int) -> dict[str, Any]:
        """Page source/index lists without reducing the underlying evidence index.

        No business question routing or source claims occur here. AI can request
        later pages explicitly; every omitted member is counted.
        """
        if response.get("status") not in {"success", "answered"}:
            return response
        inner = response.get("result")
        if not isinstance(inner, dict):
            return response
        lists = []
        details = inner.get("evidence")
        if isinstance(details, list):
            lists.append((inner, "evidence"))
        elif name == "lookup_nav_object_metadata" and isinstance(details, dict):
            lists.extend((details, key) for key, val in details.items() if isinstance(val, list))
        elif name == "inspect_nav_object_structure":
            lists.extend((inner, key) for key, val in inner.items()
                         if key in {"fields", "keys", "triggers", "variables",
                                    "procedures", "dependencies"} and isinstance(val, list))
        if not lists:
            return response
        page_info = {}
        for parent, key in lists:
            members = parent[key]
            page = []
            for item in members[offset:offset + limit]:
                if isinstance(item, dict) and isinstance(item.get("source_snippet"), str):
                    snippet = item["source_snippet"]
                    if len(snippet) > 800:
                        item = {**item, "source_snippet": snippet[:800],
                                "snippet_truncated": True}
                page.append(item)
            parent[key] = page
            page_info[key] = {
                "total": len(members), "offset": offset, "returned": len(page),
                "next_offset": offset + len(page) if offset + len(page) < len(members) else None,
            }
        inner["pagination"] = page_info
        return response

    def invoke(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        try:
            pagination_tools = {
                "search_nav_source_symbols", "find_nav_table_references",
                "lookup_nav_object_metadata", "inspect_nav_object_structure",
            }
            if name in pagination_tools:
                arguments = dict(arguments)
                offset = arguments.pop("offset", 0)
                limit = arguments.pop("limit", 10)
                if type(offset) is not int or not 0 <= offset <= 100000:
                    raise ToolContractError("offset must be 0..100000")
                if type(limit) is not int or not 1 <= limit <= 50:
                    raise ToolContractError("limit must be 1..50")
            result = call_tool(name, arguments)
            if name in pagination_tools:
                result = _bounded_tool_response(name, result, offset=offset, limit=limit)
            if (name in {"read_nav_procedure_cal_source", "read_nav_object_cal_source"}
                    and result.get("status") == "success"
                    and isinstance(result.get("result"), dict)):
                body = result["result"]
                source = body.get("source", "")
                if (isinstance(source, str) and
                        any(op in source.upper() for op in (
                            "SETFILTER", "SETRANGE", "FINDFIRST", "FINDSET",
                            "FINDLAST", "ISEMPTY"))):
                    from .semantic_relationships import analyze_predicate_source
                    result = {**result, "result": {**body, "semantic_relationships":
                        analyze_predicate_source(
                            source, body["source_file"], body["source_sha256"],
                            truncated=body.get("truncated", False))}}
            return {**result, "evidence_metadata": build_evidence_metadata(result)}
        except ToolContractError as exc:
            # Preserve MCP isError semantics for invalid parameters while giving
            # clients a machine-readable code and source-backed suggestions.
            raise ValueError(json.dumps(exc.as_error(), ensure_ascii=False)) from exc

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def describe_datascrip_source_inventory() -> dict[str, Any]:
        """Describe the available Datascrip dataset, evidence indexes, candidate domains and provenance. Optional orientation tool; the AI may directly select any other appropriate MCP tool. For multi-part questions, continue investigating unresolved caller/callee, branches, lineage, enumeration and active configuration as relevant; assess_nav_evidence_sufficiency optionally audits original-source references but does not decide when the model stops. Dataset readiness does not establish a business answer. Use when: Need dataset readiness, source availability or definitions of internal terms before selecting evidence tools. Contrast: Unlike a source reader, this returns orientation, not a procedure implementation. Inputs: No arguments. Returns: Dataset availability, source/index summary, terminology and optional capability hints. Evidence boundary: Never treat availability as proof of business behavior."""
        from .datascrip_context import describe_datascrip_source_inventory as discover
        if snapshot:
            return discover(data_dir=str(snapshot.path('data')),
                            results_dir=str(snapshot.path('reports/datascrip/business_process')))
        return discover()

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_nav_source_history_status() -> dict[str, Any]:
        """Inspect private historical evidence availability, last indexed ZIP snapshot and source freshness limits. Current Git HEAD is not checked by this tool: do not equate last indexed commit with latest pushed version. Use when: Investigating whether temporal NAV evidence exists and its snapshot coverage. Inputs: None. Returns: Snapshot count, last indexed commit, recorded date and conservative freshness status; missing private DB is an explicit error."""
        from nav_history.mcp_readonly import history_status
        return history_status()

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_nav_source_history(query: str = "", object_key: str = "",
                                  limit: int = 20, offset: int = 0) -> dict[str, Any]:
        """Search recorded object, field and procedure change metadata across indexed ZIP snapshots. Use when: Find when a source symbol changed, including changes identified without known object ID. This is textual metadata search, not complete semantic retrieval. Inputs: Optional source term, canonical ObjectTypeID, result limit 1..100 and offset 0..1000000. Returns: Commit SHA, dates, before/after source hashes, structured textual deltas and status. Never infer runtime execution or deployment from a Git commit."""
        from nav_history.mcp_readonly import search_history
        return search_history(query=query, object_key=object_key, limit=limit, offset=offset)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_nav_source_change_report(commit_sha: str = "", limit: int = 50) -> dict[str, Any]:
        """Report per-object changes, NAV Date/Time metadata and static source evidence for a selected indexed Git ZIP snapshot. Use when: The user asks what changed since a snapshot or on a specific commit. Inputs: Optional full source commit SHA (empty selects last indexed, not necessarily latest pushed) and limit 1..100. Returns: Baseline flag, source/git timestamps, counts, changed symbols and uncertainty. Git commit time is not NAV modification or production deployment time; static differences are not runtime-confirmed effects."""
        from nav_history.mcp_readonly import source_change_report
        return source_change_report(commit_sha=commit_sha, limit=limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def read_nav_historical_object_source(commit_sha: str, object_key: str,
                                          offset: int = 0, max_chars: int = 4000) -> dict[str, Any]:
        """Read bounded, SHA-256-verified original C/AL object source at an exact indexed Git snapshot. Use when: Verify a before/after change with original source rather than change metadata. Inputs: Full commit SHA, canonical ObjectTypeID, optional offset and character budget. Returns: Original source excerpt, full source SHA, Git ZIP blob identity, total characters and continuation offset. This attests bytes, not branch execution or business impact."""
        from nav_history.mcp_readonly import read_historical_source
        return read_historical_source(commit_sha=commit_sha, object_key=object_key,
                                      offset=offset, max_chars=max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def compare_nav_historical_object_versions(
        before_commit: str, after_commit: str, object_key: str,
        max_symbols: int = 24,
    ) -> dict[str, Any]:
        """Compare one NAV object's verified C/AL source at two indexed Git snapshots. Use when: determine which procedures, fields, guards, CALL sites and assignment-flow evidence changed between two commits. Inputs: two full indexed Git commit SHAs, canonical ObjectTypeID from source-history search, optional 1..32 symbol budget. Returns: before/after original source hashes, added/removed/modified symbols, static CFG/flow summary, possible effects and explicit incompleteness flags. The model must separately read original source excerpts for causal explanations. Never claim historical Git changes were deployed or executed."""
        from nav_history.mcp_compare import compare_historical_versions
        return compare_historical_versions(before_commit, after_commit, object_key,
                                           max_symbols=max_symbols)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_nav_source_diff(
        before_commit: str, after_commit: str, object_key: str,
        procedure: str = "", context_lines: int = 3,
        offset: int = 0, max_chars: int = 8000,
    ) -> dict[str, Any]:
        """Show an exact original-source Git-style unified diff with +, - and @@ line numbers. Use when: user asks to see changed NAV C/AL code (git diff, before/after, patch, specific procedure) between two indexed Git SHA snapshots. Inputs: two full indexed commit SHAs, canonical object key from search, optional procedure name, context lines 0..20 and bounded pagination offset/max_chars 200..12000. Returns: SHA-verified source hashes, source location line numbers, unified_diff with next_offset if truncated, and explicit byte-only change note. Neither source diffs nor commits prove runtime behavior or production deployment. Never invent diff text."""
        from nav_history.source_diff import get_nav_source_diff as fetch
        return fetch(before_commit, after_commit, object_key,
                     procedure=procedure, context_lines=context_lines,
                     offset=offset, max_chars=max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_nav_change_log(
        object_key: str = "", limit: int = 20, offset: int = 0,
        include_diff: bool = False, context_lines: int = 3,
    ) -> dict[str, Any]:
        """List recorded NAV source changes in reverse history order, similar to git log. Use when: user asks what changed, chronological NAV source change log, which objects changed or wants patches across commits. Inputs: optional canonical object key, limit 1..50, offset 0..1000000, include_diff true only with object key and limit <=5, context 0..20. Returns: commit/parent identities, change classification and before/after source SHA; optional bounded verified unified patch per entry. Excludes initial indexed baseline (not an observed change). This is source history, never evidence of runtime execution or deployment."""
        from nav_history.source_diff import get_nav_change_log as fetch
        return fetch(object_key=object_key, limit=limit, offset=offset,
                     include_diff=include_diff, context_lines=context_lines)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def trace_nav_historical_call_impact(
        before_commit: str, after_commit: str, object_key: str,
        procedure_name: str, max_depth: int = 2, max_candidates: int = 40,
    ) -> dict[str, Any]:
        """Trace bounded source-backed possible CALL dependencies before/after two indexed NAV snapshots. Use when: Compare which upstream NAV procedures may be affected after a source procedure changes. Inputs: Two full indexed Git SHAs, canonical ObjectTypeID, C/AL procedure name, depth 1..2, per-node discovery budget 1..80. Returns: Typed receiver or same-object validated direct CALLs and transitive upstream paths, original-source SHA provenance, unresolved/truncated warnings. A CALL edge never proves execution, changed business outcome or production deployment; static reflection/WITH/dynamic dispatch may remain unknown."""
        from nav_history.historical_call_impact import trace_historical_call_impact as trace
        return trace(before_commit, after_commit, object_key, procedure_name,
                     max_depth=max_depth, max_candidates=max_candidates)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def assess_nav_evidence_sufficiency(
        company: str, requirements: list[dict], observations: list[dict],
        unresolved: list[dict] | None = None, data_dir: str = "data",
    ) -> dict[str, Any]:
        """Audit independently re-read original NAV C/AL source locations against client-supplied proof requirements and identify remaining evidence gaps. Optional verification aid; the AI remains investigation controller and chooses its own tool order and stop decision. Use when: Check whether claims or question subparts have grounded source references and what still needs investigation. Contrast: Unlike read_nav_object_cal_source it audits a set of references; unlike analyze_nav_procedure_conditions it does not establish CFG or causal execution. Inputs: Provide company, unique requirements with evidence_kind, observations with requirement_id, original-source object or qualified Object.Procedure target (copy the read_nav_procedure_cal_source target unchanged; procedure lines are verified against its exact scope), absolute line, source_sha256 and exact statement, optional unresolved gaps; data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Returns: Independently source-attested citation coverage, unresolved requirements, and optional next-tool suggestions. Optional structural_claim on an observation supports kind=guarded_call with exact condition, Boolean outcome, receiver, and procedure; it checks only an original-source CFG guard at the specified qualified procedure CALL line and returns Verified/Contradicted/Unknown for that narrow structural relation. This does not verify the model's business conclusion. Evidence boundary: An attested line is not a semantically verified claim, complete enumeration, runtime execution or active configuration; NEVER treat coverage as approval to stop."""
        from .evidence_sufficiency import assess_nav_evidence_sufficiency as assess
        return assess(company=company, requirements=requirements,
                      observations=observations, unresolved=unresolved,
                      data_dir=data_dir)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def retrieve_nav_source_body_evidence(
        company: str, query: str, data_dir: str = "data",
        max_objects: int = 24, limit: int = 10,
        search_terms: list[str] | None = None,
        candidate_offset: int = 0,
    ) -> dict[str, Any]:
        """Retrieve source-backed C/AL procedure-body condition/effect statements using an immutable full original-source FTS5 index, without symbol-based object prefiltering. Use when: Entry-point name discovery misses causal source or a business question asks for conditions, assignments, validation, errors, return values or data changes without naming a procedure. Contrast: Unlike discover_nav_entrypoint_candidates this reads original C/AL procedure bodies and retains exact SHA-256/line citations; unlike analyze_nav_procedure_conditions it retrieves possible procedure identities, it does not verify CFG or variable propagation. Inputs: Company and natural-language question; data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Optional budgets max_objects (1..32, legacy fallback), limit (1..20), plus search_terms (up to 12 model-generated search expressions for multilingual retrieval, not business mappings; preserve the original question and supply short source-language noun/verb concept groups, including alternative translations when uncertain; terms are hypotheses, not asserted source facts), and candidate_offset (bounded original-source candidate pagination for evidence expansion; follow next_candidate_offset when incomplete). Returns: Bounded ranked original-source matches, verified index-source digest, scan gaps, and per-hit next_tool_arguments that can be passed unchanged to original-source and object-structure readers; qualified procedure readers, callers/callees, and condition tools are offered only for source-resolved procedures, not ambiguous triggers. For identity-only matches inspect direct callees and callers; no matching executable statement was established. Evidence boundary: A source statement overlapping the question is only a candidate; not proof of branch execution, business classification, complete corpus coverage or causal answer. Original-source scan limits are explicit; AI may perform further tool calls freely."""
        from .source_body_retrieval import retrieve_nav_source_body_evidence as retrieve
        return retrieve(company, query, data_dir=data_dir,
                        max_objects=max_objects, limit=limit, search_terms=search_terms,
                        candidate_offset=candidate_offset)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def analyze_nav_semantic_claims(
        company: str, target: str, claims: list[dict] | None = None,
        caller_target: str | None = None, data_dir: str = "data",
    ) -> dict[str, Any]:
        """Analyze original C/AL record filter predicates, FIND/EXIT relationships, optional caller effects and narrow semantic claims without inferring entity classification from process selection. Use when: A NAV answer depends on SETFILTER, SETRANGE, record selection, boolean return, caller or classification claims. Contrast: Unlike analyze_nav_procedure_conditions this returns normalized filter polarity and claim assessment, not general CFG; unlike assess_nav_evidence_sufficiency it examines semantic relations rather than citation coverage. Inputs: Company, canonical procedure target, optional structured claims (kind, field, value, line), optional canonical caller object target; data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Returns: Source-backed predicates, record operations, caller relations, claim status Verified/Contradicted/Unknown and limitations. Evidence boundary: Predicate selection does not establish business category, which branch ran, exhaustive configuration or runtime effects."""
        from .semantic_relationships import analyze_nav_semantic_claims as analyze
        try:
            return analyze(company, target, claims=claims, caller_target=caller_target,
                           data_dir=data_dir)
        except (ValueError, FileNotFoundError, OSError) as exc:
            return {"status": "error", "error": {
                "code": "NAV_SOURCE_UNAVAILABLE", "message": str(exc),
                "retryable": False}, "runtime_verified": False,
                "semantic_answer_verified": False}


    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_nav_source_symbols(company: str, query: str, data_dir: str = "data", offset: int = 0, limit: int = 10) -> dict[str, Any]:
        """Look up indexed NAV object, field, variable and procedure symbols and source locations. Suitable for entity discovery; returned names are candidate identities, not verified causal or runtime effects. Continue with original source tools when evidence is insufficient. Use when: Find NAV object/field/procedure names and canonical identity from text. Contrast: Unlike read_nav_procedure_cal_source, an index hit does not include the exact implementation. Inputs: Pass company and a descriptive query; data_dir is optional backend storage root. Returns: Indexed symbol candidates and source locations. Evidence boundary: Verify the relevant original C/AL before causal claims. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides."""
        return invoke("search_nav_source_symbols", {"company": company, "query": query, "data_dir": data_dir, "offset": offset, "limit": limit})

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_reconstruction_sections(
        query: str,
        artifact_id: str = "datascrip:bpr:sales_order",
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 8,
        max_chars: int = 2400,
    ) -> dict[str, Any]:
        """Search bounded, digest-verified sections of an existing canonical reconstruction. Useful for locating historical process evidence; source snippets or report presence do not prove runtime behavior or answer completeness. Use when: Find relevant passages inside an existing, checksum-checked business reconstruction. Contrast: Unlike source readers, this searches persisted report text, not the current source implementation. Inputs: Provide query; artifact_id identifies an existing reconstruction; limits cap excerpts. Returns: Matching report sections, snippet locations and digest references. Evidence boundary: A report passage is static secondary evidence and may be incomplete. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        from .reconstruction_search import search_reconstruction_sections as search
        return search(query, artifact_id, results_dir, limit, max_chars)

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_business_knowledge(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 8,
    ) -> dict[str, Any]:
        """Search available canonical process reconstructions by topic; optionally inspect matches with get_reconstruction_artifact. This is one retrieval option, not a mandatory first step; missing or partial reports should not prevent original-source investigation. Use when: Find which persisted reconstructed business-process reports may contain evidence. Contrast: Unlike discover_nav_entrypoint_candidates, it searches known reports, not arbitrary NAV source entrypoints. Inputs: Provide question/query; use returned artifact_id with get_reconstruction_artifact if useful. Returns: Ranked report references and status. Evidence boundary: If no report matches, original-source tools remain independently useful. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        from .reconstruction_search import search_reconstructions
        return search_reconstructions(query, results_dir, limit)

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def retrieve_business_evidence(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 3,
        max_chars: int = 2400,
    ) -> dict[str, Any]:
        """Retrieve bounded, checksum-verified canonical business evidence, source pointers and unresolved gaps, without tracing. This is optional supporting evidence; inspect original source or graph when the claim requires it. Use when: Retrieve verified report evidence and gaps without tracing any new CALL path. Contrast: Unlike orchestrate_business_process it does not run composite analysis. Inputs: Provide topic query and optional report bounds. Returns: Canonical evidence, source pointers, hashes and unresolved gaps. Evidence boundary: Static evidence alone does not prove runtime execution. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        from .reconstruction_retrieval import retrieve_business_evidence as retrieve
        return retrieve(query, results_dir, limit, max_chars)

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def orchestrate_business_process(
        query: str,
        results_dir: str = "reports/datascrip/business_process",
        company: str | None = None,
        data_dir: str = "data",
        inspect_source: bool = True,
        max_steps: int = 8,
        max_source_reads: int = 2,
    ) -> dict[str, Any]:
        """Optional bounded composite investigation helper for NAV/Datascrip business questions. It may internally retrieve persisted BPR reports and invoke both discovery and bounded graph analysis, so choosing this together with discover_nav_entrypoint_candidates and analyze_nav_entrypoint_call_graph can repeat work. For source-first needs, direct source/symbol/CALL tools avoid BPR report anchoring. It is NOT a mandatory entry point and does NOT control an AI client's subsequent tool selection. Inspect answer_contract.answer_semantically_verified and completeness: answer_gate.ready indicates only legacy mandatory evidence presence, not verified semantic correctness. Conditional findings, lexical matches, citations, CALL edges and provisional explanations do not prove execution, causal behavior or complete answers. When partial or unresolved, the AI may independently use search, source, CFG, data-flow and caller/callee tools; preserve source hashes, limits and unresolved gaps. Use when: Request an optional bounded combination of existing reports, source snippets, and graph candidates. Contrast: Unlike direct source tools, its answer may be partial and is not the mandatory tool for a business question. Inputs: Provide query; optional company, max_steps, max_source_reads and inspect_source govern only this call. Returns: answer_contract, candidate hypotheses, evidence, provenance and unfulfilled proof obligations. Evidence boundary: The AI may follow up with any independent source or CALL tool; never equate legacy answer_gate.ready with semantic correctness. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. Terminology: a ranked entrypoint candidate is a possible target hypothesis; it is not automatically a persisted analysis candidate or verified answer. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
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

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_reconstruction_artifacts(
        results_dir: str = "reports/datascrip/business_process",
    ) -> dict[str, Any]:
        """List checksum-verified Datascrip business reconstruction artifacts and their provenance without tracing. Use when: Enumerate persisted business-process reconstructions and their identifiers. Contrast: Unlike list_candidate_analysis_reports, it lists process reports, not per-analysis target results. Inputs: Optional results_dir selects a report storage location. Returns: Available artifact_id values, provenance and checksum status. Evidence boundary: Missing report coverage says nothing conclusive about original source. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        from .reconstruction_registry import list_reconstructions
        return list_reconstructions(results_dir)

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_reconstruction_artifact(
        artifact_id: str,
        results_dir: str = "reports/datascrip/business_process",
        max_chars: int = 24000,
        offset: int = 0,
    ) -> dict[str, Any]:
        """Read a verified business reconstruction artifact by canonical ID with bounded pagination; static source evidence only. Use when: Read a known persisted business-process report by artifact_id. Contrast: Unlike read_nav_object_cal_source, it reads a derived narrative/evidence report rather than original C/AL. Inputs: Get artifact_id from search_business_knowledge or list_reconstruction_artifacts; use offset/max_chars to paginate. Returns: Report content, checksum, status and truncation indicators. Evidence boundary: Derived report is not a runtime trace. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        from .reconstruction_registry import get_reconstruction_artifact as fetch
        return fetch(artifact_id, results_dir, max_chars, offset)

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_analysis_coverage(
        process: str = "sales_order",
        results_dir: str = "reports/datascrip/business_process",
        max_citations: int = 200,
    ) -> dict[str, Any]:
        """Get bounded, checksum-verified source citation coverage for one canonical Datascrip process. This is source-static evidence, NOT graph reachability or NAV runtime execution. Use when: Inspect verified citation-span coverage of an available process reconstruction. Contrast: Unlike analyze_nav_entrypoint_call_graph it checks citation spans, not semantic reachability. Inputs: process is a canonical registry key, not a natural-language query; max_citations caps scanning. Returns: Checked citation counts, verified/unverified source spans and coverage flags. Evidence boundary: Source span existence does not prove business interpretation. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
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

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def get_business_process_reconstruction(
        process: str = "sales_order",
        results_dir: str = "reports/datascrip/business_process",
        max_chars: int = 24000,
    ) -> dict[str, Any]:
        """Read an existing verified, persisted business-process reconstruction when a matching process exists. Optional static report evidence, not a required first step, full process coverage, or proof of runtime execution. An unavailable report is not evidence the behavior is absent. Use when: Fetch one canonical persisted business-process reconstruction by process key. Contrast: Unlike get_reconstruction_artifact it accepts a process name rather than artifact_id. Inputs: Use a supported process key; optional max_chars limits the response. Returns: Stored report or invalid/unavailable status and source metadata. Evidence boundary: Unavailability should not stop source-based investigation. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        from .reconstruction_registry import get_reconstruction_artifact as fetch
        from .process_reconstruction_reader import KNOWN_PROCESSES
        if process not in KNOWN_PROCESSES:
            return {'status': 'invalid_process', 'available_processes': sorted(KNOWN_PROCESSES)}
        return fetch(f'datascrip:bpr:{process}', results_dir, max_chars)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def discover_nav_entrypoint_candidates(company: str, query: str, data_dir: str = "data",
                                  candidate_results_dir: str | None = None) -> dict[str, Any]:
        """Discover ranked possible NAV business-process entrypoints, graph references and source limitations from a natural-language query. This is identity discovery only (with possible one-hop graph hints), not a deep graph analysis. Useful for unknown entities, but not a compulsory starting point; inspect original source to confirm relevance. Use when: Find potential NAV business entrypoints without knowing an object ID. Contrast: Unlike search_business_knowledge, this discovers source-indexed objects rather than only reports. Inputs: Supply company and natural-language query; data_dir optional index root. Returns: Ranked entrypoint candidates, matched symbols and structural limits. Evidence boundary: Candidate ranking is not verified flow or executed behavior. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. Terminology: a ranked entrypoint candidate is a possible target hypothesis; it is not automatically a persisted analysis candidate or verified answer."""
        return invoke("discover_nav_entrypoint_candidates", {"company": company, "query": query, "data_dir": data_dir,
                                                    **({"candidate_results_dir": candidate_results_dir} if candidate_results_dir else {})})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def analyze_nav_entrypoint_call_graph(company: str, query: str, data_dir: str = "data",
                                 max_depth: int = 3, max_nodes: int = 100,
                                 limit: int = 5) -> dict[str, Any]:
        """Analyze bounded static CALL flow and Table usage for candidate business entrypoints. This tool performs its own discover_nav_entrypoint_candidates call for the supplied query, so an earlier discovery call is optional and does not pass a selected candidate into this tool. The AI may use this directly or alongside independent source tools; no orchestrator is required. Graph edges are potential paths, not observed runtime execution. Use when: Inspect bounded CALL and Table usage associated with business entrypoint candidates. Contrast: Unlike orchestrate_business_process, this focuses on static graph usage rather than mixing persisted reports. Inputs: Provide company/query and depth/node/result budgets. Returns: Static CALL paths, Table usage and coverage status. Evidence boundary: Static reachability is not execution evidence. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. Terminology: a ranked entrypoint candidate is a possible target hypothesis; it is not automatically a persisted analysis candidate or verified answer."""
        return invoke("analyze_nav_entrypoint_call_graph", {"company": company, "query": query,
                                                   "data_dir": data_dir, "max_depth": max_depth,
                                                   "max_nodes": max_nodes, "limit": limit})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def lookup_nav_object_metadata(company: str, target: str, data_dir: str = "data", offset: int = 0, limit: int = 10) -> dict[str, Any]:
        """Inspect indexed NAV object identity and metadata by canonical target or indexed name. For unknown names, use any suitable symbol/source discovery tool; ambiguous names require source-backed disambiguation before causal claims. Use when: Identify a NAV object and inspect indexed metadata, dependencies and structure. Contrast: Unlike read_nav_object_cal_source it is a metadata lookup, not exact C/AL statements. Inputs: Get canonical object target from search_nav_source_symbols/discover_nav_entrypoint_candidates or known NAV object identity. Returns: Indexed object identity, available attributes and dependencies. Evidence boundary: Use read_nav_object_cal_source/inspect_nav_object_structure when exact declarations, assignments or triggers matter. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("lookup_nav_object_metadata", {"company": company, "target": target, "data_dir": data_dir, "offset": offset, "limit": limit})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def lookup_nav_procedure_metadata(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Get indexed details and source evidence for one NAV procedure. Use when: Identify a NAV C/AL procedure and inspect its indexed metadata and references. Contrast: Unlike read_nav_procedure_cal_source it is metadata/index evidence, not the exact executable body. Inputs: Provide canonical procedure target found from indexed object/symbol discovery. Returns: Indexed procedure identity, structural references and source pointers. Evidence boundary: Use read_nav_procedure_cal_source to verify IF/CASE, assignments, ERROR, VALIDATE and data mutations. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("lookup_nav_procedure_metadata", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def read_nav_object_cal_source(company: str, target: str, data_dir: str = "data",
                         start_line: int = 1, end_line: int | None = None,
                         max_chars: int = 16000) -> dict[str, Any]:
        """Read original NAV object source. Requested lines are relative to the object; citations use absolute export lines. Use when: Read the original C/AL text of an NAV object, including its declarations and triggers. Contrast: Unlike lookup_nav_object_metadata it exposes exact statements, not just indexed metadata. Inputs: Pass company/object target; start_line/end_line are object-relative; use max_chars for bounded reads. Returns: Original source excerpt, absolute export citations, source hash and pagination. Evidence boundary: A source excerpt may omit relevant procedure lines; paginate or use read_nav_procedure_cal_source. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        arguments: dict[str, Any] = {"company": company, "target": target, "data_dir": data_dir,
                                     "start_line": start_line, "max_chars": max_chars}
        if end_line is not None:
            arguments["end_line"] = end_line
        return invoke("read_nav_object_cal_source", arguments)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def read_nav_procedure_cal_source(company: str, target: str, data_dir: str = "data",
                             max_chars: int = 16000) -> dict[str, Any]:
        """Read exact NAV procedure source, signature, line citation and source hash. Use when: Read the exact original C/AL implementation of one NAV procedure. Contrast: Unlike lookup_nav_procedure_metadata it exposes IF/CASE, assignment, ERROR, VALIDATE and CALL statements for verification. Inputs: Pass company and canonical procedure target obtained via symbol/discovery tools. Returns: Procedure signature/body, original-source lines, provenance, and when present source-backed predicate/record-operation semantics. Evidence boundary: Source code establishes possible logic, not a specific runtime branch being executed. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("read_nav_procedure_cal_source", {"company": company, "target": target,
                                                "data_dir": data_dir, "max_chars": max_chars})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def inspect_nav_object_structure(company: str, target: str, data_dir: str = "data", offset: int = 0, limit: int = 10) -> dict[str, Any]:
        """Audit NAV source structure, fields, keys, triggers, variables, procedures, declarations and source provenance. Use when: Enumerate original-source declarations, fields, keys, triggers and procedures of one NAV object. Contrast: Unlike lookup_nav_object_metadata it audits the underlying C/AL structure; unlike read_nav_object_cal_source it organizes extracted members. Inputs: Provide verified NAV object target. Returns: Source-audited structure, signatures, counts and provenance. Evidence boundary: Extracted structure must not be mistaken for execution order. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("inspect_nav_object_structure", {"company": company, "target": target, "data_dir": data_dir, "offset": offset, "limit": limit})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def find_nav_direct_callers(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find direct CALL edges into an object or procedure. Use when: Discover direct callers of a known NAV object/procedure. Contrast: Unlike find_nav_direct_callees it searches incoming CALL edges; unlike trace_nav_transitive_callers it is not transitive. Inputs: Provide canonical object or procedure target from a source-backed search. Returns: Incoming direct edges with source references where available. Evidence boundary: An edge means possible invocation, not confirmed runtime execution. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("find_nav_direct_callers", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def find_nav_direct_callees(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find direct CALL edges from an object or procedure. Use when: Discover direct callees invoked by a known NAV object/procedure. Contrast: Unlike find_nav_direct_callers it follows outgoing CALL edges; unlike trace_nav_recursive_call_graph it is single-hop. Inputs: Provide canonical target and company. Returns: Outgoing direct CALL edges and indexed references. Evidence boundary: Resolve variable dispatch and branch conditions before inferring effects. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("find_nav_direct_callees", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def trace_nav_transitive_callers(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Find transitive callers affected by an object or procedure. Use when: Find possible transitive upstream callers affected by a source change. Contrast: Unlike find_nav_direct_callers it expands beyond one hop; unlike forward execution analysis it does not prove data mutation. Inputs: Provide canonical source target. Returns: Transitive caller/dependency results and scope. Evidence boundary: A potential dependency is not guaranteed production impact. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("trace_nav_transitive_callers", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def find_nav_table_references(company: str, target: str, data_dir: str = "data", offset: int = 0, limit: int = 10) -> dict[str, Any]:
        """Find indexed READ/WRITE usage for a NAV Table. Use when: Find source-indexed READ/WRITE references to a NAV Table. Contrast: Unlike lookup_nav_object_metadata it describes operations referencing the table, not its field schema. Inputs: Provide Table target (canonical NAV object identity) and company. Returns: Indexed READ/WRITE references and source locations. Evidence boundary: Indexed usage does not prove a committed database write. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("find_nav_table_references", {"company": company, "target": target, "data_dir": data_dir, "offset": offset, "limit": limit})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def analyze_nav_procedure_conditions(company: str, target: str, data_dir: str = "data",
                                         include_source_lineage: bool = False,
                                         focus_symbol: str | None = None,
                                         caller_target: str | None = None,
                                         source_claims: list[dict] | None = None) -> dict[str, Any]:
        """Statically explain IF/ELSE/CASE structure for one procedure. Use when: Inspect static IF/ELSE/CASE paths of an identified NAV procedure. Contrast: Unlike read_nav_procedure_cal_source it provides interpreted control structure rather than the raw exact body. Inputs: Pass canonical procedure target; obtain it from source/symbol discovery. Returns: Condition branches and static control-flow observations, plus a bounded source-backed explanation showing assignment origins, input parameters, possible CALL target/bindings, branch guards and potential effects. Set include_source_lineage=true to request deeper bounded evidence without changing the normal fast condition response; optional focus_symbol restricts variable/field origin evidence; optional caller_target requests original-source argument binding from a specified caller Object.Procedure. Optional source_claims is a list of 1..16 arbitrary procedure-level claims, each with claim_kind=assignment|if_condition|formal_by_reference|guarded_call|var_assignment, source_role=caller|callee, expression and for guarded_call an explicit condition. Guarded-call and VAR-assignment witnesses show possible syntax/CFG relationships only, not feasible or executed runtime paths. They are checked against independently reread original caller/callee procedure sources and SHA-256. A VerifiedSourceStatement means the literal C/AL statement was found, never that its path is feasible, it executed, or the business conclusion is correct. The model chooses investigation depth and whether other tools are necessary. Evidence boundary: The tool cannot know live values or which branch executed. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        response = invoke("analyze_nav_procedure_conditions", {"company": company, "target": target, "data_dir": data_dir})
        if response.get("status") != "error":
            from .source_lineage_explanation import explain_nav_procedure_lineage
            from .semantic_relationships import analyze_nav_semantic_claims as semantic
            try:
                relationship = semantic(company, target, data_dir=data_dir)
                response["result"] = {**response["result"], "semantic_relationships": relationship}
            except (ValueError, OSError, KeyError):
                response["result"] = {**response["result"], "semantic_relationships": {
                    "status": "unavailable", "reason": "source_semantic_analysis_unavailable",
                    "semantic_answer_verified": False}}
            if include_source_lineage or focus_symbol is not None or caller_target is not None:
                try:
                    explanation = explain_nav_procedure_lineage(
                        company, target, data_dir=data_dir,
                        focus_symbol=focus_symbol, caller_target=caller_target)
                    response["result"] = {**response["result"],
                        "source_lineage_explanation": explanation}
                except (ValueError, OSError, KeyError, TypeError):
                    response["result"] = {**response["result"],
                        "source_lineage_explanation": {
                            "status": "Unknown", "reason": "source_lineage_unavailable",
                            "runtime_verified": False, "business_answer_verified": False}}
            if source_claims is not None:
                from .analysis.source_claim_verification import (
                    attest_procedure_source_statements)
                # Validate the supplied claim shape before accessing source.
                if (type(source_claims) is not list
                        or not 1 <= len(source_claims) <= 16):
                    raise ValueError("source_claims must contain 1..16 claims")
                sources = {}
                for role, reference in (("callee", target),
                                        ("caller", caller_target)):
                    if not reference:
                        continue
                    try:
                        raw = invoke("read_nav_procedure_cal_source", {
                            "company": company, "target": reference,
                            "data_dir": data_dir, "max_chars": 16000})
                        if raw.get("status") in {"success", "answered"} and isinstance(
                            raw.get("result"), dict
                        ):
                            sources[role] = raw["result"]
                    except (ValueError, OSError, KeyError, TypeError):
                        # Source absence is Unknown, never a guessed claim.
                        pass
                review = attest_procedure_source_statements(
                    source_claims, sources)
                response["result"] = {**response["result"],
                    "original_source_claim_review": review}
        return response

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def trace_nav_bounded_call_paths(company: str, target: str, data_dir: str = "data") -> dict[str, Any]:
        """Trace bounded static CALL paths from an object or procedure. Use when: Inspect bounded static CALL paths from a known NAV target. Contrast: Unlike find_nav_direct_callees it expands call paths; unlike trace_nav_recursive_call_graph it has a simpler bounded traversal contract. Inputs: Provide canonical object/procedure target. Returns: Static paths and traversal limits. Evidence boundary: A path is possible, not an observed runtime trace. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("trace_nav_bounded_call_paths", {"company": company, "target": target, "data_dir": data_dir})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def trace_nav_recursive_call_graph(company: str, target: str, data_dir: str = "data",
                                max_depth: int = 5, max_nodes: int = 5000,
                                analyze_conditions: bool = False, include_source: bool = False,
                                resolve_object_dispatch: bool = True,
                                reuse_checkpoint: bool = True, max_chars: int = 16000,
                                timeout_seconds: int = 60,
                                include_var_effects: bool = False,
                                include_dynamic_calls: bool = False) -> dict[str, Any]:
        """Trace source-backed static CALL edges with bounded depth, nodes and time, and compatible checkpoint reuse. Requires a grounded object/procedure target; discover it using any suitable tool if unknown. Static reachability is not proof of executed branches or runtime behavior. Use when: Expand deeper, source-backed CALL relationships with budget/checkpoint controls. Contrast: Unlike find_nav_direct_callees it expands through multiple CALL levels with dispatch resolution and optional condition/source analysis. Inputs: Get canonical target from source/symbol tools; max_depth, max_nodes, timeout_seconds limit work. Returns: Recursive graph, checkpoint/continuation indicators, provenance and partial status. Evidence boundary: Truncation or unresolved dispatch requires further investigation; static paths are not executed paths. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("trace_nav_recursive_call_graph", {
            "company": company, "target": target, "data_dir": data_dir,
            "max_depth": max_depth, "max_nodes": max_nodes,
            "analyze_conditions": analyze_conditions, "include_source": include_source,
            "resolve_object_dispatch": resolve_object_dispatch,
            "reuse_checkpoint": reuse_checkpoint, "max_chars": max_chars,
            "timeout_seconds": timeout_seconds,
            "include_var_effects": include_var_effects,
            "include_dynamic_calls": include_dynamic_calls})

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_nav_object_source_previews(company: str, query: str, data_dir: str = "data",
                             limit: int = 10, offset: int = 0,
                             max_chars: int = 16000) -> dict[str, Any]:
        """Find canonical NAV source objects with bounded original source preview. Use when: Locate canonical NAV objects and obtain bounded previews of original source. Contrast: Unlike search_nav_source_symbols it returns source snippets; unlike read_nav_object_cal_source it searches rather than opens a known target. Inputs: Supply company/query plus optional pagination. Returns: Matches, canonical object references and bounded source preview. Evidence boundary: Confirm precise procedure/source spans before causal conclusions. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("search_nav_object_source_previews", {
            "company": company, "query": query, "data_dir": data_dir,
            "limit": limit, "offset": offset, "max_chars": max_chars})

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def inspect_nav_call_graph_checkpoint(company: str, target: str, data_dir: str = "data",
                         analyze_conditions: bool = False,
                         resolve_object_dispatch: bool = True) -> dict[str, Any]:
        """Inspect a compatible persistent recursive traversal checkpoint. Use when: Check whether a prior recursive CALL analysis checkpoint can be reused. Contrast: Unlike trace_nav_recursive_call_graph it reports checkpoint compatibility rather than starting graph traversal. Inputs: Provide target and matching analyze_conditions/resolve_object_dispatch settings. Returns: Checkpoint availability, identity and compatibility status. Evidence boundary: Checkpoint existence says nothing about answer correctness. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides. NAV identity syntax: compact/spaced type-number identifiers are equivalent (e.g. Table291 = Table 291; Codeunit80.Post = Codeunit 80.Post). Unresolved business names still require source-index discovery; candidate_id is a separate storage key."""
        return invoke("inspect_nav_call_graph_checkpoint", {
            "company": company, "target": target, "data_dir": data_dir,
            "analyze_conditions": analyze_conditions,
            "resolve_object_dispatch": resolve_object_dispatch})

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_nav_specialist_capabilities() -> dict[str, Any]:
        """List registered NAV specialist agents and their declared capabilities. Use when: Discover declared specialized NAV analysis agents. Contrast: Unlike delegate_nav_source_analysis/delegate_nav_issue_diagnosis it lists capabilities, not task results. Inputs: No parameters. Returns: Agent registry and supported task categories. Evidence boundary: An agent description is not evidence of source truth."""
        return get_specialized_agents()

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def delegate_nav_source_analysis(
        company: str, intent: str, query: str | None = None,
        target: str | None = None, data_dir: str = "data",
    ) -> dict[str, Any]:
        """Delegate NAV source-code questions to Agent 1 — Code Intelligence. Use when: Delegate a source-analysis question to a specialized code intelligence agent. Contrast: Unlike direct source tools it returns an agent's interpreted result, not necessarily raw source. Inputs: Provide company and intent; supply query or target as appropriate. Returns: Specialist agent status, answer/evidence and error envelope. Evidence boundary: Verify causal claims with original-source citations; delegation is optional. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides."""
        arguments: dict[str, Any] = {
            "company": company, "intent": intent, "data_dir": data_dir,
        }
        if query is not None:
            arguments["query"] = query
        if target is not None:
            arguments["target"] = target
        try:
            return execute_agent_tool("delegate_nav_source_analysis", arguments)
        except ValueError as exc:
            raise ValueError(str(exc)) from exc

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def delegate_nav_issue_diagnosis(
        company: str, issue: str, target: str, data_dir: str = "data",
    ) -> dict[str, Any]:
        """Delegate a reported NAV issue to Agent 3 — Debugging Agent. Use when: Delegate a reported NAV issue plus known target for debugging analysis. Contrast: Unlike analyze_nav_procedure_conditions it combines investigation hints; unlike direct source reads it may synthesize hypotheses. Inputs: Provide company, issue text and target; target should be source-backed. Returns: Agent diagnostic outcome and evidence references. Evidence boundary: Agent hypotheses and runtime causes need independent verification. Storage configuration: data_dir is an optional server-side source/index root defaulting to 'data', not an NAV field; clients normally omit it. Immutable knowledge snapshots restrict overrides."""
        try:
            return execute_agent_tool("delegate_nav_issue_diagnosis", {
                "company": company, "issue": issue, "target": target, "data_dir": data_dir,
            })
        except ValueError as exc:
            raise ValueError(str(exc)) from exc

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_candidate_analysis_reports(
        results_dir: str = "reports/datascrip/business_process",
        limit: int = 1000, offset: int = 0,
        candidate_type: str | None = None, status: str | None = None,
        analysis_kind: str | None = None, evidence_class: str | None = None,
        domain: str | None = None,
    ) -> dict[str, Any]:
        """List validated Candidate Results with pagination and evidence-aware filters. Use when: Find stored analysis results for NAV source-analysis units called candidates. Contrast: Unlike NAV business records, a candidate is an internal analysis target; unlike list_native_candidate_sections this lists high-level results. Inputs: Optional domain/type/status and pagination; no candidate_id required. Returns: Candidate identities, registry metadata and result status. Evidence boundary: Candidate is NOT a native NAV object type or a customer/vendor record. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        arguments: dict[str, Any] = {"results_dir": results_dir, "limit": limit, "offset": offset}
        for key, value in {
            "candidate_type": candidate_type, "status": status,
            "analysis_kind": analysis_kind, "evidence_class": evidence_class, "domain": domain,
        }.items():
            if value is not None:
                arguments[key] = value
        return invoke("list_candidate_analysis_reports", arguments)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def read_candidate_analysis_report(candidate_id: str, results_dir: str = "reports/datascrip/business_process") -> dict[str, Any]:
        """Read one persisted Candidate Result and its evidence report. Use when: Read a persisted result for one internal NAV analysis candidate. Contrast: Unlike lookup_nav_object_metadata it reads derived pipeline analysis, not native NAV metadata. Inputs: Obtain candidate_id from list_candidate_analysis_reports or candidate catalog/search. Returns: Persisted analysis report, evidence links and status. Evidence boundary: Candidate Result may be incomplete or stale; verify provenance and original source. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction. Storage configuration: results_dir points to server-side reports (default reports/datascrip/business_process), not a NAV business value."""
        return invoke("read_candidate_analysis_report", {"candidate_id": candidate_id, "results_dir": results_dir})
    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_indexed_candidate_evidence(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]:
        """Retrieve bounded static analysis evidence from the configured read-only knowledge index; not runtime proof. Use when: Search stored static-analysis evidence attached to internal NAV analysis candidates. Contrast: Unlike search_nav_source_symbols it searches derived evidence, not directly the NAV source symbol index. Inputs: Use free-text query; candidate_id and section are optional filters obtained from search/list tools. Returns: Evidence hits with candidate_id, section, digest, preview and source fingerprints. Evidence boundary: A candidate is an internal analysis unit; FTS may omit relevant records, so browse sections when needed. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .candidate_knowledge import search_knowledge
        return search_knowledge(query, candidate_id=candidate_id, section=section, limit=limit)
    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_indexed_candidate_sections(candidate_id: str, limit: int = 100) -> dict[str, Any]:
        """Enumerate ALL indexed evidence sections and record counts for a candidate; not limited to full-text matches. Use when: List stored evidence sections for one internal candidate from the knowledge index. Contrast: Unlike search_indexed_candidate_evidence it enumerates sections without keyword matching. Inputs: Get candidate_id from candidate search/result catalog; optional limit. Returns: Section names, record counts and provenance. Evidence boundary: A section is an analysis-storage category, not an NAV object section. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .candidate_knowledge import list_knowledge_sections
        return list_knowledge_sections(candidate_id, limit=limit)

    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def read_indexed_candidate_evidence_by_digest(candidate_id: str, evidence_sha256: str, offset: int = 0, max_chars: int = 16000) -> dict[str, Any]:
        """Retrieve immutable candidate evidence by exact digest, page by page, with checksum and source provenance. Use when: Read an immutable stored analysis evidence payload by digest. Contrast: Unlike read_nav_procedure_cal_source it returns derived evidence, not necessarily raw C/AL. Inputs: Obtain candidate_id and evidence_sha256 from search_indexed_candidate_evidence or list_indexed_candidate_records; paginate via offset. Returns: Payload chunks, digest, source fingerprints and completion flags. Evidence boundary: Evidence SHA-256 identifies payload, not source or analysis fingerprint; verify before business claims. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .candidate_knowledge import get_knowledge_evidence
        return get_knowledge_evidence(candidate_id, evidence_sha256, offset=offset, max_chars=max_chars)
    @tool(expose=False, annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_indexed_candidate_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]:
        """Browse every indexed evidence digest in a section, including content not included in full-text search. Use when: Enumerate indexed evidence digests in one candidate section. Contrast: Unlike FTS search it lists non-text-matching records; unlike read_indexed_candidate_evidence_by_digest it does not fetch the whole payload. Inputs: Obtain candidate_id and section through candidate searches/section listing. Returns: Record ordinals and evidence digests with pagination. Evidence boundary: Record ordinal is an index position, not an NAV object ID. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .candidate_knowledge import list_knowledge_records
        return list_knowledge_records(candidate_id, section, offset=offset, limit=limit)
    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def search_native_candidate_catalog(query: str, candidate_id: str | None = None, section: str | None = None, limit: int = 20) -> dict[str, Any]:
        """Search indexed NAV candidate evidence, using exact terms first and generic partial-term recovery when exact results are insufficient. Use when: Discover candidate IDs, section/ordinal pointers and explicit NAV source identities. Contrast: Unlike search_nav_source_symbols this searches derived candidate-analysis metadata, not the full original C/AL symbol index. For Indonesian business questions, AI should formulate relevant source concepts and may combine this with search_nav_source_symbols or retrieve_nav_source_body_evidence; do not assume this lexical index understands all synonyms. Inputs: query; optional candidate_id/section and limit. Returns: matched terms, search coverage, candidate_id, section, ordinal, referenced_source_targets and next_tool_arguments usable unchanged by list_native_candidate_sections, list_native_candidate_records and read_native_candidate_evidence_by_ordinal. read_nav_procedure_cal_source arguments are present only for an unambiguous qualified procedure reference; no procedure is guessed from candidate_id. Evidence boundary: Hits describe indexed analysis metadata, not proof of a business rule; verify details and relevant original C/AL source. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .native_candidate_catalog import search
        return search(query, candidate_id=candidate_id, section=section, limit=limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_native_candidate_sections(candidate_id: str) -> dict[str, Any]:
        """List candidate section names and counts directly from the integrity-checked Global Candidate Catalog without extracting a large per-candidate SQLite. Use when: After search_native_candidate_catalog, follow next_tool_arguments.list_native_candidate_sections unchanged. Contrast: Unlike list_native_candidate_records, this shows section metadata only; unlike read_native_candidate_evidence_by_ordinal it does not open or verify the candidate payload. Inputs: candidate_id returned by catalog search (not a procedure target). Returns: Section names/counts, catalog provenance, expected detail SHA-256 and candidate_file_verified=false. Evidence boundary: Section metadata does not prove candidate file integrity or NAV business behavior; use read_native_candidate_evidence_by_ordinal to verify actual payload SHA-256 and original C/AL reader for source claims. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .native_candidate_catalog import sections
        return sections(candidate_id)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def list_native_candidate_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict[str, Any]:
        """Browse every member in the original native candidate SQLite without omitting any details. Use when: List members of one native SQLite analysis section without loading full payloads. Contrast: Unlike read_native_candidate_evidence_by_ordinal it returns ordinals, names, sizes and hashes only. Inputs: Use candidate_id and section from native catalog/section listing; paginate offset/limit. Returns: Record members, ordinal, evidence digest, count and next_offset. Evidence boundary: Ordinals are native storage positions, not procedure IDs. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .native_candidate_catalog import records
        return records(candidate_id, section, offset=offset, limit=limit)

    @tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
    def read_native_candidate_evidence_by_ordinal(candidate_id: str, section: str, ordinal: int, offset: int = 0, max_chars: int = 16000, expected_sha256: str | None = None) -> dict[str, Any]:
        """Read exact original evidence pages, bound to the candidate ZIP SHA-256 and native file hash. Use when: Read exact persisted evidence for one analysis candidate section/member. Contrast: Unlike read_nav_procedure_cal_source it reads saved static-analysis evidence, not necessarily original C/AL. Inputs: Obtain candidate_id, section and ordinal from native catalog/record listing; expected_sha256 may verify payload; use offset/max_chars to page. Returns: Payload chunk, digest, source/analysis/candidate ZIP hashes, completion flag. Evidence boundary: Candidate is a pipeline analysis unit, not a NAV entity; checksum mismatch is an error, and evidence is not runtime proof. Terminology: candidate means an internal persisted NAV source-analysis unit, never a built-in NAV business object, customer or transaction."""
        from .native_candidate_catalog import evidence
        return evidence(candidate_id, section, ordinal, offset=offset, max_chars=max_chars, expected_sha256=expected_sha256)

    return server

def main() -> None:
    """Run the MCP server over stdio."""
    create_server().run(transport="stdio")

if __name__ == "__main__":
    main()

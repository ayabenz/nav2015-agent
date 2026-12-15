# Stage 16.2 — MCP Functional Contracts

Date: 2026-12-15. Workflow [49456564241](https://github.com/ayabenz/nav2015-agent/actions/runs/49456564241), job 152242950368 **SUCCESS**; artifact 16839839963, SHA256 `c8919e3b95a6bed3210685a65a01168ff1f95d945af7cad4c7547cb0bc64422a`; source commit `76e72c736687606fb74ea16bece610dab05fc2ae`.

## Observed results
- Production: authenticated initialize and tools/list; 31/31 JSON input schemas object-typed with required properties validated against registered source function parameters; 9/9 bounded actual tools/call returned non-error content; missing required arguments rejected; unauthenticated HTTP request rejected with 401.
- Staging: same 31/31 schemas, 9/9 actual tool calls, missing required arguments rejection, and unauthenticated HTTP 401.
- Actual calls: `get_datascrip_context`, `list_specialized_agents`, `list_reconstruction_artifacts`, `list_candidate_results`, `search_business_knowledge`, `get_analysis_coverage` (invalid-process business-status case), `get_business_process_reconstruction` (invalid-process business-status case), `search_symbols`, `get_object_details`.
- Tool names were matched against 31 registered functions. **No full schema equality claim:** this validation checks schema structure, parameter names and requiredness, not full type/default semantic parity.

## Remaining 16.2 acceptance work
- 22 registered tools not exercised by a successful direct tools/call in this run; their functional contracts remain UNVERIFIED.
- Positive cases for two tools used an intentionally invalid process identifier to validate explicit business-status behavior; they do not prove valid artifact retrieval.
- No evidence yet for bounded success/error behavior of all graph, source, trace, orchestrator, specialized agent and candidate-detail tools.

**Status: PARTIAL, not ACCEPTED.** Avoid full Hardened rebuild; expand a bounded case matrix against pinned existing source and artifact IDs, and distinguish unavailable source data from tool defects. Stage 15 strict production migration remains deferred, automatic production rebuild OFF.

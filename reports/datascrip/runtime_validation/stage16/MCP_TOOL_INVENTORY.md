# Stage 16.1 — MCP Tool Inventory (source-verified, remote discovery pending)

Date: 2026-12-15. Branch: `datascrip`. Source: `src/nav_ai/mcp_server.py`, `src/nav_ai/mcp_http.py`. Method: enumerated actual `@tool` decorated functions in `create_server()`; inspected Railway service config and active deployments. This is **repository registration evidence**, not an authenticated remote `tools/list` receipt. Never label remote tools confirmed based only on this file.

## Registered tools: 31

### Context and discovery (2)
- `get_datascrip_context`
- `search_symbols`

### Business evidence / BPR / RBP (10)
- `search_reconstruction_sections`
- `search_business_knowledge`
- `retrieve_business_evidence`
- `orchestrate_business_process`
- `list_reconstruction_artifacts`
- `get_reconstruction_artifact`
- `get_analysis_coverage`
- `get_business_process_reconstruction`
- `discover_business_process`
- `analyze_business_process`

### NAV object / procedure / graph (10)
- `get_object_details`
- `get_procedure_details`
- `get_object_source`
- `get_procedure_source`
- `audit_object`
- `find_callers`
- `find_callees`
- `analyze_impact`
- `get_table_usage`
- `explain_condition`

### Trace and source search (4)
- `trace_process`
- `trace_process_recursive`
- `search_object_source`
- `get_trace_status`

### Specialized agents (3)
- `list_specialized_agents`
- `run_code_intelligence`
- `investigate_nav_issue`

### Candidate reports (2)
- `list_candidate_results`
- `get_candidate_result`

## Transport and authentication
- MCP server name: `nav2015-agent`; Python MCP stdio server `create_server()`.
- Remote adapter: stateless Streamable HTTP ASGI at `/` (not `/mcp`); bearer authentication middleware uses `NAV_MCP_BEARER_TOKEN`. Optional authenticated health probe uses `x-nav-mcp-health-check: 1`. `src/nav_ai/mcp_http.py`.
- Production: `https://nav2015-agent-production.up.railway.app/`, environment `de699456-3058-43af-a356-def7c48477ef`, service `63f5fbb7-b0e0-4398-9e09-a98854a8ed21`; active deployment `1155b722-6830-4ef3-ac5f-d78be3ba040a` SUCCESS.
- Staging: `https://nav2015-agent-staging.up.railway.app/`, environment `8ed95478-c85a-4a7e-8665-2538d72eda3b`; active deployment `40f75ce3-c8f5-4a32-8cbd-90e18c0eb772` SUCCESS.
- Both Railway services source `ayabenz/nav2015-agent` branch `datascrip` and declare variable name `NAV_MCP_BEARER_TOKEN` (value not read or logged). Last observed online 1/1. No inference that deployed source commit exactly matches current branch tip.

## Acceptance matrix
| Requirement | Result | Evidence gap |
|---|---|---|
| Repository tool registration | VERIFIED: 31 decorated tools | Exact JSON schemas still require MCP tools/list |
| HTTP transport and auth contract | VERIFIED in source | Remote protocol probe pending |
| Production/staging endpoint and deployment identity | VERIFIED via Railway describe_service | Generation identity from authenticated tool pending |
| Live production tools/list | PENDING | Authenticated remote MCP request not executed in this inventory |
| Live staging tools/list | PENDING | Authenticated remote MCP request not executed in this inventory |
| Deployed vs repository tool/schema parity | PENDING | Compare remote tools/list with source inventory |

**Decision:** Stage 16.1 **PARTIAL**. Source inventory and live Railway service discovery completed; authenticated remote discovery and schema parity remain mandatory. No test suite, Hardened, production rebuild, Railway configuration change or deployment executed. Stage 15 strict production migration remains deferred; automatic production rebuild remains OFF.

**Next action:** perform authenticated MCP `initialize` and `tools/list` against each endpoint using existing authorized secret handling; record tool name, description, JSON input schema, generation identity and source/remote differences without logging bearer tokens. If no authorized credential execution path is available, mark remote discovery BLOCKED and continue independent 16.2 source-contract inventory.


## Authenticated remote discovery — verified 2026-12-15
- GitHub Actions [Stage 16 MCP Remote Tool Inventory run 49456109438](https://github.com/ayabenz/nav2015-agent/actions/runs/49456109438), job 152241409406: SUCCESS; authenticated JSON-RPC `initialize` and `tools/list` executed for both production and staging with existing GitHub secret, no token values recorded.
- Job log independently confirms `production tools 31 source_parity True` and `staging tools 31 source_parity True`; each returned tool had an object input schema. This proves tool **name** parity and schema presence, not schema equivalence against locally generated contracts or functional tool-call success.
- Immutable workflow artifact ID `16840412657`, name `stage16-mcp-tool-inventory-49456109438`, SHA256 `c4c9e16c19d601e1b2eaf6d6bbefa3ab5d73db00ec22c1fb240f063f616962e8`, source commit `1ed25827b631c36f4e5a5c65cf9d9af7db5dae94`, non-expired at verification. Artifact contains remote tool descriptions and input JSON schemas.
- **Stage 16.1 ACCEPTED** for authenticated discovery, 31-tool name parity, transport and schema presence. Exact source/remote schema-diff and functional calls are Stage 16.2 scope. No deployment or Hardened run.

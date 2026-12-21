# Datascrip MCP — Stage 1 contract and baseline audit

Scope: master tasks M1.1–M1.5, repository `ayabenz/nav2015-agent`, branch `datascrip`. This document records **observed implementation**, not a proposed replacement protocol.

## Entry points and tool inventory

`src/nav_ai/agent_contract.py` owns `TOOL_DEFINITIONS`, strict `_validate`, `_resolve_named_target`, and the `call_tool` envelope. `src/nav_ai/mcp_server.py:create_server` registers stdio MCP tools and translates `ToolContractError` into `ValueError` for protocol handling. `src/nav_ai/mcp_http.py:create_http_app` exposes the same MCP server via authenticated stateless Streamable HTTP.

Target-taking tools: `lookup_nav_object_metadata`, `lookup_nav_procedure_metadata`, `read_nav_object_cal_source`, `read_nav_procedure_cal_source`, `inspect_nav_object_structure`, `find_nav_direct_callers`, `find_nav_direct_callees`, `trace_nav_transitive_callers`, `find_nav_table_references`, `analyze_nav_procedure_conditions`, `trace_nav_bounded_call_paths`, `trace_nav_recursive_call_graph`, `inspect_nav_call_graph_checkpoint`. `search_nav_source_symbols`, `discover_nav_entrypoint_candidates`, `search_nav_object_source_previews` use queries; `list_candidate_analysis_reports` and `read_candidate_analysis_report` use inventory inputs. Additional MCP entry points include `describe_datascrip_source_inventory`, `delegate_nav_source_analysis`, `delegate_nav_issue_diagnosis`, `list_nav_specialist_capabilities`.

## Data and provenance

Canonical archive: `data/input/datascrip/datascrip.zip`. Symbol index: `data/search/datascrip/search.db`. Dependency graph: `data/depgraph/datascrip/depgraph.db`. Inventory: `reports/datascrip/business_process/candidate_manifest.json` and `candidate_inventory_summary.json`. `describe_datascrip_source_inventory` reports per-asset readiness. Real source archive is exercised by `tests/test_object_resolver_datascrip.py`. A successful remote smoke checks deployment-specific availability, not guaranteed readiness for every future deployment.

## Validation, errors and transport mapping (observed behavior)

- Canonical targets use `Table 81`, `Codeunit 80` and optional `.Procedure`. Noncanonical names are looked up in the company search index. Missing index may fall through to canonical validation; missing indexed name raises `ToolContractError`.
- Ambiguous indexed names return `call_tool` envelope `status=error`, `error.code=AMBIGUOUS_NAV_TARGET`, `retryable=false` and source-backed candidates. This is a **tool result**, not a top-level JSON-RPC protocol error.
- Invalid target/arguments raise `ToolContractError`; stdio adapter converts to `ValueError`. MCP SDK serializes tool-call failure with `isError` true; the HTTP JSON-RPC transport may still respond HTTP 200 for a successful JSON-RPC exchange containing a failed tool call.
- Discovery failures return `DISCOVERY_UNAVAILABLE`; recursive trace failures return `RECURSIVE_TRACE_UNAVAILABLE`. These are tool-envelope codes; they are not identical to JSON-RPC error numbers.
- `call_tool` version is `1.1.0`. The normal envelope includes `contract_version`, `tool_name`, `status`, `result`, `error`. Do not conflate `status=answered` with `status=success`: different tools preserve historical result semantics.
- Remote HTTP bearer middleware returns HTTP 401 for absent/invalid token, HTTP 503 when no token configured, HTTP 405 for stateless GET, and authenticated health JSON with `NAV_DEPLOYMENT_COMMIT_SHA`. Credentials are read from environment and must never be printed. HTTP JSON-RPC `initialize`, `tools/list`, and `tools/call` use the same registered MCP server as stdio.

## Sales-Post regression

Historical symptom: `Sales Post` was rejected by canonical-only target validation; source-index name resolution repairs it by matching actual `Sales-Post` object identity. `tests/test_agent_contract.py::test_master_stage1_sales_post_regression_and_error_envelopes` reproduces canonical-only failure with absent name symbol, inserts a source-backed symbol, then checks parity with `Codeunit 80`; also tests missing and ambiguous names. `tests/test_mcp_server.py` and `tests/test_mcp_http.py` cover stdio/HTTP ambiguity and invalid-target behavior. This is a **controlled regression reproduction**, not a claim to replay an archived historical production failure.

## Immutable candidate baseline

Read-only manifest and summary assertions in `tests/test_agent_contract.py::test_master_stage1_inventory_baseline_read_only` require 785 total, 785 completed, 0 remaining, matching `global_analysis_fingerprint`, `analysis_fingerprint`, `source_sha` across manifest/summary, and 785 completed manifest entries. Recorded source SHA: `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`. Global fingerprint: `9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607`. Analysis fingerprint: `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`. The test reads bytes before and after without writing or running tracing. Full source ZIP checksum verification is a separate source-ingest concern.

## Backward compatibility and acceptance

Canonical callers remain valid. Named resolution requires an actual index and fails closed on ambiguity. Static graph evidence is not runtime proof. The CI order is focused regression, then integration/transport, then authenticated production smoke when runtime changes require deployment. No candidate analyzer code, source ZIP, candidate fingerprints or inventory artifacts should be modified by Stage 1.

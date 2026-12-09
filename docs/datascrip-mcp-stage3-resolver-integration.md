# Master Stage 3 — Source-backed resolver integration matrix

Branch: `datascrip`. Resolution is deterministic, read-only and based on indexed symbols. It does not scan `datascrip.zip` for each tool request or invalidate analysis/candidate fingerprints.

## MCP contract tool routing

| MCP tool | Field | Allowed identity |
| --- | --- | --- |
| get_object_details, get_object_source, audit_object | target | Object only |
| get_procedure_details, get_procedure_source, explain_condition | target | Procedure only |
| find_callers, find_callees, analyze_impact | target | Object or procedure |
| trace_process, trace_process_recursive, get_trace_status | target | Object or procedure |
| get_table_usage | target | Table only |
| search_object_source | query | Object only; named queries become canonical before source search |
| search_symbols, discover_business_process | query | Free-text discovery, not a single target |
| list_candidate_results, get_candidate_result | filter / candidate_id | Persisted candidate registry, not a target-taking source tool |
| get_datascrip_context, list_specialized_agents | none | Discovery / capabilities |
| run_code_intelligence | target (except symbol_search query) | Indexed name resolution with intent-specific kind constraints |
| investigate_nav_issue | target | Indexed object or procedure name |

## Shared resolution and failure behavior

`agent_contract._resolve_named_target` handles canonical and noncanonical names before strict schema validation. Canonical identities are passed through without search. Noncanonical names use `data/search/<company>/search.db` and `object_resolver.discover`, with `kind`/`object_type` filters where required. A uniquely ranked source-backed match becomes a canonical target. If multiple candidates tie at the highest score, the tool returns `AMBIGUOUS_NAV_TARGET` with candidate identities, score and source location; lower-ranked candidates may be present for clarification. An absent indexed name raises `ToolContractError` (MCP tool-call error). Missing index retains canonical-only validation. Specialist targets use the same resolver before delegation.

Normal successful tool envelopes intentionally preserve the legacy `contract_version`, `tool_name`, `status`, `result`, `error` fields and existing result payloads, rather than changing source/trace fingerprints or adding transport-specific metadata. Resolver-specific provenance (origin, scope, alias version, source_file, line) is available in the underlying resolver candidate records; ambiguity responses expose stable canonical identities, score and source_file. Graph ranking evidence is static only and must not be interpreted as runtime execution.

## Verification

`tests/test_agent_contract.py` checks cross-tool named/canonical result parity, source audit, recursive trace arguments/checkpoint compatibility, and typed ambiguity. `tests/test_agent_tools.py` checks Code Intelligence and Debugging names, procedure targets and ambiguity. `tests/test_mcp_server.py` and `tests/test_mcp_http.py` verify stdio and authenticated HTTP JSON-RPC name resolution. `tests/test_mcp_recursive.py` guards canonical and bounded tracing contracts.

Acceptance requires focused affected tests and full NAV Agent Tests success on the integrated code, plus preservation of the 785/785 candidate baseline. This stage does not claim live Railway deployment (master Stage 8).

# Master Stage 3 — Source-backed resolver integration matrix

Branch: `datascrip`. Resolution is deterministic, read-only and based on indexed symbols. It does not scan `datascrip.zip` for each tool request or invalidate analysis/candidate fingerprints.

## MCP contract tool routing

| MCP tool | Field | Allowed identity |
| --- | --- | --- |
| lookup_nav_object_metadata, read_nav_object_cal_source, inspect_nav_object_structure | target | Object only |
| lookup_nav_procedure_metadata, read_nav_procedure_cal_source, analyze_nav_procedure_conditions | target | Procedure only |
| find_nav_direct_callers, find_nav_direct_callees, trace_nav_transitive_callers | target | Object or procedure |
| trace_nav_bounded_call_paths, trace_nav_recursive_call_graph, inspect_nav_call_graph_checkpoint | target | Object or procedure |
| find_nav_table_references | target | Table only |
| search_nav_object_source_previews | query | Object only; named queries become canonical before source search |
| search_nav_source_symbols, discover_nav_entrypoint_candidates | query | Free-text discovery, not a single target |
| list_candidate_analysis_reports, read_candidate_analysis_report | filter / candidate_id | Persisted candidate registry, not a target-taking source tool |
| describe_datascrip_source_inventory, list_nav_specialist_capabilities | none | Discovery / capabilities |
| delegate_nav_source_analysis | target (except symbol_search query) | Indexed name resolution with intent-specific kind constraints |
| delegate_nav_issue_diagnosis | target | Indexed object or procedure name |

## Shared resolution and failure behavior

`agent_contract._resolve_named_target` handles canonical and noncanonical names before strict schema validation. Canonical identities are passed through without search. Noncanonical names use `data/search/<company>/search.db` and `object_resolver.discover`, with `kind`/`object_type` filters where required. A uniquely ranked source-backed match becomes a canonical target. If multiple candidates tie at the highest score, the tool returns `AMBIGUOUS_NAV_TARGET` with candidate identities, score and source location; lower-ranked candidates may be present for clarification. An absent indexed name raises `ToolContractError` (MCP tool-call error). Missing index retains canonical-only validation. Specialist targets use the same resolver before delegation.

Normal successful tool envelopes intentionally preserve the legacy `contract_version`, `tool_name`, `status`, `result`, `error` fields and existing result payloads, rather than changing source/trace fingerprints or adding transport-specific metadata. Resolver-specific provenance (origin, scope, alias version, source_file, line) is available in the underlying resolver candidate records; ambiguity responses expose stable canonical identities, score and source_file. Graph ranking evidence is static only and must not be interpreted as runtime execution.

## Verification

`tests/test_agent_contract.py` checks cross-tool named/canonical result parity, source audit, recursive trace arguments/checkpoint compatibility, and typed ambiguity. `tests/test_agent_tools.py` checks Code Intelligence and Debugging names, procedure targets and ambiguity. `tests/test_mcp_server.py` and `tests/test_mcp_http.py` verify stdio and authenticated HTTP JSON-RPC name resolution. `tests/test_mcp_recursive.py` guards canonical and bounded tracing contracts.

Acceptance requires focused affected tests and full NAV Agent Tests success on the integrated code, plus preservation of the 785/785 candidate baseline. This stage does not claim live Railway deployment (master Stage 8).

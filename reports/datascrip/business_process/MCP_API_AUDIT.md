# MCP API routing audit — 2026-12-11

Scope: branch `datascrip`, `src/nav_ai/mcp_server.py`. This is a
source-static contract inventory, not a production client invocation.

| Requested capability | Existing MCP tool | Routing decision |
|---|---|---|
| `search_knowledge` | `search_business_knowledge(query, results_dir, limit)` | Reuse existing canonical-first search. Do not register duplicate. |
| `get_business_process` | `retrieve_business_evidence(query,...)`, `get_business_process_reconstruction(process,...)`, `orchestrate_business_process(query,...)` | Use query-based retrieval/orchestration for natural-language questions and canonical ID for explicit reads. |
| `get_analysis_artifact` | `list_reconstruction_artifacts()`, `get_reconstruction_artifact(artifact_id, results_dir, max_chars, offset)` | Reuse checksum-verified, paginated reader. |
| `get_analysis_coverage` | `get_datascrip_context()` and source-bound graph validation batch artifact | No dedicated MCP coverage tool yet. Add a bounded coverage API only if required; do not equate graph snapshot with runtime proof. |
| `analyze_business_process` | `analyze_business_process(company, query, data_dir, max_depth, max_nodes, limit)` | Already exists; do not re-register. |
| Unknown business term/custom object | `discover_business_process(company, query,...)`, `get_object_source`, `get_procedure_source` | Discovery first, original source second, tracing only for unresolved evidence. |

## Current safeguards

- Canonical-first discovery, retrieval and orchestration are separate from source
  inspection and recursive tracing.
- `get_reconstruction_artifact` already supports bounded `max_chars` and `offset`.
- `get_business_process_reconstruction` retains backward compatibility.
- Graph validation artifact from workflow 48696650288 is source-digest-bound,
  but is not automatically a deployment-ready MCP coverage endpoint.
- No claim of authenticated Railway production parity or Claude client consumption.

## Stage 7 next gates

1. Validate schema bounds, tool descriptions, and pagination contracts against
   both stdio and authenticated local HTTP.
2. Expose bounded source-static coverage through an existing contract or a
   narrowly scoped new tool, without introducing duplicate aliases.
3. Confirm canonical process discovery works from Indonesian natural-language
   queries without filenames or object IDs.
4. Verify deployed MCP client and transport separately from local CI.

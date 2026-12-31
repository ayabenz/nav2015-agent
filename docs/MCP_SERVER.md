# NAV Agent MCP Server

## Scope

The MCP server exposes the versioned, provider-neutral NAV Agent tool contract through the Model Context Protocol. It is a thin local transport adapter and contains no analyzer logic or provider-specific orchestration.

- Module: nav_ai.mcp_server
- Launch command: python -m nav_ai.mcp_server
- Server name: nav2015-agent
- Transport: stdio locally; authenticated Streamable HTTP on Railway via `nav_ai.mcp_http`
- Tools: 22 registered tools, including source-backed discovery, source reading, recursive tracing and specialist tools
- Runtime: read-only; existing indexes, source exports, and persisted Candidate Results

## Install and run

Install the core project and MCP SDK:

```bash
python -m pip install -e .
python -m pip install -r requirements-mcp.txt
python -m nav_ai.mcp_server
```

The server communicates over stdin/stdout. Stdout is reserved for MCP protocol messages.

## Local client configuration

Configure a local MCP client to launch the environment where the project and data directory are available:

```json
{
  "mcpServers": {
    "nav2015-agent": {
      "command": "python",
      "args": ["-m", "nav_ai.mcp_server"],
      "env": {
        "PYTHONPATH": "src"
      }
    }
  }
}
```

Use an absolute project working directory in clients that support cwd. An editable installation is preferable for normal use.

## Tool catalog

| Tool | Required arguments | Optional argument |
|---|---|---|
| search_nav_source_symbols | company, query | data_dir |
| lookup_nav_object_metadata | company, target | data_dir |
| lookup_nav_procedure_metadata | company, target | data_dir |
| find_nav_direct_callers | company, target | data_dir |
| find_nav_direct_callees | company, target | data_dir |
| trace_nav_transitive_callers | company, target | data_dir |
| find_nav_table_references | company, target | data_dir |
| analyze_nav_procedure_conditions | company, target | data_dir |
| trace_nav_bounded_call_paths | company, target | data_dir |\n| delegate_nav_source_analysis | company, intent | query, target, data_dir |\n| delegate_nav_issue_diagnosis | company, issue, target | data_dir |\n| list_nav_specialist_capabilities | — | — |\n| list_candidate_analysis_reports | — | results_dir, limit, offset, candidate_type, status, analysis_kind, evidence_class, domain |\n| read_candidate_analysis_report | candidate_id | results_dir |

data_dir defaults to data. results_dir defaults to reports/datascrip/business_process and must contain candidate_manifest.json plus the candidates/ report directory. Candidate tools read the persisted manifest and Markdown reports only; they never invoke candidate analysis or modify artifacts. `list_candidate_analysis_reports` defaults to `limit=1000` and `offset=0` (maximum page size 1000), and supports exact case-insensitive filters for `candidate_type`, `status`, `analysis_kind`, `evidence_class`, and `domain`. Its response includes matched/returned counts and `next_offset` for pagination. Registry loading validates coverage counters and per-candidate fingerprint/source provenance before returning data. Candidate report paths are constrained to remain inside results_dir. Targets use canonical NAV identities such as Codeunit 80, Codeunit 80.PostItemJnlLine, or Table 36. Procedure-specific tools require an object/procedure identity.

## Specialized agent tools

- `delegate_nav_source_analysis` delegates to Agent 1 — Code Intelligence. Supported intents: `symbol_search`, `object_details`, `procedure_details`, `callers`, `callees`, `impact`, `table_usage`, `condition_explanation`, and `process_trace`. Symbol search requires `query`; other intents require a canonical `target`.
- `delegate_nav_issue_diagnosis` delegates to Agent 3 — Debugging Agent and requires a short `issue` description plus a canonical NAV object/procedure `target`. Agent 3 reuses Code Intelligence to collect static source and dependency evidence.
- Both tools are read-only and return the selected agent identity, evidence, limitations, and execution trace. Static findings are not confirmation of a NAV runtime root cause.
- The provider-neutral AI orchestration layer exposes the two specialists as its default model-facing tool catalog. MCP clients may select either specialist directly. The low-level NAV tools remain available for compatibility and precise deterministic queries.

## Error behavior

- Invalid tool names or arguments are surfaced as MCP tool errors.
- Index, source, or analyzer failures retain the contract's normalized error envelope.
- Results retain evidence and runtime_executed: false.
- Protocol errors are distinct from NAV analysis results with status error.

## Security and operational boundaries

- stdio is intended for a local MCP client in a trusted user context.
- The local stdio adapter does not expose a network listener. Production Railway uses the separate authenticated HTTP adapter; never commit or print `NAV_MCP_BEARER_TOKEN`.
- Tools do not rebuild indexes, write NAV source, connect to NAV Server/SQL, or execute business transactions.
- The configured data/results directories must be trusted and readable by the server process.
- Provider credentials and conversation state are not handled here.

## Validation

The MCP integration test launches the actual stdio server, initializes an MCP client session, discovers the registered tool catalog, and invokes a low-level query plus both specialized agents against isolated test indexes. Passing this test verifies protocol interoperability with the Python MCP SDK, not compatibility with every ChatGPT, Claude, or hosted MCP deployment. Client-specific connection tests remain separate acceptance criteria.


## Production resolver and source-driven workflow (December 2026)

The active production contract exposes **22 MCP tools**; discover their schemas using `tools/list` instead of relying on the older static table above. Production Railway HTTP requires a bearer token supplied through protected GitHub Actions/Railway secrets. The existing workflow `.github/workflows/nav-remote-mcp-smoke-test.yml` runs authenticated `initialize`, `tools/list`, critical calls, all-tools calls, and a real Datascrip business scenario. Do not copy credentials into source, test reports, or terminal output.

**Name/alias resolution** is source-index-backed: `lookup_nav_object_metadata(company="datascrip", target="Sales-Post")` resolves to `Codeunit 80` with `codeunit/Codeunit80.txt:1` provenance. `read_nav_object_cal_source(company="datascrip", target="Sales-Post", start_line=1, end_line=35)` returns a source hash and citation. `find_nav_direct_callees(company="datascrip", target="Sales-Post")` reports static CALL edges, not observed execution. For custom or nonstandard names, start with `search_nav_source_symbols` or `discover_nav_entrypoint_candidates`, inspect canonical identity and source provenance, then call the target-taking tools. Never invent object IDs. If several candidates tie, ask for a process direction, object type, or source-specific discriminator.

**Terminology examples:** `Sales Post` may refer to `Sales-Post`; `General Journal` may refer to the `Gen. Journal Line` table, while posting may instead involve a `Gen. Jnl.-Post Line` codeunit. These are distinct semantics; use the source-indexed resolution and inspect ambiguity rather than assuming a fixed ID. Custom objects must exist in the active Datascrip index to be returned as verified.

**Warehouse/WMS discovery:** `discover_nav_entrypoint_candidates(company="datascrip", query="warehouse posting")` finds at least two separate standard directions: warehouse receipt (`Whse.-Post Receipt`, `Codeunit 5760`) and warehouse shipment (`Whse.-Post Shipment`, `Codeunit 5763`). A broad phrase like “posting order gudang WMS” does not by itself prove which direction or any custom WMS order integration. Inspect both source files and their CALL edges; label source/graph results as *static*, include uncertainty, and do not claim a transaction ran. A generic posting CALL is not evidence of a WMS workflow. `insufficient_evidence` and `ambiguous` are valid outcomes, not grounds to fabricate a route.

**Bounded incremental tracing:** `trace_nav_recursive_call_graph(company="datascrip", target="Sales-Post", max_depth=0, max_nodes=5000, reuse_checkpoint=true)` returned 152 root nodes on the production dataset. Repeating the identical request produced `recursive_checkpoint_reused=true` and `recursive_traversal_zero_work=true` in authenticated run `48466072049`. Increase depth only as needed, with a bounded node/time budget, and preserve source/analysis fingerprints. A root-set budget failure should not be hidden by a generic success response.

**Troubleshooting:** `NOT_FOUND` means no verified indexed target; `AMBIGUOUS_TARGET` means select an actual candidate; `INDEX_UNAVAILABLE` means check deployed source/search/graph artifacts; `INVALID_TARGET` means correct target syntax. A 502 during Railway rollout can be transient: compare deployment status and SHA, wait for the rollout to settle, then rerun the focused smoke job. The production smoke workflow uses a 60-second settle delay and cancels superseded runs. Never use a successful HTTP response alone as evidence of semantic correctness; inspect `structuredContent`, source citations, and checkpoint fields.

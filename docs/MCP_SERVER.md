# NAV Agent MCP Server

## Scope

The MCP server exposes the versioned, provider-neutral NAV Agent tool contract through the Model Context Protocol. It is a thin local transport adapter and contains no analyzer logic or provider-specific orchestration.

- Module: nav_ai.mcp_server
- Launch command: python -m nav_ai.mcp_server
- Server name: nav2015-agent
- Transport: stdio
- Tools: eleven low-level contract tools, two registered specialist tools, and one registry-discovery tool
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
| search_symbols | company, query | data_dir |
| get_object_details | company, target | data_dir |
| get_procedure_details | company, target | data_dir |
| find_callers | company, target | data_dir |
| find_callees | company, target | data_dir |
| analyze_impact | company, target | data_dir |
| get_table_usage | company, target | data_dir |
| explain_condition | company, target | data_dir |
| trace_process | company, target | data_dir |\n| run_code_intelligence | company, intent | query, target, data_dir |\n| investigate_nav_issue | company, issue, target | data_dir |\n| list_specialized_agents | — | — |\n| list_candidate_results | — | results_dir, limit, offset, candidate_type, status, analysis_kind, evidence_class, domain |\n| get_candidate_result | candidate_id | results_dir |

data_dir defaults to data. results_dir defaults to reports/datascrip/business_process and must contain candidate_manifest.json plus the candidates/ report directory. Candidate tools read the persisted manifest and Markdown reports only; they never invoke candidate analysis or modify artifacts. `list_candidate_results` defaults to `limit=1000` and `offset=0` (maximum page size 1000), and supports exact case-insensitive filters for `candidate_type`, `status`, `analysis_kind`, `evidence_class`, and `domain`. Its response includes matched/returned counts and `next_offset` for pagination. Registry loading validates coverage counters and per-candidate fingerprint/source provenance before returning data. Candidate report paths are constrained to remain inside results_dir. Targets use canonical NAV identities such as Codeunit 80, Codeunit 80.PostItemJnlLine, or Table 36. Procedure-specific tools require an object/procedure identity.

## Specialized agent tools

- `run_code_intelligence` delegates to Agent 1 — Code Intelligence. Supported intents: `symbol_search`, `object_details`, `procedure_details`, `callers`, `callees`, `impact`, `table_usage`, `condition_explanation`, and `process_trace`. Symbol search requires `query`; other intents require a canonical `target`.
- `investigate_nav_issue` delegates to Agent 3 — Debugging Agent and requires a short `issue` description plus a canonical NAV object/procedure `target`. Agent 3 reuses Code Intelligence to collect static source and dependency evidence.
- Both tools are read-only and return the selected agent identity, evidence, limitations, and execution trace. Static findings are not confirmation of a NAV runtime root cause.
- The provider-neutral AI orchestration layer exposes the two specialists as its default model-facing tool catalog. MCP clients may select either specialist directly. The low-level NAV tools remain available for compatibility and precise deterministic queries.

## Error behavior

- Invalid tool names or arguments are surfaced as MCP tool errors.
- Index, source, or analyzer failures retain the contract's normalized error envelope.
- Results retain evidence and runtime_executed: false.
- Protocol errors are distinct from NAV analysis results with status error.

## Security and operational boundaries

- stdio is intended for a local MCP client in a trusted user context.
- No network listener, HTTP endpoint, authentication service, or remote multi-user deployment is enabled.
- Tools do not rebuild indexes, write NAV source, connect to NAV Server/SQL, or execute business transactions.
- The configured data/results directories must be trusted and readable by the server process.
- Provider credentials and conversation state are not handled here.

## Validation

The MCP integration test launches the actual stdio server, initializes an MCP client session, discovers all fourteen tools, and invokes a low-level query plus both specialized agents against isolated test indexes. Passing this test verifies protocol interoperability with the Python MCP SDK, not compatibility with every ChatGPT, Claude, or hosted MCP deployment. Client-specific connection tests remain separate acceptance criteria.

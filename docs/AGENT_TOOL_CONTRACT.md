# NAV Agent Tool Contract

## Purpose

The provider-neutral tool contract is the adapter boundary between the deterministic NAV Agent Core and external clients such as MCP servers, ChatGPT, Claude, and other compatible AI applications.

- Python module: `nav_ai.agent_contract`
- Contract version: `1.0.0`
- Runtime: read-only; tools query existing symbol/dependency indexes and source exports.
- No LLM/provider SDK is required by this module.
- Existing `nav_ai.agent` CLI and analyzer implementations remain unchanged.

## Public API

```python
from nav_ai.agent_contract import CONTRACT_VERSION, list_tools, call_tool

print(CONTRACT_VERSION)
for tool in list_tools():
    print(tool["name"], tool["input_schema"])

result = call_tool(
    "find_nav_direct_callers",
    {"company": "datascrip", "target": "Codeunit 80.PostItemJnlLine"},
)
```

### Contract operations

- `list_tools()` returns tool definitions with JSON Schema input schemas.
- `call_tool(name, arguments)` validates arguments, dispatches to the existing deterministic router, verifies the expected intent, and returns a normalized envelope.
- `ToolContractError` represents invalid tool names or arguments. An MCP adapter should map this to its protocol-level invalid-params error.
- Execution failures are returned as structured errors.

## Tool catalog

| Tool | Required arguments | Expected deterministic intent |
|---|---|---|
| `search_nav_source_symbols` | `company`, `query` | `symbol_search` |
| `lookup_nav_object_metadata` | `company`, `target` | `object_detail` |
| `lookup_nav_procedure_metadata` | `company`, `target` | `procedure_detail` |
| `find_nav_direct_callers` | `company`, `target` | `direct_callers` |
| `find_nav_direct_callees` | `company`, `target` | `direct_callees` |
| `trace_nav_transitive_callers` | `company`, `target` | `transitive_impact` |
| `find_nav_table_references` | `company`, `target` | `table_usage` |
| `analyze_nav_procedure_conditions` | `company`, `target` | `condition_explanation` |
| `trace_nav_bounded_call_paths` | `company`, `target` | `process_trace` |

All tools accept optional `data_dir` (default: `data`). Targets use canonical NAV identities, for example `Codeunit 80`, `Codeunit 80.PostItemJnlLine`, or `Table 36`. Procedure-specific tools require an object/procedure identity; table usage requires a Table identity.

## Result envelope

Successful dispatch:

```json
{
  "contract_version": "1.0.0",
  "tool_name": "find_nav_direct_callers",
  "status": "answered",
  "result": {
    "intent": "direct_callers",
    "runtime_executed": false
  },
  "error": null
}
```

Errors use the same envelope keys, with `status: "error"`, `result: null`, and an error object containing a stable `code`, human-readable `message`, and `retryable` flag. Current codes:

- `NAV_ANALYSIS_ERROR`: index/source lookup or analysis execution failed.
- `ROUTING_MISMATCH`: the deterministic router returned an intent other than the tool's declared intent; dispatch fails closed.

Invalid tool names and arguments raise `ToolContractError` before execution. Unknown properties are rejected. Company identifiers are restricted to simple path-safe names.

## Evidence and safety guarantees

- Tool dispatch does not ingest source, rebuild indexes, connect to NAV Server/SQL, or mutate NAV data.
- Results retain the deterministic Agent's evidence, citations, limitations, and `runtime_executed=false`.
- A static CALL edge is not proof of runtime invocation.
- The contract checks that each explicit tool maps to its declared deterministic intent. It does not claim semantic correctness of the underlying analyzer beyond its existing test coverage.
- Keep provider credentials, conversation state, MCP transport, and model-specific orchestration outside this module.

## Validation

Run the contract tests with:

```powershell
python -m pytest tests/test_agent_contract.py -q
python -m pytest -q
```

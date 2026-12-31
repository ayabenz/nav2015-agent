# NAV2015 MCP — BPR Visibility & Business Process Tool Overlap Review

**Branch:** `aq-universal-p0-p2-20261221`  
**Scope:** AI-visible MCP contract, not original NAV evidence or pipeline artifacts.  
**Decision:** Seven direct BPR retrieval endpoints and the BPR-dependent composite are **hidden, not deleted**; the two non-BPR discovery/graph endpoints remain visible.

## 1. Model-facing tool exposure

All 39 tool implementations and original docstrings remain present in `src/nav_ai/mcp_server.py`. The registered decorator has a narrowly scoped `expose=False` option that returns an unregistered function for the approved BPR retrieval set only. There is **no automatic environment or question-based exception**.

**Not in `tools/list` (8):**

- `search_reconstruction_sections`
- `search_business_knowledge`
- `retrieve_business_evidence`
- `list_reconstruction_artifacts`
- `get_reconstruction_artifact`
- `get_analysis_coverage`
- `get_business_process_reconstruction`
- `orchestrate_business_process` (BPR-dependent composite)

**Still model-visible (31):** all remaining source/symbol/CFG/CALL/candidate evidence tools, including `discover_nav_entrypoint_candidates` and `analyze_nav_entrypoint_call_graph`; the orchestrator is private backend code.

Hidden tools cannot be invoked by external clients through MCP `tools/call` under the new registration; the implementation and underlying BPR helper modules remain available for internal/regression purposes. This is **not a deployment**. Earlier hosted plugin releases can still advertise them.

## 2. Confirmed capability differences

| Property | `discover_nav_entrypoint_candidates` | `analyze_nav_entrypoint_call_graph` | `orchestrate_business_process` |
|---|---|---|---|
| Business text as input | Yes | Yes | Yes |
| Source-index candidate discovery | Yes | **Calls discovery internally** | May invoke discovery via internal planner |
| One-hop related graph hints | Yes | Inherits candidate information | May consume graph evidence |
| Bounded multi-hop CALL traversal | No | Yes: `analyze_indexed_roots` | May invoke `analyze_nav_entrypoint_call_graph` |
| Table usage aggregation | Indexed hints | Yes, per traversed root | May consume graph/table results |
| Exact C/AL procedure source reads | Not its core purpose | No | Optional bounded source reads |
| Existing BPR report retrieval | No | No | **Yes, unconditionally initiates `retrieve_business_evidence`** |
| Identity of returned results | Ranked hypothesis | Static graph rooted in ranked hypotheses | Mixed proof obligations, source and report evidence |
| Proves runtime execution | No | No | No |
| Can return partial or misleadingly ranked evidence | Yes | Yes, inherits discovery issues | Yes, can amplify uncertain discovery/report evidence |

### Root causes and risks

1. **Discovery is repeated**: `analyze_nav_entrypoint_call_graph` invokes `discover_nav_entrypoint_candidates(company, query, ...)` itself, rather than accepting an explicitly resolved candidate selected by an AI. Calling both from the client may duplicate index work and may independently reselect candidate roots.
2. **Graph evidence inherits discovery accuracy**: the graph analyzer traverses the candidates returned by discovery; having correct CALL edges cannot rescue an unrelated starting root.
3. **Composite performs overlapping work and keeps BPR influence**: `orchestrate_business_process` starts with `retrieve_business_evidence` and, depending on its planner, calls discovery, graph analysis, symbol search and original source. **Hiding only the seven direct BPR endpoints does NOT disable BPR retrieval inside the composite.** `answer_gate.ready` is still not independent semantic verification.
4. **Surface-level confusion**: three tools accept similar `query` inputs, while only the graph analyzer does bounded multi-hop CALL traversal and only the composite reads both BPR and source under a budget. The refreshed tool descriptions now explicitly name these differences. The composite is hidden so new AI sessions cannot accidentally select it.

## 3. Recommendation (not yet implemented)

- Keep `discover_nav_entrypoint_candidates` for natural-language entrypoint hypotheses and `analyze_nav_entrypoint_call_graph` for bounded indexed CALL/Table exploration; neither should substitute for original-source verification.
- Investigate a **general, source-backed explicit-root analysis contract** for the graph analyzer so clients can pass a confirmed root, avoiding duplicate discovery when already known. Do not hardcode question/entity mappings.
- **Implemented:** hide `orchestrate_business_process` from model-facing discovery too, because it unconditionally starts BPR retrieval internally. Preserve direct backend execution and regression coverage without encouraging AI to use BPR.
- Measure latency, evidence precision/recall, root relevance and semantic correctness on independent unseen questions and model-selected tool traces before concluding any one tool improves Answer Quality.

## 4. Regression and remaining gates

- Static test: `tests/test_mcp_bpr_tool_visibility.py` verifies exact eight hidden / 31 visible registrations, internal helper preservation and actual overlap boundaries.
- Existing stdio regression test updated to expect 31 advertised tools, and the BPR composite's existing source-proof checks now invoke its retained backend implementation rather than its removed MCP endpoint.
- Authenticated `tools/list` smoke updated to assert none of the seven hidden tools are advertised and both BPR-independent discovery/graph analysis tools remain.
- `tests/test_mcp_ai_tool_discoverability.py` validates **all 39** docstrings plus human-readable visibility; cold-start scorer only treats the **31 visible** tools as AI-selectable.
- Existing focused CI includes the precise new test file and remains **manual `workflow_dispatch` only**. No workflow has been dispatched for this change. Static repository checks confirmed 39 declarations, seven hidden and Markdown parity; this is not an authenticated E2E pass.

**Gate:** tool visibility change **IMPLEMENTED / RUNTIME VERIFICATION PENDING**. Semantic Answer Quality remains **PARTIAL / NOT ACCEPTED**. Do not claim the active ChatGPT plugin changed until a separately authorized deployment uses the new server image.

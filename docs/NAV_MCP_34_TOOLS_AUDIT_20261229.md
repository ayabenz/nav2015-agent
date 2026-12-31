# NAV2015 MCP — Audit 34 Public Tools (29 December 2026)

**Status: audit completed; findings NOT remediation acceptance.** Source inspected: `src/nav_ai/mcp_server.py` on branch `aq-universal-p0-p2-20261221`; compared with the 34 tools advertised by the connected Nav2015 Agent, and each of those 34 tools was invoked at least once with read-only inputs. No production/source/Hardened/OAuth changes and no full suite run.

## Architectural contract

**AI controls investigation and answer composition. MCP is a tool provider:** original-source search and reads, symbol resolution, caller/callee, CFG/conditions, data flow and immutable evidence. Do not require a central orchestration tool or an AI-like backend agent. The runtime has **34 exposed tools** and **8 hidden BPR-derived tools**. Four exposed tools are currently unavailable because `NAV_KNOWLEDGE_DB` is not configured.

## Complete tool inventory and recommendation

Legend: **CORE** keep visible for common AI investigation; **ADVANCED** keep callable for specific needs but reduce default clutter; **HIDE** remove from ordinary AI tools/list after compatibility review, keep backend implementation if still necessary; **FIX/HIDE** unavailable or inconsistent. "Callable" describes this limited live smoke only, not semantic answer correctness.

| # | Public MCP tool | Live observation | Recommendation |
|---:|---|---|---|
| 1 | `describe_datascrip_source_inventory` | Callable, dataset orientation | ADVANCED |
| 2 | `assess_nav_evidence_sufficiency` | Callable, gap audit on missing source observation | ADVANCED |
| 3 | `retrieve_nav_source_body_evidence` | Callable; original source candidates, bounded `matches` | CORE; reconcile live schema |
| 4 | `analyze_nav_semantic_claims` | Callable on valid procedure; raw RPC exception for invalid procedure | ADVANCED; FIX error contract |
| 5 | `search_nav_source_symbols` | Callable; roughly 99 KB output for 20 matches | CORE; FIX output budget |
| 6 | `discover_nav_entrypoint_candidates` | Callable; top results can be broad/unrelated | ADVANCED; avoid required initial routing |
| 7 | `analyze_nav_entrypoint_call_graph` | Callable; reruns discovery internally, cannot take selected target | HIDE or redesign to accept grounded target |
| 8 | `lookup_nav_object_metadata` | Callable; ~83 KB on Codeunit 80 | CORE; FIX default summary/pagination |
| 9 | `lookup_nav_procedure_metadata` | Callable for normal procedure; fails canonical `Codeunit 103.@OnRun` | CORE; FIX generic trigger identity |
| 10 | `read_nav_object_cal_source` | Callable; original line-bounded source | CORE |
| 11 | `read_nav_procedure_cal_source` | Callable for normal procedure and `Codeunit 103.@OnRun`; rejects `.OnRun` | CORE; harmonize aliases with candidate catalog |
| 12 | `inspect_nav_object_structure` | Callable; ~166 KB for Codeunit 80, no response size parameter | CORE; FIX limited field/trigger/procedure slices |
| 13 | `find_nav_direct_callers` | Callable | CORE |
| 14 | `find_nav_direct_callees` | Callable | CORE |
| 15 | `trace_nav_transitive_callers` | Callable; 119 upstream nodes in sample | ADVANCED; bounded/paginated output |
| 16 | `find_nav_table_references` | Callable; ~123 KB for Table 36, 723 indexed usages | CORE; FIX pagination |
| 17 | `analyze_nav_procedure_conditions` | Callable for ordinary procedure; `needs_clarification` for `@OnRun` | CORE; FIX/clarify trigger support |
| 18 | `trace_nav_bounded_call_paths` | Callable; ~55 KB, overlaps recursive traversal | HIDE from default; retain compatibility |
| 19 | `trace_nav_recursive_call_graph` | Callable with explicit source and traversal budgets | CORE; default small budgets |
| 20 | `search_nav_object_source_previews` | Callable with limit/offset | CORE; tune source relevance |
| 21 | `inspect_nav_call_graph_checkpoint` | Callable, checkpoint absent as expected | HIDE (infrastructure detail) |
| 22 | `list_nav_specialist_capabilities` | Callable, internal specialist registry | HIDE (AI already controls investigation) |
| 23 | `delegate_nav_source_analysis` | Callable; nested tool reasoning/metadata | HIDE; prefer direct source tools |
| 24 | `delegate_nav_issue_diagnosis` | Callable but **~620 KB** on one known procedure | HIDE pending strict output limits |
| 25 | `list_candidate_analysis_reports` | Callable; validated candidate catalog | ADVANCED |
| 26 | `read_candidate_analysis_report` | Callable; derived result, not original source | ADVANCED |
| 27 | `search_indexed_candidate_evidence` | `unavailable` — `NAV_KNOWLEDGE_DB` absent | FIX/HIDE |
| 28 | `list_indexed_candidate_sections` | `unavailable` | FIX/HIDE |
| 29 | `read_indexed_candidate_evidence_by_digest` | `unavailable` | FIX/HIDE |
| 30 | `list_indexed_candidate_records` | `unavailable` | FIX/HIDE |
| 31 | `search_native_candidate_catalog` | Callable, native catalog active | ADVANCED |
| 32 | `list_native_candidate_sections` | Callable for Codeunit 103 | ADVANCED |
| 33 | `list_native_candidate_records` | Callable; returns digest and ordinal | ADVANCED |
| 34 | `read_native_candidate_evidence_by_ordinal` | Callable; verified exact expected SHA-256 | ADVANCED |

## Reproduced failure classes and concrete evidence

1. **Cross-tool canonical trigger identity.** `read_nav_procedure_cal_source(company='datascrip',target='Codeunit 103.@OnRun')` succeeds with source at line 15; `lookup_nav_procedure_metadata` on the same canonical target returns `Expected intent 'procedure_detail', received 'object_detail'`. For `Codeunit 103.OnRun` both source and procedure lookup fail, while native evidence describes `entry_id='Codeunit 103.OnRun'`. Callers/callees and recursive graph accept `@OnRun`; conditions return `needs_clarification`. Fix symbol/trigger resolution as a general class, never a one-object mapping.
2. **Unavailable tool advertisement.** All 4 `*_indexed_candidate_*` tools currently advertise callable APIs but return `unavailable` with index not configured. Native candidate tools work and could fulfill many evidence reads. Do not expose tools as ready when the required dependency is absent.
3. **Unbounded response/context waste.** `delegate_nav_issue_diagnosis` ~620 KB, `inspect_nav_object_structure` ~166 KB, `find_nav_table_references` ~123 KB, `search_nav_source_symbols` ~99 KB, `lookup_nav_object_metadata` ~83 KB. Tool outputs also include bulky repeated evidence metadata even for unavailable/error responses (~8 KB baseline). Prefer minimal summaries + paging + explicit drilldown.
4. **Error/return inconsistency.** Direct handlers return `ok`, `partial`, `analyzed`, `unavailable`; adapter tools use `answered`, `success`, `needs_clarification` or `error`. Invalid target for `analyze_nav_semantic_claims` yielded an unstructured RPC error instead of a consistent, actionable diagnostic. Standardize capability state, source integrity, unresolvable target and budget limits.
5. **Model-facing schema drift.** Repository `retrieve_nav_source_body_evidence` advertises `candidate_offset` for paginated investigation; the currently connected tool signature lacks `candidate_offset`. Compare deployed tool schema/commit with expected branch before promotion.
6. **Internal wrapper takes away AI control.** `analyze_nav_entrypoint_call_graph` internally calls entrypoint discovery again, ignoring an already selected grounded target. Agent delegation tools orchestrate other tools and duplicate the model's role. Existing 8 BPR-dependent helpers are correctly hidden.
7. **Missing direct, focused API for value lineage.** Public tools include condition analysis and graph traversals, but none directly advertises targeted assignment/field-origin/VAR propagation exploration. Review backend capabilities and demand before exposing one small tool; do not implement a second reasoning engine.

## Recommended staged response (not yet implemented)

**P0: correctness and actual usability**
- Normalize object/procedure/trigger/source identity generically across readers, lookup, graph and candidate evidence; explicitly distinguish source trigger from depgraph symbol and return resolved canonical IDs.
- Remove the 4 unavailable indexed tools from ordinary advertised tools until their index is configured and verified; continue offering operational native candidate tools.
- Cap/paginate the five oversized tools, prevent nested duplicative evidence, and keep lightweight response envelopes with source citation and limits.
- Make unknown targets and unsupported operations return consistent structured errors and suggested discovery paths. Compare live tool declarations with repository contracts.

**P1: simplify model-facing tool menu**
- Expose ~13 source/graph/condition tools as the common surface; make native candidate, provenance/sufficiency, and specialized explorers discoverable only when needed.
- Stop advertising specialist-agent orchestration and checkpoint internals as general-purpose investigation actions. Preserve implementations/backward compatibility until consumers are checked.
- Rewrite descriptions to include short `when-to-use`, input/output and evidence limits; no compulsory tool order.

**Acceptance:** tests must verify tool choice, source availability, 1-hop and multi-hop investigation, failure recovery and final answer correctness using independent new cross-domain questions, not only green CI or successful MCP invocation. Keep production, OAuth and `datascrip` branch unchanged.

## Evidence boundaries

Audit invocations were read-only live MCP requests on the currently connected Datascrip instance. These were targeted functional smoke calls, **not exhaustive individual functional contracts, semantic answer verification, runtime execution, or a holdout quality score**. Deliberately invalid target probes do not imply valid procedure tools are wholly broken. Source: `src/nav_ai/mcp_server.py`, `src/nav_ai/agent_contract.py`, `tests/test_mcp_tool_description_contract.py`, plus live MCP responses. No new workflow run or production deployment was required for this audit.

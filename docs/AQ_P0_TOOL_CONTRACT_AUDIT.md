# P0 — AI-controlled MCP Tool Contract Audit

## Scope

- Working branch: `aq-universal-p0-p2-20261221`. Never modify `datascrip` without explicit authorization.
- Audit source: `src/nav_ai/mcp_server.py` (server-advertised tool docstrings).
- **39** registered server tool functions: 31 longstanding NAV tools plus 8 candidate-knowledge/native-index tools. The currently connected ChatGPT NAV plugin may advertise only 31; its live deployment/release must be compared separately before asserting parity.
- Design invariant: **AI controls the investigation**. NAV MCP supplies original-source search, symbols, source reads, CFG, CALL graph, analysis and evidence. Composite orchestration is optional. Tool descriptions must not require a single global first step, tool order or answer generator.

## Failure classes and changes

1. **Contradictory precedence** — multiple descriptions said `FIRST`, `Start here`, `BEFORE`, `prefer orchestrate_business_process` or `use discover_nav_entrypoint_candidates first`. This made fresh clients likely to follow different paths or stop after one composite response.
2. **Legacy answer gate overclaim** — the composite's legacy `answer_gate.ready` checks mandatory evidence presence, NOT independently verified semantic correctness. Descriptions now explicitly distinguish `answer_contract.answer_semantically_verified`, source findings, lexical links and runtime evidence.
3. **Discovery not a verified cause** — discovery descriptions now distinguish candidate identities, report metadata, static graph paths and audited original-source claims. Unavailable reports must not block source inspection.

Changed exactly 11 tool descriptions without changing signatures, result formats, implementation paths, OAuth, source artifacts, source generation or any automatic workflow configuration:
`describe_datascrip_source_inventory`, `search_nav_source_symbols`, `search_reconstruction_sections`,
`search_business_knowledge`, `retrieve_business_evidence`,
`orchestrate_business_process`, `get_business_process_reconstruction`,
`discover_nav_entrypoint_candidates`, `analyze_nav_entrypoint_call_graph`,
`lookup_nav_object_metadata`, `trace_nav_recursive_call_graph`.

Remaining 28 tool descriptions were audited for compulsory routing instructions and retained without behavior changes. Direct tools such as `read_nav_procedure_cal_source`, `inspect_nav_object_structure`, `find_nav_direct_callers`, `find_nav_direct_callees` and `analyze_nav_procedure_conditions` stay available without calling a composite helper.

## Verification

- Focused test file: `tests/test_mcp_tool_description_contract.py` statically enumerates all 39 server functions, prohibits competing routing rules, checks optional composite language, and preserves independent availability of source/graph tools.
- Authenticated `tools/list` verification added to `scripts/workflows/aq_isolated_authenticated_smoke.py`. This checks the client-visible advertised descriptions and unchanged `inputSchema` on the **branch-matched local MCP server**; it does not deploy to staging/production.
- Trigger only through existing dedicated `.github/manual-triggers/aq-p0-focused.trigger` and `.github/manual-triggers/aq-source-e2e.trigger`, never ordinary push/PR/schedule.
- Focused CI: [#50834212255](https://github.com/ayabenz/nav2015-agent/actions/runs/50834212255) — 4 contract + 49 P0 + 3 cache + 3 legacy = 59 passed.
- Authenticated source E2E: [#50834436636](https://github.com/ayabenz/nav2015-agent/actions/runs/50834436636) — **SUCCESS** on code SHA `3805365c2f15123319b6439f1a28c2df3c0cf649`. The real authenticated MCP `tools/list` returned exactly 39 descriptions and preserved `inputSchema`; the independent composite advertised `Optional bounded composite investigation`, and conflicting FIRST/START directives were absent. Image fingerprint `f76f5e56df9a4515a9f3bef7dbc143bd5f912ad4aba5a0bacb2a5595e06ebce2`; a new local build was required because server code changed. Source diagnostic coverage remained 2/5 questions with selected targets, 2/5 with procedure reads, 1/5 with conditional source findings; semantic accuracy `not_scored`.

## Acceptance boundaries

**P0 local tool-description contract gate: VERIFIED** (focused static audit and actual authenticated tools/list). The full goal of cross-session consistency is **not yet verified**. P0 tool-contract acceptance requires focused contract tests **and** authenticated MCP `tools/list` validation. It does **not** establish that fresh ChatGPT sessions actually use tools consistently. No two-session tool-call traces or independently scored untouched semantic holdouts have yet been collected; overall Answer Quality remains **PARTIAL / NOT ACCEPTED**. Changes are not visible on an existing hosted plugin until a separately authorized deployment/release updates its server.

# NAV 2015 Agent — Roadmap & Validation Tracker

**Branch:** `datascrip`  
**Last updated:** 2026-12-08
**Project:** NAV 2015 Agent — unified product roadmap, source intelligence, and Datascrip analysis  
**Authoritative roadmap:** The **Product Roadmap** below is the single source of truth for product-stage order, priority, and exit criteria. Supporting technical workstreams, validation matrices, and dated execution notes retain implementation detail and history; they do not define a competing product sequence.  
**Tracker rule:** Only mark a test PASS/FAIL when its execution output or NAV evidence is recorded. Historical validation entries are preserved and must not be presented as current HEAD results. Static source findings are not runtime test results.

## 2026-12-08 — Latest pipeline and inventory checkpoint

- NAV Agent Tests [47981808005](https://github.com/ayabenz/nav2015-agent/actions/runs/47981808005): 473 passed, 1 skipped.
- Source Object Cache [47981895107](https://github.com/ayabenz/nav2015-agent/actions/runs/47981895107), Incremental Source Analysis [47981980585](https://github.com/ayabenz/nav2015-agent/actions/runs/47981980585), Extended Entry-point Validation [47982131585](https://github.com/ayabenz/nav2015-agent/actions/runs/47982131585), Global Business Process Analysis [47982307408](https://github.com/ayabenz/nav2015-agent/actions/runs/47982307408), and Candidate Inventory [47982402505](https://github.com/ayabenz/nav2015-agent/actions/runs/47982402505) all succeeded for source SHA `87521441b867f7748d1f43a23b23cadf0b75d222`.
- Candidate inventory is 785/785 generated (579 call graph, 181 object structure, 25 UI navigation); 43 results are metadata-only. This is not equivalent to 785 complete business-process traces.
- Quality backlog: 332 candidates have zero indexed procedures, 206 have zero reachable procedures in the trace, and 272 unresolved CALL targets remain. Conditional logic is static/unevaluated. The detailed metrics and evidence boundary are recorded in [EXECUTION_STATUS.md](./EXECUTION_STATUS.md) and [candidate inventory summary](./reports/datascrip/business_process/candidate_inventory_summary.md).
- Two obsolete runs [47900308904](https://github.com/ayabenz/nav2015-agent/actions/runs/47900308904) and [47899889933](https://github.com/ayabenz/nav2015-agent/actions/runs/47899889933) are still Queued on old commit `bf26895` with no jobs. Cancel them manually if they remain queued; do not use them as current pipeline evidence.
- Next priority: resolve CALL-target gaps, investigate candidates without reachable procedures, and implement candidate-specific dependency fingerprints with full-vs-incremental equivalence tests. Preserve NAV runtime validation as blocked until a matching isolated NAV 2015 test environment exists.

## 1. Executive status

| Workstream | Status | Evidence / next step |
|---|---|---|
| NAV export ingestion and deterministic parsing | COMPLETE — implementation exists | CLI supports TXT, ZIP and folder inputs; rerun full suite for current baseline |
| Symbol indexing and search | COMPLETE — implementation exists | SQLite symbol index and find CLI |
| Semantic diff and change audit | COMPLETE — implementation exists | Datascrip vs original baseline reports |
| Dependency graph and impact analysis | COMPLETE — implementation exists | Graph database and Excel report generated |
| Datascrip stocktake source audit | COMPLETE — documented | Entry-point audit and related process-flow reports |
| Business-rule confirmation | PARTIAL | Accepted behavior documented in Issue #3; other policy decisions remain open |
| NAV runtime validation | BLOCKED | Requires isolated non-production NAV 2015 test company and matching Datascrip build |
| Remediation implementation | NOT STARTED / gated | Do not change posting logic until policy is confirmed and runtime cases are reproducible |
| Deterministic Code Intelligence query layer | IMPLEMENTED — first vertical slice | `nav-intel` queries existing symbol/graph SQLite databases; object/procedure/callers/callees/impact/table usage; tests and CI validation passing (99 passed, 1 opt-in test skipped by default on 2026-11-27) |
| Conditional Logic Intelligence | IMPLEMENTED — static analysis foundation | IF/ELSE/CASE parsing, metadata-backed predicates, filter paths, explicit snapshots, local assignment provenance, Boolean-specialized multi-hop VAR propagation, semantic assignment resolution, and bounded nested Record-filter composition; broader grammar validation remains open |
| Automatic entry-point discovery and direct Table-footprint mapping | IMPLEMENTED — heuristic first pass | `nav-intel discover` ranks candidates; `nav-intel map-processes` groups overlapping direct Table usage. Validated process boundaries and non-CALL entry-point semantics remain open. |
| NAV Agent deterministic core | IMPLEMENTED — MVP | Deterministic router exposes symbol/object/procedure lookup, callers/callees, impact, table usage, condition explanation, process tracing, and source snippets; conversational orchestration remains the next product stage |
| Conversational NAV Agent | IN PROGRESS — primary product priority | Existing MCP/conversation foundation extended with Multi-Agent Core and the first two requested specialists: Code Intelligence and Debugging Agent |

## 2. Product roadmap — authoritative development sequence

This is the only section that determines the order of product development. Work may proceed in parallel where useful, but a lower stage must not delay the main agent path unless it is a real dependency or release blocker.

### Stage 1 — Source foundation
**Status: IMPLEMENTED; current-HEAD verification remains an ongoing gate.**

- [x] NAV TXT / ZIP / folder ingestion and deterministic parsing.
- [x] Symbol index and search.
- [x] Semantic diff, source audit, dependency graph, and impact foundation.
- [x] Preserve source provenance and explicit analysis limitations.
- [ ] Keep one canonical full-suite result and current branch validation evidence.

**Exit criteria:** reproducible source ingestion and queryable, versioned analysis outputs with a current automated-test baseline.

### Stage 2 — Analysis engine
**Status: IMPLEMENTED FOUNDATION; incremental and coverage improvements remain.**

- [x] Static object/procedure, caller/callee, dependency, and table-usage analysis.
- [x] Conditional logic and bounded interprocedural flow analysis.
- [x] Entry-point discovery, process tracing, and business-process inventory foundations.
- [x] Incremental ingestion and reusable analysis artifacts/cache foundations.
- [ ] Verify cross-run Semantic Diff and Source Change Audit cache reuse.
- [ ] Continue selective downstream refresh only where it materially improves end-to-end runtime and correctness.
- [ ] Reconcile remaining inventory coverage and known analysis limitations.

**Exit criteria:** the agent can request the required analyses through stable interfaces and receive reproducible evidence. Do not hold product progress for optional micro-optimizations once this criterion is met.

### Stage 3 — Agent core
**Status: MVP IMPLEMENTED; initial stable tool contract implemented; integration hardening continues.**

- [x] Deterministic intent router and analyzer dispatch.
- [x] Symbol search, object/procedure details, callers/callees, impact, and table-usage intents.
- [x] Condition explanation and bounded process tracing routes.
- [x] Source snippet retrieval with file/line evidence.
- [x] Add a provider-neutral stable agent-facing tool contract in `src/nav_ai/agent_contract.py`.
- [ ] Validate graceful handling of unsupported, ambiguous, and evidence-insufficient requests.

**Exit criteria:** one agent entry point can reliably invoke the relevant deterministic capability and return structured evidence.

### Stage 4 — Conversational NAV Agent
**Status: IN PROGRESS — primary product priority; Multi-Agent Core and the first two specialized agents are being implemented.**

Implementation order:
1. Stabilize the agent-facing tool contract over the existing deterministic Agent Core.
2. Expose the tool contract through an MCP Server; keep the core usable independently through the existing CLI/API boundary.
3. Add conversation/session management for multi-turn context, explicit context reset, and safe context switching.
4. Add provider-neutral AI orchestration so compatible models (including ChatGPT and Claude) can select and sequence NAV tools without embedding provider-specific logic in the analysis engine.
5. Produce evidence-grounded answers with source object, procedure, file, and line/range references; distinguish static findings, supplied snapshots, configuration data, and runtime evidence.
6. Add AI/tool evaluation and conversation regression tests.

- [x] Implement initial versioned tool contract (`nav_ai.agent_contract`, v1.1.0) with JSON Schema inputs, argument validation, normalized execution errors, and expected-intent checks. Bounded output-size policy remains open.
- [x] Implement MCP stdio Server adapter over the stable tool contract; expose existing deterministic tools and read-only Candidate Result manifest/report tools. Add executable entry point, optional dependency, and setup documentation. Protocol integration validation is tracked separately below.
- [x] Add Candidate Result read layer through Agent Tool Contract v1.1.0 (`list_candidate_results`, `get_candidate_result`); read persisted manifest/report artifacts without invoking or modifying analysis workflows. Validated by NAV Agent Tests run #1239 on commit `2bf4ef83ff11591f4ccee9c3ffc0496c7211ddf1`: 351 passed, 1 skipped, including MCP stdio invocation of both Candidate Result tools.
- [x] Validate MCP stdio discovery and invocation of the Candidate Result tools using the Python MCP client (covered by NAV Agent Tests run #1239).
- [ ] Validate broader client schema compatibility, error mapping, cancellation/timeouts, and transport behavior with external MCP clients.
- [x] Add provider-neutral orchestration protocol and bounded tool-loop engine in `src/nav_ai/orchestration.py`; keep provider SDKs and credentials outside the deterministic core. Provider-adapter documentation added. Validated by NAV Agent Tests run #1248 on commit `80c4d5c0c505da92838bc2b88e78adda220fe9fa`: 359 passed, 1 skipped.
- [x] Exclude conversational orchestration from Global Analysis and Candidate Analysis fingerprints and from Incremental Source Analysis path triggers; synchronize the default-branch Autonomous Project Runner to manual-only so AI-only changes do not start NAV analysis workflows.
- [x] Implement OpenAI-compatible Chat Completions provider adapter in `src/nav_ai/openai_compatible.py`; environment-based credentials/model/base URL/timeout, function-tool and transcript conversion, sanitized timeout/connection/status errors, disabled automatic retries, and mocked adapter tests. Validated by NAV Agent Tests run #1272 on commit `a5e6a11ee9e8b637e798d0913c133ad31d2ba585`: 388 passed, 1 skipped. No live provider credential/API call was used.
- [x] Add initial multi-turn session management in `src/nav_ai/conversation.py`: session creation, transcript persistence, context reset, per-session operation serialization, and isolation. The default store is process-local/in-memory; validated by NAV Agent Tests run #1257 on commit `fdcd7581240d69e13f0d4e8f018a50d717fed5f1`: 368 passed, 1 skipped.
- [ ] Add a durable ConversationStore implementation and context compaction/token-budget management; validate follow-up resolution with a concrete provider adapter.
- [x] Add deterministic grounded response assembly in `src/nav_ai/grounded_response.py` and enforce it after NAV tool use in orchestration: source file/line citations, static-index references, Candidate Result report/fingerprint provenance, multi-tool citation aggregation, and fail-closed behavior for errors/empty evidence/incomplete reports. Validated by NAV Agent Tests run #1266: 379 passed, 1 skipped.
- [ ] Add provider-facing answer composition that preserves evidence references and limitations, then evaluate semantic claim-to-evidence support; deterministic citation packaging alone is not semantic verification.
- [ ] Add evaluation fixtures for intent selection, tool selection/order, argument correctness, evidence coverage, answer correctness, and refusal to infer runtime facts.
- [ ] Add conversation regression cases for follow-up questions, ambiguous requests, context switches, unsupported requests, and tool failures.
- [ ] Add end-to-end smoke tests using at least one real MCP-compatible AI client; keep deterministic contract tests runnable without external AI credentials.
- [ ] Document setup and connection instructions for ChatGPT, Claude, and other compatible clients, including authentication and network requirements.

#### Multi-Agent Core and initial Specialized Agents

**Scope decision (2026-12-05):** implement Multi-Agent Core and only two specialized agents in this increment: **Agent 1 — Code Intelligence** and **Agent 3 — Debugging Agent**. Agent 2 — Object Developer and Agent 4 — Testing & Deployment are explicitly deferred; do not scaffold or activate them as part of this scope.

- [x] Add a common specialized-agent contract: task, context, result, capabilities, evidence, and limitations.
- [x] Add Agent Registry with duplicate-ID protection, capability discovery, and deterministic task resolution.
- [x] Add Multi-Agent Orchestrator with deterministic dispatch, per-agent execution trace, prior-result context, failure isolation, and structured aggregation.
- [x] Add Agent 1 — Code Intelligence as a specialist adapter over the existing versioned Agent Tool Contract; do not duplicate analyzers or indexes.
- [x] Add Agent 3 — Debugging Agent using Code Intelligence tools for object/procedure details, impact, process tracing, and condition evidence. Findings remain investigation leads; runtime root cause is never claimed without runtime evidence.
- [x] Add initial deterministic tests for registry, routing, unsupported tasks, missing targets, and root-cause evidence boundaries (tests/test_multi_agent_core.py).
- [x] Validate Multi-Agent Core, AI specialist routing, MCP discovery/invocation, and the full Python suite on this feature branch: NAV Agent Tests run #1291 on commit `4f4ff406684cd034a561f48ad0f84900407860e5` — **409 passed, 1 skipped**. Run #1285 exposed an `agent_tools.py` fingerprint-boundary regression; the conversational adapter was excluded from Global Analysis/Candidate Analysis fingerprints and incremental triggers before successful validation.
- [x] Connect AI orchestration to Multi-Agent task planning while keeping deterministic dispatch independently testable: the provider-facing catalog selects Agent 1 or Agent 3; specialist arguments are validated and routed through the registry, and existing NAV tools are delegated internally.
- [x] Add initial multi-agent evaluation for routing, Agent 3 → Agent 1 handoff, evidence aggregation, partial failures, and conversation context isolation (`tests/test_agent_tools.py`, `tests/test_multi_agent_core.py`, `tests/test_orchestration.py`, and `tests/test_conversation.py`).
- [x] Expose specialist tools, registry discovery, capabilities, structured evidence, and execution traces through MCP stdio (`run_code_intelligence`, `investigate_nav_issue`, `list_specialized_agents`); all analysis continues through the existing Agent Tool Contract. No separate HTTP API server exists in this repository yet.

**Multi-Agent Core exit criteria:** the orchestrator can discover the two registered agents, route Code Intelligence and Debugging tasks, pass shared context, preserve tool evidence/provenance, isolate agent failures, and return a stable aggregate result. The AI provider chooses/plans tasks; the deterministic core executes only registered capabilities.

**Exit criteria:** a user can connect a compatible AI client to the NAV Agent through MCP, ask natural-language NAV questions and follow-ups, and receive answers grounded in traceable tool results. Deterministic tests must cover the tool contract independently of any AI provider; AI evaluation results must record model/provider and test configuration.

#### Remote MCP deployment — Vercel (deployment scope: Phase 1)

**Decision:** deploy the MCP Server as a standalone remote service first. Keep the existing STDIO transport working for local clients; add a Streamable HTTP adapter rather than replacing the current server or changing the provider-neutral Agent Tool Contract.

- [ ] Add a Vercel-compatible Streamable HTTP MCP entry point over the existing MCP tools and Agent Tool Contract.
- [ ] Preserve STDIO startup and add regression coverage proving both transports expose the same tool contract and behavior.
- [ ] Resolve Candidate Registry, report, and source-cache access for the serverless deployment; do not assume repository-local files are writable or persist between invocations.
- [ ] Add authentication and authorization for remote MCP access; keep tools read-only and enforce bounded request, execution, and response limits.
- [ ] Add Vercel configuration, environment-variable documentation, and deployment instructions without committing credentials.
- [ ] Add HTTP transport integration tests for initialization, tool discovery/calls, errors, session behavior, and transport compatibility.
- [ ] Deploy to a Vercel preview environment and run an authenticated remote-client smoke test before production promotion.
- [ ] Document supported MCP clients and connection configuration; record deployment URL/environment and tested revision.

**Phase 1 exit criteria:** a deployed HTTPS MCP endpoint can be securely connected by at least one external MCP-compatible client and invoke the existing NAV tools, including Candidate Result reads, with evidence and provenance preserved. Local STDIO remains functional. This phase does not include a full platform/dashboard deployment or moving heavy NAV analysis execution into Vercel functions.

**Implementation update — 2026-12-06:** the first implementation slice is committed on `datascrip`: authenticated stateless Streamable HTTP adapter (`src/nav_ai/mcp_http.py`), Vercel ASGI entrypoint (`api/index.py`), Vercel function configuration and bundled Candidate Result/source data paths, MCP SDK optional package extra, and setup documentation. Added HTTP tests for fail-closed configuration, bearer-token rejection, initialization, and tool discovery. NAV Agent Tests run [#1373](https://github.com/ayabenz/nav2015-agent/actions/runs/47642973984) completed the pytest step successfully. Preview deployment, external-client smoke test, and production promotion remain pending; do not mark Phase 1 complete yet.

#### Full Nav2015 Agents platform deployment — Vercel (deployment scope: Phase 2)

**Dependency:** begin after Phase 1 remote MCP is deployed and its security, transport, and external-client acceptance criteria pass.

- [ ] Define the target platform topology for dashboard/UI, remote MCP, Agent Core, session/conversation services, and data access.
- [ ] Decide which components are suitable for Vercel Functions and which require a persistent or background compute service for long-running NAV analysis.
- [ ] Add durable session/conversation storage and a deployment-safe data layer for Candidate Registry, reports, and source artifacts.
- [ ] Implement centralized authentication, authorization, user/session isolation, secrets management, and audit logging across platform components.
- [ ] Add asynchronous job orchestration and status/result retrieval for workloads that exceed serverless execution limits.
- [ ] Deploy the platform UI/dashboard and connect it to the remote MCP and Agent Core APIs.
- [ ] Add end-to-end tests covering UI → Agent Core → specialist agents → MCP tools/data, including failure recovery and access-control boundaries.
- [ ] Establish observability, health checks, usage limits, backup/recovery, deployment rollback, and environment separation.
- [ ] Run staging acceptance tests and promote to production only after security, reliability, and functional gates pass.

**Phase 2 exit criteria:** the complete Nav2015 Agents platform is accessible through its deployed UI/API, with durable state, secure multi-user boundaries, observable agent execution, and a documented operational/recovery process. Heavy analysis execution must use an execution environment appropriate to its runtime rather than being forced into short-lived serverless functions.

### Stage 5 — NAV knowledge intelligence
**Status: PLANNED — build incrementally on real user questions.**

- [ ] Connect object, procedure, table, entry-point, and business-process knowledge into cross-domain reasoning.
- [ ] Explain end-to-end business flows and data lineage with evidence-backed call paths and table effects.
- [ ] Generate change-impact summaries and candidate regression scenarios from verified dependencies.
- [ ] Improve business-rule summaries while distinguishing source facts, configured metadata, and assumptions.

**Exit criteria:** the agent can answer cross-object and cross-process questions with traceable evidence and clearly stated coverage limits.

### Stage 6 — NAV 2015 integration and runtime intelligence
**Status: BLOCKED / CONDITIONAL — implementation preparation can proceed; live validation requires an authorized isolated NAV 2015 environment matching the Datascrip build.**

- [ ] Define a NAV Test Harness with test-case definitions, preconditions, fixtures, expected outcomes, execution evidence, result comparison, and regression history.
- [ ] Implement an offline/mock harness mode first so test orchestration, evidence formats, and reporting can be developed before NAV access is available.
- [ ] Prepare an isolated non-production NAV 2015 environment: matching NAV Server/build and application objects, SQL database, dedicated test company, controlled test data, least-privilege accounts, backup, and restore procedure.
- [ ] Add a NAV environment adapter for approved read-only metadata/configuration access and explicitly controlled test execution.
- [ ] Validate object, field, key, option, and configuration metadata against the actual NAV environment.
- [ ] Execute documented business-process scenarios (including stocktake ST-001 through ST-008) and retain source, input, environment, and execution evidence.
- [ ] Compare Agent predictions and explanations with actual NAV outcomes; classify results as PASS, FAIL, BLOCKED, or INCONCLUSIVE.
- [ ] Capture relevant posted documents, ledger entries, error messages, and before/after state for each runtime case.
- [ ] Add negative/control cases, rollback checks, repeatability checks, and regression runs after relevant source or analyzer changes.
- [ ] Correlate runtime evidence with static source paths without treating current database state as proof of historical execution.
- [ ] Keep all state-changing execution disabled by default; require explicit authorization and isolated test data for approved runtime tests.

**Exit criteria:** the harness can execute or coordinate documented tests against a matching non-production NAV 2015 environment, compare expected and actual outcomes, and publish auditable evidence. Static CI success must never be represented as NAV runtime validation. This stage must not block source-grounded conversational agent development.

### Stage 7 — Production readiness
**Status: PLANNED — after the conversational product path and applicable NAV validations are complete.**

- [ ] Add security boundaries, authentication, authorization, tenant/session isolation, auditability, and safe read-only defaults.
- [ ] Establish representative deterministic, MCP, AI-evaluation, and (when an environment is available) NAV runtime regression datasets with explicit quality/reliability thresholds.
- [ ] Add operational monitoring, structured tool-call logs, failure handling, timeout/retry policy, and reproducible deployment.
- [ ] Add release acceptance gates covering functional correctness, evidence quality, security, compatibility, and regression results.
- [ ] Keep code modification, posting, and other state-changing actions outside autonomous permissions unless explicitly approved and executed in an isolated test environment.
- [ ] Document supported NAV versions/builds, AI clients/providers, deployment topology, backup/recovery, and known limitations.

**Exit criteria:** the agent is secure, observable, testable, and deployable for its approved use cases, with release claims backed by the appropriate level of automated, AI-client, and NAV runtime evidence.

### Cross-stage testing and evidence policy

Testing is layered; success in one layer does not imply success in another.

- [ ] **Automated code tests:** parser, analyzers, deterministic Agent Core, tool contract, and regression suite.
- [ ] **MCP integration tests:** server discovery, schemas, tool calls, transport, errors, timeout/cancellation, and client compatibility.
- [ ] **AI/conversation evaluation:** intent and tool selection, argument correctness, context retention/isolation, evidence grounding, answer quality, and uncertainty handling. Record model/provider and evaluation configuration.
- [ ] **NAV integration tests:** validate metadata/configuration against a matching NAV 2015 environment.
- [ ] **NAV business runtime tests:** execute controlled business scenarios and verify actual documents, ledger entries, errors, and state transitions.

Every result must identify its evidence source and tested revision/environment. Use PASS, FAIL, BLOCKED, or INCONCLUSIVE; do not mark an unexecuted or evidence-free scenario as PASS. Static analysis, mocks, and GitHub Actions are not substitutes for live NAV execution evidence.

**Priority rule:** Stage 4 is the next primary development target. Complete only the Stage 2/3 fixes that are necessary for reliable agent behavior; keep runtime environment and optional analyzer optimizations as parallel or conditional work.


## Multi-Agent implementation scope — 2026-12-05

- Work started on branch feature/multi-agent-core, based on datascrip; no changes are made to the existing analysis workflows or their fingerprints.
- Initial Multi-Agent Core and the two selected specialists are implemented under src/nav_ai/core/ and src/nav_ai/agents/.
- Agent 1 reuses the existing stable Agent Tool Contract. Agent 3 delegates evidence collection to the same Code Intelligence capability and explicitly labels static findings as leads rather than confirmed runtime root causes.
- Agent 2 — Object Developer and Agent 4 — Testing & Deployment are intentionally deferred.
- NAV Agent Tests run #1277 on commit aca4f5af08cec69f678815553608043a096fe17f passed (394 passed, 1 skipped). Run #1291 on commit 4f4ff406684cd034a561f48ad0f84900407860e5 passed (409 passed, 1 skipped), including provider-to-specialist routing, MCP registry discovery and both specialist invocations, evidence grounding, handoff, and failure isolation. An intermediate run #1285 found a new `agent_tools.py` fingerprint regression; it was excluded from Global Analysis and Candidate Analysis fingerprints and incremental triggers before run #1291 passed.

## 3. Supporting technical workstreams and validation backlog

The following phases preserve the detailed implementation checklist and historical scope. They are supporting engineering records, not a separate product roadmap.

### Phase 1 — Deterministic NAV source-analysis foundation

- [x] Parse NAV 2015 C/AL TXT exports.
- [x] Support ZIP and folder ingestion.
- [x] Extract object metadata, fields, keys, controls/actions, procedures, variables and triggers.
- [x] Build SQLite symbol index and symbol search.
- [x] Compare company export against original baseline using semantic diff.
- [x] Classify changes as REAL, WHITESPACE ONLY or BOUNDARY ARTIFACT.
- [x] Build object dependency graph and CUSTOM / MODIFIED_STANDARD / STANDARD_UNCHANGED classification.
- [x] Generate dependency and impact-analysis reports.
- [ ] Re-run the complete test suite on the current `datascrip` HEAD and publish one canonical result.
- [ ] Reconcile historical test snapshots in Section 3; do not combine their counts.

**Exit criteria:** reproducible CLI pipeline, clean test run, versioned reports and known parser limitations documented.

### Phase 2 — Datascrip semantic and process analysis

- [x] Establish original baseline and Datascrip export inventory.
- [x] Generate semantic object/procedure change inventory.
- [x] Build dependency graph and custom-to-standard impact view.
- [x] Audit stocktake entry points across Sales, Purchase, Transfer, Warehouse, P2B, Item Journal, Ownership, Production, Job and Service routes.
- [x] Document Sales Return Order / Credit Memo flow.
- [x] Document Transfer Order, Loan and Return Loan flow.
- [x] Record accepted company behavior and unresolved business-policy decisions in [Issue #3](https://github.com/ayabenz/nav2015-agent/issues/3).
- [x] Prepare stocktake runtime test plan.
- [x] Prepare runtime environment readiness checklist.
- [ ] Review remaining process audits for coverage gaps and conflicting conclusions.
- [ ] Obtain explicit business decisions for all POLICY REQUIRED scenarios.

**Known analysis metrics (from the recorded analysis run):**

| Metric | Recorded result |
|---|---:|
| Original baseline objects | 4,168 |
| Datascrip objects | 4,696 |
| Changed objects | 491 |
| Added procedures | 242 |
| Changed procedures | 217 |
| Dependency graph objects | 4,696 |
| Dependency graph procedures | 20,246 |
| Dependency edges | 77,364 |
| Table-usage records | 49,536 |
| Custom-to-standard edges | 5,031 |

These are recorded analysis outputs, not a claim that every NAV object or indirect/dynamic dependency has been resolved. See [NAV Dependency Report](../../reports/datascrip/NAV_Dependency_Report.xlsx) in the repository.

### Phase 2.5 — Conditional Logic Intelligence (new)

**Goal:** explain why a NAV procedure takes a particular branch by connecting C/AL conditions to the underlying table, field, variable and option values. This extends the existing symbol index and dependency graph; it does not replace or rebuild them.

- [x] Initial conservative parser for nested IF / THEN / ELSE and CASE / OF / ELSE; preserve branch structure and source spans. ELSEIF is represented as nested ELSE → IF where syntax permits.
- [ ] Expand grammar coverage and validate against representative Datascrip C/AL procedures; handle edge cases in statement boundaries and CASE labels.
- [x] Add initial expression-tree normalization for comparisons, IN lists, AND / OR / NOT and parentheses; raw operands are retained.
- [x] Add evidence-backed operand descriptions for resolved fields, Option members and basic literals; mark every explanation as unevaluated.
- [ ] Complete literal typing, constant classification, and normalized Option / Enum operand semantics.
- [x] Resolve qualified Record-variable field references to NAV Table / Field identities when matching Table TXT metadata is supplied, including procedure parameters and local VAR declarations.
- [x] Resolve Option members against field OptionString values; mark missing metadata or unknown values explicitly instead of guessing.
- [ ] Extend resolution to unqualified WITH-scope fields, RecordRef/FieldRef and dynamic expressions.
- [ ] Build branch paths with parent/child relationships and explicit TRUE / FALSE / CASE-match / CASE-default outcomes.
- [x] Extract SETRANGE / SETFILTER / RESET and FIND operations, preserving arguments, source locations and resolved field metadata where available.
- [x] Implement path-sensitive filter-state tracking across IF / ELSE / CASE branches; preserve distinct states at joins rather than merging incompatible filters. Compatible-state compaction remains an optimization.
- [x] Add conservative local assignment tracking for explicit `:=` statements; attach incoming assignments to IF predicates and preserve divergent IF/CASE path alternatives. Expressions remain symbolic, not evaluated.
- [x] Add first conservative direct-call argument binding: match receiver Codeunit type, map positional actual arguments to formal parameters, resolve Record variables/Rec via TableNo and identify Boolean literals; mark VAR formals by-reference. 
- [x] Summarize explicit assignments to VAR scalar parameters and qualified fields of VAR Record parameters; attach these symbolic effects to matching caller arguments. Nested-call effects, complete caller-state propagation and runtime values remain open.
- [x] Propagate supported direct-call VAR mutations into caller assignment flow when unconditional or fully selected by Boolean literal arguments; automatic caller procedure analysis now exposes the mutation to subsequent IF predicates. Function return values, multi-hop call chains and unresolved conditional effects remain open.
- [x] Add initial nav-intel conditions command with explicit source-file and optional object/procedure selection; return branch tree, raw predicates and source spans.
- [x] Add automatic source discovery for a CALL-graph trace: resolve exact object type/ID against TXT/ZIP/directory exports, use symbol-index source labels to disambiguate, and report missing/ambiguous exports and object-level CALL targets explicitly. Conditions integration into object/procedure queries remains open.
- [x] Add unit fixtures for nested IF/ELSE, CASE arms/default, comment/string masking and source line spans.
- [x] Add fixtures for Option values, qualified field comparisons and unresolved metadata.
- [x] Add fixtures for SETRANGE clearing, SETFILTER placeholders, RESET invalidation, FINDFIRST lookup annotation and path isolation across IF / ELSE / CASE.
- [x] Add initial fixtures for literal and Record-field assignments, reassignment, IF/ELSE divergence and unknown-call invalidation. ELSEIF and broader unresolved/dynamic expression coverage remain open.
- [x] Trace simple intra-procedural assignment provenance transitively (local variable → Record field → IF predicate), preserving source locations and unresolved/cycle markers. Regression tests included in the passing 98-test suite (2026-11-27).
- [x] Add `--call-source` to `nav-intel conditions` for direct call-site binding evidence; repeated caller exports are supported. Regression fixtures cover typed `Rec`, Boolean literals, comments and receiver type mismatch; included in the passing 98-test suite (2026-11-27).
- [x] Document static-analysis limits and avoid presenting inferred branch reachability as runtime fact.
- [x] Add a separate pure evaluator for explicitly supplied Record snapshots; preserve provenance and return indeterminate for missing/unsupported values.
- [ ] Add NAV runtime evidence integration only as a separate later capability; a supplied snapshot evaluation is not proof of historical execution.

**Design boundary:** static analysis explains the predicates and possible paths encoded in source. It cannot say which branch actually ran for a particular document unless the corresponding runtime values and execution context are supplied. SQL/current table values must never be silently treated as proof of historical execution.

**Initial data model (implementation may evolve):** conditions / conditional_branches store object, procedure, condition ID, parent condition, branch type, normalized expression, source file and line range; condition_operands store operand text, resolved table/field IDs, operator, expected value and value type. Keep raw expression and resolution diagnostics so conclusions remain auditable.

**Exit criteria:** for a selected procedure, nav-intel can explain each supported branch in readable form (for example, Sales Header.Status = Released → TRUE path / ELSE path), identify source lines and resolved field metadata, and explicitly label unknown or runtime-dependent values.

### Phase 3 — Stocktake runtime validation

**Current status: BLOCKED — environment access required.** See [Issue #4](https://github.com/ayabenz/nav2015-agent/issues/4) and [environment readiness checklist](./stocktake/STOCKTAKE_RUNTIME_ENVIRONMENT_READINESS.md).

- [x] Define evidence requirements and safe test conditions.
- [x] Define company-confirmed scenarios ST-001 through ST-008.
- [x] Separate policy-required scenarios from company-confirmed scenarios.
- [ ] Provision isolated non-production NAV test company with matching Datascrip objects/build.
- [ ] Capture Table 50063 configuration, test/control item, location, Owner and opening balances.
- [ ] Execute ST-001 — Sales Return Order Receive via Codeunit 50081.
- [ ] Execute ST-002 — Sales Return Order invoice-only via Codeunit 50082; preserve the approved no-duplicate-check exception.
- [ ] Execute ST-003 — Transfer Order shipment OUT via Codeunit 5704.
- [ ] Execute ST-004 — Transfer Order receipt IN via Codeunit 5705.
- [ ] Execute ST-005 — Loan shipment / Return Loan receipt through shared transfer posting codeunits.
- [ ] Execute ST-006 — Warehouse Shipment with Transfer Line source.
- [ ] Execute ST-007 — Warehouse Receipt with Transfer Line source.
- [ ] Execute ST-008 — Warehouse Activity with Transfer Line source; inspect pre-check COMMIT effects.
- [ ] Run negative/control cases (no active rule, non-matching item/location, direction, date window, multi-line rollback).
- [ ] Compare before/after Item Ledger Entry, Value Entry, Ownership Ledger Entry, posted documents and warehouse state.
- [ ] Publish runtime results with evidence references; no result is PASS until the actual NAV execution evidence is attached.

### Phase 4 — Policy decisions and targeted remediation

- [ ] Confirm whether non-WMS P2B Negative Adjustment posting is blocked during stocktake.
- [ ] Confirm whether same-location Ownership Transfer is blocked.
- [ ] Confirm Purchase Invoice receipt and Purchase Credit Memo shipment policy.
- [ ] Confirm Purchase batch posting and warehouse purchase posting policy.
- [ ] Confirm job-queue execution-time validation policy.
- [ ] Confirm manual Item Journal, Item Reclass, Assembly, Production, Job, Service and Warehouse Activity movement policy.
- [ ] Confirm Undo/reversal behavior and Warehouse Journal reclassification policy.
- [ ] Preserve Physical Inventory Journal operation for posting stocktake differences unless the company explicitly decides otherwise.
- [ ] Design the smallest targeted changes for confirmed gaps; do not add blanket checks to Codeunit 80, 90 or 22.
- [ ] Implement approved changes with source-level regression tests.
- [ ] Run runtime regression tests for each changed route.
- [ ] Review and merge the remediation PR.

### Phase 5 — NAV AI agent capabilities (legacy technical checklist)

This checklist is retained for traceability. Its completed items are now reflected in Stages 3–5 of the authoritative Product Roadmap above; remaining items are tracked there in product order.

- [x] Define the initial read-only agent boundary.
- [x] Expose the first deterministic search, object/procedure, dependency/impact, and table-usage capabilities through the agent router.
- [x] Add condition explanation, bounded process tracing, and source snippet retrieval.
- [x] Preserve source evidence and citations in agent-facing results.
- [ ] Consolidate all analyzer invocation behind a stable agent-facing tool contract.
- [ ] Add multi-turn conversational context and automatic multi-analyzer orchestration.
- [ ] Add conversation-level regression/evaluation dataset from known NAV questions and verified answers.
- [ ] Add optional SQL metadata/runtime evidence integration with least-privilege read-only access when the environment is available.
- [ ] Add cross-object change-impact and test-scenario generation grounded in verified dependencies.
- [x] Keep code modification and posting execution outside autonomous agent permissions by default.

## 4. Test and validation history

The repository README currently records an earlier test snapshot of **44 passed, 4 failed**. The four failures were attributed there to missing, previously deleted `data/incoming/*.txt` fixtures in `test_real_exports.py`; they were described as pre-existing. A later conversation run recorded **27 collected tests, all passing** for the then-current test selection.

These are separate historical runs with different collection scopes. They must not be added together or represented as the current full-suite status. The current canonical full-suite result is **59 passed** on `datascrip` commit `11006682e4d5b9a049b5061ca9923c27351ffe2b` (GitHub Actions run [#57](https://github.com/ayabenz/nav2015-agent/actions/runs/45922644494)).

| Validation | Result | Classification | Notes |
|---|---|---|---|
| Earlier repository test snapshot | 44 passed, 4 failed | Historical automated test run | README attributes failures to absent `data/incoming/*.txt` fixtures |
| Later focused test run | 27 passed | Historical automated test run | Output in project conversation showed all 27 collected tests passing |
| Previous canonical full suite — 2026-11-27 | 59 passed in 0.53s | PASS — GitHub Actions | Commit `11006682e4d5b9a049b5061ca9923c27351ffe2b`; [run #57](https://github.com/ayabenz/nav2015-agent/actions/runs/45922644494) | 
| Previous full suite — 2026-11-27 | 73 passed in 0.74s | PASS — GitHub Actions | Commit `abdc19354b6b984e83e96fc60b11b09cc981adf4`; [run #117](https://github.com/ayabenz/nav2015-agent/actions/runs/45924798203) |
| Previous full suite — 2026-11-27 | 77 passed in 0.75s | PASS — GitHub Actions | Commit `023426daf4c2c89f458ca1b1854feced9975ba28`; [run #132](https://github.com/ayabenz/nav2015-agent/actions/runs/45926585814) |
| Current full suite — 2026-11-27 | 80 passed in 0.45s | PASS — GitHub Actions | `python -m pytest -q`; commit `1ddf702a61167dab607700ba6b131087ee6cf6e7`; [run #142](https://github.com/ayabenz/nav2015-agent/actions/runs/45926903904) |
| Parser / ingest / diff / audit / depgraph / search / ZIP support | Reported passing in README snapshot | Historical automated coverage | Confirm again in canonical full-suite run |
| Stocktake source audit | Completed | Static analysis | Does not prove NAV runtime behavior |
| Stocktake runtime ST-001…ST-008 | Not executed | Blocked | Requires non-production NAV environment |
| Policy-required scenarios ST-101…ST-311 | Not executed | Pending policy | Do not classify as defects until business owner confirms expected behavior |

## 5. Stocktake runtime test matrix

| Case | Scenario | Expected / policy | Status |
|---|---|---|---|
| ST-001 | Sales Return Order Receive, Codeunit 50081 | Company-confirmed: block before posting | BLOCKED — no NAV runtime |
| ST-002 | Sales Return Order invoice-only, Codeunit 50082 | Company-confirmed: proceed; no duplicate stocktake check | BLOCKED — no NAV runtime |
| ST-003 | Transfer Shipment OUT, Codeunit 5704 | Company-confirmed: block before posting | BLOCKED — no NAV runtime |
| ST-004 | Transfer Receipt IN, Codeunit 5705 | Company-confirmed: block before posting | BLOCKED — no NAV runtime |
| ST-005 | Loan / Return Loan | Company-confirmed: inherit Codeunit 5704/5705 checks | BLOCKED — no NAV runtime |
| ST-006 | Warehouse Shipment, Transfer Line source | Company-confirmed: transfer posting boundary blocks | BLOCKED — no NAV runtime |
| ST-007 | Warehouse Receipt, Transfer Line source | Company-confirmed: transfer posting boundary blocks | BLOCKED — no NAV runtime |
| ST-008 | Warehouse Activity, Transfer Line source | Company-confirmed: transfer posting boundary blocks; inspect COMMIT side effects | BLOCKED — no NAV runtime |
| ST-101…ST-109 | Purchase routes | Business policy required | PENDING POLICY |
| ST-201…ST-204 | P2B / Ownership routes | Business policy required | PENDING POLICY |
| ST-301…ST-311 | Item Journal / inventory / production / service / undo routes | Business policy required; preserve Physical Inventory Journal exception | PENDING POLICY |

**Important accepted rule:** Codeunit 50081 checks before Codeunit 80; Codeunit 50082 invoice-only route intentionally does not repeat that check. This is company-approved behavior and must not be changed solely for consistency.

## 6. Current blockers and required actions

1. **Runtime blocker:** an environment owner must provide an isolated non-production NAV 2015 company with the matching Datascrip application objects/build, Table 50063 setup, test data and authorized test user. Do not provide production credentials or production database access.
2. **Policy blocker:** business owner must record expected behavior for the policy-required routes before they are treated as defects or remediated.
3. **Test baseline blocker:** run the full automated test suite at current branch HEAD and record one canonical result.

## 7. Source documents and tracking

- [Stocktake entry-point audit](./stocktake/STOCKTAKE_ENTRYPOINT_AUDIT.md)
- [Stocktake runtime test plan](./stocktake/STOCKTAKE_RUNTIME_TEST_PLAN.md)
- [Runtime environment readiness](./stocktake/STOCKTAKE_RUNTIME_ENVIRONMENT_READINESS.md)
- [Issue #3 — accepted behavior and policy decisions](https://github.com/ayabenz/nav2015-agent/issues/3)
- [Issue #4 — non-production runtime environment blocker](https://github.com/ayabenz/nav2015-agent/issues/4)


**Implementation update (2026-11-27):** `nav_ai.semantic_conditions` now parses Table TXT field definitions and OptionString metadata, resolves declared Record variables to Table IDs, and annotates IF/CASE expressions with field and Option resolution evidence. The `conditions` CLI accepts repeatable `--table-source` arguments. Current resolver coverage is intentionally limited to qualified `RecordVariable.Field` references; WITH-scope and data-flow remain open. See `docs/CODE_INTELLIGENCE.md` for an actual Stocktake command.


**Implementation update (2026-11-27 — Record filter flow):** Added `nav_ai.record_filters` and integrated it into `nav-intel conditions`. The analyzer extracts SETRANGE / SETFILTER / RESET and FINDFIRST / FINDLAST / FINDSET operations, preserves raw filter arguments and resolves filter fields against supplied Table metadata. Procedure-local Record declarations are included in variable resolution. The path-sensitive pass now forks state at IF/ELSE and CASE arms, preserves each filter state through subsequent statements, and attaches all path alternatives to direct FINDFIRST predicates. It never evaluates predicate values or claims a lookup found a row. Tests cover filter accumulation, clearing, RESET, IF/CASE branch isolation, NOT FINDFIRST annotation, the actual Stocktake Sales Header OUT / IN / unfiltered document-type alternatives, initial expression normalization, metadata-backed operand explanations, explicit snapshot evaluation, CLI snapshot annotation, Record parameter resolution, and conservative indeterminate handling when metadata is missing. GitHub Actions run [#57](https://github.com/ayabenz/nav2015-agent/actions/runs/45922644494) passed on commit `11006682e4d5b9a049b5061ca9923c27351ffe2b`: `59 passed in 0.53s`.


**Implementation update (2026-11-27 — Static assignment flow):** Added `nav_ai.assignment_flow` and integrated it into `nav-intel conditions`. The first conservative pass tracks explicit local-variable and qualified Record-field assignments, links known assignments to later IF predicates, preserves separate incoming values across IF/ELSE and CASE paths, and invalidates tracked values when an unknown procedure call is encountered. Assignment expressions remain symbolic and are never evaluated. Interprocedural parameter flow, triggers, WITH scopes and implicit database mutations remain unsupported. Initial regression tests cover literal assignment, Record-field assignment, reassignment, divergent IF/ELSE values and unknown-call invalidation. GitHub Actions validation is running for the implementation commits; do not update the canonical test count until the run completes.


**Implementation update (2026-11-27 — Direct call bindings):** Added `nav_ai.interprocedural.analyze_direct_call_bindings` and the repeatable `--call-source` option to `nav-intel conditions`. The first slice binds direct `Receiver.Procedure(...)` actual arguments to parsed formal parameters, checks the receiver's declared Codeunit ID, recognizes Record variables and `Rec` via `TableNo`, identifies Boolean literals, and marks `VAR` formals by-reference. It deliberately does not infer runtime values. Explicit callee-side VAR mutations are summarized by `nav_ai.var_mutation` and attached to matching by-reference arguments. A limited caller-state effect map now maps unconditional assignments through simple actual arguments; conditional mutation paths and complete caller-state propagation remain open. Regression tests are included in the passing full-suite run [#117](https://github.com/ayabenz/nav2015-agent/actions/runs/45924798203).


**Implementation update (2026-11-27 — VAR parameter mutation summaries):** Added `nav_ai.var_mutation`. For a selected callee procedure, it extracts explicit assignments to `VAR` scalar parameters and qualified fields of `VAR Record` parameters, preserving source line and IF/ELSE/CASE path. The `--call-source` result now associates these effects with the corresponding by-reference actual argument at each recognized direct call site. Values remain symbolic; this is not a complete side-effect model and does not follow nested calls. Regression tests are included in the later full-suite validation [#132](https://github.com/ayabenz/nav2015-agent/actions/runs/45926585814): `77 passed in 0.75s`.


**Implementation update (2026-11-27 — Limited caller-side VAR propagation):** `analyze_assignment_flow` now accepts an optional `call_effects` map keyed by caller statement line. At a recognized call statement, it invalidates pre-call facts and restores only mapped explicit VAR assignments. `build_caller_var_effect_map` maps unconditional callee scalar assignments and qualified VAR Record field assignments through simple identifier arguments. Conditional callee mutations are intentionally excluded from definite caller state because callee branch predicates have not yet been translated into caller path alternatives. Complex actual arguments are not mapped. CLI output exposes this map as `caller_state_effect_map`; the CLI does not yet automatically reparse and analyze the caller's post-call procedure body. Full suite [#132](https://github.com/ayabenz/nav2015-agent/actions/runs/45926585814): **77 passed in 0.75s**.


**Implementation update (2026-11-27 — Call-site Boolean branch specialization):** Added `annotate_callsite_boolean_branches`. When a direct call passes a Boolean literal to a Boolean formal, simple callee IF predicates referencing that formal are annotated with the compatible and incompatible branch outcomes. This is particularly useful for the Datascrip Stocktake path: Codeunit 50081 calls `BlockStocktakeSalesHeader(Rec, FALSE)`, and Codeunit 50107 tests `IF CreateWhseShipment THEN`; for that call site, the ELSE branch is compatible and the THEN branch is incompatible. The tree is annotated, not rewritten; no branch is claimed to have executed. Compound predicates and nonliteral Boolean arguments remain unresolved. Full suite [#142](https://github.com/ayabenz/nav2015-agent/actions/runs/45926903904): **80 passed in 0.45s**.


**Implementation update (2026-11-27 — Conditional interprocedural VAR propagation and caller flow):** Callee VAR mutations are now specialized against Boolean literals supplied at each direct call site. Mutations on incompatible paths are discarded; only unconditional or fully resolved compatible paths enter `caller_state_effect_map`. The `conditions --call-source` workflow automatically reparses caller procedures containing those call sites and runs path-sensitive assignment analysis with the mapped effects. The result includes `caller_assignment_flow` and control-flow nodes, allowing later caller IF conditions to expose the symbolic value and its callee source provenance. Unknown/compound predicates, nonliteral Boolean arguments, complex actual arguments, nested calls, and implicit effects remain unresolved. No runtime execution is inferred. Regression coverage added for propagation into a caller IF; latest CI is tracked separately and the test count is not updated until it passes.


**Validation (2026-11-27):** The conditional interprocedural VAR propagation and automatic caller-flow implementation passed the full GitHub Actions test suite: [run #161](https://github.com/ayabenz/nav2015-agent/actions/runs/45928398309), **86 passed in 0.87s**. The regression test confirms a callee VAR Record-field mutation is visible in the caller's subsequent IF assignment context. A later test-only refinement is also running separately.


**Implementation update (2026-11-27 — bounded nested-call propagation):** `nav-intel conditions` now accepts repeatable `--nested-source` exports. It analyzes direct callees invoked by the selected procedure, specializes supported Boolean branches from literal arguments, and includes resulting mapped VAR effects in the selected procedure's mutation summary. Those effects can then be propagated to the selected procedure's own callers via `--call-source`, covering a bounded A → B → C chain. Traversal now supports configurable bounded recursion through `--max-call-depth`; unbounded whole-application call-graph discovery remains open. Regression fixtures cover B passing `FALSE` to C and a three-Codeunit chain where C delegates to D.


**Validation (2026-11-27):** Bounded nested-call VAR propagation passed the complete GitHub Actions suite: [run #172](https://github.com/ayabenz/nav2015-agent/actions/runs/45928951416), **88 passed in 0.77s**. This validates the new nested mutation-summary path and the existing direct caller propagation tests; arbitrary-depth call graph traversal remains future work.


**Validation (2026-11-27 — bounded multi-hop):** The configurable `--max-call-depth` implementation passed [GitHub Actions run #176](https://github.com/ayabenz/nav2015-agent/actions/runs/45929145882), **89 passed in 0.49s**. Regression coverage includes a three-Codeunit chain where the deepest callee's Boolean literal selects its ELSE-side Record field mutation, which is summarized through the intermediate Codeunit. This validates the bounded source-analysis fixture, not runtime NAV execution.


### Phase 2.6 — Automatic source discovery and call tracing

- [x] Add `nav-intel trace` to traverse existing `CALL` edges from an object or procedure with depth/node limits, including object-level and trigger-scope roots.
- [x] Resolve reachable objects against user-supplied TXT, ZIP, or directory roots; use symbol-index `source_file` labels when multiple exports share an object identity.
- [x] Report source procedure absolute line ranges, shortest discovered call paths, direct Table usage, aggregate process summary/origin counts, and explicit missing/ambiguous source states.
- [x] Report object-level/non-procedure CALL targets (such as possible `Var.RUN` edges) instead of expanding them into guessed procedures.
- [x] Feed discovered source files directly into IF/ELSE/CASE, assignment and Record-filter analysis; automatically load Table metadata from the same source roots with explicit missing/ambiguous statuses.
- [x] Validate tracing against the full Datascrip export with automatic conditions and Table metadata discovery; review uncovered dynamic/trigger call paths remains open.

**Design boundary:** trace follows only existing dependency-graph `CALL` edges. It is a source-discovery and call-graph traversal layer, not proof that a call or branch ran in NAV.


**Validation (2026-11-27 — automatic trace and conditions):** [GitHub Actions run #209](https://github.com/ayabenz/nav2015-agent/actions/runs/45930614213) passed: **97 tests in 0.81s**. Coverage includes TXT/ZIP source discovery, exact graph traversal, missing/ambiguous source handling, object/trigger roots, absolute source line offsets, and automatic condition analysis with Table Option metadata. This is parser/source-fixture validation; no live NAV runtime execution was performed.


**Validation update (2026-11-27 — explicit source/metadata statuses):** [GitHub Actions run #214](https://github.com/ayabenz/nav2015-agent/actions/runs/45930876706) passed: **98 tests in 0.74s**. Automatic condition analysis now reports `source_unavailable`, `procedure_not_found`, or `analyzed` per procedure and lists required Table IDs missing from the supplied source roots. No runtime NAV execution is implied.


**Full-export validation (2026-11-27):** [GitHub Actions run #216](https://github.com/ayabenz/nav2015-agent/actions/runs/45931034390) completed the full `data/input/datascrip/datascrip.zip` Stocktake trace with `analyze_conditions=True`: **99 passed in 272.76s**. The integration test was subsequently split into a fast default Stocktake-source check and an opt-in full ZIP check (`NAV_RUN_FULL_DATASCRIP_TRACE=1`) to avoid imposing a multi-minute full-export scan on every ordinary CI run. Static source analysis only; no NAV runtime was executed.


**Fast CI validation (2026-11-27):** [GitHub Actions run #223](https://github.com/ayabenz/nav2015-agent/actions/runs/45931717791) passed: **99 passed, 1 skipped in 0.96s**. The skipped test is the opt-in full ZIP scan; that full Datascrip scan was separately executed and passed in run #216.


**Process-trace output validation (2026-11-27):** [GitHub Actions run #233](https://github.com/ayabenz/nav2015-agent/actions/runs/45932114995) passed: **99 passed, 1 opt-in full-export test skipped in 1.29s**. The trace now returns a representative shortest call path per procedure, preserves all discovered edges (including alternate/cycle edges), and aggregates table usage and IF/CASE counts into `process_summary`.


### Phase 2.7 — Automatic interprocedural analysis on traced edges

- [x] For every discovered CALL edge, resolve caller/callee source and attempt direct receiver/procedure argument binding.
- [x] Summarize explicit callee VAR parameter and Record-field mutations and map supported effects back to simple caller arguments.
- [x] Apply existing Boolean-literal path specialization so incompatible mutations are discarded and unresolved paths are not treated as definite.
- [x] Preserve unavailable, ambiguous, nonmatching and unsupported edge states explicitly; retain `runtime_evaluated: false`.
- [x] Compose mutation summaries across multiple graph hops with bounded propagation rounds; cycles cannot expand beyond the configured depth.
- [ ] Feed the composed graph effects into every reached procedure's condition/assignment-flow output so downstream IF/ELSE nodes expose multi-hop symbolic context.
- [x] Resolve propagated Record-field assignment targets against Table/Field metadata and validate Option RHS members against OptionString; Direct and bounded multi-hop interprocedural Record-filter effects are propagated into caller path states.

**Current boundary:** this phase provides direct per-edge bindings and symbolic VAR effects. It does not yet perform recursive graph-wide effect composition or assert that any branch/call executed in NAV.


**Validation (2026-11-27 — automatic interprocedural edge summaries):** [GitHub Actions run #239](https://github.com/ayabenz/nav2015-agent/actions/runs/45933401095) passed: **101 passed, 1 opt-in full-export test skipped in 1.66s**. Coverage includes direct traced-edge call binding, Boolean-specialized explicit VAR Record-field effects, and explicit missing-source status. The run validates static fixtures and the fast suite; recursive graph-wide effect composition remains open.


**Implementation update (2026-11-27 — bounded multi-hop VAR composition):** `trace` now accepts `--max-interprocedural-depth` (default 2). Explicit VAR mutation summaries are iteratively composed from callee to caller across the discovered CALL edges, with a fixed propagation-round bound to prevent unbounded cycle traversal. Procedure-level summaries and composed per-edge caller effect maps are included in the JSON. Regression tests cover a three-Codeunit A → B → C chain and depth-zero behavior. The next remaining integration is to inject these composed effects into all reached procedures' condition-analysis assignment contexts, rather than only exposing them in interprocedural summaries.


**Implementation update (2026-11-27 — condition-context integration):** The bounded interprocedural effect maps are now injected into assignment-flow analysis for each reached caller procedure. Call-site line numbers are translated from object-local coordinates to absolute source-file lines before injection. This makes multi-hop Record-field mutations visible in downstream IF nodes' `assignment_context`, with an `interprocedural_call_effect_count` per procedure. A three-Codeunit trace fixture validates A → B → C propagation into both A and B's later IF contexts. CI validation for this integration is running.


**Implementation update (2026-11-27 — semantic assignment enrichment):** Assignment events and IF-node incoming assignment alternatives now carry `semantic_assignment` metadata. Record variable declarations resolve target Table IDs; target fields resolve to field IDs/types; Option RHS members are checked against the field's exported OptionString and classified as resolved, unverified, or unresolved. This enriches the A → B → C multi-hop fixture so the downstream caller context identifies the Sales Header Status field and verifies the Released Option member without evaluating it. Record-filter-state correlation remains the next enhancement.


**Validation (2026-11-27 — multi-hop condition and assignment semantics):** [GitHub Actions run #261](https://github.com/ayabenz/nav2015-agent/actions/runs/45935404655) passed: **108 passed, 1 opt-in full-export test skipped in 1.38s**. Regression coverage verifies A → B → C VAR-field propagation into both caller IF assignment contexts, semantic Table/Field resolution, OptionString membership, unresolved/unknown Option handling, and Table metadata stored in a separate field-property block. The earlier failed run exposed that the Table parser did not read OptionString when its property block followed a closed field declaration; that parser case is now covered and fixed.


**Implementation update (2026-11-27 — direct interprocedural Record filters):** Added a separate filter-effect summary for direct CALL edges. Explicit callee `SETRANGE`, `SETFILTER`, `SETRANGE(Field)` clear, and `RESET` operations on typed VAR Record parameters are mapped to simple caller Record arguments. Supported Boolean call literals specialize conditional filter operations. With condition analysis enabled, these effects are applied at the caller's call statement and appear in later lookup snapshots. A regression fixture verifies a callee-set Sales Header Status filter is visible at the caller's subsequent FINDFIRST. Nested filter-effect composition remains open.


**Validation (2026-11-27 — direct interprocedural Record filters):** [GitHub Actions run #277](https://github.com/ayabenz/nav2015-agent/actions/runs/45936281636) passed: **109 passed, 1 opt-in full-export test skipped in 1.28s**. The fixture confirms a Boolean-specialized `SETRANGE` on a callee's `VAR Record 36` parameter is mapped to the caller's Record variable and appears in the caller's subsequent `FINDFIRST` active-filter snapshot. During validation, direct call binding was corrected to normalize `VAR Record N` declarations as `Table N`, and filter argument text is now retained in the effect summary. No NAV runtime was executed.


**Implementation update (2026-11-27 — bounded nested Record-filter composition):** The traced-edge filter analyzer now builds procedure-level filter summaries and iteratively maps explicit `RESET`, `SETRANGE`, `SETFILTER`, and field-clear effects through typed `VAR Record` arguments across discovered CALL edges. It uses the same `--max-interprocedural-depth` bound as VAR-assignment propagation, specializes supported Boolean literal paths at each boundary, and injects composed effects into caller path-sensitive lookup analysis. Added an A → B → C regression fixture in which C filters a Record passed through B and A's subsequent FINDFIRST receives the filter. The first CI attempt exposed an over-escaped Record-type matcher; this was corrected in commit `40c4d569ba3527f79f9ca6f056b32dba09e369ab`. Validation: GitHub Actions [run #45937720261](https://github.com/ayabenz/nav2015-agent/actions/runs/45937720261) on commit `fc81717ece7c3671e8f6f0bf59c8af5429377980` passed: **110 passed, 1 opt-in full-export test skipped in 1.72s**. The nested regression confirms that C's explicit filter and its raw argument survive propagation through B into A's later FINDFIRST snapshot. Earlier failed attempts exposed and corrected a Record-type regex escaping issue and loss of filter arguments in intermediate summaries. No NAV runtime or SQL query was executed. No NAV runtime or SQL query was executed.


**Implementation update (2026-11-27 — snapshot evaluator contract and type safety):** Added `docs/RECORD_SNAPSHOT_CONTRACT.md` to define the JSON input schema, native value expectations, supported predicate subset, provenance and indeterminate semantics. Tightened `snapshot_evaluator.py` so Python's bool/int equality and comparisons across incompatible primitive types cannot silently produce TRUE/FALSE; these now return an indeterminate result with a diagnostic. Added focused regression fixtures for Boolean fields and cross-type comparisons. The focused and full test suites have **not yet been executed for these latest commits**; do not treat this increment as validated until CI/full-suite evidence is available. Snapshot evaluation remains caller-supplied evidence, not NAV runtime execution.


**Implementation update (2026-11-27 — predicate-level snapshot explanation):** Snapshot evaluation now emits an ordered `explanation` trace for individual comparisons and parent Boolean operators, including resolved values and TRUE/FALSE/indeterminate results. IF nodes expose `selected_branch` as THEN, ELSE or UNKNOWN; UNKNOWN is preserved when snapshot evidence is incomplete. Added a regression test for comparison-level and combined AND results. Focused/full CI validation for the latest commits is still pending; do not report these tests as passing until a run completes. This remains evaluation against caller-supplied data, not evidence that NAV executed the branch.


**Validation (2026-11-27 — snapshot predicate explanation and fixture correction):** GitHub Actions [run #46014884764](https://github.com/ayabenz/nav2015-agent/actions/runs/46014884764) passed on commit `583cf83ae9a870b9f05c55d13e48ce4bb642a6e0`: **123 passed, 1 skipped in 1.35s**. The run includes the type-safety, per-comparison explanation, IF selected-branch, and regression coverage. The skipped test is the opt-in full Datascrip export test. A previously failing assignment-flow fixture contained escaped backslash-n text rather than actual newlines; the fixture was corrected. This validates the automated source fixtures only, not NAV runtime execution.


**Implementation update (2026-11-27 — selected-branch effect summaries):** Added `nav_ai.branch_effects` to classify recognizable effects beneath an IF branch: ERROR, MESSAGE, CONFIRM, EXIT, COMMIT, Record writes (INSERT/MODIFY/DELETE/RENAME), Record validation (VALIDATE/TESTFIELD/FIELDERROR), Record filters, and CODEUNIT/REPORT/PAGE RUN calls. Snapshot output now includes `branch_effects` for the selected branch, or separately labeled possible TRUE/FALSE branch effects when the predicate is indeterminate. Nested IF effects are narrowed only when that nested IF also has a determinate snapshot result; nested CASE arms remain marked unevaluated. Source lines are preserved and every effect carries `runtime_executed=false`. Tests cover classification, nested uncertainty, and selected nested paths. CI validation is pending for these latest commits.


**Validation (2026-11-27 — branch effect summaries):** GitHub Actions [run #46015531881](https://github.com/ayabenz/nav2015-agent/actions/runs/46015531881) passed on commit `00efecc15fb74cd2960d39789b4eb39298518b7f`: **127 passed, 1 skipped in 1.26s**. Coverage includes classification of ERROR/MESSAGE/CONFIRM/EXIT/COMMIT, Record writes/validation/filter calls, object RUN calls, selected and indeterminate branches, and nested branch certainty. The opt-in full Datascrip ZIP test remains skipped in the default suite. The tests validate source parsing and classification, not NAV runtime execution.


**Implementation update (2026-11-27 — broader NAV Record effects):** Expanded branch-effect classification to include Record bulk writes (`DELETEALL`, `MODIFYALL`), lookups (`GET`, `FIND`, `FINDFIRST`, `FINDLAST`, `FINDSET`, `ISEMPTY`, `COUNT`), and calculations (`CALCFIELDS`, `CALCSUMS`). EXIT with a return expression is also recognized. These remain source-level classifications, not proof of database persistence. Regression tests added; CI pending.


**Validation (2026-11-27 — expanded branch effect analysis):** GitHub Actions [run #46015849420](https://github.com/ayabenz/nav2015-agent/actions/runs/46015849420) passed on commit `6429312dda59015f36724b365a2f52b5bc7483d4`: **128 passed, 1 skipped in 1.51s**. This includes source-level branch effect classification for record lookups, calculations, bulk writes and EXIT(value), plus selected/nested branch certainty. The skipped test is the opt-in full Datascrip ZIP test. No NAV runtime was executed.


**Implementation update (2026-11-27 — cross-procedure business-flow inventory):** `nav-intel trace --analyze-conditions` now returns `business_flow`, one evidence bundle per reachable procedure: graph call path, direct table usage, source resolution, and a source-level effect inventory. The inventory preserves all IF/ELSE and CASE branch predicates instead of assuming a branch executed. Process summary adds effect counts. New tests cover IF branches, CASE arms/default, and unconditional procedure effects. CI validation passed: GitHub Actions run #46016359498 reported 132 passed, 1 skipped. The skipped test is the opt-in full Datascrip ZIP integration test.


**Validation (2026-11-27 — cross-procedure business-flow trace):** GitHub Actions [run #46016359498](https://github.com/ayabenz/nav2015-agent/actions/runs/46016359498) passed on commit `c355ac31ded5f609841cf16ed431209f4256c47a`: **132 passed, 1 skipped in 0.98s**. This includes an integration fixture proving that a reachable callee's call path, table usage, both IF branches, and unconditional procedure effects are assembled in `business_flow`. The skipped test is the opt-in full Datascrip ZIP trace. This validates the synthetic integration fixture, not the live Datascrip NAV environment.

**Implementation update (2026-11-27 — business-process report generator):** Added `nav-intel document` to run the dependency-graph trace and write paired Markdown and JSON artifacts. Markdown documents call paths, source resolution, direct/aggregate table usage, branch effects with source references, unresolved call targets, and evidence limitations. JSON preserves the complete trace for agent ingestion. Added tests for report content, paired output files, and safe filenames. GitHub Actions [run #46016877573](https://github.com/ayabenz/nav2015-agent/actions/runs/46016877573) passed on commit `f82d28d98e1726be1c8edc14ea70b2f590d6c453`: **135 passed, 1 skipped in 1.00s**. The skipped test is the opt-in full Datascrip ZIP integration test; no NAV runtime was executed.


**Implementation update (2026-11-27 — custom/standard process boundary mapping):** Each `business_flow` entry now retains its object-origin classification. Trace also emits `origin_transitions` for discovered procedure CALL edges crossing origin classes (for example CUSTOM → STANDARD_UNCHANGED). The Markdown generator includes a dedicated boundary section to highlight where company customizations enter standard NAV and vice versa. These are graph relationships, not runtime execution claims.

**Validation (2026-11-27 — custom/standard process boundaries):** GitHub Actions [run #46017163658](https://github.com/ayabenz/nav2015-agent/actions/runs/46017163658) passed on commit `d5bf0b352361776641cff254bcab694dc4b4f5a0`: **136 passed, 1 skipped in 1.62s**. The skipped test remains the opt-in full Datascrip ZIP integration test. The tests validate synthetic graph fixtures and report rendering, not live NAV runtime behavior.


**Implementation update (2026-11-27 — automatic process entry-point discovery):** Added `nav-intel discover` and a deterministic candidate-ranking module. It inventories Page, Report, XMLport, and Codeunit objects, prioritizes CUSTOM/MODIFIED_STANDARD objects, and ranks by indexed graph connectivity and procedure count. Unchanged standard objects are excluded by default and can be included explicitly. Results are labeled `heuristic_candidate`; no candidate is asserted to be a confirmed business process or runtime entry point. Unit tests cover ranking, standard-object filtering, inclusion override, and limit validation. CI validation pending.


### Phase 2.6 — Automatic business-process discovery and mapping

- [x] Rank candidate entry objects from Page, Report, XMLport and Codeunit metadata plus graph connectivity.
- [x] Group candidate entry objects using pairwise Jaccard similarity of Table-usage sets aggregated across bounded CALL-reachable procedures; retain call paths, contributing procedure evidence, unresolved targets and explicit heuristic semantics.
- [ ] [x] Extend each candidate's Table footprint through bounded, CALL-only reachable procedure/object traversal, retaining call paths and unresolved edge targets.
- [ ] Distinguish UI entry points, scheduled/integration entry points and internal helpers using trigger/action/job-queue evidence.
- [ ] Generate process maps with candidate roots, reachable procedures, Tables, source references, branch effects and unresolved edges.
- [ ] Evaluate clustering against manually audited Datascrip process examples; tune thresholds only from evidence.

**Current boundary:** direct Table overlap is a prioritization heuristic. It is not yet transitive process mapping and must not be presented as a complete business-process inventory.


### Phase 2.7 — Automated full business-process inventory

- [x] Orchestrate ranked entry-point discovery and transitive CALL/Table mapping.
- [x] Generate an inventory summary in Markdown and JSON.
- [x] Generate individual Markdown/JSON source-trace reports for each resolvable candidate.
- [x] Generate heuristic cluster summaries with pairwise shared-Table evidence.
- [x] Continue when individual source traces are missing or ambiguous; record per-candidate status.
- [ ] Run against the complete Datascrip TXT export and review coverage, duration, source-resolution rate and duplicate/ambiguous exports.
- [ ] Audit candidate clusters with business owners and label validated business-process boundaries.
- [ ] Add explicit UI action, job queue, XMLport and integration entry-point evidence beyond CALL-only traversal.

**Evidence boundary:** inventory generation is implemented as a static analysis pipeline. It is not a runtime execution monitor and does not certify business-process completeness.


### Phase 2.8 — Evidence-backed process domain hints

- [x] Add lexical domain hints using candidate object identity, reachable procedure names and CALL-reachable Table names.
- [x] Rank multiple domain hints and retain source-category/term evidence for audit.
- [x] Return unclassified when no domain vocabulary is found and ambiguous when top domains tie.
- [x] Mark classification as heuristic, not validated business-process identity or runtime evidence.
- [ ] Validate domain vocabulary against Datascrip-specific naming conventions and manually reviewed process examples.
- [ ] Add structural/behavioral features (entry action, posting calls, write profile, integration boundary) before increasing confidence.

- [x] Add a separate operational-role hint from CamelCase-aware posting verbs and indexed Table READ/WRITE usage (posting/transaction, data exchange, setup/configuration, inquiry, data maintenance, undetermined).
- [x] Keep domain classification and operational-role evidence separately inspectable in inventory JSON; expose both hints in Markdown.
- [ ] Validate role vocabulary against representative Datascrip posting, inquiry, integration and setup objects.

### Phase 2.9 — Procedure-level entry-point mapping

- [x] Extract individual Page Action `OnAction` bodies with Action IDs and absolute source line ranges.
- [x] Extract supported object trigger bodies from the C/AL CODE section.
- [x] Emit `entrypoint_bodies.json` automatically during `nav-intel inventory`.
- [x] Preserve explicit non-runtime semantics for every extracted body.
- [ ] Resolve each extracted body's local procedure calls and typed Record / Codeunit / Page / Report / XMLport calls into exact source-level targets.
- [ ] Add per-entry synthetic roots or graph nodes and traverse CALL edges independently for each Action/trigger.
- [ ] Extend trigger coverage to DataItem and field-level triggers where the export format requires distinct ownership.
- [ ] Add Event Subscriber and Job Queue configuration evidence as separate entry-point families.
- [ ] Validate extraction against representative full Datascrip TXT exports and run the complete CI suite.

**Current boundary:** extraction is implemented, but exact per-Action call trees are not yet implemented. The existing object-level entry-point trace must not be presented as an individual Action's call tree. No test or CI pass is claimed for this change set.

### Phase 2.10 — Per-entry-point CALL mapping

- [x] Match individual entry bodies to same-object procedure identifiers as independent graph roots.
- [x] Resolve explicit numeric or uniquely named `CODEUNIT.RUN`, `REPORT.RUN`, `PAGE.RUN`, and `XMLPORT.RUN` object references.
- [x] Traverse existing CALL edges from resolved procedure roots with bounded depth/node limits and per-entry call paths.
- [x] Emit `entrypoint_call_mapping.json` during automatic inventory generation.
- [x] Preserve explicit non-runtime and non-execution-order semantics.
- [ ] Resolve typed variable method calls using source VAR declarations and graph object/procedure metadata.
- [ ] Resolve direct calls with parameter/receiver typing and distinguish same-name local symbols from actual invocations.
- [ ] Add procedure-level roots for individual Table field triggers, Report DataItem triggers and XMLport triggers.
- [ ] Add Event Subscriber and Job Queue configuration-to-entry mapping.
- [ ] Validate against representative Datascrip source exports and run the complete CI suite.

**Current boundary:** only local procedure identifier matches and explicit RUN object references are mapped. Object RUN targets are not expanded into object-wide procedure lists because that would overstate per-entry reachability. No runtime execution or call ordering is inferred.
\n

### Phase 2.11 — Extended source entry-point mapping

- [x] Resolve typed object-variable method calls when receiver type, object ID and target procedure are uniquely available in source and graph metadata.
- [x] Inventory explicit RUN expressions and preserve unresolved dynamic target expressions rather than guessing.
- [x] Extract EventSubscriber attribute declarations with publisher type/identity and event name.
- [x] Identify Job Queue Entry Table 472 and source-level Job Queue dispatcher/reference candidates.
- [x] Extract individual Table field OnValidate / OnLookup / OnDrillDown / OnAssistEdit bodies with field identity and source locations.
- [x] Integrate extended evidence into automatic inventory as `extended_entrypoints.json`.
- [x] Document evidence semantics and limitations.
- [x] Resolve typed object variables per object/procedure scope; procedure-local declarations shadow object-level declarations and literal RUN assignments are scoped to the procedure.
- [x] Resolve unambiguous numeric assignment aliases and alias chains within each procedure scope; conflicting assignments remain unresolved.
- [ ] Resolve branch-dependent assignments, computed object IDs and function-return RUN targets.
- [x] Resolve numeric and uniquely named RUN targets plus unambiguous literal numeric assignments.
- [ ] Resolve branch-dependent assignments, aliases, computed expressions and function-return RUN targets.
- [x] Map EventSubscriber declarations to matching IntegrationEvent / BusinessEvent / InternalEvent publisher declarations by object identity and event name. Static CALL-graph caller candidates are attached; proving runtime publisher invocation remains open.
- [x] Add optional JSON Job Queue Entry configuration snapshot input; map Object Type / Object ID to indexed NAV targets, retain schedule metadata and redact Parameter String content. This remains configuration evidence, not execution evidence.
- [x] Add fixture coverage for same-line and multiline Table field trigger properties, nested control-flow analysis, and source line ranges.
- [ ] Validate Table field trigger extraction against representative Datascrip Table exports, including real Datascrip export formatting and quoted field names.
- [x] Integrate field-trigger CALL paths and source IF/ELSE/CASE structure plus branch-effect inventory into per-field evidence.
- [x] Attach company-wide Table field metadata to individual field triggers; resolve qualified Record.Field and uniquely matching implicit owning-Table field references in IF/ELSE/CASE conditions, including OptionString members.
- [x] Aggregate downstream Table READ/WRITE usage from reachable procedures with contributing call paths.
- [x] Map local procedure calls and downstream Table READ/WRITE effects independently for each IF/ELSE branch and CASE arm in Table field triggers.
- [ ] Propagate assignment/filter value provenance and branch constraints through interprocedural calls.
- [x] Run full CI on current branch head: commit `918a733d5faf153a729ba36f29d7c40fcf3edb9b` — 173 passed, 1 skipped (GitHub Actions run 46333011519).

**Evidence boundary:** source-level typed calls, RUN expressions, subscriber attributes, Job Queue references and field trigger bodies are static declarations. None proves runtime invocation. Actual configured Job Queue rows require an explicitly supplied NAV snapshot; runtime invocation requires execution telemetry or equivalent evidence.

<!-- AUTO-EXECUTION-SNAPSHOT:START -->
## Automated execution snapshot

- Snapshot branch: datascrip.
- Current source HEAD: 7447d12e07ad ([commit](https://github.com/ayabenz/nav2015-agent/commit/7447d12e07ad51f9d0ebeb937a5df985973e91e6)).
- Runner execution ID: 47526522492.
- Legacy sequential batch checkpoint: SUPERSEDED by Hardened Inventory run #47139467286; 785 candidates; next offset 0; batch size 10; source 479e97137e2f.
- The table reports the latest GitHub Actions run for each workflow; a successful run is not proof of NAV runtime execution.

| Workflow | Latest status | Run | Tested commit |
|---|---|---|---|
| Python tests | completed / success | [#1248](https://github.com/ayabenz/nav2015-agent/actions/runs/47526417016) | 80c4d5c0c505 |
| Extended entry-point validation | completed / success | [#137](https://github.com/ayabenz/nav2015-agent/actions/runs/47520616219) | 73541bc9194e |
| Global Business Process Analysis | completed / success | [#24](https://github.com/ayabenz/nav2015-agent/actions/runs/47491638448) | 479e97137e2f |
| Hardened Candidate-Level Business Process Inventory | completed / success | [#51](https://github.com/ayabenz/nav2015-agent/actions/runs/47519055025) | 811aae592643 |
| Autonomous runner | completed / success | [#1121](https://github.com/ayabenz/nav2015-agent/actions/runs/47520995719) | 5f264a24fd45 |
| OpenCode auto-repair | completed / cancelled | [#93](https://github.com/ayabenz/nav2015-agent/actions/runs/46688894170) | bf41cb4dbe0d |

- Runtime boundary: real NAV Server/SQL/database-dependent validation remains BLOCKED until the matching isolated NAV 2015 environment and test data are available.
- Branch policy: project work remains on datascrip; do not merge to main until source-only completion criteria and inventory reconciliation are satisfied.
<!-- AUTO-EXECUTION-SNAPSHOT:END -->

## Automatic documentation synchronization — 2026-12-01

- Added a dedicated `sync-project-docs` job to `.github/workflows/autonomous-project-runner.yml`.
- The job runs even when orchestration fails, reads the current `datascrip` HEAD, latest GitHub Actions runs, and the global Business Process Inventory batch manifest.
- It maintains a single replaceable execution snapshot in `ROADMAP_TRACKER.md`, `EXECUTION_STATUS.md`, and `HANDOFF.md`; repeated runs replace the marked section instead of appending duplicate history.
- The snapshot records workflow status/run links/tested commit, inventory completion state, source HEAD, runtime blockers, and the no-merge-before-completion branch policy.
- Documentation-only commits do not trigger the source validation pipeline because the runner compares relevant source paths and the push trigger is restricted to its own workflow file.
- The runner workflow is synchronized on `datascrip` and `main`; project source changes remain on `datascrip`.
- Configuration is committed. First end-to-end execution of the new documentation-sync job is pending verification; do not claim the generated snapshot is operational until its job succeeds.

## Extended validation duplicate-dispatch fix — 2026-12-01

- Added persistent source fingerprint checkpoint at `.github/state/extended-validation.json`.
- Successful validation for an unchanged relevant-source fingerprint is skipped; an active run is awaited; a failed fingerprint is paused rather than blindly redispatched.
- A changed relevant-source fingerprint permits a new validation run. Documentation/report-only commits do not change the fingerprint.
- The autonomous runner workflow is synchronized between `datascrip` and `main` (infrastructure only; no project source merge).
- Implementation commit on `datascrip`: `22dab9dca0018af6926d0b26ab0ac3c6a0db4dd0`.
- Main workflow mirror commit: `745c46b08f136f404bfcb66ce8f7864f15e65038`.
- First end-to-end GitHub Actions execution of the new checkpoint logic is still pending; do not mark the fix operational until that run is successful.

## Fingerprint dispatch-path hardening — 2026-12-01

- Follow-up review found two remaining duplicate-dispatch paths: the NAV Agent Tests completion handler used commit comparison instead of the persistent fingerprint, and the validation completion handler could redispatch when `compareCommits` returned `too_large` despite identical relevant source.
- Both paths now use the persistent validation fingerprint as the authoritative freshness check. A matching successful checkpoint skips validation; a matching failed checkpoint pauses automatic redispatch; an active validation run is awaited.
- `compareCommits` is no longer used to decide freshness after matching fingerprints, avoiding duplicate scans caused solely by oversized commit comparisons.
- Updated `datascrip` workflow commit: `13839589a12a08e1324ad3ec6c4f0980575c89df`.
- Synchronized default-branch workflow commit: `0ab0eb29323d3637bb895f038f9ac499ea5dd5e5`.
- Workflow content SHA on both branches: `bc3809cdac438f95a861919fd19ab4decec0cac8`.
- First end-to-end run using these guards remains unverified. The checkpoint file will be created only after a validation workflow completion is processed by the runner.

## Inventory offset-resume correction — 2026-12-01

- Audit of runner job `46552596110` logs confirmed the previous orchestrator stopped because an Extended Entry-point Validation run was active; the documentation synchronization job completed successfully.
- Found a separate chaining defect: after validation success, the runner dispatched Business Process Inventory without `offset`/`limit`, which could restart offset 0 and overwrite/repeat the first batch instead of continuing from the manifest.
- Corrected validation-to-inventory handoff to read `batch_state.json`, resume at `next_offset` with the persisted `batch_size`, stop on blocked state, and skip dispatch when global inventory is complete.
- `datascrip` workflow commit: `43f38f9dc6aec7a8e5234e08d07a1bb3a8c87058`.
- `main` infrastructure mirror commit: `d102155937ec6f5f68b2575d3cd2cc41f092942e`.
- Workflow content SHA on both branches: `a55ef715beacd827c7dda163d5b9ba8da8b10809`.
- Last confirmed global inventory manifest remains 10/785 candidate traces (offset 0 complete, next offset 10); the next batch has not yet been confirmed as started.
- End-to-end execution of the updated fingerprint and offset-resume logic remains pending.


## Continuous pipeline chaining repair — 2026-12-01

- Root cause: the pipeline relied on `workflow_run` events to advance stages. Runs dispatched by a workflow using `GITHUB_TOKEN` do not reliably generate downstream workflow events, so a successful test or inventory run could finish without starting its successor. The 15-minute scheduled runner was also not observed executing in the current run history.
- Replaced the critical path with explicit `workflow_dispatch` calls authenticated by each workflow's `GITHUB_TOKEN`:
  - NAV Agent Tests dispatches Extended Entry-point Validation only after a successful test suite and checks for an already-active validation run first.
  - Extended Validation reads the latest remote `batch_state.json`, refuses blocked/complete states, checks for an active inventory run, and dispatches the exact persisted `next_offset` and `batch_size`.
  - Each successful Inventory batch publishes its checkpoint, verifies that the offset advanced, then dispatches the next batch itself. This does not depend on the runner's `workflow_run` listener or cron schedule.
- Added explicit OpenCode failure-repair dispatch steps to Tests, Extended Validation, and Inventory. Failures invoke the existing `opencode-auto-repair.yml` workflow with the run ID and a task to diagnose, test, and repair without merging to `main`.
- Added duplicate-validation protection to the test-to-validation handoff. Inventory uses a single concurrency group with `cancel-in-progress: false`, preserving sequential batches.
- Workflow files were mirrored and verified byte-identical on `main` and `datascrip`:
  - `python-tests.yml`: blob `734bb171aa1621ffe7ce0696b26061892775cfa3`
  - `nav-extended-entrypoint-validation.yml`: blob `ee087a4e64fbb9b139065a603d73b07fc714512e`
  - `datascrip-inventory.yml`: blob `98f1eb57cc1ab3a7344331659aff0fa290250ca3`
- First live verification: NAV Agent Tests run [46580490954](https://github.com/ayabenz/nav2015-agent/actions/runs/46580490954) passed and its explicit dispatch successfully started Extended Validation run [46580549234](https://github.com/ayabenz/nav2015-agent/actions/runs/46580549234). A second test run [46580769410](https://github.com/ayabenz/nav2015-agent/actions/runs/46580769410) also passed; its duplicate validation dispatch is queued as run [46580832630](https://github.com/ayabenz/nav2015-agent/actions/runs/46580832630). A subsequent guard was added and is being verified by test run [46580909597](https://github.com/ayabenz/nav2015-agent/actions/runs/46580909597).
- At this checkpoint, the global inventory manifest is still 10/785, with `next_offset=10`. The new inventory self-chaining has not yet been confirmed end-to-end; do not mark the full inventory complete until the manifest reaches `complete=true` and all batch offsets reconcile.
- Runtime NAV execution remains externally blocked pending a matching isolated NAV 2015 environment. Static CI and inventory traces are not runtime execution evidence.
- Project source and reports remain on `datascrip`; `main` receives only mirrored workflow infrastructure. Do not merge project work before source-only completion and inventory reconciliation.


## Incremental Analysis Workstream — 2026-12-01

- [x] Add source-file SHA-256 cache and parser-version compatibility guard to ingestion.
- [x] Make incremental mode the default CLI behavior; expose explicit `--mode full`.
- [x] Reuse parsed objects for unchanged source files.
- [x] Detect added, changed, removed and unchanged object identities; preserve content-addressed snapshots.
- [x] Add regression tests for cache reuse, deltas and full reparse.
- [x] Add GitHub Actions workflow for export changes: ingestion → tests → symbol index → semantic diff → audit → dependency graph; upload evidence artifact.
- [x] Document cache boundaries and rebuild policy.
- [ ] Extend cache granularity inside ZIP archives so a changed member does not require reparsing every member.
- [ ] Make symbol and dependency SQLite updates object-level incremental rather than full deterministic rebuilds.
- [ ] Compute transitive affected-object/process set and selectively refresh only impacted business-process traces.
- [ ] Add baseline identity/version tracking and explicit baseline migration/reconciliation behavior.

**Current limitation:** incremental ingestion is implemented and tested. Downstream symbol index, semantic diff, audit and dependency graph are currently rebuilt in full by the automated workflow. Therefore the entire analysis chain is not yet object-level incremental. See [docs/INCREMENTAL_ANALYSIS.md](./docs/INCREMENTAL_ANALYSIS.md).


### Incremental pipeline verification update — 2026-12-01

- Parser version is now **0.3.1**. ZIP parsing preserves an object-level SHA-256 and stores the containing TXT member hash separately, so edits to one object do not falsely mark every object in the same ZIP member as changed.
- Latest test run [46585527467](https://github.com/ayabenz/nav2015-agent/actions/runs/46585527467): **248 passed, 1 skipped**.
- First end-to-end incremental-analysis workflow run [46584818939](https://github.com/ayabenz/nav2015-agent/actions/runs/46584818939) completed successfully: regression tests, ingestion, symbol index, semantic diff, source audit, dependency graph, delta summary and evidence artifact all passed. Artifact: `nav-incremental-analysis-46584818939`.
- Persistent GitHub Actions cache restore/save was added after that first successful run. A subsequent cache-enabled workflow run is being exercised; do not claim cross-run cache reuse verified until the cache-save step succeeds and a later run demonstrates reuse.
- Full downstream rebuild remains intentional in this first increment: symbol index, semantic diff, audit and dependency graph are refreshed completely. Object-level incremental updates and selective business-process trace refresh remain open.


### Parallel inventory performance — 2026-12-01

- [x] Remove redundant company-wide source/entrypoint scans from each parallel candidate batch; candidate-only mode is opt-in and full inventory mode retains global analysis.
- [x] Record per-candidate processing duration and trace status in progress and inventory JSON.
- [x] Add worker preflight compilation and CLI-option validation.
- [ ] Verify the optimized workflow on a new run created from `datascrip` HEAD `0e9ebfe2`; current run `46613844912` uses the older pinned revision `f55fda42` and cannot be changed in place.
- Official inventory coverage remains 50/785 until validated batch artifacts are aggregated into `batch_state.json`.


### Performance repair verification addendum
- Full Python suite passed after candidate-only mode and timing changes: **249 passed, 1 skipped**, GitHub Actions run [46614888030](https://github.com/ayabenz/nav2015-agent/actions/runs/46614888030), tested commit `6a8a910b`.
- Workflow guard was subsequently adjusted to allow only the two execution-optimization files (`business_inventory.py`, `intelligence.py`) while keeping all other `src/nav_ai` changes blocked against the existing manifest baseline. Workflow indentation was corrected in commit `496a053c`.
- Remaining verification: the next parallel run must pass worker preflight (`compileall` + CLI flag check) and complete a candidate batch. Existing run `46613844912` is pinned to `f55fda42` and still uses the pre-optimization implementation.

## 2026-12-01 — Reusable Global Analysis architecture

- Implemented the target pipeline on `datascrip`: Global Analysis is fingerprinted from the Datascrip archive, dependency graph, analyzer modules, project dependencies, workflow configuration, and analysis limits.
- Global Analysis now builds the full ranked candidate catalog, source entrypoint/body indexes, extended triggers, invocation graph/coverage, entrypoint traces, and shared CALL adjacency/procedure index once. It uploads an immutable GitHub Actions artifact named `nav-datascrip-global-{fingerprint}` with a manifest and per-file SHA-256 checksums.
- Parallel workers must download that artifact, verify its fingerprint/checksums and Datascrip archive blob SHA, then load the cached candidate catalog and CALL index. Candidate-only mode now fails closed if the artifact or expected fingerprint is missing; it no longer silently substitutes empty global-analysis data.
- Aggregator validates the worker fingerprint and candidate coverage before advancing `batch_state.json`. Autonomous Runner now checks the fingerprint and reuses a successful artifact; it dispatches Global Analysis only when no valid artifact exists for the current fingerprint.
- Control-plane workflows (`autonomous-project-runner.yml`, `datascrip-global-analysis.yml`, `datascrip-inventory-parallel.yml`) were synchronized to `main` so GitHub `workflow_run` and `workflow_dispatch` events can operate. No application source code was merged to `main`.
- Validation: `NAV Agent Tests` run [46692335212](https://github.com/ayabenz/nav2015-agent/actions/runs/46692335212) passed. Extended Entry-point Validation run [46691399941](https://github.com/ayabenz/nav2015-agent/actions/runs/46691399941) was still in progress at this update. Global Analysis and the new parallel worker pipeline have not yet completed an end-to-end run; do not mark inventory complete until the manifest and artifacts are validated.
- Legacy checkpoint migration is implemented: the prior 50/785 candidates are preserved only when the old commit exists, candidate/source/graph/trace modules and configuration are unchanged, the reviewed orchestration-only code hashes match, candidate count/batch size match, and prior offsets are contiguous. Otherwise the inventory safely restarts at offset 0. This avoids discarding the known-good 50 candidates while preventing incompatible results from being mixed.
- Execution update 16:54: validation run `46694362864` completed with a workflow-level failure after its evidence upload because the legacy post-validation step attempted to dispatch disabled `datascrip-inventory.yml` (validation/audit steps themselves succeeded). That legacy dispatch and disabled OpenCode repair dispatch were removed; replacement validation run `46696732483` is now in progress.

## Latest pipeline handoff update — 2026-12-01 22:08 UTC
- Root cause of the stalled handoff: the validation workflow's previous final step only printed an echo message; it did not actually dispatch Autonomous Runner. Downstream progression also relied on `workflow_run`, which is not a safe sole trigger for workflows dispatched by a token.
- Fixed all three successful-stage handoffs to explicitly call `workflow_dispatch` for `autonomous-project-runner.yml` on `main`: Extended Validation, Global Analysis, and successful Parallel Inventory aggregation. Added `actions: write` permission to Global Analysis. Changes are present on `datascrip` and synchronized to `main`.
- Current Global Analysis run: [46756249189](https://github.com/ayabenz/nav2015-agent/actions/runs/46756249189), in progress, analyzing immutable source commit `517aca657ca2a63154a2503117e2be1f6893a783`. Its fingerprint and archive preflight passed; company-wide analysis is running.
- Current validation rerun: [46756405313](https://github.com/ayabenz/nav2015-agent/actions/runs/46756405313), in progress. Focused tests and Codeunit 9180 audit passed; full source archive validation is running. This rerun includes the new explicit runner handoff.
- Autonomous Runner [46756388178](https://github.com/ayabenz/nav2015-agent/actions/runs/46756388178) completed successfully after detecting the active validation run. It will not start duplicate validation or Global Analysis while those runs are active.
- Official inventory manifest remains 50/785 (6.37%); no new candidate batch has been aggregated. Preserve this as the official progress until the aggregator commits and validates new offsets.
- Note: Global Analysis run 46756249189 was dispatched before the new explicit completion-handoff step was added, so after it completes the next runner invocation must verify its artifact and dispatch workers. The new validation run also has the explicit handoff; Autonomous Runner checks active Global Analysis before dispatching anything duplicate.

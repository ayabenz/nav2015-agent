# Incremental source depth tracing — execution plan
Branch: feature/incremental-source-depth-tracing
Baseline: 93a3c79ead8cdb524f4e418579155f429992b908

Goal: extend depth 2 to 5 without reprocessing visited nodes or changing semantic identity solely because execution limits change. Invalidate safely when source or analyzer semantics change.

| ID | Stage | Depends on | Acceptance criteria |
|---|---|---|---|
| A | Fingerprint and BFS checkpoint | — | Stable identity across limits; incompatible checkpoint rejected; focused CI passes |
| B | Source impact and provenance | A | Changed dependencies rejected; unchanged static dependencies reusable only with complete proof; focused CI passes |
| C | Worker/planner/aggregation contracts | A,B | Actual limits forwarded, checkpoint metadata persisted, duplicate ZIPs excluded; focused CI passes |
| D | Controlled integration | A–C | Depth 2→5 resume equals fresh depth 5; node budget resume; changed/unchanged source cases; actual checkpoint reuse verified |
| E | Hardened workflow validation | D | Baseline and extension runs succeed; artifact provenance, registry and no duplicate results verified; no unnecessary upstream rebuild |
| F | Final review and merge | E | All acceptance criteria verified; no unresolved critical issues; merge to datascrip only after gates pass |

Execution rules: focused tests first; retain valid artifacts; never delete production caches for routine tests; record actual CI results and checkpoint after each stage. Fail closed on incomplete coverage, unresolved calls, source member additions/deletions or semantic mismatch. Static CALL coverage is not proof of dynamic/implicit calls. Existing detailed history: docs/INCREMENTAL_SOURCE_DEPTH_TRACING_PLAN.md.

## Mandatory targeted validation gate
Before any full Hardened run, execute a fixed subset of five catalog candidates: Page 50165, Page 133, Report 50136, Report 50062, XMLport 50098. First verify planner/worker/manifest semantic identity at depth 2; then extend the same subset to depth 5 and require actual resume for eligible call-graph checkpoints, fresh-result equivalence, and unchanged fingerprints. Repeat depth 5 to verify zero unnecessary tracing. Test node-budget extension and selective source invalidation on controlled fixtures. Expand to a 25-candidate integration distributed across up to six parallel workers only after subset gates pass; full 785-candidate integration only after shard gate passes. Preserve unrelated registry entries and artifacts. Never interpret workflow success alone as incremental success. Record run IDs, actual reuse counts and failures before advancing.

- Worker allocation: fill up to six parallel slots first, balance candidate counts across matrix jobs, retain max 25 candidates per job and 256 matrix job limit. For 12 candidates use six jobs of two; for five use five jobs of one. Implementation 67d9a4da, regression tests e400b11d; verification pending.

- Actual depth 5→6 resume 48211553258, repeat zero-work 48212626259, node budget 500→1000 resume 48214580942 passed. Controlled source proof tests passed in 48214491008. Next gate: 25 selected catalog candidates, including ten previously validated candidates and fifteen additional candidates, depth5/node1000; preserve deeper results and unrelated registry. Do not modify actual NAV source solely for testing.

- Pre-final-review SCC gate: independent scripts/postprocessing/recursive_cycles.py (3155436e), tests ae93c283, pinned candidate fingerprint assertion 4ce3d600, standalone existing-artifact workflow 374541cc. No analyzer or fingerprint contract changes. Full repeat 48221956143 succeeded but 778 reusable and 7 structural candidate checkpoint metadata rejections; zero-work gate remains open. SCC validation pending.

### Pre-final-review summary optimization gate
Require cold/warm equivalence, digest-bound registry/cache reuse, actual 785-candidate zero-download benchmark, no candidate semantic fingerprint change, and fail-closed missing or mismatched artifacts. Cold and digest migration passed; warm gate pending.


## Recursive Cross-Candidate Tracing Engine and MCP Source Access

Active workstream — 2026-12-09. Target branch: datascrip. Supersedes the earlier four-phase deep-analysis proposal, not the completed incremental pipeline history.

### Architecture and invariants
- MCP → recursive orchestration → existing incremental traversal; reuse existing source resolver, dependency graph, condition/assignment/interprocedural analyzers, candidate store, checkpoint and table metadata. deep_analysis.py is a procedure evidence adapter, not a second traversal engine.
- Resolve static object dispatch with source evidence; retain unresolved dynamic/implicit dispatch explicitly. Global depth/node budget across all candidates, deterministic deduplication and cycle handling. Preserve call context and source citations.
- Separate source, existing candidate semantic, recursive engine and checkpoint identities. Budget changes must not invalidate source identity. Bind checkpoint to semantic policy and dependencies; invalidate safely when semantics/source change. Never force old fingerprints for incompatible results.
- Existing baseline: 785/785 reusable, final zero-work 48282600332, regression 48282373264 (528 passed, 2 skipped), semantic 41b40571207131ab76cbdff46b88f2da9581a474da72b023b5f866d0e749a1b9. No full retrace for adapter-only changes.
- MCP target contract: trace_process_recursive(company,target,max_depth,max_nodes,analyze_conditions,include_source,resolve_object_dispatch,reuse_checkpoint); preserve existing defaults and tools. Example Codeunit 90, depth10, nodes5000, all flags true. search_object_source and get_trace_status are new proposed tools, not yet available.
- Do not treat candidate summary reports as complete graph/checkpoint evidence; validate actual artifact coverage and digests. Static analysis is not runtime execution proof.
- Focused tests before integration; record actual results and run IDs. No unnecessary cache deletion or dispatch. Stop only at verified completion or genuine blocker; persist checkpoints.

### Stages and acceptance criteria

| ID | Stage | Acceptance criteria | Dependencies |
|---|---|---|---|
| 1 | Audit implementasi aktif | Inventaris entrypoint tracing, dispatch, checkpoint, source resolver, candidate store dan MCP; dokumentasikan gap dan kontrak existing. | Existing baseline |
| 2 | Integrasi source object resolver | Gunakan resolver existing untuk split ZIP, cache dan source bundle; bukti SHA-256 dan baris absolut; pagination, batas output, ambiguity fail closed; fixture tanpa SQLite. | 1 |
| 3 | Recursive traversal dan object dispatch | Orkestrasi traversal existing, resolve dispatch statis ke entrypoint yang terbukti, global depth/node budget, cycle detection, unresolved dynamic targets; tanpa traversal/cache duplikat. | 2 |
| 4 | Cross-candidate evidence merging | Validasi kompatibilitas source/semantic fingerprint, digest dan coverage candidate; gabungkan CALL/dispatch, kondisi, assignment, VAR effects, table metadata dengan provenance per edge; jangan klaim runtime. | 3 |
| 5 | Incremental checkpoint dan invalidation | Persist frontier, visited, edges, policy, dependency proof; depth/node bukan identitas; resume wajib jika kompatibel, selective invalidation atau fallback aman; cold/warm equivalence dan zero-work. | 4 |
| 6 | Integrasi MCP stdio dan HTTP | Perluas trace_process secara backward-compatible; trace_process_recursive, search_object_source, get_trace_status; pertahankan source/audit tools; schema validation, bounded responses, transport parity. | 5 |
| 7 | Pengujian unit dan regresi | Focused tests untuk dispatch, siklus, budget global, resume, invalidation, evidence, pagination, missing artifacts dan contract; seluruh regression suite lulus. | 2–6 |
| 8 | Pengujian source Datascrip aktual | Codeunit 90 dan 80, verifikasi source/edge nyata, perluasan depth/node, reuse checkpoint, unresolved dispatch; 785 inventory tetap kompatibel. | 7 |
| 9 | Validasi MCP end-to-end | Panggilan stdio dan HTTP pada source store nyata, autentikasi existing, status checkpoint, bukti source, bounded response, deployment readiness. | 8 |
| 10 | Final review dan merge | Semua gate lulus, audit fingerprint, tidak ada critical blocker, dokumentasi dan checkpoint lengkap; review perubahan pada datascrip (merge hanya jika branch terpisah diperlukan). | 1–9 |

Progress is counted only for verified stages. Initial state: 1/10 audit complete; source adapter partial, untested. Remaining stages pending. Existing audit must be expanded as implementation reveals gaps.


## NAV intelligent object discovery — active workstream (datascrip)

Prerequisite: recursive tracing stages 9 and 10 passed; authenticated MCP smoke 48326281075 and NAV tests 48326280933 succeeded. Preserve existing candidate fingerprint and 785-candidate inventory.

1. Universal Object Resolver: canonical identities, exact names, object/procedure lookup, ambiguity fail-closed; indexed queries only.
2. NAV Terminology Resolver: punctuation/case normalization, NAV abbreviations (Gen., Jnl., Whse., Purch.), contextual business aliases, deterministic scoring.
3. Source-Driven Business Discovery Engine: discover unknown custom objects through symbol index, source behavior and dependency graph; return ranked candidates with source provenance and avoid unsupported conclusions.
4. MCP integration: accept natural names in existing target tools without breaking canonical callers; provide structured ambiguity/not-found diagnostics; focused and regression tests.
5. Production validation: authenticated remote smoke and real Datascrip source evidence; final fingerprint/inventory audit.

Acceptance: `Sales Post` resolves `Sales-Post`; `General Journal` yields context-sensitive candidates rather than arbitrary `Gen. Journal Line`; unknown custom names are discoverable through indexed evidence; no candidate retracing caused by search-only changes.


### Detailed execution status — intelligent discovery

Status legend: VERIFIED = acceptance tests passed; IMPLEMENTED_UNVERIFIED = code exists but not yet validated; PENDING = not implemented. Progress counts VERIFIED only.

| Stage | Subtask | Acceptance | Initial status |
|---|---|---|---|
| 1 — Universal Object Resolver | 1.1 Audit kontrak target dan indeks aktif | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 1 — Universal Object Resolver | 1.2 Canonical ID tetap kompatibel | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 1 — Universal Object Resolver | 1.3 Pencarian nama object dari SQLite | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 1 — Universal Object Resolver | 1.4 Pencarian procedure custom | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 1 — Universal Object Resolver | 1.5 Penanganan ambiguity fail-closed | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 1 — Universal Object Resolver | 1.6 Focused tests pada source nyata | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.1 Normalisasi case, spasi, tanda baca | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.2 Ekspansi singkatan NAV | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.3 Alias bisnis dan istilah custom | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.4 Token/fuzzy matching terkendali | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.5 Ranking berdasarkan konteks object/intent | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.6 Deteksi ambiguitas alias | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 2 — NAV Terminology Resolver | 2.7 Regression standard dan custom | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.1 Audit symbol, graph dan source evidence | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.2 Indeks perilaku procedure/trigger | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.3 Pencarian entry point proses bisnis | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.4 Relasi antar-object berbasis graph | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.5 Peringkat kandidat dan provenance | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.6 Recovery nama object custom tak dikenal | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.7 Incremental discovery index dan invalidation | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 3 — Source-Driven Business Discovery Engine | 3.8 Tool discover_business_process | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 4 — MCP integration and compatibility tests | 4.1 Integrasi resolver ke target tools | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 4 — MCP integration and compatibility tests | 4.2 Schema dan structured ambiguity errors | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 4 — MCP integration and compatibility tests | 4.3 Integrasi recursive tracing | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 4 — MCP integration and compatibility tests | 4.4 Unit dan integration tests | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 4 — MCP integration and compatibility tests | 4.5 Regression stdio/HTTP dan backward compatibility | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 5 — Production smoke and final audit | 5.1 Uji Datascrip real source | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 5 — Production smoke and final audit | 5.2 Validasi fingerprint dan 785 kandidat | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 5 — Production smoke and final audit | 5.3 Authenticated production smoke | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 5 — Production smoke and final audit | 5.4 Audit log, plan, state, dokumentasi | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |
| 5 — Production smoke and final audit | 5.5 Final acceptance dan penutupan | Functional evidence + focused test; preserve baseline compatibility | VERIFIED |

Stage gates: 1→2→3→4→5 (overlapping implementation allowed; completion requires tests). Record actual commit SHA, CI run ID, acceptance result, and next action per subtask in EXECUTION_STATE.json. Log each failure/fix in EXECUTION_LOG.md.


### NAV Intelligent Object Discovery — final acceptance (2026-12-10)
- All 31 subtasks verified against repository code, focused CI, full MCP regression, and authenticated production smoke.
- Real Datascrip source ZIP and source-backed discovery: focused CI 48415667283, 19 passed.
- Tracked candidate manifest: exactly 785 distinct completed candidates, consistent global/analysis fingerprints, unchanged source Git SHA; integrity test `tests/test_discovery_stage5.py`.
- MCP stdio/HTTP and recursive compatibility: 48339945063 SUCCESS; NAV Agent Tests 48339940688 SUCCESS (607 passed, 3 skipped).
- Authenticated Railway MCP: smoke workflow 48415390434 attempt 2 SUCCESS (critical 4 passed, full 23 checks passed, 0 failed; 22 tools registered).
- Analyzer/source fingerprint inputs and candidate artifacts untouched; this workstream uses existing read-only search and dependency graph indexes.


## Stage 6 — Real-World Business Analysis Validation (verified 8/8)
Scope: read-only, source-backed validation of real NAV 2015 Datascrip business analysis; preserve all 785 candidates and existing fingerprints.

| ID | Acceptance criterion | Verification |
|---|---|---|
| 6.1 | Natural-language queries return evidence-backed matches | Deterministic aliases + real Datascrip sample queries |
| 6.2 | Object/procedure/trigger and source evidence are correct | Indexed source paths and line checks |
| 6.3 | Recursive tracing resolves cross-object paths | Bounded graph traversal and checkpoint tests |
| 6.4 | Graph edges and table operations agree with source evidence | Read-only depgraph assertions |
| 6.5 | Unknown custom Datascrip object can be discovered without hardcoding | Real custom source index queries |
| 6.6 | Ranking is relevant and false positives are rejected | Ambiguity/negative query acceptance |
| 6.7 | Repeated queries reuse indexes and do not mutate caches | Determinism, mtime and performance guards |
| 6.8 | Authenticated production analysis is auditable | MCP smoke, trace provenance and CI final audit |

Acceptance: VERIFIED 8/8. Focused 48419815539 SUCCESS; full 48419815592 SUCCESS (612 passed, 4 skipped); recursive 48339945063 SUCCESS; authenticated production 48421129705 attempt 2 SUCCESS (22 tools, 23 checks, 0 failed, source evidence for Codeunit 12). No analyzer fingerprint changes, no candidate retracing.


## Stage 7 — Intelligent Business Process Analysis Engine (VERIFIED 8/8)
Goal: analyze bounded, source-backed NAV process paths and indexed table operations without pretending static CALL references represent runtime execution.

| Gate | Acceptance criterion |
|---|---|
| 7.1 | Explicit static-evidence contract, bounded parameters, runtime_executed=false |
| 7.2 | Deterministic multi-hop CALL traversal with depth/node budgets |
| 7.3 | Table READ/WRITE attribution and source file/line provenance |
| 7.4 | Cycle safety, missing graph partial status, negative query handling |
| 7.5 | MCP tool registration, schema validation, transport parity |
| 7.6 | Focused synthetic and real Datascrip source validation |
| 7.7 | Full regression and authenticated production smoke |
| 7.8 | Integrity audit of fingerprints and 785 candidates; close state/log |

Do not change analyzer fingerprints, candidate registry, or run candidate tracing for this workstream.

### Stage 7 acceptance checklist — verified 2026-12-10
- [x] 7.1 Static evidence contract, bounds and runtime_executed=false (48423888941).
- [x] 7.2 Deterministic CALL traversal (48423888941).
- [x] 7.3 Table usage and source provenance (48423888941).
- [x] 7.4 Cycle/ambiguity/incomplete-index handling (48423888941).
- [x] 7.5 MCP stdio/HTTP tool registration and contract tests (48470493405, 113 focused passed).
- [x] 7.6 Real Datascrip Sales-Post and Whse.-Post Shipment static analysis with source evidence (authenticated production 48471788537, 3/3 Stage7 checks).
- [x] 7.7 Full regression and production smoke (NAV Agent Tests 48471788530: 737 passed, 2 skipped; authenticated 48471788537: critical 4/4, all tools 24/24, Stage7 3/3, Stage9 12/12).
- [x] 7.8 Fingerprint/candidate integrity and execution checkpoint: NAV Agent Tests explicitly skipped downstream analysis because NAV analysis inputs were unchanged; 785 candidate baseline preserved; no candidate retracing.

Evidence is static source/index analysis, not actual NAV runtime transaction execution.



## Consolidated Master Acceptance Plan — DATASCRIP MCP Resolver (69 tasks, 11 stages)

Source: user-provided `EXECUTION_PLAN_DATASCRIP_MCP_RESOLVER.txt` v1.0 (2026-12-10). This is an **additive acceptance overlay**, not a renumbering or invalidation of previously verified workstreams. Original Stage 7 Intelligent Business Process Analysis Engine is independently VERIFIED (8/8) with production evidence. All 69 master tasks are initially `needs_evidence_review` or `gap_pending` until independently mapped to code, tests and production evidence. Do not interpret prior stage numbers as matching this document.

### Master stage 1 — Contract, source and baseline audit (5/5 VERIFIED)
- [x] M1.1 Inventory every MCP target/object/procedure/business query tool, schemas and entry points.
- [x] M1.2 Verify source ZIP layout, search/symbol index, dependency graph, inventory and production readiness.
- [x] M1.3 Audit canonical validation, ToolContractError and MCP JSON-RPC propagation.
- [x] M1.4 Document compatibility, envelopes, error codes, auth and deployment contracts.
- [x] M1.5 Reproduce Sales-Post failures and capture 785-candidate fingerprints/checkpoint baseline.
Acceptance: documented call graph and reproducible focused tests, without data/fingerprint mutation.
Evidence: docs/datascrip-mcp-stage1-contract.md; tests/test_agent_contract.py, tests/test_mcp_server.py, tests/test_mcp_http.py; NAV Agent Tests 48425512360 SUCCESS (626 passed, 2 skipped, 334.13s); candidate manifest/summary 785/785, fingerprint identity preserved. All M1.1–M1.5 VERIFIED.

### Master stage 2 — Universal Object Resolver (6/6 VERIFIED)
- [x] M2.1 Resolve existing canonical object IDs.
- [x] M2.2 Resolve exact standard/custom names using source index.
- [x] M2.3 Distinguish object and object.procedure targets.
- [x] M2.4 Normalize case, whitespace, punctuation, dash and dot, retaining display identity.
- [x] M2.5 Return ranked source-backed candidates and explicit ambiguity.
- [x] M2.6 Test real Datascrip canonical, custom, absent and name fixtures.
Acceptance: shared deterministic source-backed resolver, no per-request ZIP scan.
Evidence: src/nav_ai/object_resolver.py; tests/test_object_resolver.py and tests/test_object_resolver_datascrip.py; focused CI 48428315441 SUCCESS (37 passed); NAV Agent Tests 48428315415 SUCCESS (630 passed, 2 skipped). Qualified procedure lookup and duplicate-symbol ambiguity safeguards verified. M2.1–M2.6 VERIFIED.

### Master stage 2A — NAV Terminology & Alias Resolution (7/7 VERIFIED)
- [x] M2A.1 Normalize punctuation, separators and token boundaries.
- [x] M2A.2 Expand curated NAV abbreviations (Gen., Jnl., Whse., Purch., etc.).
- [x] M2A.3 Track provenance, scope, version and validation for custom/source-derived/curated aliases.
- [x] M2A.4 Bounded fuzzy matching with deterministic tie-breakers and typo safeguards.
- [x] M2A.5 Rank posting/journal/UI intent using object, procedure and graph evidence.
- [x] M2A.6 Disambiguate one-to-many General Journal aliases without silent mapping.
- [x] M2A.7 Regress Sales Post, General Journal, Whse. Shipment and custom aliases.
Acceptance: source-backed normalized results or explicit ambiguity.
Evidence: src/nav_ai/object_resolver.py normalization, source-backed alias provenance, bounded fuzzy/intent and read-only graph evidence; tests/test_object_resolver.py; focused CI 48433154637 SUCCESS (44 passed); full NAV Agent Tests 48433154551 SUCCESS (637 passed, 2 skipped). M2A.1–M2A.7 VERIFIED. Graph evidence is static-only, never runtime execution; candidate inventory/fingerprints unchanged.

### Master stage 3 — Resolver Integration Across MCP Tools (5/5 VERIFIED)
- [x] M3.1 Integrate get_object_source, get_procedure_source, audit_object.
- [x] M3.2 Integrate find_callers, find_callees, analyze_impact.
- [x] M3.3 Integrate trace_process, trace_process_recursive.
- [x] M3.4 Integrate object/procedure details, conditions, table usage and all remaining target tools.
- [x] M3.5 Normalize resolution metadata, ambiguity/errors and canonical compatibility.
Acceptance: identical inputs resolve consistently, no generic UnexpectedToolError for ordinary unresolved names.
Evidence: docs/datascrip-mcp-stage3-resolver-integration.md; src/nav_ai/agent_contract.py and src/nav_ai/agent_tools.py; tests/test_agent_contract.py, tests/test_agent_tools.py, tests/test_mcp_server.py and tests/test_mcp_http.py; NAV Agent Tests 48435101602 SUCCESS (667 passed, 2 skipped). M3.1–M3.5 VERIFIED. Earlier focused 48434941396 failed on subsequently corrected test-only expectations; all tests green in full suite. No downstream NAV analysis workflow dispatched.

**Checklist policy:** [x] = acceptance verified with recorded evidence; [ ] = pending or not yet independently verified. Implemented code alone does not qualify as complete. Master progress is calculated from verified tasks in `EXECUTION_STATE.json`, not historical workstream status.\n\n### Master stage 4 — Intelligent Business Process Discovery (13)
- [x] M4.1 Discover WMS, posting, warehouse, sales and inventory requests.
- [x] M4.2 Fuse symbol index, candidate inventory, source references and dependency graph.
- [x] M4.3 Identify Page/Report/Codeunit/XMLport/trigger/procedure entry points with evidence.
- [x] M4.4 Rank by relevance, domain, evidence strength and intended action.
- [x] M4.5 Return canonical identity, source location, evidence and explanation.
- [x] M4.6 Expose discover_business_process through MCP.
- [x] M4.7 Discover unknown custom objects throughout actual Datascrip source.
- [x] M4.8 Index C/AL procedure/trigger behavior (posting, validation, INSERT/MODIFY, document flow, event calls).
- [x] M4.9 Discover cross-object semantic relationships from actual call/dependency edges.
- [x] M4.10 Expand business synonyms and Datascrip-specific terminology.
- [x] M4.11 Provide traceable evidence strength and explicit confidence/uncertainty.
- [x] M4.12 Behavior-first retrieval and graph expansion for opaque custom names.
- [x] M4.13 Incremental discovery-index updates, isolated fingerprints and correct source/indexer invalidation.
Acceptance: source-grounded business entrypoints without user IDs or unrelated candidate retracing.

Stage 4 checklist: **13/13 VERIFIED**. Real Datascrip source+graph+785-candidate fusion smoke 48452428412 SUCCESS; NAV Agent Tests 48452428377 SUCCESS (697 passed, 2 skipped). M4.1–M4.13 independently mapped to source, regressions and observed run evidence. No candidate retracing; static CALL edges do not prove runtime execution.nding independent acceptance: M4.2, M4.3, M4.4, M4.8, M4.10, M4.11. Source and graph smoke 48450603653 SUCCESS; focused discovery CI 48450672003 SUCCESS; custom Codeunit 50000 and negative-query smoke 48451557862 SUCCESS.\n\n### Master stage 5 — Intelligent Recursive Tracing (6)
- [x] M5.1 Resolve canonical entry point and optional procedure before tracing.
- [x] M5.2 Trace source-backed procedure and cross-object edges.
- [x] M5.3 Attach object/file, line range, source SHA and relevant snippets.
- [x] M5.4 Enforce max_depth/max_nodes/max_chars, cycles and timeouts.
- [x] M5.5 Verify valid checkpoint reuse, zero-work repetition and incremental depth/node extension.
- [x] M5.6 Verify candidate inventory, fingerprints and checkpoint compatibility.
Stage 5 checklist: **6/6 VERIFIED**. Recursive Tracing Regression 48454213642 SUCCESS: 78 focused MCP, 36 checkpoint/evidence, 586 other tests passed, 2 skipped. Candidate baseline 785 preserved without retracing; timeout in worker threads uses cooperative Python trace hooks, so native blocking calls may overrun until return.

### Master stage 6 — Structured Errors & AI Guidance (5)
- [x] M6.1 Typed INVALID_TARGET/NOT_FOUND/AMBIGUOUS_TARGET/INDEX_UNAVAILABLE errors with remediation.
- [x] M6.2 Nearest source-backed candidates on missing targets where safe.
- [x] M6.3 Ranked candidates and clarification requirements for ambiguous inputs.
- [x] M6.4 MCP schemas/descriptions guiding alias/name/business discovery before tracing.
- [x] M6.5 get_datascrip_context dataset readiness, real examples and limitations.
Acceptance: actionable structured outcomes rather than opaque errors.

### Master stage 7 — Automated Regression & Integration (6)
- [x] M7.1 Unit-test normalization, aliases, ranking and ambiguity.
- [x] M7.2 Integration-test every affected target-taking MCP tool.
- [x] M7.3 Cover canonical, names, procedures, custom, typos, aliases, ambiguous and absent inputs.
- [x] M7.4 Verify recursive evidence, budgets, incremental extension and checkpoint reuse.
- [x] M7.5 Verify stdio/HTTP JSON-RPC, auth failures and backward compatibility.
- [x] M7.6 Focused then integration CI with passing run IDs and runtime evidence.
Acceptance: green affected suites, baseline/fingerprint invariants preserved.

### Master stage 8 — Railway Production Deployment (5)
- [x] M8.1 Build image with committed source, graph and valid indexes.
- [x] M8.2 Deploy approved changes to Railway nav2015-agent.
- [x] M8.3 Verify startup, authenticated initialize, tools/list and discovery registration.
- [x] M8.4 Authenticated name/alias resolution and trace smoke calls.
- [x] M8.5 Review runtime logs, failures, latency and resources; fix regressions.
Acceptance: matching deployed SHA, live authenticated smoke and protected secrets.

### Master stage 9 — Real Business Scenario Validation (6)
- [x] M9.1 Resolve Sales-Post by name, not manually supplied Codeunit 80.
- [x] M9.2 Verify canonical identity against actual Datascrip source/index.
- [x] M9.3 Read object source with provenance.
- [x] M9.4 Retrieve callees and cross-object dependencies without name-format errors.
- [x] M9.5 Bounded recursive trace with evidence and checkpoint reuse.
- [x] M9.6 Answer 'Jelaskan alur posting order gudang WMS' via discovered real standard/custom entrypoints, citations and uncertainty.
Acceptance: end-to-end real MCP client scenario without user-provided object IDs.

### Master stage 10 — Final Audit & Closeout (5)
- [x] M10.1 Verify all acceptance criteria and critical blockers.
- [x] M10.2 Confirm 785-candidate baseline or document justified invalidation.
- [x] M10.3 Finalize alias provenance, MCP examples and troubleshooting.
- [x] M10.4 Finalize plan/state/log with evidence, SHA, workflow IDs.
- [x] M10.5 Final authenticated production smoke and verified completion report.
Acceptance: reproducible CI, production, data integrity and end-to-end business correctness.

### Integration into active Stage 7 and follow-on execution

1. Finish existing Stage 7.5–7.8 (MCP integration, real Datascrip validation, regression, production smoke, audit) while closing corresponding M3/M4/M7/M8 evidence gaps.
2. Implement behavior-first C/AL discovery, source/graph/candidate fusion, alias provenance, confidence and incremental isolated discovery indexing (M2A.3, M4.2, M4.8, M4.11–M4.13).
3. Close MCP-wide target resolution and structured error/context gaps (M3.1–M3.5, M6.1–M6.5).
4. Validate recursive source SHA/line ranges/snippets and checkpoint reuse (M5.3–M5.6).
5. Run actual Sales-Post and warehouse WMS business scenarios end-to-end (M9.1–M9.6), then full audit M10.

**Invariants:** 785 valid candidate results and compatible recursive checkpoints remain reusable; source/candidate fingerprints unchanged unless result-affecting inputs change; isolated discovery/index invalidation; no silent ambiguous selection; never claim runtime execution from static CALL references; focused tests before full tests and authenticated production smoke; no bearer secrets in logs. Completion of this master plan requires 69/69 independently evidenced tasks.

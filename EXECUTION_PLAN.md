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

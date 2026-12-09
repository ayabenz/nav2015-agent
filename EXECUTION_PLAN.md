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


## Deep analysis and MCP source evidence
- Phase 1: source-backed procedure control/assignment analysis using existing analyzers; no index required; absolute source citations and SHA-256; bounded output and explicit limitations.
- Phase 2: MCP contract and transport integration, split ZIP fixtures, regression tests.
- Phase 3: bounded interprocedural graph traversal, VAR effects, unresolved edges and candidate evidence provenance; verify against real Datascrip objects.
- Phase 4: deployment source availability and MCP end-to-end validation. Preserve existing inventory fingerprints and do not rebuild candidate results for adapter-only changes.

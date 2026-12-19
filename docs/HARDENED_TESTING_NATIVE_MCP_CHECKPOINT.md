# Optimized Hardened Testing — worker Native MCP integration

Target branch: `baseline-49686568745-hardened-optimization`.
Target workflow: `.github/workflows/datascrip-candidate-inventory-testing.yml` (Standalone Testing).
Original Hardened production workflow: **unchanged**, SHA f10bee186d1472766387c9cf17d104dbf49152af.

## Changes ported from temporary integration branch
- Worker script creates and uploads an immutable, per-candidate MCP SQLite v2 projection only if NAV_WORKER_MCP_PROJECTION=1. This flag is enabled in the optimized testing worker, not original Hardened.
- Testing worker sparse checkout includes projection code and catalog import dependencies.
- Catalog builder consumes SHA-bound worker evidence with legacy/structural ZIP fallback.
- Resumable catalog's workflow_run listener targets Standalone Testing on this baseline.
- Focused CI and targeted E2E CI configurations live on this baseline.

## Acceptance status
- Previous focused CI #50446225913 PASS on temporary branch; verified real Page668 candidate plus workflow linkage.
- Previous CU80 #50445728392 failed **after successful tracing** because its temporary testing checkout omitted the projection script; checkout fixed before migration.
- Previous rerun #50446246702 was cancelled and **does not** prove acceptance.
- All ported changes require fresh CI and real tracing results on the target baseline. Do not infer 785/785 production acceptance, native catalog merge acceptance, Railway deployment, or Stage 15 acceptance from focused tests alone.
- Do not promote to datascrip or enable production automatic rebuild.

## Next actions
1. Inspect focused CI run on baseline and resolve any failures.
2. Trigger a CU80-only real optimized testing run; verify worker SQLite artifact and worker manifest digest.
3. Validate catalog building and MCP retrieval, including same-run provenance and cross-candidate parity, then 785 coverage and recovery.

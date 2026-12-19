# Hardened worker native MCP integration checkpoint — 2026-12-19

Status: INTEGRATION TESTING; do not promote or enable production rebuild.

Branch: `integrate-native-mcp-hardened-worker-20261219`
Baseline: `07eacf1ee8d466a18d9d90f393e61006d9973b01`

## Implemented
- Worker-local projection `scripts/workflows/project_worker_candidate_mcp.py` converts source native SQLite v1 (or JSON/report fallback) to lossless compressed v2 while excluding internal `traversal_checkpoint`. Original worker candidate ZIP/SQLite remain unchanged.
- `scripts/run_candidate_inventory_shard.py` generates and independently uploads `nav-mcp-candidate-evidence-<candidate slug>` alongside original candidate-result/manifest artifacts; manifest now includes MCP artifact ID/digest/size/version.
- Hardened worker sparse checkout includes required projection implementation.
- Focused workflow `.github/workflows/nav-hardened-worker-native-mcp-focused.yml` checks Python compilation, lossless fields, SQLite integrity, checkpoint omission, source immutability, and refusal to overwrite.
- CI #50445194846 completed SUCCESS; focused job projection SUCCESS. CI #50445355628 completed SUCCESS including mocked worker manifest -> catalog SQLite import, checksum-tamper rejection, and source immutability. CI #50445430400 was triggered for a verified real Page668 candidate and awaits final inspection.

## Not yet accepted
- Catalog builder now prefers worker-produced MCP SQLite v2 using authenticated candidate manifest and artifact ID, digest, source SHA, analysis fingerprints and ZIP identity. It retains original ZIP fallback for legacy producers or structural auxiliary evidence.
- Hardened Aggregate now builds and uploads immutable SHA-bound consolidated candidate manifest using worker receipts and validated existing catalog for unchanged candidates; downstream resumable native catalog is configured for successful Hardened workflow_run events on datascrip (once integrated). No 785/785 worker-integrated run yet.
- Reuse path currently bypasses worker and needs either verified prior MCP artifact reuse or a fallback single-candidate projection, without re-tracing.
- Need CI simulating changed/unchanged candidate and interrupted worker; validate aggregate, lossless parity and performance/peak RSS relative to baseline.
- Focused CI #50445430400 SUCCESS with verified real Page668 artifact, no tracing; #50445562135 and #50445623181 SUCCESS with compilation and workflow linkage checks; #50445673233 SUCCESS after serialized projection and cleanup. Real CU80 standalone tracing workflow #50445728392 has been triggered on integration branch; inspect its actual job logs and artifacts before marking worker runtime acceptance.
- Need verified production-compatible Stage 15 acceptance and Railway staging authenticated remote MCP tests before promotion.
- Never infer stage acceptance from focused passing job.

## Next exact action
Inspect real CU80 workflow #50445728392 and fix any failures. Then verify global manifest/resumable catalog together on the same generation, test exact-fingerprint reuse and mid-run retry, and reconcile changes against datascrip (branches diverged 293 ahead/928 behind as of 2026-12-19). Do not merge broad baseline history into datascrip; port only isolated tested commits/files. Keep production automatic rebuild disabled. Keep production automatic rebuild disabled.

## Scope correction: optimized Hardened Testing only
- User clarified target is `.github/workflows/datascrip-candidate-inventory-testing.yml` on baseline branch, not `datascrip-candidate-inventory-hardened.yml`.
- Restored original Hardened workflow content in this integration branch (blob f10bee186d1472766387c9cf17d104dbf49152af). Shared worker MCP operations now require explicit `NAV_WORKER_MCP_PROJECTION=1`, enabled only by testing worker environment. Production does not enable it.
- Initial real CU80 test #50445728392 failed *after successful tracing* because testing worker sparse checkout omitted `project_worker_candidate_mcp.py`; missing file error was fixed in testing workflow. Rerun #50446246702 started on commit 5547ee7e4f6a2755c874469d22b85f275b5565f5.
- Resumable catalog workflow listener now names Standalone Testing, but GitHub workflow_run availability and branch scope must be verified; focused YAML check alone does not prove automatic downstream dispatch.
- Avoid merging to datascrip until optimized testing demonstrates worker artifact, aggregate, and native catalog acceptance.

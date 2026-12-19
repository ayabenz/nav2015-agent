# Hardened worker native MCP integration checkpoint — 2026-12-19

Status: PARTIAL; do not promote or enable production rebuild.

Branch: `integrate-native-mcp-hardened-worker-20261219`
Baseline: `07eacf1ee8d466a18d9d90f393e61006d9973b01`

## Implemented
- Worker-local projection `scripts/workflows/project_worker_candidate_mcp.py` converts source native SQLite v1 (or JSON/report fallback) to lossless compressed v2 while excluding internal `traversal_checkpoint`. Original worker candidate ZIP/SQLite remain unchanged.
- `scripts/run_candidate_inventory_shard.py` generates and independently uploads `nav-mcp-candidate-evidence-<candidate slug>` alongside original candidate-result/manifest artifacts; manifest now includes MCP artifact ID/digest/size/version.
- Hardened worker sparse checkout includes required projection implementation.
- Focused workflow `.github/workflows/nav-hardened-worker-native-mcp-focused.yml` checks Python compilation, lossless fields, SQLite integrity, checkpoint omission, source immutability, and refusal to overwrite.
- CI #50445194846 completed SUCCESS; focused job projection SUCCESS.

## Not yet accepted
- Aggregate has not been updated to consume per-candidate MCP worker artifacts, validate all IDs/digests and assemble global catalog. No 785/785 worker-integrated run.
- Reuse path currently bypasses worker and needs either verified prior MCP artifact reuse or a fallback single-candidate projection, without re-tracing.
- Need CI simulating changed/unchanged candidate and interrupted worker; validate aggregate, lossless parity and performance/peak RSS relative to baseline.
- Need verified production-compatible Stage 15 acceptance and Railway staging authenticated remote MCP tests before promotion.
- Never infer stage acceptance from focused passing job.

## Next exact action
Implement verifier/collector for worker-MCP artifacts in Hardened Aggregate, including immutable provenance matching and independently recoverable artifact reuse; then launch targeted Hardened candidate smoke and verify end-to-end catalog merge. Keep production automatic rebuild disabled.

# MCP Sales Order posting P0–P2 checkpoint — 2026-12-20

Branch: `stage-trial-public-mcp-20261220` only. Never promote to production before separate acceptance. OAuth untouched. No Hardened rebuild.

## Verified and implemented
- P0 query intent: process-flow questions containing validation stay business-process intent.
- P0 graph selection: an incidental Purchase Posting `Codeunit90` match is excluded from Sales Order roots. Verified custom wrapper `Codeunit50081.Code` is the selected bounded graph root (static, not runtime).
- P0 native per-candidate: when global FTS returns no hits, a bounded exact-candidate lookup tries `Codeunit80` and `Page42`, calls the SHA-checking native reader, and rejects source/analysis/detail digest mismatches. No invented evidence on missing storage.
- Focused CI [#50598613948](https://github.com/ayabenz/nav2015-agent/actions/runs/50598613948) SUCCESS on `df2ddf50` covering posting intent/graph and native retrieval positive/negative cases. Current branch contains these changes.

## Open acceptance blockers (do not mark complete)
- Live staging trial deployment/remote authenticated answer using the updated native-candidate code has not been established. The runtime-image staging workflow watches orchestrator, not native cross-reference module.
- Direct source-reader error seen from the connected NAV app has not been reproduced or fixed against the staging trial source archive; may be another deployment.
- Full semantic BPR: independent oracle for entrypoint CALL ordering, CFG guards, table writes, ledger effects, COMMIT, rollback and whole-process completeness is missing. Existing source-statement citation tests do not prove these semantics.
- Prior broad orchestrator suite [#50598472920](https://github.com/ayabenz/nav2015-agent/actions/runs/50598472920) FAILED (65 passed, 11 failed) including pre-existing/stale assertions; focused checks are not full regression acceptance.
- Stage 15 production acceptance, persistence and rollback remain independently blocked. Production rebuild stays disabled.

## Exact next actions
1. Trigger a runtime-only staging image build with the updated native module included, retain public no-NAV-data policy, then deploy only to staging with OAuth preserved.
2. Run authenticated live staging source-read and generate_business_answer queries; verify native evidence, correct sales root, partial vs complete gate and screenshots/logs/artifact fingerprints.
3. Create a source-derived semantic oracle for Sales Order posting (Page42 -> wrapper -> Codeunit80 -> item and financial ledger) and negative fixtures; verify actual conditions and writes, not token matching.
4. Reconcile historical broad tests separately and repeat relevant integration/regression/security gates. Checkpoint exact run IDs, digests and deployment evidence.

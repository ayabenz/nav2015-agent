## 2026-12-20 — Sales Order posting MCP P0–P2 scoped staging acceptance VERIFIED
- **Branch:** `stage-trial-public-mcp-20261220`; production untouched, OAuth retained, no Hardened rebuild, no forced history rewrites.
- **Implementation:** deterministic Sales Order intent and verified posting root selection (custom `Codeunit50081.Code`, `Codeunit80`; no unrelated `Codeunit90`); direct `Codeunit 80.OnRun` C/AL trigger reader; native SQLite exact candidate ID `Codeunit 80`/FTS alias fallback with source/analysis/detail fingerprint checks; prevent Purchase candidate leakage without dropping legitimate Sales/Warehouse mixed-process evidence; diversified BPR evidence rank with metadata excluded from phases; separate `complete_answer_ready=false` until independently verified full-process semantic coverage.
- **Affected regression CI:** [#50601519098](https://github.com/ayabenz/nav2015-agent/actions/runs/50601519098) **SUCCESS: 88 passed, 56.06s**; commit `2ec0102b7babc30e0730b325cb77492ec6082210`.
- **Public code-only runtime:** [#50601518940](https://github.com/ayabenz/nav2015-agent/actions/runs/50601518940) SUCCESS; pinned GHCR image `ghcr.io/ayabenz/nav2015-agent-mcp@sha256:3e5e95299ffdf50c3044837fe72abea82baf7699b385cfb1388e45be8153cc2d`; no private NAV source embedded.
- **Staging deployment:** Railway `b3ecaaf7-e2c8-4a3d-a4c8-2f84d07b3976` SUCCESS with that exact digest; OAuth issuer/client/audience/resource/subjects variable names preserved; production not deployed.
- **Authenticated final remote E2E:** [#50601777587](https://github.com/ayabenz/nav2015-agent/actions/runs/50601777587) **SUCCESS**, workflow head `b3c212fe6ce81723989c48c7bfe3728c88dd466e`. Exact source/graph+785 native evidence and eight BPR reimport verified; original Page42->Codeunit50081->Codeunit80 static dispatch oracle PASS; original `get_object_source` and `get_procedure_source(Codeunit 80.OnRun)` PASS; Sales root/Native SQLite correlation PASS; BPR bounded continuation + stale cursor reject PASS. All five scenarios generated source-attested narratives **5/5 PASS**, each 12/12 source statements verified, 3 pages and 100/100 literal citation support.
- **Evidence artifact:** [#17355953668](https://github.com/ayabenz/nav2015-agent/actions/runs/50601777587/artifacts/17355953668), ZIP digest `sha256:2abe98e5408a99c9a707032c914d16be76ec83d356c7c23848cee57618b221e1`, size 4035 bytes, not expired when checked. Private source text/tokens not logged.
- **Acceptance scope:** P0/P1/P2 retrieval, answer-gating and bounded source-backed staging E2E **COMPLETE**. Still **NOT** complete semantic business-process reconstruction: independent CFG branch feasibility, complete CALL-edge ordering, actual ledger effects, transaction rollback/runtime outcomes are *not* proved. `complete_answer_ready=false` for that scope. Do not represent 100/100 literal citation fidelity as whole-process semantic accuracy.
- **Operational limitation:** Railway Trial staging storage is ephemeral and this image holds no NAV private data; after a container replacement re-run the pinned authenticated knowledge refresh. No persistent volume was attached. Stage15 production auto rebuild stays disabled.
- **Next independently scoped task:** Source-derived CFG/table write oracle and staged restart-safe storage, followed by independent full business-process semantic acceptance; neither is required for the bounded P0–P2 evidence gate and neither is claimed complete.


---

# MCP Posting P0–P2 Staging Checkpoint

## 2026-12-20 — Sales Order MCP P0–P2 staging correction, final remote acceptance pending
- **Branch only:** `stage-trial-public-mcp-20261220`. No production promotion, no Hardened rebuild, OAuth variables preserved.
- Fixed Sales flow intent and bounded entrypoint reseeding (`Codeunit50081.Code` and `Codeunit80.PostItemJnlLine`), excluding `Codeunit90` purchase-only roots. Generic posting BPR ranking now interleaves key object families; source citation/metadata alone is not a business phase.
- Fixed `get_procedure_source(Codeunit 80.OnRun)` by bounded original C/AL trigger lookup. Authenticated live staging source-reader probe progressed through both source tools (failure in subsequent native lookup, not source reader).
- Native FTS/exact fallback now uses **actual candidate IDs with spaces** (`Codeunit 80`/`Page 42`), while accepting query aliases without spaces. Per-candidate file checksum and source/analysis fingerprint remain mandatory; wrong-generation and purchase-only candidates are rejected.
- Added explicit `complete_answer_ready=false` for incomplete static process reconstruction, keeping source-evidence readiness separate from semantic/runtime proof.
- **Focused + affected regression:** [#50601132933](https://github.com/ayabenz/nav2015-agent/actions/runs/50601132933) SUCCESS **87 passed** in 53.37s at commit `6b8edf9e797fa43bb5bd3a26c57d882d40ac3843`.
- **Runtime GHCR:** [#50601132923](https://github.com/ayabenz/nav2015-agent/actions/runs/50601132923) SUCCESS, source-only public image `sha256:4d0419ed9c7bfd78032c647cbd458efb73be888e661afa1d909faa1c17ab7d56`.
- **Railway staging only:** deployment `769263e8-94ec-4cf5-ba93-9098f68c7cdc` SUCCESS; OAuth configuration still present; no mounted volume.
- **Remote acceptance:** [#50601369945](https://github.com/ayabenz/nav2015-agent/actions/runs/50601369945) running to reimport exact 785 native SQLite / eight BPR reports, check pinned source static dispatch, direct `OnRun` source, Sales graph/native correlation, and five generated answers. No PASS claim until jobs/artifact inspected.
- **Outstanding semantic boundary:** Independent whole-process CFG CALL ordering, branch path feasibility, ledger writes, COMMIT/rollback and runtime execution remain unproved; source-static oracle cannot certify these.
- **Next exact action:** Inspect #50601369945 job steps/logs and artifact; fix any remaining live no-match/fingerprint failure (max 3 focused retries), then record exact final acceptance and deployment image. Keep production automatic rebuild disabled.


---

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

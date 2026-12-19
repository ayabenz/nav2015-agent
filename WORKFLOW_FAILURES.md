
## Internal worker vs MCP evidence separation — 2026-12-19
- USER ACCEPTANCE: split internal worker checkpoint/recovery artifacts from MCP deployment evidence, preserving complete analysis and no repeated tracing.
- Implemented in testing branch commits 35d3540, 94387d6, a144e91, 1911990, 48c7c75, e8c4ef1. Internal source-of-truth: unchanged original candidate ZIP at verified producer #50352287034, including full v1 native SQLite and 439,137,953-byte CU80 traversal_checkpoint payload. Internal-only reference manifest holds original artifact ID, source SHA, analysis fingerprint, ZIP SHA-256. MCP-only package: global catalog and native SQLite v2 compressed per candidate, excluding **only** traversal_checkpoint; ALL other candidate fields remain included byte-identical after decompression, including procedures, interprocedural analysis, condition analysis nested in procedures, business flow, dependencies and call graph. Catalog metadata records projection version=2 and explicit exclude-list; exact reuse refuses older projection versions.
- **CU80 split CI #50433753239 SUCCESS**: MCP projection 18,669,568 bytes (vs previous 28,000,256 bytes with checkpoint, vs original 1,161,060,352 bytes v1). 439,137,953 original checkpoint bytes excluded, 17 checkpoint members, and 26 other field sections preserved; full evidence parity, MCP protocol FTS search, paginated 32,912 char sample, SHA check, exact-reuse PASS, direct MCP access to traversal_checkpoint returns not_found. Two physically distinct artifact names: MCP evidence artifact 17287283363 (14,010,605 compressed bytes), internal reference artifact 17287391585 (561 bytes); original internal checkpoint remains in worker ZIP, NOT in MCP artifact.
- Initial CI #50433642556 failed solely because internal references serialized a literal escaped newline; fixed by commit 1911990. Re-run passed. No data integrity mismatch.
- Structural Page668 CI #50433874017 SUCCESS: 26 sections and real MCP protocol PASS, exact reuse PASS, MCP artifact 17286759093, internal manifest artifact 17286524666.
- Full 785 candidate end-to-end catalog CI #50433896701 running at checkpoint; do not mark full stage accepted until it succeeds and all 785 records/artifacts are verified. Earlier legacy full run #50432275175 CANCELLED after ~320 candidates and 14.8GB accumulated due uncompressed native files; new v2 compresses candidate projections. No Railway staging/production promotion; persistent immutable internal ZIP retention and MCP deployment remain outstanding. Previous 14.28GB monolithic Knowledge SQLite preserved as historical fallback.
- Next: inspect #50433896701, verify counts/size/artifact provenance and structural plus CU80 gates, then test authenticated Railway staging only after storage and deployment acceptance. Never enable automatic production rebuild from this work.

## Codeunit80 native SQLite v2 compression acceptance — 2026-12-19
- Root cause prior measured: native v1 Codeunit80 1,161,060,352 bytes (payload 1,156,674,412 bytes); 439MB checkpoint, 368MB procedures, 185MB interprocedural, 161MB filter analysis. Index overhead only ~78KB.
- Implemented lossless per-member zlib compressed projection v2 in scripts/workflows/native_candidate_sqlite.py, preserving 27 field names/membership and original immutable worker ZIP v1; native catalog reader/builder updated for v1/v2 mixed schemas and SHA provenance. Only Codeunit80 native catalog projection is compressed; other candidates unchanged. Commits da70a07, 83e39f2, 66593fc, de6b0ca, 99e920c. Verified workflow #50433124054 SUCCESS: CU80 native v2 28,000,256 bytes vs 1,161,060,352 bytes, ~97.59% reduction; raw JSON payload 1,156,674,412 bytes → 26,117,503 bytes encoded; 1,970 compressed members. Build 23.44s, peak RSS 1,943,936 KB with initial memory-hungry decompression parity. SQLite physical integrity check, full byte parity per member, complete real MCP stdio retrieval 27 sections, FTS search, evidence 32,912 chars in 258 chunks, catalog 1/1 and exact no-redownload reuse 1/1 all PASS.
- Additional parity-memory fix commit c5f1186 bounds verification memory using streaming 8KB compressed chunks + SHA256 instead of full restoration copy; focused retest #50433274610 triggered; validate actual duration/peak RSS and digest before declaring memory optimization accepted.
- Full 785 candidate catalog workflow #50432275175 was **cancelled** (not success); do not claim full catalog acceptance. No production/staging deployment, no full candidate tracing rerun. Preserve historical monolithic knowledge artifact and old original candidate worker ZIPs immutable.
- Remaining: verify #50433274610, update docs with measured RSS; full 785 catalog rerun/recovery, staging file storage, authenticated MCP remote E2E, regression/security. Stage incomplete.

## MCP stdio and knowledge checkpoint recovery acceptance — 2026-12-19
- Focused recovery #50414152305 intentionally failed AFTER committing Page 668 (test-only injected fault), then actions/cache/save succeeded. Recovery #50414222741 succeeded: restored exact cache, '[knowledge] restored 1 committed candidates', no reimport, integrity and local MCP retrieval PASS.
- MCP protocol CI commit 0345f97, test registration inventory commit f3270e1. Workflow #50414394198 SUCCESS: restored 1 committed Page 668, 'MCP_KNOWLEDGE_CONTRACT_PASS Page 668 1' and actual ClientSession over stdio 'MCP_STDIO_KNOWLEDGE_PASS Page 668 1', artifact 17279045743. This is protocol E2E inside GitHub runner, NOT remote staging deployment.
- Full 785-candidate immutable DB #50410081814 remains verified: 14,277,083,136 bytes uncompressed, 329,693,741-byte ZIP artifact 17277203513, source producer #50352287034, success 785/785, retrieved locally. Strong candidate parity and selective reuse already verified.
- Remaining blocker: Railway staging service remains on stage17-staging-integration, no volume, 14.28GB index is not deployed. Need approved staging data provisioning (20+GB with headroom, persisted immutable copy and SHA verification), code integration/cherry-pick onto approved staging branch, authenticated remote MCP retrieval test, and deployment provenance. No production change/automatic rebuild.
- Full-scale partial knowledge cache restore is not verified and a 14.28GB .building file can exceed typical Actions cache quota. Do not mark durable full-scale recovery accepted based on targeted 90KB checkpoint; segment or persist incremental immutable shards first.

## Verified 785-candidate Knowledge SQLite and targeted recovery — 2026-12-19
- Full native Knowledge Builder run 50410081814 **SUCCESS**: 785/785 candidates, all SQLite integrity/foreign-key checks and local read-only retrieval passed. 14277083136-byte SQLite, DB SHA-256 6e67c9a719e1117494e429c5b61e2dfe835be6da7620aa2603b0f27db09f7b27; compressed artifact 17277203513, 329693741 bytes, 16m35s, peak RSS 1998932 KB. Producer native full run 50352287034, manifest SHA 3e780a55878682e7fb39f81710850156319dd84038e583ad6e852337fa62996f. Exact producer/retrieval evidence and completeness verified; not deployed.
- Targeted recovery test: commit 37ec272 adds post-commit fault injection, 8c1b1cc wires opt-in workflow input. Run 50414152305 deliberately failed after Page 668 transaction; actions/cache/save successfully stored partial .building. Run 50414222741 **SUCCESS** restored compatible prior cache from 50414152305, output 'restored 1 committed candidates', full targeted integrity and MCP retrieval passed; no candidate reimport. This proves targeted recovery, **not** full 14GB cache reliability.
- Railway staging read-only inventory: project captivating-reflection / staging; MCP service nav2015-agent points to stage17-staging-integration, has no persistent volume, live deployment from 2026-12-15. 14.28GB DB is not yet mounted; no staging/production changes. Full remote MCP integration remains BLOCKED by deployment/data provisioning and authorization. Large SQLite size may exceed default GitHub Actions cache limits; prefer segmented durable artifacts/object store or dedicated volume before production.
- Next: decide suitable storage/promotion workflow for 14.28GB immutable DB, verify fingerprint/generation/DB checksum at staging mount, deploy approved staging integration, run authenticated MCP remote E2E and regression; do not enable automatic production rebuild/promote without stage acceptance. No completed stage declaration.

## Knowledge structural projection and resume recovery
- Page 668 targeted run 50407561669 failed: object_structure contains both objects/Page_668.json and .sqlite, not missing detail. Fix dcd3eec preserves both structural projections separately, rejects ambiguous call graph detail. Partial knowledge checkpoint support commits dcd3eec/d052a6f, cache keyed by producer/scope/builder, committed candidate digest checks; cache capacity/actual recovery pending.
- Depth-six run 50407590997 succeeded but resume_checkpoint=False; not resume acceptance. Depth-seven/2000-node diagnostic retry d833680/7865b73, trigger 5ff764f. Targeted structural retry 812afeec. Runs [{"sha":"812afeec84453662d9f7ba7a0f76508682757efb","runs":[{"id":50409899121,"status":"completed","conclusion":"success"}]},{"sha":"5ff764f64180b433746bf79b51ffb5b0e041b037","runs":[{"id":50409980469,"status":"queued","conclusion":null}]}].
- Next inspect both results, verify resume actual execution, validate structural index, then full knowledge build with recoverable checkpoints. No production changes.

## Full knowledge failure and native resume checkpoint
- Full knowledge run 50358912738 failed at Page 668 after 393/785, 1043.21s, peak RSS 1999828 KiB: missing/ambiguous candidate detail. Structural report support fd85378/c770779, MCP contract 831757e; targeted Page 668 retry 50407561669 in progress. Missing call graph detail remains fatal. Root cause hypothesis pending targeted artifact validation.
- Native checkpoint depth-six resume trigger 6aafcba6177c9a1a00cbab07ad6aeaaf8693cdbb, runs [{"id":50407590997,"status":"queued","conclusion":null}]. Verify actual resume not cold rebuild.
- Full knowledge resumable checkpoint not yet implemented; prior partial database not published, so cannot claim reuse of 393 imported candidates. Next validate structural candidate, implement persistent bounded knowledge checkpoint, then retry full knowledge generation and verify complete inventory and retrieval. Remote MCP deployment not authorized in this branch. Production unchanged.

## Verified native selective aggregate acceptance
- Run 50360478832 succeeded; aggregate job 155363631051 restored exact native snapshot 17252121907, downloaded only 5 current ZIPs (67605876 bytes, 1.237s), skipped all 780 reusable ZIPs by digest, consolidated metadata 785 verified. Prior 50358900810 redundant 780 downloads and import failure resolved. Superseded run 50360181362 cancelled.
- Native full rebuild and targeted checkpoint parity passed. Full knowledge run 50358912738 still in progress; native resume execution, full knowledge retrieval/evidence acceptance and remote MCP deployment remain pending. No production changes.

## Native selective aggregate recovery
- Run 50358900810 aggregate job 155357275912 failed Build consolidated candidate metadata and inventory summary: ModuleNotFoundError native_candidate_sqlite in package-import fallback reader. Prior snapshot discovery restored old artifact 17245150558 instead of full native snapshot 17252121907; 780 ZIP downloads, 600702671 bytes, 142s. Fix exact run/attempt snapshot query and artifact digest verification 6d987c3. Fix package-aware native reader a7a556f. Retry trigger 5343964feac5abb38d37f1a73c944ff5e764551e: [{"id":50360478832,"status":"pending","conclusion":null}]. Verify actual snapshot identity, zero redundant downloads, complete summary and selective coverage. Production unchanged.

## Native checkpoint bootstrap recovery
- Run 50350217474 failed bootstrap F823 local shutil shadowing at worker line 113; aggregate failure consequential, no worker tracing. Fix c255b26 removes redundant local import. Retry c45e275a812a63cf3907330899de20e21631f069: [{"id":50350762248,"status":"in_progress","conclusion":null}].
- MCP knowledge run 50350305989 passed local retrieval contract, artifact 17249453877, 42.04s, RSS 1761704 KiB; same database SHA as previous run. Remote transport and deployment not verified.
- Next verify retry checkpoint, then native full rebuild and selective reuse. Acceptance open; no production changes.

## Native candidate parity recovery
- Run 50348437847: 27/27 canonical detail values and all five provenance checks match; standalone checkpoint byte SHA differs, value parity not yet verified.
- Run 50348465894: native knowledge import success, 36.79s vs JSON 472.84s; peak RSS 1762460 vs 2067568 KiB; all reported section counts equal; artifact 17250310733. Full retrieval payload parity pending.
- Commit 495b0b7 adds standalone checkpoint field equality verification, retains byte comparison as evidence. Retry trigger 3e4fd69642f9820c316ea8bd885bdcb416a11a87; runs [{"id":50349441071,"status":"in_progress","conclusion":null}]. No retracing. Acceptance open; inspect checkpoint mismatch and preserve immutable artifacts. No production change.

## Native SQLite import failure recovery
- Run 50345229355, worker 155308875123: ModuleNotFoundError nav_ai.analysis.native_candidate_sqlite after tracing; no candidate ZIP published.
- Fix commits 468cff0 and 513be43: resolve workflow module via explicit PYTHONPATH, preflight import before tracing.
- Retry trigger 7d616accc80145a974409ec28e3bc7c27946bb1e, native SQLite Codeunit 80 only. Acceptance remains open; inspect retry and compare canonical evidence. Production unchanged.
## 2026-12-15 — Strict-mode fixture recovery VERIFIED
- Commit fc46dc18d8ec2180b9d447621c2eb230f3cd8b5b repaired three pre-existing positive fixtures by explicitly setting acceptance_mode=strict. No production gate weakening.
- Stage 15 Trigger Contract 49441812693 SUCCESS, 13 passed. Knowledge Lifecycle Validation 49441812761 SUCCESS, 329 passed, 1 deselected; separate isolated differential 1 passed. Artifact 16833014239 digest sha256:a8feda3bdeb5419c5191a3a53fb96572f9935013b7aa4631a66e6a83fe515321, unexpired at inspection.
- Failure class from 49441684905 resolved; prior failure preserved in WORKFLOW_FAILURES.md. Strict migration acceptance OPEN; dedicated independently verifiable strict producer missing. User-waived full-scale equivalence is not passed. automatic_production_rebuild=false, no candidate rebuild or production dispatch.

## 2026-12-15 — Explicit strict-mode parity and regression recovery
- Conservative Dispatch 49441470405 SUCCESS (commit 0c285bff); rejects unknown/null acceptance modes. Planner commit 4e7e361e now blocks any mode other than explicit `strict`, with regression test commit ed514068.
- Trigger Contract 49441684905 FAILED: 3 existing positive fixtures omitted explicit strict mode, 10 passed. Root cause: fixtures relied on old implicit mode; no production dispatch or rebuild occurred. Fixed all three fixtures at fc46dc18d8ec2180b9d447621c2eb230f3cd8b5b without weakening gate.
- Recovery validation Trigger Contract 49441812693 and Knowledge Lifecycle Validation 49441812761 triggered; both not yet verified at checkpoint. Do not mark fixed until CI passes. Strict acceptance remains OPEN, automatic_production_rebuild=false; no candidate rebuild.

## Validation-only trigger contract regression

49430809287: 324 focused tests passed, historical/current integrity passed; orchestration assertion expected obsolete migration_acceptance_incomplete instead of conservative_dispatch_not_enabled. Fixed workflow assertion in 56d8a883f50548a325f2b22f1759ffe092ef5af8, awaiting rerun. Focused Trigger Contract 49430827180 passed. No production dispatch or candidate rebuild. Next: verify corrected lifecycle run and implement actual conservative dispatch integration.

## 2026-12-15 — Final artifact acceptance passed

Run 49427969649, job 152145277407, commit 38bf19e982e851a11de766061b4364c5db344063, artifact 16826749134, digest sha256:0b8d1630e768c9e1ebf7492134c9417fc65f89c554a3e869d7fc0278032ca71b. Verified exact producer metadata, both immutable generations, fresh authenticated remote identity, real artifact rollback and restoration in isolated store, planner noop and blocked. Production generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf; previous 2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917. Validation-only operational acceptance passed. Original migration acceptance remains OPEN: lifecycle compatibility unproved, full-scale equivalence and full regression not evaluated, live rollback not exercised. Do not fabricate compatibility or enable automatic rebuild. Next action: resolve explicit acceptance policy for these remaining gates; retain verified production deployment.

## 2026-12-15 — Current generation production deployment verified

Run 49427342789 SUCCESS, job 152143069092, commit 8cd75cc6ba0786d6eea27f5c805377c24f425807. Generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf from immutable artifact 16824809087. Railway deployment 436f70d6-d81e-4a64-9109-d07402c96993; rollback target 2ce9c8b2-24ea-4461-b9e7-7655515b8d26. Authenticated remote verification passed after one startup retry. Receipt artifact 16827825486 sha256:edb3ff42457892dd5fab3a52d9a5474091f65c9d824c06337f3a222d393bd669. No candidate rebuild. Validation-only and focused regression passed; original full-scale equivalence and full suite not evaluated, live rollback not exercised, automatic production rebuild remains disabled. Do not mark original Stage 15 acceptance complete without resolving these gates. Next: reconcile acceptance policy and verified active generation identity; no redundant rebuild.

## 2026-12-15 — Production artifact validation verified

User directed validation-only acceptance, no expensive differential replay. Run 49426695690 at 308dc911 SUCCESS, job 152140944976 completed in 18 seconds, exact BPR producer 49423926307, artifact 16826327404 sha256:c3056a1c9f1972c9fb695c41ac3faa4a7bd4c68fb549cafa2ec24fbb35057e21. Zero candidate rebuilds. Full rebuild equivalence not evaluated; original differential gate not claimed passed. Obsolete run 49425739492 cancelled; older 49424858162 still running at inspection. Next: focused final regression and current generation deployment/remote acceptance, with automatic production rebuild disabled.

## 2026-12-15 — Verified zero-rebuild Hardened and downstream

Hardened 49423179275 SUCCESS: 785/785 manifests reusable, zero rejected, zero pending, bootstrap/workers skipped; aggregate passed (zero-work fast path not verified). Stage knowledge recovered immutable indexes from successful Incremental 49422746080 and validated fingerprints, checksums, SQLite integrity and local authenticated generation. Generation artifact 16824809087 sha256:0ac18c8d6779bb0b8a66afce061cb96dc70294198de2716c4806ef19b74d579b; receipt 16826425195. Exact downstream BPR 49423926307 SUCCESS, acceptance artifact 16826580079. Fixes d25a0f1, 9a39de5, 514472f; supersedes failed 49420869665 missing bootstrap indexes. Stage 15 remains open: production-scale equivalence failure Codeunit 103, final regression and remote/rollback acceptance for current generation. Automatic production rebuild disabled. Next: repair terminal no-trace handling in production equivalence harness without weakening acceptance.

### 2026-12-15 — Hardened downstream dispatch validation blocked before staging
- Run 49417933780 prepare job 152110358886 rejected nine changed orchestration/test/fingerprint files since Extended Validation 49320178360. Global artifact 49320461678 fingerprint and provenance passed. Dispatch correctly skipped. Do not weaken history guard.
- Recovery request 53bbdf48 refreshes focused NAV → compatible Source Cache → Incremental → Extended → Global → Hardened with staging enabled. No full NAV suite requested.
- Production differential run 49417448872 failed in harness at Codeunit 103 (no indexed procedures or object-scope calls). No equivalence receipt. Next: handle explicit terminal no-trace outcomes consistently with actual inventory producer and use production trace policy; defer executable changes until current validation chain completes to avoid invalidating pinned evidence. Production unchanged.

### 2026-12-15 — Authorized production deployment and remote attestation PASS
- User authorized direct production deployment, no staging. Docker fingerprint parity 8/8 passed in run 49413176020; original Docker build rejected mixed reconstruction lineage. Pinned artifact image validation run 49413480585 SUCCESS. No historical candidate rebuild.
- Explicit deployment request commit 7e4e40f6; run [49414526525](https://github.com/ayabenz/nav2015-agent/actions/runs/49414526525) SUCCESS including authenticated remote health exact snapshot, initialize and get_datascrip_context. Railway deployment 2ce9c8b2-24ea-4461-b9e7-7655515b8d26 independently SUCCESS; prior rollback target 7c00ba9f-6a0a-4a21-96aa-b2a163b8cd1d.
- Generation 2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917; source artifact 16815952170; remote receipt artifact 16818089829 sha256:15b181b7e109f3fe2501bf63e539dd7701e41d8540e739b08443a57e1740fddb. Remote mismatch resolved. No separate filesystem active-pointer promotion or live rollback exercised.
- Stage15 OPEN: production-scale selective/full equivalence, current downstream acceptance, final regression and rollback/recovery acceptance remain. Automatic production rebuild disabled. NEXT: inspect differential harness and run production-scale equivalence with exact inputs; then downstream reconciliation and final acceptance. Do not redeploy merely for documentation.

### 2026-12-15 — Remote exact-generation attestation blocked
- [Run 49412395312](https://github.com/ayabenz/nav2015-agent/actions/runs/49412395312), request `23caefb1`: pinned artifact provenance, download and layout passed; authenticated health returned HTTP 200 but verifier rejected remote generation or snapshot mismatch. No success receipt emitted. No deployment or promotion performed.
- Do not retry unchanged endpoint or weaken exact-generation guard. Next: authorized deployment of staged generation `2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917` to isolated remote staging endpoint, then authenticated health and tool attestation. Production remains unchanged. Production-scale differential and current downstream acceptance remain open.

### 2026-12-14 — Focused validation separated from full regression, downstream dispatch verified
- `.github/workflows/python-tests.yml`: explicit request-file push and default manual NAV validation now use existing `stage15` selector (not `ci/nav-test-batch.json` full scope). Explicit `full_suite=true` remains available. Removed weekly full-suite schedule.
- `.github/workflows/nav-full-regression.yml`: separate manual/weekly (Sunday 02:00 UTC) full pytest regression, read-only permissions and independent concurrency. `scripts/select_nav_test_batch.py` stage15 scope reuses existing lifecycle/plan/generation/remote-attestation/trigger tests. Existing `tests/test_knowledge_trigger.py` guard assertion updated to request-file authorization rather than brittle commit-prefix requirement. No new standalone tests.
- [Focused NAV run 49319782309](https://github.com/ayabenz/nav2015-agent/actions/runs/49319782309) SUCCESS, job 151759503726: 117 passed in 8.71 seconds. Actual dispatch log: `NAV Test passed; Source Object Cache dispatched because source archive/parser/builder inputs changed or no safe cache could be selected: manual operator request`. Therefore downstream continuation was genuinely invoked, unlike previous silent skip.
- Previous [full NAV run 49318258981](https://github.com/ayabenz/nav2015-agent/actions/runs/49318258981) failed 1 contract test (`test_legacy_production_dispatch_held_during_migration`) despite 1284 passed/1 skipped/6931 subtests; corrected assertion in commit 463a8e37bae5365651720f19244092ebaa909822. No claim full regression success after this fix.
- Stage15 OPEN; automatic production rebuild/promotion disabled. Next: verify Source Cache -> Incremental -> Extended -> Global -> Hardened actual runs and acceptance evidence. Do not run full suite per commit.

### 2026-12-14 — NAV Tests success did not advance pipeline: root cause and correction
- [NAV Tests 49314481228](https://github.com/ayabenz/nav2015-agent/actions/runs/49314481228) completed SUCCESS, but the `Advance NAV analysis pipeline` step returned early because `explicitRequest` required a commit message starting with an exact string, even when `.github/nav-pipeline-request.txt` was changed. Thus a green step did not imply downstream dispatch.
- Fixed `.github/workflows/python-tests.yml` to authorize explicit pipeline continuation by the actual changed request file, independent of commit message wording, preserving ordinary push fail-closed behavior. Commit ca17e735ed87593aeba887a0c27202df4b7c18ca.
- Issued one consolidated exact-commit NAV acceptance request at ce8dd50709d52f2140ead75c88da68df804d48ee; [NAV Tests 49318258981](https://github.com/ayabenz/nav2015-agent/actions/runs/49318258981) in progress at checkpoint. Do not claim downstream chain success until Source Cache, Incremental, Extended, Global and Hardened runs appear and pass. Stage15 OPEN, production promotion disabled.
- Next: inspect 49318258981 dispatch step and identify next Source Cache run; follow entire chain, diagnose any failed job, and continue acceptance.

### 2026-12-14 — Focused native Hardened shell integration 49300311820
- New real-script test executed actual `stage-knowledge` validation/promotion-denial Bash against synthetic immutable generation, but run [49300311820](https://github.com/ayabenz/nav2015-agent/actions/runs/49300311820) failed at job 151690580398: `ModuleNotFoundError: knowledge_generation`. Test ran from isolated tmp directory while workflow script sets relative `PYTHONPATH=scripts/workflows`; native workflow itself runs from repository root and was not implicated.
- Corrected test to resolve native script PYTHONPATH to absolute repository path (commit `901436a6a6d38b5b2b254f411dbb67e4a8f13c63`). Request commit `6f6ebb04c53e440c4550658943f2d20a296ee0ce` triggered [retry 49300468410](https://github.com/ayabenz/nav2015-agent/actions/runs/49300468410), in progress at checkpoint. No full NAV or 32-worker Hardened rerun.

### 2026-12-14 — Stage15 staging replay 49298565262 (fixed test checkout ordering)
- Failure: job 151684438219, `Native Hardened immutable staging contract regression` exited 5 with `31 deselected`, zero tests collected. Root cause: replay checked out historical Hardened SHA before running newly added test, so test did not exist in historical checkout. This was a CI test selection error, **not** a generation failure or failed staging acceptance.
- Fix: commit `9278008c8add9dd81b82a2b447268d31776e4129` runs current-branch native workflow contract test before checkout to pinned historical source; request commit `faea649100e5a665834d3f726a96f1a3ed1978ba` triggered [run 49298899478](https://github.com/ayabenz/nav2015-agent/actions/runs/49298899478). Pending verification at checkpoint. No full NAV/Hardened rerun.

# GitHub Actions Failure Ledger

Snapshot audited: 2026-11-30; 888 workflow runs returned across the repository history.

## Policy
A historical failure remains recorded. It is considered superseded only when a later successful run on a newer revision validates the same workflow purpose. Do not rerun every historical development failure against today's code.

## Failure classes

| Workflow | Historical failures | Latest failure | Root cause / recovery | Current interpretation |
|---|---:|---|---|---|
| NAV Agent Tests | 327 | 46454765250 | NameError: invocation traversal root variable was not initialized. Fixed in invocation_graph.py; later run 46454905628 passed 231 tests, 1 skipped. Earlier recent revision also had a SyntaxError in business_inventory.py; fixed in a later commit. | Latest test failure superseded by successful later run; current HEAD still requires new validation workflow/tests. |
| NAV Datascrip Business Process Inventory | 7 | 46454124171 | SyntaxError from escaped newline literals in business_inventory.py. Later source fix committed. | Stale run 46454439338 on commit 77663a4e remains in progress and must reach terminal status; latest-code rerun not yet verified. |
| NAV Datascrip Custom Process Wave 005 | 2 | 46392299714 | Rebase conflict while applying cohort-generation commit after ZIP was generated and verified. | Dedicated retry workflow later succeeded; inspect artifact/commit evidence. |
| NAV Datascrip Custom Process Wave 004 | 1 | 46385684348 | Trace step exited 2; subsequent rerun 46391397503 succeeded. | Superseded by success. |
| NAV Datascrip Custom Process Wave 002 | 1 | 46391040549 | Git push rejected after publication race. | Subsequent rerun 46391381126 succeeded. |
| Archive Datascrip Inventory Artifact | 1 | 46379338604 | Commit ZIP archive step exited 1 after successful artifact download and ZIP integrity check; a later archive run succeeded. | Superseded by success. |
| NAV transfer posting caller audit | 2 | 45743823858 | Caller discovery succeeded; commit/push failed due non-fast-forward race. | Later run 45744097558 succeeded. |
| NAV object extraction | 7 | 45743594183 | Extraction and caller exports succeeded; commit/push failed. | Later run 45743977133 succeeded. |

## Active or unsuperseded items
- 46454439338: inventory workflow on stale commit 77663a4e; inspect to terminal state.
- 46457553084: full-source extended entry-point validation; inspect result and artifact.
- New test workflow after ee34f7d9: verify final test suite.

## Retry accounting
- No blind retries were initiated for historical failures that have a later successful successor.
- Code failures were fixed before new verification.
- Push/rebase failures were addressed by later successful workflow runs.
- New failures are limited to 3 attempts per failure class, with a corrective approach between code attempts.


## 2026-12-04 — Hardened inventory zero-pending recovery

- Initial failure: NAV Datascrip Candidate-Level Business Process Inventory - Hardened run [47256832172](https://github.com/ayabenz/nav2015-agent/actions/runs/47256832172), commit `18a825bbb253`, failed in `plan_candidate_matrix.py`. The current candidate checkpoint already had 785/785 completed, but the planner treated an empty pending set with no reusable artifact ZIPs as an error.
- Repair 1: commit `d7f0e76ddddd` changed zero pending candidates into a valid empty matrix with `pending_count=0`; added `tests/test_plan_candidate_matrix.py`.
- Follow-on failure: rerun [47257611937](https://github.com/ayabenz/nav2015-agent/actions/runs/47257611937) passed prepare after repair 1, then exposed two downstream assumptions:
  1. `merge_candidate_results.py` rejected zero ZIPs even when zero candidates were pending. Commits `9bc5425e58bd` and `89112d63692a` added `EXPECTED_PENDING_COUNT` and allow an empty merge only when it is exactly zero. Added `tests/test_merge_candidate_results.py`. Existing completed records are preserved; nonzero pending with no ZIPs still fails.
  2. `build_candidate_inventory_summary.py` required one candidate ZIP per completed candidate. Old ZIP artifacts had expired/been cleaned while the 785 candidate reports and completed checkpoint remained. Commits `4e60c645e10a`, `959b7f387efd`, and `7e2e3078b167` added guarded reuse of the existing summary only when both fingerprints, 100% catalog coverage, every candidate status/trace status/report mapping, and every report file validate. The existing detailed metrics are preserved; the summary source SHA is synchronized to the current Global Analysis manifest. Added a regression test to `tests/test_candidate_inventory_summary.py`.
- Verification:
  - NAV Agent Tests [47258102973](https://github.com/ayabenz/nav2015-agent/actions/runs/47258102973): **274 passed, 1 skipped**.
  - Extended Entry-point Runtime Validation [47258200434](https://github.com/ayabenz/nav2015-agent/actions/runs/47258200434): success; validation evidence restored from the matching cache.
  - Hardened Inventory [47258327706](https://github.com/ayabenz/nav2015-agent/actions/runs/47258327706): **success**. Prepare: 785 catalog candidates, 0 pending; workers correctly skipped; aggregate and finalizer succeeded.
  - Final repository manifest and consolidated summary both verified at 785/785 completed, 0 remaining, Global Analysis fingerprint `32262408504bf1c420efa2144d146b1244c96b89581e5472bfb65db26bc3edaf`.
- Interpretation: this was a zero-work checkpoint reconciliation, not a new 785-candidate tracing pass. No candidate was retraced; the prior detailed summary was reused only after its coverage and report references were verified.

## 2026-12-04 — Procedure extraction, index provenance, and orchestration repairs

- Procedure-index defect: Codeunit 9180 source declared 54 procedures while the prior dependency graph indexed only 11. The initial indentation-only regex correction did not resolve the mismatch because section() also treated braces inside single-quoted C/AL string literals as section delimiters.
- Repair: src/nav_ai/semantic_diff.py now handles single-quoted and double-quoted strings, doubled quote escapes, and // comments while locating section boundaries. Procedure declarations accept variable indentation and quoted names. Regression coverage is in tests/test_depgraph_procedure_parser.py.
- Verification: Incremental Source Analysis run [47290646426](https://github.com/ayabenz/nav2015-agent/actions/runs/47290646426) succeeded. Its generated dependency graph contains **54 Codeunit 9180 procedures**, matching the source audit. This verifies the graph database itself; its accompanying index-manifest JSON was separately found to have an invalid literal backslash-n suffix.
- Manifest repair: .github/workflows/nav-incremental-analysis.yml now writes a real newline and validates the JSON immediately. The workflow checkout is pinned to the triggering commit. The next fingerprinted Incremental Analysis run must verify the corrected manifest before this artifact is considered authoritative.
- Fingerprint alignment: verify_inventory_fingerprint.py and the Autonomous Runner now use the same source/config inputs. The runner no longer fingerprints the generated dependency-graph database as a source input; it locates Incremental Analysis artifacts by the canonical source fingerprint. Workflow definitions affecting index generation are included in that fingerprint.
- Validation gating: Extended Validation no longer starts directly from the test workflow. The Autonomous Runner waits for a successful Incremental Analysis artifact matching the current fingerprint; Extended Validation downloads and verifies that exact symbol index and dependency graph before auditing or validating the full archive.
- Candidate trace quality: The candidate node limit was raised from 150 to 500 consistently across Global Analysis, workers, and candidate reuse fingerprints. Candidate analysis fingerprints now include the worker and workflow utility code hashes, preventing reuse across changed trace implementations.
- Runner reliability: stale successful runs are ignored only when relevant inputs changed; documentation-only or unrelated commits no longer invalidate evidence. Execution-snapshot writes retry up to three times after GitHub 409 concurrent-update conflicts.
- Regression results:
  - NAV Agent Tests [47290722812](https://github.com/ayabenz/nav2015-agent/actions/runs/47290722812): **277 passed, 1 skipped**.
  - NAV Agent Tests [47290931513](https://github.com/ayabenz/nav2015-agent/actions/runs/47290931513): **279 passed, 1 skipped, 2 warnings**.
  - The first section-parser regression run [47290301992](https://github.com/ayabenz/nav2015-agent/actions/runs/47290301992) failed because the replacement regex was double-escaped; corrected and superseded by the passing runs above.
  - Runner documentation sync [47290579611](https://github.com/ayabenz/nav2015-agent/actions/runs/47290579611) hit a GitHub 409 concurrent-write conflict; bounded re-read/retry was added and runner run [47290845382](https://github.com/ayabenz/nav2015-agent/actions/runs/47290845382) succeeded.
- Pending verification: the corrected index-manifest JSON and new 500-node candidate analysis fingerprint must pass in the next full Incremental → Validation → Global Analysis → Hardened Inventory sequence. The old 785/785 inventory remains historical evidence for the 150-node configuration, not completion evidence for the new configuration.

- Full-source procedure parity audit [47293002614](https://github.com/ayabenz/nav2015-agent/actions/runs/47293002614) exposed two normalization/parser gaps: source and graph object-node keys differed only by type casing (XMLport/Xmlport and MenuSuite/Menusuite), and one Report 50190 declaration named @5 was not accepted by the graph procedure regex. The audit measured 20,293 source procedures versus 20,292 graph procedures after accounting for object-key casing.
- Repair: scripts/validate_procedure_index.py now compares object-node keys case-insensitively; src/nav_ai/semantic_diff.py accepts @-prefixed procedure identifiers. Regression fixtures cover both cases. A new Incremental Source Analysis run [47293295663](https://github.com/ayabenz/nav2015-agent/actions/runs/47293295663) is rebuilding the graph before the full parity audit is retried.
- Inventory clustering review: the prior 0.25 default produced a 708-candidate transitive component. The summary builder now computes default connected components at 0.50 while retaining the 0.25 catalog similarity floor and full sensitivity table. The summary schema is version 2; summary-only code is excluded from the candidate trace fingerprint so cluster presentation changes do not invalidate trace artifacts.

- The first full-source parity regression run [47293295663](https://github.com/ayabenz/nav2015-agent/actions/runs/47293295663) stopped before graph rebuilding because one test expected original object-type casing after the validator intentionally normalized object keys. The implementation was correct; the fixture now expects normalized keys in commit 17ea79d2930fab7c8a38fbcc4311e39b328e7fcf. The next test/Incremental Analysis cycle will re-run the full graph audit.

- After correcting the normalized-object-key test expectation, NAV Agent Tests run [47293466812](https://github.com/ayabenz/nav2015-agent/actions/runs/47293466812) passed **286 tests, 1 skipped**. The subsequent Incremental Analysis run also passed its embedded regression suite before rebuilding the graph.

- Follow-up Incremental Source Analysis run [47293595949](https://github.com/ayabenz/nav2015-agent/actions/runs/47293595949) succeeded after the @5 parser fix. Its manifest JSON is valid; the graph has 4,696 objects and 20,293 procedures, including 54/54 Codeunit 9180 procedures. Full-source procedure parity is now queued in Extended Validation.

- Full-source parity retry [47294897961](https://github.com/ayabenz/nav2015-agent/actions/runs/47294897961) confirmed object-node casing and graph indexing were fixed: 4,696/4,696 objects and 20,293/20,293 procedure rows. It found one remaining comparison-only mismatch because the source parser returned the @5 declaration with its parameter signature (`@5(ploc@1000 : text[30])`) while the graph correctly stores the identifier `@5`. The validator now strips parameter lists while preserving quoted identifiers; regression tests cover both forms. This changes validation code only, so the existing fingerprint-matched index artifact remains valid.

- Full-source parity audit [47295311785](https://github.com/ayabenz/nav2015-agent/actions/runs/47295311785) now **passes**: 4,696 source objects = 4,696 graph objects; 20,293 source procedures = 20,293 graph procedures; zero missing/extra objects or procedures. Codeunit 9180 remains 54/54. The full Datascrip archive validator is running after this gate.
- NAV Agent Tests [47295388270](https://github.com/ayabenz/nav2015-agent/actions/runs/47295388270) passed **290 tests, 1 skipped**. Added explicit no-cap regression coverage for 130 CASE arms, 130 OR operands, 130 Table Record.Field comparisons, and 130 nested ELSE IF branches. The Extended Validation focused-test list now includes these condition-parser tests as well.

## 2026-12-04 — Global Analysis cache restore condition repair

- Current branch HEAD before repair: `2f27dc43fea3182085d424ea0528f3cbb13b45ff`.
- Global Analysis run [47297521804](https://github.com/ayabenz/nav2015-agent/actions/runs/47297521804) failed at the guard requiring fingerprint-matched Incremental Analysis indexes.
- The matching index artifact did exist: run [47293595949](https://github.com/ayabenz/nav2015-agent/actions/runs/47293595949), artifact `nav-datascrip-analysis-indexes-4cd4bdb8c57ee11f842e21f5dc888a7c050f3ebaac47e36d6c3f96020a51fb80`, SHA-256 `ba262d1940d2a32af85eb0d1960fba83e179184a10e908337a6aaaa09c5b46dd`.
- Root cause: `actions/cache/restore` restored a cache via the configured restore-key prefix. GitHub correctly sets `cache-hit=false` for a restore-key match (only an exact primary-key match returns true). The workflow incorrectly treated every non-true result as a cache miss, skipped manifest validation, and failed even though the files had been restored.
- Repair commit: `f23618c906cd37f6e423a63c77f4a303f93d963d`. Global Analysis now runs manifest/database validation whenever `cache-hit` is non-empty (exact or restore-key hit), and reports a miss only when the output is empty. SHA-256, source fingerprint, SQLite integrity and required-table checks remain mandatory.
- This is a workflow-control defect, not a parser/index defect. The previously verified index artifact remains valid for fingerprint `4cd4bdb8...`.
- Pending: confirm the runner dispatches Global Analysis against the repaired workflow; then verify company-wide outputs, immutable manifest and artifact. Do not mark Global Analysis complete until its run succeeds.

### Follow-up hardening — cache-hit output is not a miss detector

- The first repair `f23618c` changed the validation condition to run on non-empty `cache-hit`. Further review found this is not sufficient: `cache-hit` is an exact-primary-key indicator, so `false` can represent either a restore-key match or no cache.
- Corrective commit: `a2ccc35497d362536e7b616a7cf398e6a21dbe21`.
- The Global Analysis workflow now validates the restored manifest unconditionally after the restore action. It explicitly checks that the manifest exists, then verifies the expected fingerprint, per-database SHA-256, SQLite integrity and required tables. The separate guard based on `cache-hit` was removed.
- A missing cache now fails at the manifest-presence check; a prefix-restored valid cache passes all integrity/provenance checks.
- This changes the canonical fingerprint again. Incremental run 47298094362 is still building against the preceding commit and must not be treated as the final artifact for current HEAD. Autonomous Runner push run 47298448864 is queued for the new HEAD and must be inspected after it starts.


## 2026-12-05 — Incremental impact planner test fixture correction

- Workflow: NAV Agent Tests [47490540755](https://github.com/ayabenz/nav2015-agent/actions/runs/47490540755), commit `171427ed`.
- Failure: the first planner test asserted that an old-only dependent (`Codeunit 30`) remained in `affected_current_objects`. The intended contract is to retain that node in `affected_objects` for auditability while excluding it from the current-object subset. The test fixture also contained a literal escaped newline in the generated manifest source.
- Classification: test-fixture/assertion defect; planner behavior was correct.
- Repair: corrected the expected current-object set, added explicit assertions for the deleted dependent, and fixed the manifest fixture newline. Added additional full-invalidation coverage for manifest schema changes and incompatible previous graph schema.
- Verification: NAV Agent Tests [47490824207](https://github.com/ayabenz/nav2015-agent/actions/runs/47490824207) on commit `03256869` passed **299 tests, 1 skipped**.
- No production workflow or analysis output was accepted from the failed run.


## 2026-12-05 — Stale Global Analysis artifact selected by candidate workflow

- Workflow: Candidate-Level Business Process Inventory - Hardened [47492057564](https://github.com/ayabenz/nav2015-agent/actions/runs/47492057564), commit `9d19c891`.
- Failure mode: candidate prepare selected the newest successful Global Analysis artifact without checking that its fingerprint matched the current source/analyzer identity. It selected stale fingerprint `db19dd5e...` instead of the reusable published fingerprint `421507523a...`. All 785 existing candidate manifests were rejected and a 32-shard re-trace was started.
- Root cause: Global Analysis artifact discovery used a prefix match rather than exact fingerprint identity. In addition, the runner's generic active-workflow guard would leave a stale candidate run untouched.
- Repair: candidate prepare now computes the expected fingerprint and selects only an artifact named exactly `nav-datascrip-global-<expected fingerprint>`. The runner compares active-run analysis fingerprints and the workflow/fingerprint contract files; stale runs are replaced. Candidate workflow concurrency now allows the replacement to cancel a stale run.
- Verification of the repair: regression suite [47492417965](https://github.com/ayabenz/nav2015-agent/actions/runs/47492417965), **307 passed, 1 skipped**. A follow-up replacement run must still confirm 785/785 reusable results and cancellation of the stale run before this incident is closed.

## Candidate artifact recovery completed in part

- The stale run `47492057564` was cancelled after the replacement guard dispatched `47492686957`. Six shards had completed before cancellation; their outputs are under the stale fingerprint and must not be reused.
- Replacement prepare selected exact Global Analysis fingerprint `421507523a...`, validated 648 candidate artifacts, and scheduled zero pending candidates.
- The zero-work aggregate is still downloading reusable ZIPs; final aggregate validation remains pending.


## 2026-12-05 — Mixed ZIP/registry aggregate failure resolved

- Original failure [47492686957](https://github.com/ayabenz/nav2015-agent/actions/runs/47492686957): summary builder required one ZIP per candidate and failed on Page 1308 because 137 completed candidates were represented by durable registry/report records without ZIPs.
- Fix: when ZIP coverage is incomplete, reuse the prior consolidated summary only after exact fingerprint/schema/coverage checks, 785 completed registry records, exact prior-summary row coverage, matching trace statuses/report paths, safe and existing report files, uniqueness of any present ZIP, and ZIP-vs-registry trace-status agreement.
- Tests added for mixed ZIP/registry reuse and rejection of a present ZIP whose trace status conflicts with registry. NAV Agent Tests [47493433823](https://github.com/ayabenz/nav2015-agent/actions/runs/47493433823): **309 passed, 1 skipped**.
- Hardened rerun [47493625221](https://github.com/ayabenz/nav2015-agent/actions/runs/47493625221): success; 648/648 ZIPs downloaded and checksum-verified, 137 no-ZIP candidates accepted only through validated registry/report evidence, summary build and registry commit succeeded.
- Final result: 785/785 complete, 0 remaining, 785 summary rows, 0 trace/manifest mismatches. The aggregate failure is closed.
- This does not close selective candidate execution or its full-vs-incremental equivalence requirement.



## 2026-12-12 — RBP Stage 12 and Stage 10.12 focused validation failures
- Stage 12 source probe 48992325909 failed because a test accessed another test class's `.source` fixture. Classified as test-only fixture defect; changed the regression to reopen the verified ZIP.
- Stage 12 reader run 48992680546 failed because an assertion expected a citation pointer within a shorter bounded excerpt; expanded the inspected excerpt while retaining exact source-path assertion.
- Stage 12 reader run 48992842731 failed from an incorrectly escaped literal newline in a test assertion. Corrected the literal. Final focused MCP reader workflow 48993149555 passed (71 orchestrator, 94 reader, 15 MCP integration tests).
- Stage 10.12 workflow 48994027951 passed all steps, including 72 orchestrator, 94 reader, and 15 MCP integration tests. No failures on this run. These test-only failures do not indicate source/graph behavior defects; all were superseded by successful focused validation.

## 2026-12-13 Stage14 local validation repairs

- Full suite at the pre-Stage14 baseline: 1055 passed, 2 skipped, four failing purchase subtests. Root cause: historical Purchase reconstruction contract read the new MCP execution plan instead of completed/business-process-reconstruction/EXECUTION_PLAN.md. Corrected the path; all four historical acceptance checks pass without deleting assertions.
- Original source callsite audit exposed incorrect literal newline counting, multiline comment line loss, and an apostrophe in Codeunit1317's comment consuming subsequent source as a string. Added exact-line fixture and real-source regressions; lexical masking now preserves line positions and comment/string boundaries.
- Original Query7150 columns used id/indentation/Column/name export layout, absent from the old synthetic-only parser. Explicit names now resolve; automatic unnamed columns remain unverified.
- Direct-ZIP validator omitted source digest (null). It now records the SHA256 of the actual archive; the audit requires equality with promoted graph source identity.
- Repaired suite before final lexical hardening: 1066 passed, 2 skipped, 6931 subtests passed. Final suite and independent CI pending.

## Stage14 deployment probe transition — 49006701894

30 tests passed, but health probe hit HTTP502 during Railway replacement (17:56:14Z; deployment SUCCESS17:56:16Z). Added bounded retry only for502/503/504 during identity polling;401 is never retried. Explicit expected deployed SHA separates unchanged app revision from probe-only Git commits. Subsequent verification pending.

Stage14 deployment transition superseded:49006924522 SUCCESS,32 focused tests, exact deployed identity matched, two evidence-consuming HTTP200 calls.49006701913 was auto-cancelled by the corrected sparse-checkout regression run49006795028; it was not an independent unexplained code failure.

## 2026-12-14 — Stage 15 Hardened recovery and historical lineage mismatch

- Hardened #49208284985 failed: Incremental Analysis index cache missing; fail-closed bootstrap.
- Hardened #49208848662 failed: immutable index artifact downloaded but extracted at `data/`-relative root; bootstrap could not find manifest.
- Hardened #49209121907 **SUCCESS**: artifact layout normalized, bootstrap, 31 worker shards, aggregation and finalization succeeded. No production promotion.
- Knowledge Lifecycle #49211820815 **FAILED**: 2 focused tests failed (235 passed). Historical `reconstruction_state.json` and `canonical_evidence_manifest.json` have analysis fingerprint `dac7f527...` and source SHA `5845d289...`; committed `candidate_manifest.json` has analysis fingerprint `f7699042...` and source SHA `600cee91...`. This is a mixed-lineage artifact state; do not rewrite historic evidence, bypass assertions, or claim reuse equivalence. Diagnose provenance and preserve both generations in immutable storage before repairing the baseline checkout/acceptance fixture.
- Next action: compare historical candidate reports and manifest against pinned historical baseline, isolate current-generation outputs, restore an internally consistent historical snapshot only with exact digest evidence, rerun Knowledge Lifecycle and full Stage 15 acceptance. Automatic production promotion remains disabled.

### 2026-12-14 — Exact historical candidate divergence audit

- Compared all 785 records from `reports/datascrip/runtime_validation/stage15/baseline.json` against current `reports/datascrip/business_process/candidate_manifest.json`.
- **379/785 report SHA-256 digests differ**; all 785 source SHA and analysis fingerprints differ. Candidate paths, dependency-proof flags and semantic-fingerprint fields match for all 785.
- This is real historical-vs-current generation divergence, not a cosmetic fingerprint mismatch. Do not overwrite historical baseline or rewrite current candidate manifest to force acceptance.
- Knowledge Lifecycle #49211820815 failed 2 focused tests (235 passed): pinned historical analysis fingerprint assertion and `mixed reconstruction lineage` from `stage_repository`. Existing reconstruction state/canonical evidence remain historical while candidate manifest and inventory summary refer to current Hardened generation.
- Required: immutable capture of both generations, provenance-complete reconstruction metadata for the current generation (or explicit historical-only validation), separate lineage-aware acceptance tests, and authenticated E2E evidence. Stage 15 remains OPEN.

- Knowledge Lifecycle #49212520670 **FAILED**: 235 passed, 2 failed. The first failure exposed an incorrect newly introduced test comparison (`current_identities.global` equals current manifest global, as expected); fixed test to compare current manifest global against immutable historical baseline, commit `8094c0c`. Second failure is genuine fail-closed `mixed reconstruction lineage` in authenticated HTTP integration test. Do not disable the integration test; reconstruct a provenance-consistent snapshot before rerunning acceptance.

- Knowledge Lifecycle #49212778158: **236 passed, 1 failed** (`test_real_datascrip_generation_authenticated_http_consumes_evidence`), confirming historical identity test repair. Exact current tracked manifest provenance: `reconstruction_state.json` and `canonical_evidence_manifest.json` analysis `dac7f527...` / source `5845d289...`; `candidate_manifest.json` analysis `f7699042...` / source `600cee91...`. Staging must remain fail-closed. Remediation requires restoring complete historical candidate snapshot (including 379 changed report digests) into an immutable generation, or regenerating reconstruction/canonical evidence against the new candidate lineage and validating all checksums. No metadata-only rewrite is acceptable.


### 2026-12-14 — Focused lifecycle contract failures after commit-triggered replay
- Runs #49245905244 and #49246090170 failed in "Verify lifecycle and differential contracts": 3 failed, 264 passed, 1 deselected (latest inspected run). Exact failures in tests/test_download_current_run_candidate_zips.py:456, 504, 510. Root cause: structural assertions expected literal workflow_dispatch-only expressions, while replay now uses path-gated push fallback expressions with authenticated pinned source inputs. Actual cross-run replay #49245937234 SUCCESS and reports 785/785 byte-identical with reference.
- Fixed test assertions to accept exact pinned fallback values AND original manual dispatch expressions without relaxing SHA provenance checks; commit c7c7310982f66d947bd2fe27fd1f18a0085c5093. Replacement Knowledge Lifecycle Validation run #49247862404 IN_PROGRESS at last inspection.
- NEXT: inspect #49247862404 focused/full results; diagnose any new failures before acceptance. Production automatic rebuild disabled; Stage 15 OPEN.


### 2026-12-14 — Remote MCP tool attestation fixture mismatch (resolved)
- CI #49252118992 job #151524558023 FAILED focused suite: `tests/test_verify_remote_generation.py::test_remote_attestation_exact_identity_and_fail_closed[none]`, `ValueError: remote MCP tool missing structured evidence` (1 failed, 283 passed, 1 deselected). Root cause: verifier added a mandatory authenticated tool call but mocked opener still returned initialize-shaped response for the third request.
- Fixed in commit 3a06f3171c1f1b2caaa92afea356542f3999abd4: mock now returns exact-generation structured tool content, plus tool error/mismatch cases. CI #49252136248 job #151525196414 SUCCESS: 286 passed, 1 deselected. No repeat needed for this failure class.
- Additional JSON-RPC response ID binding hardening commits 45f8ae61d877e0b8c876a1095650c7830c99e50c and 19c698a2a7f8c8a8b84804daca6dc562b76c9776: CI #49252701930 queued at inspection; unverified.


### 2026-12-14 — Escaped newline broke JSON-RPC correlation guard (fix pending CI)
- CI #49252687151 and #49252701930 FAILED at focused pytest collection. Job #151526883686: `SyntaxError: unexpected character after line continuation character` in `scripts/workflows/verify_remote_generation.py`, caused by literal `\\n` in two multiline conditions added by 45f8ae6. This is a code syntax defect, not remote authentication failure.
- Commit cbf8817c390e5deac29bb6bed85e22edc0d74a2a replaces literal escaped newline with real newline in both guards; CI #49253139158 QUEUED at inspection. Verify final result and fix if necessary.


### 2026-12-14 — Initialize-ID negative fixture masked mutation
- CI #49253139158 job #151527992016 FAILED focused test `test_remote_attestation_exact_identity_and_fail_closed[initialize_id]`: 1 failed, 287 passed, 1 deselected. Root cause: fixture constructed a top-level mutated `id=999` but the conditional success dictionary was nested/returned as a separate expression, yielding actual `id=1`. The verifier correctly accepted the actual valid response; the negative fixture was wrong.
- Fixed in e2c3d8f2e6cc584b8b3f78627d236f83f8e722f2 by composing the JSON-RPC response envelope with a single ID and conditional result/error keys. CI #49253582041 QUEUED at last inspection. Await evidence before marking fixed in CI.


### 2026-12-14 — Railway Docker generation build lacks git executable
- Railway production deployment `46e3b210-f000-4a4e-9490-1f84a0ebffbb`, source commit `f6347715b28dd416f5be234ce95ec61745e9d7ac`, FAILED at BUILD_IMAGE. Build logs end in `FileNotFoundError: [Errno 2] No such file or directory: 'git'` during `python scripts/workflows/build_knowledge_generation.py --store /app/knowledge --receipt /app/generation-receipt.json`.
- Root cause: `knowledge_lifecycle.audit_baseline()` invokes `git rev-parse HEAD` in `python:3.11-slim` image without git; Dockerfile also did not copy `.github/workflows` used by fingerprint audit.
- Draft PR #54 proposes fail-closed explicit source SHA and copies workflow inputs. PR checks SUCCESS: focused #49256635495 (65 passed) and full pytest #49256635505 (1256 passed, 1 skipped, 6931 subtests passed). **Not merged/deployed**: Docker image build and Railway build-ARG contract remain unverified. No remote generation attestation.


### 2026-12-14 — Isolated Stage15 Docker build failed on unreconciled canonical lineage
- PR #54 Docker CI #49257662471 job #151543324551 FAILED at Dockerfile RUN generation staging: `ValueError: mixed reconstruction lineage` in `knowledge_generation.stage_repository`. Prior `git` executable failure was resolved by explicit source SHA and workflow input COPY; depgraph provenance check passed.
- Root cause: Docker build omitted `--reconcile` while successful lifecycle CI invokes `build_knowledge_generation.py --reconcile`. Repair commit 34f2f34d8bda9b0d44abcdc34635197836434fa0 adds `--reconcile` to isolated Docker generation build. New Docker CI queued at checkpoint. Do not merge or deploy until actual Docker build passes and Railway source SHA availability is established.


### 2026-12-14 — Docker generation fingerprint still invokes Git after reconciliation
- PR #54 isolated Docker #49258216911 job #151545228735 FAILED after `--reconcile` successfully rebuilt eight canonical processes: `verify_inventory_fingerprint._tracked_paths()` invokes `git ls-tree` in image without git. Root cause: commit identity fallback fix did not cover all fingerprint producers.
- Proposed PR branch commits `5cc0ff94a071b7b70486415a3e623fc1bbba6b34` and `5a9d63596f79c8180c27c1102169679e03e628d0` install git and construct an explicitly **ephemeral image-input Git tree** from copied data/source/scripts/workflows/actions, keeping image-byte fingerprinting functional. This tree is NOT the upstream source commit; external source SHA remains separately declared. This is a CI validation candidate, not accepted provenance equivalence. Docker CI result pending. Do not merge or deploy without exact-source fingerprint comparison and source SHA trust verification.

### 2026-12-14 — Hardened run 49320616995: aggregate publication blocked by documentation drift
- Run: https://github.com/ayabenz/nav2015-agent/actions/runs/49320616995; `prepare` and worker jobs succeeded, aggregate failed in `Commit candidate registry and reports`.
- Pinned commit `c9496356f87481697b64f016d1529057c8e9ed14` versus branch head at failure `a9fae13a08a3bd95466972aa0d2e83845871f8da`: changed paths were `EXECUTION_STATUS.md`, `HANDOFF.md`, `WORKFLOW_FAILURES.md`, and `reports/datascrip/business_process/batch_state.json`. `HANDOFF.md` and `WORKFLOW_FAILURES.md` were missing from the documentation-only publication allowlist.
- Fix `994d4d4d2f52e9bec2da296c29c03ba53758ea96` adds these two paths to the existing exact Git diff exclusion; source/executable/artifact input changes remain fail-closed.
- Aggregate snapshot artifact `16771953740` preserved. **Recovery pending**: failed-job rerun uses original workflow revision and cannot apply the fix; a new explicitly authorized recovery/publish path must verify the archived snapshot against current inputs before publishing. Do not launch full Hardened merely to retry publication.


### 2026-12-15 — Railway staging failures resolved; attestation blocked
- Staging deployment e2a7414c-e2e3-422f-973d-630ea90cbc0b failed mixed reconstruction lineage. Commit 9d5409eead80a95ee46a1d7aaeb4e3cd721ade45 preserves independent candidate and BPR historical identities without rewriting candidate report hashes.
- Staging deployment c0e4a21b-6c80-481c-9ac5-59be66863894 failed FileNotFoundError git in Docker. Commit d5873b43044ee544d5fb33cb2819e542aef5c8ae marks Git-backed identities unavailable instead of claiming equivalence.
- Deployment 8e48bbba-2aaf-44bf-8fe9-f431cf6735c3 SUCCESS and same-build recovery 03375c19-7153-4840-8395-a6727c628de1 SUCCESS. Local build receipt passed for generation de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b.
- Authenticated remote staging attestation remains blocked: endpoint DNS resolution from execution environment failed; bearer token value redacted; available generation artifact 16735877154 from workflow 49254684470 is a different generation (745f9a258f5953e117cd5c6c05e0a62250f984d0b6c7f4cfe1cdd4a951a81548). No mismatched artifact reuse or false attestation. Stage15 OPEN; automatic production rebuild disabled.


### 2026-12-15 — Focused lifecycle CI failure: brittle strict-dispatch assertion
- Workflow `Knowledge Lifecycle Validation` run `49448123107`, job `152214482434`, FAILED at focused lifecycle suite: 331 passed, 1 failed, 1 deselected. Real-source differential passed (1 test). Failure: `tests/test_knowledge_trigger.py::test_conservative_workflow_unknown_mode_does_not_dereference_strict_evidence` asserted exactly 2 strict guards while current `.github/workflows/stage15-conservative-dispatch.yml` has 3 guards (independent provenance, pinned workflow/commit, artifact content). All 3 guards are fail-closed and must remain intact.
- Fixed only the existing assertion (2 -> 3), commit `434ad2d7318aacce5ab28160eaf1babed9bb2067`. No new tests, no Hardened rebuild, no full regression requested. CI outcome for fix PENDING verification; do not mark test passed until a new run confirms it.


### 2026-12-15 — Authorized staging live rollback attempt, in progress
- User explicitly authorized temporary Railway STAGING deployment/rollback; production must remain unchanged.
- Submitted staging deployment of historical commit `9d5409eead80a95ee46a1d7aaeb4e3cd721ade45`: deployment `9f14f11c-17a9-433f-934c-79dc5b69745e` (BUILDING at last check). WARNING: that historical commit previously FAILED startup due to missing git metadata in Docker, so it is NOT a verified healthy previous generation. Never call this successful live rollback.
- Submitted restore of known healthy image from deployment `03375c19-7153-4840-8395-a6727c628de1`: new staging deployment `90ca331a-c3d7-4fc3-b9c0-79d094137c28` (BUILDING at last check). MUST inspect terminal statuses, ensure known healthy image active and 1/1 replicas before acceptance. Avoid any production action.
- Enabled-mode E2E remains unexecuted because the current conservative dispatch requires independent strict acceptance and production rebuild enablement; do not disable security checks to force a green result.


### 2026-12-15 — Staging rollback attempt resolved; healthy recovery verified
- Historical staging deployment `9f14f11c-17a9-433f-934c-79dc5b69745e` ended REMOVED after BUILD FAILURE, with Docker build log `FileNotFoundError: [Errno 2] No such file or directory: 'git'`. It never became a valid previous runtime generation; **live cross-generation rollback NOT verified**.
- Recovery deployment `90ca331a-c3d7-4fc3-b9c0-79d094137c28` SUCCESS, running commit `d5873b43044ee544d5fb33cb2819e542aef5c8ae`, Uvicorn startup complete, Railway staging service online, replicas 1/1. Production unchanged. This is verified healthy recovery, not live cross-generation rollback.
- Strict conservative dispatch gate still requires an independent strict acceptance artifact, strict receipt, and `automatic_production_rebuild=true`. Current policy is `validation_only`, `migration_acceptance_receipt=null`, `automatic_production_rebuild=false`. Thus actual enabled production dispatch is intentionally fail-closed; a safe isolated E2E harness or approved strict acceptance path is needed before attempting it. Do not claim E2E passed.


### 2026-12-15 — Live staging deployment rollback and recovery PASSED (runtime level)
- New Dockerfile commit `31b395a54204fdf8cf495a45823916222a83edae` built/deployed on staging as `a9a601a8-98f9-4e70-a9ec-ba099ff398bc`: SUCCESS, service online 1/1.
- Actual Railway staging rollback to prior successful image commit `d5873b43044ee544d5fb33cb2819e542aef5c8ae`: deployment `04e271c2-f40a-48de-a8df-a13ca5365455` SUCCESS, online 1/1.
- Actual Railway staging recovery to newer successful image commit `31b395a54204fdf8cf495a45823916222a83edae`: deployment `65cde74f-21d0-4bb3-922b-1b9504107b8e` SUCCESS, online 1/1, sole active deployment. Production unchanged.
- Scope limitation: **live runtime deployment rollback/recovery PASSED**, but authenticated remote MCP generation identity before/after and cross-generation semantic equivalence were NOT verified by these Railway status checks. Do not upgrade strict `live_rollback_verified` acceptance until remote MCP generation evidence is captured and compared.


## 2026-12-15 — Stage16 native ChatGPT OAuth staging evidence
- Native connector exposes 31 tools; get_datascrip_context, get_object_source (Codeunit 80 lines 1–15), retrieve_business_evidence (sales order, limit=3, max_chars=2400) succeeded directly in ChatGPT after user OAuth authorization. 4696 indexed objects, 785/785 completed candidates. Initial retrieval limit=1/max_chars=500 returned invalid_limit; corrected request succeeded.
- Railway staging deployment 9e541e24-bc19-4f76-af64-96c352a7c8c8 SUCCESS, branch stage16-oauth commit b5089499de4d3b4debab0231419d6ad3a33e9c80. OAuth discovery/negative smoke run 49471271820 passed on earlier staging deployment. Auth0 callback and user-delegated API grant corrected; staging audience and exact client ID corrected. No secrets recorded.
- Native generation 692bedd3e96df7655c8ce1346005382f3437708bf62b65eb28d0a45a05a1f7e5 consistent across three tools; prior generation 383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a differs. Codeunit80 SHA256 5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198 and sales_order artifact SHA256 cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4 match baseline. ZIP SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86 matches. Lifecycle compatibility explicitly unproved; no full equivalence claim.
- 16.7 native staging client functional criterion PASS; 7/8 accepted in scoped staging integration. 16.8 OPEN: verify legacy bearer on latest staging deployment, review OAuth implementation and generation identity, reconcile final matrix; production OAuth not deployed or authorized. Preserve Stage15 strict gate and automatic production rebuild OFF. No Hardened/full regression.


### Standalone candidate benchmark — run 49547571496
Prepare job 152552802440 failed at matrix planning: shallow checkout lacked pinned Global Analysis source commit 1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd. Input provenance and Extended Validation 49435088592 passed. Fix f37ada1 fetches exact pinned commit only; retry request 769e4c6. Runtime verification pending; no production change.


Codeunit 80 profiling run 49560975806: prepare passed, bootstrap job 152601540196 failed Ruff F823 (local shutil import shadowed module import). Removed local imports; retry fresh single candidate. Profile and optimization remain pending.


Codeunit 80 run 49561791807: worker success, aggregate lifecycle count mismatch. cProfile 603.02s, json.dumps 457.716s cumulative, report writer 287.602s. Standalone experiment: compact report JSON via runtime patch, scheduled reuse count from verified lifecycle plan, profiling disabled for timing. Output bytes will differ; semantic comparison pending. No production changes.


Run 49565317424 worker 152617482479 failed stale lifecycle input evidence: scheduled reuse count incorrectly controlled index download. Restore discovered count for downloads, use separate scheduled count for aggregate validation. Retry compact JSON benchmark; no tracing executed in failed run.


Equivalence run 49573841179 job 152646338918 failed orjson allocation parsing 2.176 GB report. Retry with ijson streaming event digest (order-sensitive; mismatch requires investigation, not proof of semantic inequality). No retracing. Baseline archive SHA verified. Condition phase instrumentation a59f056 pending next focused run.


Bootstrap failure run 49578943876 job 152666144220: generated source_discovery.py SyntaxError line 957 near safe_cache after parallel transformation. No candidate tracing was started. Added precise generated-code diagnostics in commit 966020c and triggered focused retry commit 4d34947, run 49579700888. Acceptance still blocked pending source syntax fix, run success and report/checkpoint semantic equivalence; production unaffected.


Run 49579700888 bootstrap job 152668321179 failed generated Python syntax: a 12-space substring removal matched inside the 16-space `condition_analysis_count` line, preserving four stray spaces before `except` (generated source line 957). Fixed removal order in 15f4202 and removed duplicate original `procedures.append(item)` in 9baeff5. Focused retry ccc15fb triggered. No tracing was executed in either failed bootstrap; no artifacts produced. Verify syntax and worker results before acceptance.


ACCEPTED — Candidate pipeline five-area focused optimization, 2026-12-15. E2E standalone candidate workflow run 49580307694, tested commit ccc15fb7a90117d53d1dffb9df5b9d9ad7393ab8: prepare/bootstrap/worker/aggregate/finalize SUCCESS; targeted smoke verified 1 candidate (Codeunit 80); no full inventory publication, no production changes. Tracing 55.22s vs baseline 378.86s (6.86x, -85.42%); vs previous success 91.32s (-39.53%). 128 objects/998 procedures/1628 edges/1480 analyzed, max_depth=5, max_nodes=1000 unchanged. Phases: CALL 15.10s, Record filters 6.90s, conditions 15.20s, checkpoint validation 1.69s. Result artifact 16898999703; targeted smoke artifact 16899008437. Semantic equivalence run 49581366804 success, two independently downloaded artifact ZIP checksums valid: objects/Codeunit_80.json baseline=optimized Merkle SHA256 8e9ef52683ec174eff097b0589d41110d2054b3a413e02c2ef67ec5528590935; checkpoints/Codeunit_80.json baseline=optimized SHA256 31193b38db9bb186b7d5cd03b49b1752b7f089bfcf793577a2450c65c8422479. Comparator ignores JSON object member order but preserves array ordering, values and types; avoids whole-2GB JSON in RAM. Five scoped areas implemented: bounded ordered two-thread local filter and propagation, direct CALL binding and VAR local/round analysis, per-procedure conditions, cached parsed source and batched SQLite procedure lookup, memoized cache validation. Source parser caches worker-local, per-key memo locks, parsed-object cache locked, no process copies; GIL limits general CPU throughput but actual workload speedup verified. Bootstrap syntax failures 49578943876 and 49579700888 resolved by commits 15f4202 and 9baeff5; final run and equivalence green. Acceptance LIMITED to Codeunit 80 focused testing; no 785-candidate E2E/full regression and no canonical/production promotion. Stage17 remains paused. Subsequent work only upon separately defined scope.

### 2026-12-18 — Standalone Hardened metadata publication recovery (testing-only)
- Failed run [50314203330](https://github.com/ayabenz/nav2015-agent/actions/runs/50314203330): 34/34 workers and `Merge candidate results into durable registry` successful; new Aggregate metadata step failed on `Aggregate ZIP missing or size mismatch: Page 55`. Root cause: metadata verifier used `candidate-results/<slug>/<slug>.zip`, but current-run downloader writes `candidate-results/current-run/<slug>/<slug>.zip`.
- Secondary issue: `actions/download-artifact` matched 22 of 34 worker diagnostics within 1,611 run artifacts; replaced with explicitly paginated GitHub API retrieval plus archive-digest verification. Fix commits `a6bf48a`, `c1ca197` on testing branch.
- Focused immutable artifact recovery [50316926656](https://github.com/ayabenz/nav2015-agent/actions/runs/50316926656) SUCCESS: 785/785 compact candidate metadata, 34/34 shards, authoritative original Aggregate merge successful, consolidated index artifact `17236585333` (JSON 901,949 bytes; uploaded archive 78,173 bytes). No tracing rerun, no production promotion.
- Follow-up reuse run [50317071247](https://github.com/ayabenz/nav2015-agent/actions/runs/50317071247): Prepare verified `metadata-only index entries=785`, `metadata hits=785`, `785 reusable`, `0 rejected`, zero workers. Old snapshot candidate digest mismatch forced Aggregate reconciliation of reusable ZIPs; acceptance of the entire follow-up workflow is PENDING until its Aggregate conclusion is verified.

### 2026-12-18 — Five-object changed-candidate simulation (testing-only) — PASSED
- Simulation setup: exactly `Codeunit 12`, `Codeunit 22`, `Codeunit 5704`, `Codeunit 5705`, `Report 121` marked changed in the planner; actual NAV source and canonical fingerprint left untouched. CU80/CU90 explicitly excluded. Requested full 785-candidate catalog with skip-completed enabled.
- Initial run [50320218715](https://github.com/ayabenz/nav2015-agent/actions/runs/50320218715) failed Prepare because regex `[,;\\n]+` accidentally split object names containing `n`; fixed commit `cb2d420`. Next run [50320424742](https://github.com/ayabenz/nav2015-agent/actions/runs/50320424742) failed archived lifecycle snapshot verification because the new simulation input was not included in the verifier; fixed commit `b626d09` with explicit simulation decision proof.
- Final run [50320597441](https://github.com/ayabenz/nav2015-agent/actions/runs/50320597441) `success`: Prepare reported 785 consolidated metadata hits, 5 pending rebuild, 780 validated reuse, 5 ordinary shards and no CU80/CU90 priority workers. Five out of five worker jobs succeeded. Aggregate verified lifecycle proof, merged 5 new result records, produced 785/785 completed canonical candidate registry, and published metadata-only consolidated index with 785 entries, artifact `17236254578` (78,164 bytes). Snapshot artifact `17236778854` was uploaded after summary builder success. All verified on isolated testing branch; NOT a real source-diff impact-analysis test and NOT production promotion.

### 2026-12-18 — Worker metrics performance A/B and recovery
- New worker-side SHA-bound metrics path introduced by commits `8eb4418`, `c424056`, `7d68f08`; focused CI #50328203544 SUCCESS; optimized 785-worker full rebuild #50328312997 SUCCESS, Aggregate validated 785/785 worker metric receipts.
- A/B [#50330303393](https://github.com/ayabenz/nav2015-agent/actions/runs/50330303393) initially failed due to comparator expecting `baseline/reports/datascrip/business_process` instead of archive's actual flat layout. Fix `9be7fe6` uses recursive file discovery under artifact root. A/B rerun [#50330455416](https://github.com/ayabenz/nav2015-agent/actions/runs/50330455416) SUCCESS: exact JSON/MD summary hashes, 785/785 trace+metrics values, clusters equal. All 785 ZIP SHA differ across independent full runs and are not asserted byte-identical.
- Performance: Build Summary 166s -> 1s, Aggregate 231s -> 94s, end-to-end 669s -> 600s. Worker span rose 366s -> 426s; investigate only if pursuing further end-to-end optimization. Production unchanged.

### 2026-12-19 — Zero-work recovery falsely published partial manifest (resolved on isolated branch)
- Trigger: Hardened warm fast-path run [50477786647](https://github.com/ayabenz/nav2015-agent/actions/runs/50477786647) SUCCESS with 785/785 reuse, Prepare verified snapshot and skipped Aggregate, but `partial-consolidate` mistakenly interpreted skipped Aggregate as failure and published a partial `consolidated-candidate-manifest` (artifact 17306001836). This would poison the subsequent latest-manifest discovery.
- Root cause: partial recovery condition `needs.aggregate.result != 'success'` included expected `skipped` for zero-work; Prepare selected newest artifact regardless of partial/complete status.
- Fix commits af9f70a3 and 1ef62561: recovery only runs on failed/cancelled Aggregate with nonzero work; zero-work publishes a verified full metadata manifest; Prepare checks artifact archive SHA-256, schema v3, full catalog identity/coverage and skips partial artifacts to locate newest complete index.
- Recovery regression [50477973772](https://github.com/ayabenz/nav2015-agent/actions/runs/50477973772) SUCCESS: ignored partial artifact 17306001836, restored complete artifact 17305996669, 785/785 reuse, zero-work verified, worker/Aggregate/partial recovery skipped; published complete replacement manifest artifact 17305897686 (as reported by run artifact listing). No ZIP download.
- Independent second warm repeat [50478060274](https://github.com/ayabenz/nav2015-agent/actions/runs/50478060274) COMPLETED SUCCESS (48s): 785/785 reusable, 0 pending, Prepare zero-work fast path verified, Bootstrap/Workers/Aggregate/partial recovery skipped, full manifest publication retained. Recovery durability check ACCEPTED.
- No production promotion or automatic rebuild enablement. Preserve partial artifact as historical evidence; do not delete immutable receipts.

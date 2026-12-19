## 2026-12-19 — Hardened #50487866038 Stage Knowledge index artifact recovery VERIFIED
- Pipeline source commit 68ee16f73c9a4fbb6b870f8c9d2e628270662caf; NAV Tests #50487238744 SUCCESS, Source Object Cache #50487296639 SUCCESS, Full Incremental #50487339907 SUCCESS, Extended #50487644328 SUCCESS, Global #50487712643 SUCCESS.
- Full Hardened #50487866038: Prepare, Bootstrap, all 34 candidate Worker shards (2 priority + 32 ordinary), Aggregate SUCCESS. Only Stage Knowledge FAILED because it unconditionally downloaded nonexistent current-run candidate-analysis-indexes-50487866038 while Bootstrap selected immutable Incremental indexes instead. Subsequent receipt upload failure was cascading.
- Commit 9b67941 modifies Stage Knowledge to honor bootstrap immutable_index_run_id, download exact authenticated Incremental index artifact or current-run index only as appropriate, normalize and verify SHA-256/fingerprint/SQLite schema and integrity. Focused CI #50489174995 SUCCESS (focused and minimal runtime). Test e0a5198 covers index-source choices.
- Isolated read-only recovery workflow commit ab92867, triggered dfec20f: #50489327297 SUCCESS. Reused original Aggregate artifact candidate-aggregate-snapshot-50487866038-1 ID 17310092397 and immutable Incremental index artifact ID 17309219815 (source fingerprint 92c48aa8dc07334f9b9a523bc0ac0681b04d246cccc1421c3f105f882011a754). Logs IMMUTABLE_INDEX_RECOVERY_PASS and STAGE_KNOWLEDGE_RECOVERY_PASS; generation a9c2249a53e32cc73a64ec3f23a3cae7f5c406b98875f41593235e62aa0bc86d, staging status passed, active pointer unchanged, local-only receipt rejected for promotion.
- Published recovery generation artifact ID 17310103704 SHA256 1093bfe47892c121fbd0a8f993987fba348dea20e1a6a65964fb757f0ddb7f98 (33,796,702 bytes) and receipt artifact ID 17310502330 SHA256 8c27776cf7a679438165922dd4b880e1e030b681dea58d6ed453164cbce07997 (2,947 bytes). No Worker rerun or 785 re-tracing.
- Stage Knowledge local immutable recovery accepted. Original Hardened run remains FAILED historically; full integrated new-run regression, authenticated remote staging/rollback and strict Stage15 acceptance remain OPEN; automatic production rebuild OFF, OAuth unchanged, no production promotion.
- Next action: verify warm Hardened index-source conditional on a fresh eligible compatible run without re-tracing (or a targeted Stage Knowledge execution), then strict Stage15 remote acceptance and rollback before production changes.

## 2026-12-18 — Final focused validation of Hardened Worker-metrics path
- Last implementation commit before focused trigger: b86391390920188d00a245156a0d415de2910dce; optimized workflow/producer library at 9e6bbda9d3f9fac04b953eda085a5cef9bf313df and e0a2ebc7d240a832152801ae235106608a8440f6.
- CI #50282363438 SUCCESS at 1bcd69145653e1f322bf555ee1b2559e71d4fd22: 52 focused tests PASSED, syntax/import checks passed, including synthetic canonical SQLite -> Worker metrics -> SHA-authenticated candidate-manifest -> Aggregate metrics parity without downloading SQLite.
- CI #50282203221 FAILED only from Python-vs-JSON tuple/list representation in the new test assertion (51 passed, one failed), resolved in b86391390920188d00a245156a0d415de2910dce; no production algorithm change was required. Previous CI #50282059411 SUCCESS before the extended assertion.
- Scope accepted for focused source/CI integration; full real 785 candidate Worker→Aggregate→Stage Knowledge→Finalize evidence on this implementation is NOT verified. This task deliberately ignores the previous full Hardened outcome per user direction. Stage 15 strict acceptance, authenticated remote promotion, rollback, and automatic production rebuild remain OPEN/OFF.
- Next: verify a real bounded new Worker manifest under controlled workflow and its Aggregate consumption; then only if explicitly required run full pipeline Stage 15 acceptance. Preserve exact receipts and per-candidate SQLite for recovery, do not rerun prior 785-byte comparison.

## 2026-12-18 — Hardened Prepare→Finalize no-SQLite-download optimization (focused validated, stage acceptance OPEN)
- User instructed to ignore the preceding full Hardened workflow outcome; do not use it as optimization baseline and do not dispatch another full rebuild for these focused changes.
- Implemented on datascrip through 9e6bbda9d3f9fac04b953eda085a5cef9bf313df: Prepare shares its artifact discovery inventory with consolidated-manifest restore (fewer historical GitHub API lookups) and entirely skips historical manifest discovery with an exact empty reuse index for explicit full rebuild (push marker [full-rebuild] or workflow_dispatch skip_completed=false). Fingerprint, Global Analysis, lifecycle plan, SHA and Extended Validation gates remain.
- Bootstrap restores immutable tracing/uploader runtime bundle from cache keyed to source, instrumentation/Worker sources and workflow definition, reusing cached Node/Python runtime and source-object cache; exact source ZIP blob reused in Bootstrap and Stage Knowledge when identical.
- Worker generates canonical SQLite from the original candidate ZIP as before, and now folds exact 11 Aggregate condition metrics per candidate directly from SQLite; attaches a fingerprint/ZIP/SQLite-SHA bound metrics receipt in the small Worker manifest. Immutable ZIP and SQLite artifact retained for recovery, MCP/BPR future use.
- Aggregate downloads only already-required result ZIPs plus tiny authenticated candidate-manifest artifacts from the same paginated discovery, verifies GitHub archive digest and candidate/source fingerprints + candidate ZIP SHA, then folds stored Worker metrics. SQLite artifact download step is removed from main Hardened; legacy/recovery artifacts without metrics use original bounded ijson ZIP streaming and do not re-create SQLite. Extra manifest downloading is explicitly opt-in for main Hardened, not legacy recovery.
- Stage Knowledge retains fingerprint-matched Incremental Analysis graph/index reuse and verified immutable snapshot path, with exact source blob re-materialization avoided. Push [full-rebuild] enables staged validation; Finalize dispatch to BPR requires successful Stage Knowledge and successful Aggregate (or verified zero-work).
- Focused CI run #50281548996 SUCCESS for existing summary/archive/Worker artifact regression suite, including Worker metrics manifest, mismatch and digest rejection. Later Bootstrap/source-reuse/workflow-gate changes have not yet been revalidated by focused CI. No current full Hardened 785-worker / Aggregate / staged-generation E2E acceptance and no authenticated remote deployment or rollback proof. Stage 15 strict acceptance OPEN; automatic_production_rebuild remains OFF.
- Next: trigger focused CI at latest head and inspect jobs/tests; fix any failure; optionally verify new Worker-manifest → Aggregate real candidate evidence without full rebuild. Do not promote production without authenticated Stage15 acceptance. Do not re-run old 785 byte-equivalence tests.

## 2026-12-18 — Persistent Worker-generated SQLite integration on datascrip
- User clarified target architecture: create canonical SQLite once inside Hardened Worker, upload a durable candidate-sqlite-<slug> GitHub Actions artifact, store source/ZIP/SQLite SHA and artifact ID in candidate manifest, then have Aggregate download/reuse the exact SQLite; no temporary SQLite regeneration in Aggregate.
- Implemented on datascrip: Worker 7b8cadec384986f80da87ab59684197c4d03c557; persistent downloader 255c2100455138cd56930960d8bf27daafb3e585 with fix f0690a88690056832ebceee4c3a433052e2f1674 and selective cache-hit optimization 891324c6f53edada53c98b3759c11a8c28afedbd; validated reuse index b58cef6ddf68bcc27f54e53bbfd251745c9f7422; Aggregate summary reader 840c28678b919e1860f2c5717a182cb587515c65; Hardened orchestration bdbc546643d5abd63296192f3946c46dcb17856e. Keep original candidate result ZIP for recovery and provenance; old generations without sqlite use original ijson, no reconversion.
- Worker SQLite bundle: <slug>/<slug.lower()>-complete.sqlite, complete-canonical-report.json, sqlite-reuse-receipt.json. Manifest stores sqlite_artifact_name/id, sqlite_sha256, sqlite_bundle_sha256, sqlite_size_bytes. Candidate ZIP and analysis/source fingerprint checks fail closed, database SQLite integrity checked before consumption.
- Scoped CI: #50277019798 SUCCESS 49 tests; #50277253640 SUCCESS 50 tests including synthetic canonical SQLite generation -> bundle upload representation -> downloaded artifact -> Aggregate metric equivalence. No re-tracing. Previously accepted Codeunit 80/90 parity preserved; no 785-byte-parity rerun.
- ACCEPTANCE: source integration and focused tests verified. Production Hardened on the new Worker/SQLite artifacts, authenticated 785 candidate coverage, real current-run SQLite download, rollback and Railway production deployment remain UNVERIFIED; never claim production promotion or enable automatic_production_rebuild. GitHub installation artifact API 403 rate limit was confirmed on unrelated prior focused download (#50276047241); do not blindly retry full download/trace pipeline.
- Next: focused REAL new worker candidate run and Aggregate download/consume of resulting persisted sqlite without rerunning full NAV pipeline; then validate recovery/reuse and Stage15 acceptance before production promotion. Avoid redundant per-candidate byte equality tests.

## 2026-12-18 — SQLite default integrated into datascrip Hardened Aggregate
- Operator requested integration (no rerun of Codeunit 80/90, no whole-pipeline/full 785 byte parity). Fast-forward integration commit d9a844bc5cb578b3cca181dd9b5c5870a254901d: generalized SQLite canonical converter, verified direct metrics read, builder conditional path, and main Hardened Aggregate enables NAV_SUMMARY_DIRECT_SQLITE=true by default. SHA-256 source ZIP, canonical roundtrip, sqlite integrity, fingerprint/provenance validations fail closed. Per-candidate SQLite temp DB auto-removed; no silent ijson fallback on SQLite failures.
- Hardened lifecycle bug fixed: separate 785 available reusable manifests from 0 actual selected reuse, and download hashed reuse index for lifecycle attestation even on full rebuild. Previous real source run 50268998858 has 32/32 worker success, Aggregate failed in lifecycle comparison; immutable ijson baseline recovery 50272479440 SUCCESS with 785/785, 0 cache hits, peak RSS 423.2 MiB and immutable artifact 17216148009.
- Focused direct SQLite previous branch run 50274464723 SUCCESS with original Page 7364 and sparse Codeunit 103. New datascrip direct focused #50276047241 FAILED at GitHub artifact download HTTP 403 installation API rate limit BEFORE testing converter; not a parity failure. Fallback focused regression workflow additionally compiles all SQLite files, triggered by a1bb27a26da954130d187efa086c79412cd647ac; result pending inspection. Knowledge Lifecycle Validation #50276004709 running at last check.
- Production promotion, automatic_production_rebuild and Stage15 strict acceptance remain OFF/OPEN. Source integration is complete; real production default SQLite 785-run acceptance not yet proven. Next action inspect artifact-free focused CI, then when GitHub artifact API limits clear run one targeted Aggregate/recovery verification without tracing; verify full Stage15 remote deployment/rollback before promotion.

## 2026-12-18 — Hardened 785 SQLite full-parity and immutable recovery execution
- User authorized 785-candidate SQLite equivalence, Hardened default migration and production acceptance; do not bypass Stage15 gate. Guarded SQLite modules integrated to datascrip at 65644c7e2fa9900f25efab0439867b0ffbd3dfa5; focused #50271163305 SUCCESS. Default SQLite remains OFF until full A/B parity and strict acceptance are verified.
- Hardened #50268998858 32/32 workers SUCCESS; Aggregate FAILED before consuming ZIPs because reusable-availability count=785 was confused with actual scheduled reuse=0. Fixed producer/consumer outputs on datascrip e9f20fe4257329e74909edf26718fb017b499903, 2adbfbd8b6a3876fa5bfa3810cc87bca186fa2a3 and preserved the original optional reuse index for immutable lifecycle attestation at c153c52e81833febe891e2141c5be82111026aca. Knowledge Lifecycle #50272358368 and #50272375723 SUCCESS; latest c153 CI pending.
- No tracing rerun. Authenticated immutable recovery #50272479440 currently assembling 785 ijson baseline summary from original candidate ZIPs; publishing staging artifact only, not candidate registry or production. Original worker run source_sha 79c09836866bd2e68fd27e1cf2d9cb5d28ed04e4, Global fingerprint 17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b, Analysis e348cd5396eeaeb3449e8d2533adfe3f559a4d0bd67b41516f1a8263590f9e2d.
- Branch feature/hardened-sqlite-785-20261218: canonical converter generalized to all NAV candidate types; Codeunit 80, Page 7364, Report 492 exact verified #50272040650; sparse 13/0-field Codeunit 103 roundtrip and metric parity verified #50273276922 (do not fabricate 27/17 missing from original). Full 32-shard immutable 785 SQLite SHA/metric proof #50273357966 RUNNING, earlier invalid runs #50272204290 failed pre-contract, #50272586389 safely cancelled after known sparse-parser failures.
- Acceptance OPEN: require 785 authenticated ZIP SHA+canonical SQLite byte/metric parity; classify native sparse source schemas, full 785 summary JSON/Markdown/cache A/B, peak RSS, generation staging, authenticated remote deployment/rollback and independent strict Stage15 acceptance. automatic_production_rebuild=false; no production promotion.
- Next: inspect #50272479440 and #50273357966, diagnose every failing candidate rather than rerun tracing, then integrate gated default and perform full-source acceptance.


## 2026-12-18 — Aggregate streaming recovery verified; RSS profiling follow-up
- Original Hardened #50207355657 had 32 successful worker shards, aggregate OOM. Branch recovery #50211519628 SUCCESS end-to-end with 785/785 candidate coverage, complete digest-bound registry/summary/receipt, zero retracing, and immutable recovery artifact 17188899055 SHA256 7db635af660870883e23731e15e2c686d72d5b9741399d3e164b0689eaeb665b. Focused regression #50210759487 SUCCESS (45 tests). Cold summary runtime 674.56 seconds, 0 cache hits; memory-intensive detail decoding replaced by ijson procedure-by-procedure sequential fold. Recovery is staging-only and production promotion stays disabled.
- New peak-RSS instrumentation commit fd50561ffafddffc958f4c7165424c6a61ed0276, focused trigger commit d8894b9cb52117da0bc83aa3ff8e7205890423d9. RSS change not yet separately CI-verified; no measured peak RSS recorded in successful recovery. Remaining optimizations: verify new focused CI, benchmark warm cache and peak RSS on real evidence, inspect 674s multi-pass streaming bottleneck; avoid full rebuild. Do not claim full Stage15 production acceptance.


## 2026-12-18 — Hardened aggregate original-worker recovery ongoing
- Focused CI #50210759487 SUCCESS, 45 regression tests. Recovery #50211322201 FAILED before downloading artifacts because regular downloader unit test inherited CANDIDATE_ARTIFACT_RUN_ID; isolated test environment. Recovery #50211519628 has passed focused regression and exact Global Analysis artifact steps; last observed active step: 'Download and attest original 785 result ZIPs without retracing'. Original Hardened 32/32 shards SUCCESS, #50207355657 aggregate OOM, not yet published; do not rerun workers. Recovery job preserves source run #50207355657 in final registry and uses ijson streaming for condition metrics. No recovery acceptance claim until 785/785 registry + summary + snapshot artifact verified. Production promotion OFF. Next: inspect #50211519628 jobs and logs; if successful retrieve artifact digest and validate candidate reports, then consider controlled merge; if failure fix root cause without retracing.

## 2026-12-18 — Hardened #50207355657 aggregate OOM diagnosis and recovery
- Source run #50207355657: prepare SUCCESS, bootstrap SUCCESS, 32/32 worker shards SUCCESS, aggregate FAILED while `build_candidate_inventory_summary.py` decoded `objects/<candidate>.json` with `orjson.JSONDecodeError: Not enough memory to allocate buffer for parsing`; preceding merge logged 785/785 candidate registry updated. Failed aggregate did NOT upload final aggregate snapshot or publish candidate manifest; do not claim Stage15 acceptance.
- Root cause: previous ThreadPoolExecutor(max_workers=4) independently uncompressed and materialized very large detailed JSON candidate traces simultaneously. Fix branch `fix-hardened-aggregate-memory-20261218` introduces deterministic sequential digest-bound summary fold and streaming JSON one procedure at a time via `ijson==3.4.0.post0` (aggregate-only pinned dependency, analyzer unchanged), with exactly equivalent condition metrics and checksum/status verification.
- Focused CI #50210441737 FAILED: uv command absent from restored runtime; #50210646764 FAILED: `python -m pip` resolved to pip-free .venv; repaired by using `$pythonLocation/bin/python -m pip install uv==0.9.21` only when required. Focused CI #50210759487 SUCCESS with 45 tests passed (stream-vs-reference counters and download/recovery contracts). The existing 32 worker outputs are immutable; they must not be retraced.
- Recovery workflow `hardened-aggregate-recovery.yml` gates on focused regression and authenticated original workflow jobs/artifacts; source HEAD 3e69... differs from tested source SHA d9a034..., so requires independently digest-verified original Global artifact with exact catalog SHA, global fingerprint 17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b and source SHA d9a034dbde770e9dcdd2033bccd1b02e65055c6b. Recovery downloader verifies all 785 result/manifest artifact pairs and digests; merger preserves source run ID #50207355657 instead of new coordinator ID. Recovery produces immutable staged snapshot only; production promotion/automatic rebuild stays OFF. Pending real recovery run, complete 785/785 summary and final artifact verification, then controlled publication.
## 2026-12-18 — Shared runtime cold/warm analysis
- NAV #50188914985 and #50189116633 both passed 125 tests. Cold build+save succeeded; warm restore downloaded same 53MB cache but receipt differed and rebuilt. Source Cache #50189002842 also succeeded after same fallback. Cause of receipt mismatch not yet proven; previous distribution enumeration included ambient paths and duplicates. Normalize inventory to virtualenv purelib only with canonical distribution names, isolate user site/PYTHONPATH, record package list and log exact differences; bump cache namespace v2 to avoid immutable rejected cache. Preserve exact worker receipt gate. Existing Incremental #50189130530 active; no extra pipeline dispatch to avoid stale/duplicate runs. Next validate new cold and warm receipts.

## 2026-12-18 — Direct shared runtime restore for Hardened workers
- Remove candidate-python-env packaging, upload, worker download/link and extraction. Bootstrap restores/builds verified runtime; workers independently restore exact shared cache and must match Bootstrap runtime receipt. Cache miss rebuild is permitted only if receipt matches; no dependency drift accepted.
- BPR #50188129349 failed on uv venv unsupported --copies flag; remove flag. Knowledge Lifecycle #50188129337 succeeded. No change to OAuth, fingerprints or production hold. Pending cold/warm runtime validation, actual worker receipt match and timing. No manual full rebuild.

## 2026-12-18 — Global Analysis Python optimization P1–P10
- Baseline successful Global #50108470291: job ~260s, six-worker scan 120.521s, mapping 51.9s, tracing 11.8s. Port invocation-local exact SQL memoization, shared read-only graph index, cached procedure regex and table usage, single receiver scan per scope, weighted six-worker partition, shared CALL rows, partial checkout and uv install, optional orjson diagnostics only (canonical bytes unchanged). Preserve source and validation provenance, OAuth and production hold.
- Request verified NAV chain for changed analyzer fingerprint, downstream Codeunit 80 only. Previous Hardened #50184954140 rejected old Global #50108470291 on source-object builder fingerprint mismatch; lifecycle and trigger checks passed. No full candidate rebuild or publication. Pending focused tests, real Global payload equivalence and timing against prior baseline. No speedup or acceptance claimed.

## 2026-12-18 — Focused Hardened Codeunit 80 request
- Knowledge Lifecycle #50184164527 failed: 331 passed, 1 failed, 1 deselected; obsolete planner.subprocess mock restored by rollback. Remove obsolete mock and use valid consistent 40-hex fixture, retain assertions.
- Dedicated benchmark push marker [codeunit-80-only] selects exactly Codeunit 80, disables completed-candidate skip, canonical publication and staging. No full rebuild or production promotion. Strict fingerprint and Extended Validation gates retained; run may block on stale prerequisite. Next inspect actual prepare/worker and artifact results.

## 2026-12-18 — Reapply 2648826 optimization snapshot to datascrip
- Source `26488264b4aec4ef88694b16e5c1a63cdb7acc18`; target parent `6fed86e9aad79393fc4f8305cf0df2522d297c93` restored to 926af24. Source-side code, tests and standalone workflows reapplied against common ancestor 395b597; source commit is already in Git ancestry, so a normal merge would be a no-op. Preserve datascrip OAuth middleware, smoke workflow, PyJWT dependency, canonical reports, and production workflow configuration. No Rust migration from later source commits imported.
- Preserve historical datascrip execution documents; imported source documents remain available at source SHA. Standalone testing branch restriction unchanged. Automatic production rebuild must remain disabled; no deployment or stage acceptance authorized. No explicit workflow dispatch. Next: verify imported blobs, OAuth identity, CI and fingerprint compatibility before using new artifacts.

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

## 2026-12-19 — Isolated datascrip Metadata-Driven Aggregate integration (pending live provenance gate)

- New branch `integrate-metadata-aggregate-datascrip-20261219` created from production `datascrip` at `e156c21e45ee0d49d5cebd22ecd0e46f39e1bbc5`; original `datascrip` was not modified. The branch retains production Hardened `stage-knowledge` job, auth/MCP setup, contents-write publication and hard fingerprint/provenance checks; opt-in staging generation default is disabled on this integration branch.
- Scoped code: `scripts/workflows/restore_aggregate_snapshot.py` now enforces archive size and SHA256, full candidate count/registry and summary identity, cache coverage, digest-bound Prepare reuse records, report/evidence SHA and safe filenames. It may discover baseline `datascrip` snapshots **only** on the named integration branch with an explicit environment flag; exact fingerprints and immutable artifact provenance are still mandatory. `.github/workflows/datascrip-candidate-inventory-hardened.yml` was modified only for scoped branch opt-in, immutable datascrip artifact discovery, safe validation allowlist, and `[reuse-only]` fail-closed guard.
- Focused CI [50481132429](https://github.com/ayabenz/nav2015-agent/actions/runs/50481132429) SUCCESS and [50481240632](https://github.com/ayabenz/nav2015-agent/actions/runs/50481240632) SUCCESS. Tests exercise digest-valid fixture, cross-branch snapshot discovery, full/delta cache summary, and intentional archive tampering/source/digest rejection. First run #50481069417 failed due missing required ijson in isolated CI only; fixed by `a243df9b`.
- Real branch warm/no-rebuild E2E [50481252322](https://github.com/ayabenz/nav2015-agent/actions/runs/50481252322) FAILED CLOSED in Prepare BEFORE worker or aggregate. The branch's expected Global Analysis fingerprint was `17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b`; no matching successful retained Global Analysis artifact exists on `datascrip`. This is an external provenance baseline prerequisite, not permission to substitute a mismatching artifact. Zero candidate rebuilds and zero remote production deployment.
- Scope status: integration code and focused regression PASS; live branch Hardened E2E BLOCKED by exact Global Analysis prerequisite. Previous standalone-branch metadata Aggregate acceptance remains valid only for its own fingerprint and artifacts. Stage 15 strict acceptance remains OPEN, automatic production rebuild OFF. No production merge or promotion.
- Next: produce/locate successful authenticated Global Analysis evidence with exact `17ea0762...` fingerprint through approved isolated pipeline; rerun `[reuse-only]` without tracing and validate 785 candidate reuse and Aggregate snapshot. If no candidate artifacts with exact provenance exist, run a separately authorized rebuild in isolated staging, then prove full/selected/warm equivalence and remote Stage 15 gates. Never downgrade SHA/fingerprint validation.

## 2026-12-19 — Complete Hardened optimization port to isolated datascrip integration branch

- Base `datascrip` SHA `e156c21e45ee0d49d5cebd22ecd0e46f39e1bbc5`. Branch `integrate-metadata-aggregate-datascrip-20261219` retains all original OAuth-related code and strict Stage 15 acceptance/production gates.
- Ported **all tested Hardened benchmark optimization categories**, not only snapshot reuse: metadata-only consolidated manifest v3, SHA-bound artifact discovery/worker native MCP v2 projection, CU80+CU90 exclusive first-start priority workers with ordinary batches <=25, bootstrap/index reuse and unchanged parallel batch runtime, native candidate SQLite handling and optimized condition/checkpoint tracing patch, Worker summary-metric SHA receipts, bounded-memory original `datascrip` ijson Aggregate parser, ZERO_WORK Prepare-only fast path, DELTA_MERGE selective ZIP download, immutable snapshot recovery and poisoned partial-manifest protection. Benchmark executable files matched exactly via their Git blob SHA in CI.
- Retained original Datascrip Stage Knowledge job and authenticated downstream dispatch only from `datascrip`. Added manual-only native knowledge/catalog/parity workflows and eight read-only MCP evidence tools, retaining all prior MCP tool registrations byte-for-byte; OAuth middleware, Auth0 config and strict migration workflow remain unchanged. No production dispatch or deployment attempted.
- Focused integration CI [50483841693](https://github.com/ayabenz/nav2015-agent/actions/runs/50483841693) **SUCCESS** at `c1be40a6`: 8 focused Aggregate/snapshot tests, 5 priority/lifecycle tests, 2 native MCP projection tests; exact original MCP prefix Git blob SHA `40a4181376f484b40014916a3a6094cf11099564`, strict Stage15 acceptance workflow blob SHA `af14af62d1eb5a4c5619fcc1e6fcf665f4fd0fb8`, manual-only native workflow trigger validation and exact benchmark source blob attestation passed. Earlier focused CI failures `50482949513`, `50483237289`, `50483505459`, `50483646662` were resolved by implementation/integration test fixes and are not acceptance evidence.
- **Acceptance boundary:** Source port + focused regression **PASS**. Full Hardened branch run **BLOCKED** pending matching successful Global Analysis artifact; earlier isolated integration run [50481252322](https://github.com/ayabenz/nav2015-agent/actions/runs/50481252322) failed closed before workers for expected fingerprint `17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b`. No 785-candidate E2E acceptance for port, no proven cross-revision selective parity and no production promotion. Automatic production rebuild remains OFF. Isolated benchmark original end-to-end acceptance records remain historical evidence, not substitute for this branch's E2E.
- **Next action:** secure a matching authenticated Global Analysis receipt for the isolated branch, then complete 785 warm / 5-object selective / full parity and Stage15 authenticated remote generation staging/rollback gates; do not bypass provenance, trace 785 unexpectedly, or merge/deploy before strict acceptance.

- 2026-12-19 native parity manual workflow syntax incident: run [50483586687](https://github.com/ayabenz/nav2015-agent/actions/runs/50483586687) FAILURE at commit 72fb8aeb (duplicate env mapping in manually dispatchable parity workflow). Fixed by commit 6addb74b, later focused YAML/contract CI [50483841693](https://github.com/ayabenz/nav2015-agent/actions/runs/50483841693) SUCCESS. Native parity producer-to-producer E2E not executed; no source tracing or production deployment.

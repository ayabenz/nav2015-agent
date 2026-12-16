## 2026-12-16 — P8 optimized entrypoint tracing, candidate catalog, six workers: VERIFIED
- Real full-compute profiling run **49707547768 SUCCESS** at commit `194c8578c5a859aa921a8709795b1f2875df06e3`, focused contracts **41 passed**, full actual NAV Datascrip source (4,696 objects), six workers, all **785 candidates**.
- Immutable profiling artifact **16958810692**, GitHub Actions artifact outer SHA256 `ac5af357c0bbe3ac3a706f60bab047302ad129b3e5237904be67e309a334c27d`. Locally inspected report in ZIP: `outputs_semantically_equal_except_timing=true`, ten Global Analysis JSON outputs byte-for-byte identical and only four runtime measurements differ in `global_analysis_summary.json`; raw 11/11 SHA identity deliberately NOT claimed. Peak RSS **1,205,564 kB**.
- Compared to prior successful actual full compute **49705863896** (artifact 16957352822), inventory **66.0s → 43.0s (-34.8%, 1.53×)**; entrypoint tracing **14.3s → 0.5s** (pre-index procedures by object to avoid unindexed per-object SQL), candidate catalog **10.5s → 5.7s** (pre-index procedure ownership and ordered Table usage to avoid repeated unindexed queries), six-worker processing **26.0s → 22.2s** (C-level regex lexical masking preserving newlines); entrypoint CALL mapping also **10.1s → 9.5s**, not the primary focus. Runner noise caveat for per-step timings.
- Commits: tracing `0807867efb7170014c8fe6ccab654d449e134c7e`, candidate procedure index `8fbeaa6051ab2f2079a4312e72846f181e88b525`, candidate table-usage index `084a2750e4a5d548236c81e64132b231719e67e9`, worker masking `f3e3eea484b96fdf018699fcb148b64f582cef8c`, focused workflow tests `db2f287dda797cef42eeffeaff72ff911ef084dc`. No production merge, no automatic production rebuild and no full Hardened pipeline.
- Acceptance for targeted P8 real Global Analysis test **PASS**: focused unit contracts, complete actual six-worker profiling, strict unchanged analysis outputs, preserved catalog, provenance and artifact digest. Further improvements should profile 9.5s global CALL mapping / 22.2s extended entrypoint worker separately, and use same-run A/B to remove runner noise. Keep this testing branch isolated from main pipeline.

## 2026-12-16 — P5 isolated CALL-mapping optimization: final verified performance evidence
- Full new profiling workflow **49703433185 SUCCESS**, commit `6c216df2c6d592fdfc93a1e255cd2040f89d9c9b`, with **27/27 focused tests PASS** and artifact `16955668571` (outer ZIP SHA256 `58409b5f05a81717b3baccec452fddf53fb614037b490862b4a2da9b5ffcb6fe`). All 785 NAV candidates present. Ten immutable source-analysis outputs byte-for-byte SHA-identical; `global_analysis_summary.json` differs exclusively in its four measured duration fields, with other content exactly equal. Report has `outputs_semantically_equal_except_timing=true`. No production changes.
- ACTUAL full-compute runtime measurements across separate Actions runners: baseline 49699874514 **242.0s** (six-worker 161.3s; CALL mapping 56.9s; peak RSS 1,211,744 kB); P1 log sampling 49700333803 **284.3s** (worker 173.3s; mapping 79.7s); P3 49701491072 **313.9s** (worker 261.3s; mapping 12.9s); P4 49702562789 **255.3s** (worker 214.2s; mapping 10.3s); isolated P1+P2 49703433185 **281.8s** (worker 235.9s; mapping 12.0s; peak RSS 1,243,668 kB). Run-to-run GitHub runner/CPU variability prevents a verified end-to-end speedup assertion despite a repeatable CALL mapping stage improvement.
- Controlled SQL microbenchmark on EXACT immutable depgraph artifact 16830626967, 54,491 table_usage rows without src index, 1,500 distinct source procedure IDs: old 1,500 full scans **3.775s** vs single rowid-order preload **0.169s**, **22.4x** faster, exactly identical result tuples for all 1,500 sources. P2 implementation commit 67fb48a4a7f4818a2e56c9d7e39c288dc9c5848a remains. P3/P4 extended source modifications were rolled back to exact historical blob d12dc74c5c61a847a49ba6db6dc0f83f8875d479 in commit 33466542e624dcc43f3a15e0b754dd720d8655c7; no unsupported claim they sped up overall.
- Acceptance completed: real standalone Global Analysis testing workflow, source/provenance, full six-worker computation, focused CI, immutable artifacts, per-stage bottleneck profiling, strict all-output equivalence with only measured timing fields normalized, measured scoped SQL improvement. Broader cross-run total-speed acceptance NOT established. Next engineering focus: profile per-object `discover_extended_entrypoints` CPU hotspots with reproducible same-run A/B to control runner variance; optimize only changes that preserve actual outputs. Keep automatic production rebuild disabled.

## 2026-12-16 — Performance P3 regression diagnosed, corrected by rollback
- Full Global Analysis + focused contracts run `49701491072` SUCCESS: **27/27 focused tests PASS**, 785 candidates, 10 raw SHA-identical Global Analysis outputs plus `global_analysis_summary.json` matched after removing only four runtime-duration values. Actual inventory **313.9s**, peak **1,245,068 KB**; CALL mapping **12.9s** (vs baseline 56.9s) but six-worker processing regressed to **261.3s** (vs baseline 161.3s), so whole P3 was rejected as a speed optimization.
- Scoped follow-up P4 `49702562789` SUCCESS, 27 focused tests and output equivalence still PASS. Added typed-scope early guard, reducing total to **255.3s** and six-worker processing to **214.2s**, mapping further to **10.3s**, but still above 242s baseline. Reject P4 as an overall speedup.
- Root cause: P3 changed `src/nav_ai/analysis/entrypoint_extended.py` to scan typed-call scopes/build procedure lookup; source worker CPU increased materially. Reverted the file to its exact pre-P3 Git blob `d12dc74c5c61a847a49ba6db6dc0f83f8875d479` in commit `33466542e624dcc43f3a15e0b754dd720d8655c7`, preserving proven P2 table_usage prefetch in `entrypoint_call_mapping.py` and P1 logging sampling. No unrelated source rollback.
- Isolated combined P1+P2 optimization full benchmark `4970... TBD` triggered commit `6c216df2c6d592fdfc93a1e255cd2040f89d9c9b`; verify focused tests, total runtime, 11 output SHA/semantic equivalence before acceptance. No production changes; historical benchmark and failure reports retained.

## 2026-12-16 — Real Global Analysis baseline and targeted bottleneck optimizations
- Full-compute performance workflow run **49699874514** ran the actual six-worker `nav-intel --global-analysis-only --parallel-global-analysis` (fresh `global-analysis/`), NOT reused global results. Compute succeeded; final job marked FAILURE only due overstrict raw-SHA comparator on `global_analysis_summary.json` which embeds measured durations. Artifact **16954258142** retains 11 outputs, logs, resource telemetry and `profile.json`. Baseline actual inventory **242.0s**, peak RSS **1,211,744 KB**, CPU user **626.40s** / system **31.09s**.
- Bottlenecks measured: **six-worker processing 161.3s**, mainly `discover_extended_entrypoints` per-worker 107–158s; **entrypoint CALL mapping 56.9s**, **entrypoint trace 11.2s**, candidate catalog **8.2s**. Source read/split ~1.1s, shared metadata ~1.3s. Four runtime-only duration fields in `global_analysis_summary.json` changed; the other **10/11 files exactly SHA-matched**. The summary's remaining semantic fields were identical, with differences limited to `archive_read_seconds`, `global_metadata_catalog_seconds`, `six_worker_processing_seconds`, `total_source_scan_seconds`. Profiler comparator fix `a76f8879678e756743ea852508630aaf45bd868a` excludes only these measured values when declaring semantic equivalence, while retaining raw SHA mismatch evidence; no silent waiver for any other change.
- P1 commit `368041ec4fd5002536981a02159d1c0248ee743b`: reduce thousands of per-member stdout events to every 250, preserve analysis data.
- P2 commit `67fb48a4a7f4818a2e56c9d7e39c288dc9c5848a`: `table_usage` contains **54,491 rows** and no index on `src` (SQLite EXPLAIN query plan: SCAN table_usage). Prefetch once in rowid order and reuse per-source lookup instead of N×54K full scans during CALL mapping, maintaining exact row order/output.
- P3 commit `fafc56144121fbfc3862153819fcdb53de136da6`: in extended entrypoint processing, index call-shaped tokens only once per scope and precompute typed procedure lookup once per graph instead of repeated regex scans per variable and unindexed SQL queries; preserve receiver-first emission order. Focused existing tests `test_entrypoint_extended.py`, `test_entrypoint_call_mapping.py`, `test_global_analysis_parallel.py` now gate the next full compute.
- Run `49700333803` is P1 log sampling benchmark in progress; P2-only queued request was superseded by combined P3 run **49701134434** (GitHub concurrency permits one queued run). Combined P1+P2+P3 full-compute SHA comparator acceptance pending. Do NOT mark optimized stage accepted until focused tests and output equivalence pass.
- Workflow clarification: `datascrip-global-analysis-performance-testing.yml` is REAL bottleneck profiling. Existing `datascrip-testing-global-analysis.yml` is renamed in UI to `NAV Global Analysis Equivalence Reuse - Recovery Only` and remains a distinct helper; not a profiling workflow. No production or datascrip changes.

## 2026-12-16 — Compatible Global Analysis ACCEPTED; bounded recovery E2E evidence verified
- Testing Global Analysis proof/publish workflow **49697066614 SUCCESS**, immutable artifact **16954140223**, ZIP SHA256 `528c4c9ec80930acf43f2f08f17efbb7e259455d6d7fcb75ce37e91a10b1c5da`, fingerprint `289695c7190170da657cf4fb168962f7364b5b1d8f8ce6bc8492995f0f9c8c45`. Independently downloaded and verified ZIP digest, 11/11 manifest checksums, 785 candidate catalog, exact source ZIP Git blob identity, AST-equivalent global-stage code except bounded candidate CALL tracing, and historical upstream producer 49435213686. Produced by verified equivalence reuse of global outputs; this is **testing only**, not new production Extended Validation.
- Recovery flow E2E **49697545958** Select SUCCESS (Codeunit 311, 312, 414), Prepare SUCCESS (3 rebuild / 0 old-candidate reuse), Bootstrap SUCCESS using SHA/SQLite-verified immutable equivalent indexes, Workers 3/3 SUCCESS, Aggregate SUCCESS, Finalize SUCCESS. The bundled Verify failed due downloader forwarding GitHub bearer token across Azure blob redirect (HTTP 401); root cause fixed in `scripts/workflows/dependency_coverage_recovery.py` commit 59df7440afbd261cf3e802e1893b1d8ecd420c01. Do NOT rerun tracing just to correct report transport.
- Dedicated artifact-only verification workflow **49698152081 SUCCESS**, final report artifact **16953432364** SHA256 `09b87a058d9344a48fa64ed260a9df53b8ed3981d3813d2c9da0593290f1b4a1`. Independent ZIP/hash validation, three candidate manifests and source/global fingerprint records PASS. Recovered coverage = **0/3**. Codeunit 311 frontier 22 -> 10, incomplete reason unfinished_call_frontier and table_dependency_coverage_unknown; Codeunit 312 frontier 2 -> 0, incomplete because table_dependency_coverage_unknown; Codeunit 414 frontier 13 -> 0, incomplete because table_dependency_coverage_unknown. No unresolved object dispatch in these 3. This confirms Global Analysis integration and artifact validity, NOT closure of 524 originally incomplete candidates.
- Current task **produce compatible testing Global Analysis: COMPLETE/VERIFIED**. Broader dependency coverage repair remains OPEN. Next scoped action investigate why the source tracer marks table_dependency_coverage_complete=false for these three with exact trace/table-source status evidence; do not force coverage=true, rerun all candidates, or alter production.
- No production deployment or automatic production rebuild triggered. Branch optimize-candidate-pipeline only.

## 2026-12-16 — Compatible testing Global Analysis GENERATED and verified
- New dedicated testing workflow `.github/workflows/datascrip-testing-global-analysis.yml` (commit f37776250ca006818952b3c2fb2d0cf1a2723562) executed run **49697066614 SUCCESS** at testing commit 74cca4508423cfe058f737e234f7aac3414e400a.
- Immutable artifact **16954140223** `nav-datascrip-global-testing-289695c7190170da657cf4fb168962f7364b5b1d8f8ce6bc8492995f0f9c8c45`, ZIP SHA256 `528c4c9ec80930acf43f2f08f17efbb7e259455d6d7fcb75ce37e91a10b1c5da`, not expired. Independently downloaded ZIP, recomputed outer SHA256, parsed manifest, verified **all 11 outputs against declared SHA256** and 785/785 candidate catalog.
- Provenance: derived from successful canonical datascrip Global Analysis producer **49435213686**, input artifact 16830946362, source commit 1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd, old Global fingerprint 2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6. Both source ZIP Git blobs unchanged; the only analyzer source change is inside `trace_call_graph` of `source_discovery.py`, with AST-identical remaining module and no CALL tracer invocation before the `global_analysis_only` return. This is an explicitly scoped **testing-only global-stage equivalence reuse**, NOT a new full Global Analysis compute or new production Extended Validation for the altered tracer. Proof persisted in `manifest.json.testing_derivation` and fail-closed.
- Recovery orchestrator now discovers exactly the successful testing Global Analysis artifact on testing branch, and reusable candidate testing workflow allows it only under explicit `testing_global_equivalence=true`, proving manifest fields + source ZIP/blob/provenance. First recovery E2E run 49697249065 selected 3 incomplete candidates and Prepare SUCCESS: 3 pending, 0 reused (old candidate semantic fingerprint correctly rejected). Bootstrap failed because old immutable Incremental Analysis index manifest declares old analyzer fingerprint although index-producing code, source, graph outputs unchanged; run stopped without worker trace.
- Recovery fix commit cd14d010e56f18bc36d19b3871b27a5b0d887e3c accepts old analyzer index fingerprint only inside explicit tested derivation mode (unchanged database SHA256 and SQLite integrity gates). Follow-up **49697545958** triggered by commit 3299694e046adbabe0ab5cd22dea8f507e236cce: Select SUCCESS, Prepare in progress at checkpoint. Inspect Bootstrap/Workers/Verify before claiming E2E. Neither workflow changes production or triggers Hardened.
- Current task user's target **compatible Global Analysis artifact achieved and independently verified**; candidate coverage improvement verification remains separate pending acceptance.

## 2026-12-16 — Coverage recovery gate blocked on missing Global Analysis
- New workflow run 49695772548 failed at Select before running workers because exact current Global Analysis fingerprint `289695c7190170da657cf4fb168962f7364b5b1d8f8ce6bc8492995f0f9c8c45` has no successful nonexpired datascrip artifact. Expected fail-closed; no stale source, no production dispatch, no candidate re-tracing. Recovery requires compatible authenticated upstream Global Analysis; do not blindly rerun identical failing request. Focused selector contract CI 49696025327 and 49696224803 both SUCCESS (29 and 30 tests).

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

- 2026-12-16: Hardened standalone testing failure recovery VERIFIED (run 49759632483, SUCCESS). Earlier run 49759266441 bootstrap failed because scripts/workflows/apply_candidate_testing_optimizations.py still patched legacy `import json` after canonical business_inventory.py migrated to orjson; previous checkpoint-specific guard did not match instrumented source. Fixed detection using canonical `import orjson` plus `_json_dumps` marker (commit 2da46196; trigger b280419c). Actual prepare, bootstrap, Codeunit 80 worker, aggregate, finalization all SUCCESS. Aggregate explicitly verified 1 targeted candidate and did NOT publish full inventory; 785-candidate acceptance remains unverified. Artifacts: targeted-smoke-evidence 16979129292, candidate-result-Codeunit_80 16981205737, candidate-manifest-Codeunit_80 16980836006, consolidated-candidate-manifest 16979979979. Production Hardened unchanged. Next: evaluate full-candidate scope separately and compare candidate semantic evidence before promoting optimization.

- 2026-12-16 Candidate tracing optimization experiment (Codeunit 80 ONLY): baseline run 49759632483 SUCCESS, condition=14.25s, CALL-effects=12.40s, candidate=53.21s. Test patch 0b9a0aef reused immutable table ID metadata per condition and filtered verbose per-edge/per-VAR logs, run 49761075504 SUCCESS, condition=18.04s, CALL-effects=14.60s, candidate=68.71s. Follow-up patch 4bcc027b cached parsed global Record variable declarations per object, run 49761985076 SUCCESS, condition=20.56s, CALL-effects=18.60s, candidate=83.98s. Both aggregate targeted smoke checks passed; 128 objects, 998 procedures, 1628 edges unchanged. Artifact byte-level comparison baseline versus follow-up: identical candidate_metadata.json, objects/Codeunit_80.md, process_inventory.md and every top-level object JSON field except traversal_checkpoint.local_analysis_cache; condition_cache (361389741 bytes) identical; 3104 cached local-analysis values have identical sorted (length, CRC32) multiset, but cache keys/order differ; process_inventory/candidate_progress differ only in duration. Raw candidate ZIP hashes are NOT identical. Performance IMPROVEMENT NOT VERIFIED; runs were progressively slower across all phases (including unmodified source catalog), potentially runner variance, not proof of causal regression or speedup. Changes remain TESTING-ONLY, not approved for production Hardened. Need controlled same-revision repeat or CPU profiling before asserting gain; no full 785-candidate acceptance. Trigger commits 8b918bdc and 3d7a13cd. Next: investigate CPU-level hot functions in condition and CALL effects using focused Codeunit 80 workload, then retain only proven improvements and verify artifact semantic fidelity.

- 2026-12-16 FINAL CHECKPOINT — Codeunit 80 condition/CALL optimization benchmark: additional targeted smoke runs 49763545392 (single-threaded CALL + condition) and 49764304685 (one CALL thread, two condition threads) both SUCCESS end-to-end; measured CALL 14.40s / 16.60s, condition 19.44s / 20.15s, candidate 71.57s / 80.74s respectively, versus baseline 49759632483 12.40s / 14.25s / 53.21s. All four experiment runs passed worker/aggregate but NONE demonstrated absolute wall-clock improvement. Semantic verification: identical published metadata and Markdown; objects/Codeunit_80.json top-level fields CRC-identical except traversal_checkpoint.local_analysis_cache, where 3104 values have identical sorted (size, CRC32) multiset; checkpoint condition_cache bit-identical (361389741 bytes); cache key/order and timing differ. No speed claim or promotion permitted. Safely REVERTED both experimental patch scripts to exact previously verified git blobs in commits 95ff992e and efe7262e (SHA equality independently verified against successful baseline commit b280419c). Global Analysis/production Hardened untouched. Remaining acceptance: measurable optimized condition/CALL performance on controlled comparable runners, full semantic provenance where needed; focused CPU-function profiling required, avoid blind increase in threads or repeated unchanged workflow trials. This experiment is CLOSED as no-gain with baseline restored, NOT completed speed optimization.

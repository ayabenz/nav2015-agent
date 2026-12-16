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

## 2026-12-16 — CORRECTED intent: real standalone Global Analysis bottleneck profiling
- User clarified the purpose of Global Analysis testing is to **execute and profile full real Global Analysis**, like previous Hardened optimization, NOT to merely derive an unchanged global artifact.
- Created dedicated real-compute workflow `.github/workflows/datascrip-global-analysis-performance-testing.yml` commit `8acd38e7237c86cdb252ecc22355e25670a518d2`; CLI must actually execute `nav-intel --global-analysis-only --parallel-global-analysis` for full candidate catalog, with six workers and **NO Global Analysis output cache**. Uses exact source ZIP, SHA/SQLite verified immutable symbol/graph indexes, and verified per-object source cache (restore or build on miss), with no datascrip/production writes or Hardened dispatch.
- Profiler `scripts/workflows/profile_global_analysis.py` commit `9d4edd9d2a4fbc4324c70103158c8abf44b241fe` parses real `[inventory +Ns]` milestones and `[global-analysis-parallel]` worker stage timings, captures /usr/bin/time peak RSS and CPU, compares SHA256 of **all 11 freshly computed outputs** against successful canonical Global Analysis run 49435213686. A nonmatching output or incomplete candidate catalog fails acceptance; logs/profile remain as artifacts even on failure.
- Testing baseline compatibility uses existing AST proof only to validate that baseline is suitable for **comparison**; baseline global computation outputs are relocated to `canonical-reference/`, then a genuinely new `global-analysis/` is computed from indexed source and catalog. The prior `datascrip-testing-global-analysis.yml` is an equivalence-reuse artifact helper for recovery and is NOT a performance benchmark; preserve separately until downstream recovery is integrated.
- Actual workflow triggered as run **49699874514**, commit `3c7350d70f9fe1ec07df8eb3de214bc82465c9b1`; at checkpoint running. Verify profiling/ZIP SHA and investigate bottlenecks, optimize actual hot stages in focused commits, rerun to compare, no production changes.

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

## 2026-12-16 — Global Analysis → coverage recovery workflow registered; upstream fingerprint blocked
- Created `.github/workflows/datascrip-dependency-coverage-recovery.yml` (commit 24e6087dbb7ce26cd780b40a02412ef452c1dd0a) and `scripts/workflows/dependency_coverage_recovery.py` (2847eb37cf11784ef5f3985a60e9ab0ed54776ef). The existing standalone testing workflow now supports scoped `workflow_call` (96d216e2b178c15ece0ba4c9c48d7444bd0794c7). Branch restriction: optimize-candidate-pipeline; normal branch/source/production workflows unchanged.
- Runtime request 13ca85dada80ee225a68df42535e3851c584566b triggered NEW workflow run 49695772548. Select FAILED CLOSED before any candidate rebuild: required successful datascrip Global Analysis artifact `nav-datascrip-global-289695c7190170da657cf4fb168962f7364b5b1d8f8ce6bc8492995f0f9c8c45` does not exist (current testing analyzer fingerprint); recover/verify SKIPPED. This is a real prerequisite blocker, not successful E2E. Do not substitute old incompatible GA or claim recovery of 524 existing incomplete candidates.
- Selection-only baseline enhancements (ef2f9639ed505cec02346bcdabfc732c7fcf122a, 39f0a37ff8f739a1cf7cbe78d355a8532bdd4351, 6ae9cb3832e34235ad57caae20110827a6f56f73): prior source-compatible consolidated generation can select incomplete candidates even if analyzer fingerprint differs, but only when NAV source ZIP Git blob identity matches; never use baseline for cross-analyzer reuse proof. Prioritize bounded unfinished static CALL frontiers before no-procedure/unmapped cases. Recovery always retraces selected candidates, max 3 default / max 25 explicit; publishes SHA-verified per-candidate delta receipt on success.
- Focused CI `49696025327` SUCCESS: 29 tests passed including selector boundary and cross-fingerprint selection-only contract. Follow-up `49696224803` SUCCESS: 30 tests passed including exact source ZIP blob identity guard; full candidate retrace deliberately skipped.
- Acceptance: workflow file registered and trigger verified; focused contracts PASS; **source-bound full recovery workflow E2E BLOCKED** by missing freshly validated Global Analysis for current analyzer. Next action: produce authenticated compatible upstream Source Cache → Incremental → Extended Validation → Global Analysis artifacts for current analyzer/branch without weakening provenance, then rerun this recovery workflow on optimize-candidate-pipeline; inspect 3 new candidate artifacts, coverage delta, and selection provenance. Automatic production rebuild=false; no production changes.

## 2026-12-16 — New Global Analysis → Dependency Coverage Recovery workflow
- New testing-only workflow `.github/workflows/datascrip-dependency-coverage-recovery.yml` (commit 24e6087dbb7ce26cd780b40a02412ef452c1dd0a) and bounded selector/verifier `scripts/workflows/dependency_coverage_recovery.py` (2847eb37cf11784ef5f3985a60e9ab0ed54776ef). Existing standalone candidate testing workflow is reusable via workflow_call (96d216e2b178c15ece0ba4c9c48d7444bd0794c7).
- Verifies current exact Global Analysis fingerprint and successful immutable datascrip producer; downloads checksum-validated Global Analysis catalog/manifest; requires same source SHA, fingerprint and full candidate coverage in a verified successful testing consolidated generation. Selects up to 3 incomplete candidates by default (bounded 1-25), allows explicit IDs, forces only selected candidates to rebuild (skip_completed_candidate=false), invokes the existing standalone testing pipeline as a reusable workflow, and independently verifies per-candidate output artifact SHA/digest/source/provenance. Publishes detailed coverage change receipt; does not claim coverage recovery for unresolved graph.
- No production triggers, no automatic production rebuild, no full 785-candidate trace. Safety: if Global Analysis is stale after the analyzer changes, the selector fails closed until the authenticated upstream Global Analysis chain produces a compatible artifact. New workflow acceptance pending CI trigger and real compatible Global Analysis.

## 2026-12-16 — Focused dependency coverage repair CI VERIFIED
- Final isolated contract run 49694881899 SUCCESS at commit 93393199bfbf47495c08b398fb65e3826f437e59. Job coverage-contract passed **28 tests in 8.64s**, including bounded depth terminal/root frontier and active-ZIP-digest metadata selection; Prepare/Bootstrap/Worker/Aggregate/Finalize intentionally SKIPPED for [coverage-fix]. Prior 49694773866 had coverage-contract SUCCESS but unrelated Finalize FAILED because isolated mode lacked a prepare job; isolation fix 055f32e83b8e6bf52b77abcf84cb4b2990f4b25c verified in 49694881899.
- No claim of regenerated full source/aggregate artifact. Existing immutable generation 16950064072 still shows 261 complete / 524 incomplete; core analyzer change modifies fingerprint and requires separately pinned compatible Global Analysis before scoped candidate rebuild. Dynamic dispatch, no-procedure evidence and missing table source resolution remain strict incomplete. Production and automatic production rebuild untouched.
- Acceptance: focused code/contract PASS; end-to-end coverage improvement against new analyzer artifact PENDING. Next step refresh compatible Global Analysis safely in testing, then rebuild a small representative set of previously incomplete candidates and compare source-bound coverage counts and manifests before expanding scope.

## 2026-12-16 — Dependency coverage root-cause repair (focused verification)
- Audited immutable artifact 16950064072 against aggregate snapshot 16949674942. Existing 785 candidates: 261 complete; 524 incomplete, split 206 missing CALL traversal checkpoint/source resolution, 190 unfinished frontier, 128 frontier cleared but static graph not proven. Of 524, 144 include unresolved object dispatch. These groups are evidence categories and cannot be silently accepted for cross-revision reuse.
- Core trace fix commits 883db16a61729204c8d2cdc5c10006589fe4bbd5, 704f2c4c826576eef311a190756a031cdb295146 and 040d2f7db2904485cb0d25f905f6999accbf1b64: bounded traversal consumes terminal leaf and already-resolved closed-cycle nodes at depth boundary; scans the entire depth boundary while preserving unresolved frontier in order. Does NOT exceed requested depth or guess dynamic object dispatch.
- Snapshot diagnostics commit f005ce2e24e968631ac569297aa87631e0e40552 adds explicit incomplete_reasons and table coverage flag; publisher commits edcb9eaec857b0f75ba448627cacc17960489290 and b6b8be5923cf42f030db03b948d167ddc4c177e5 expose reasons, deriving evidence for legacy immutable snapshots without retracing. No weakening of existing fail-closed assessor.
- Critical manifest correctness fix 06c81d6c895e61992c5c1ae7922c7e044d107214 selects ACTIVE dependency snapshot by exact ZIP SHA256 in aggregate registry, not artifact ID chronology. Independently cross-checked existing 785 registry ZIP digests against 1579 consolidated manifest records: 785/785 matches, 0 missing, 0 conflicting.
- Focused contract tests modified in existing tests/test_source_discovery.py and tests/test_candidate_fingerprint_contract.py. Isolated testing mode in existing standalone workflow avoids 785-candidate retrace. Run 49694285684 failed due incomplete sparse checkout fixture (25 passed, 1 failed), corrected by ce3688f3b0a131b5a9cf84b0b849c14e5069009c. Run 49694416101 SUCCESS; run 49694636973 SUCCESS. Run 49694773866 had coverage-contract SUCCESS but independent Finalize job incorrectly ran with skipped prepare and FAILED; corrected by 055f32e83b8e6bf52b77abcf84cb4b2990f4b25c. Final focused run 49694881899 triggered, pending conclusion at this checkpoint.
- Acceptance scope: code changes and bounded focused tests, NOT regeneration of 785 candidate footprints. Old immutable generation still reports 524 incomplete; changes to core analyzer require compatible new Global Analysis snapshot and targeted retracing before claiming any numerical improvement. No production deployment or automatic rebuild.

## 2026-12-16 — Dependency metadata generation + latest reuse ACCEPTED (testing)
- Selective workflow 49692425786 SUCCESS; 3 rebuilt (Page 41/46/50), 782 reused; completed 785/785. Publisher produced consolidated generation artifact 16950064072, outer ZIP SHA256 12621a052286717a104776862dedd47427c11361a3ed763a2d550124d93350d5. Direct download + ZIP/JSON parse verified 1579 immutable historical manifest records and 785 unique candidate dependency records. Independently recomputed all available canonical dependency snapshot hashes, active object sets and source-label maps; zero mismatches. 261 complete and 524 incomplete coverage (fail-closed for actual source changes).
- First reuse run 49693215644 SUCCESS but used older artifact 16950771686 because GitHub artifact listing order differed from creation time; this exposed 3 avoidable manifest downloads. Fixed chronological selection in Prepare 3cfba203d67abc1593071b9ff9abdf0e07c9ffa8 and publisher be2bd373dd1ec1b28d4566134f1f2ef89817f408.
- Recovery E2E workflow 49693421720 SUCCESS (commit 7497d7798609589c7a1a7734a6ef690d032fbbd6): Prepare restored EXACT newest artifact 16950064072 (1579 entries), 785 consolidated cache hits, 0 manifest downloads, 785 reusable/0 rejected/0 pending, restored aggregate snapshot 16949674942, verified zero-work fast path=true; Bootstrap/Worker/Aggregate skipped and Finalize succeeded.
- Acceptance PASSED for consolidated dependency metadata publication and same-source zero-work reuse, with no independent persistent dependency index and no production changes. Automatic real changed-source dependency impact classification remains NOT tested; incomplete dependency coverage must not authorize reuse.

## 2026-12-16 — Consolidated dependency metadata acceptance scope
- Preserve consolidated manifest schema_version=1 and immutable manifest history; embed candidate dependency metadata in the same artifact from existing dependency snapshots, no separate persistent dependency index.
- Keep dependency coverage fail-closed. Verify new metadata is generated only after a scoped selective rebuild, then run 785-candidate zero-work reuse without retracing unchanged candidates. This testing simulation does not prove real source-diff impact classification.
- Testing-only acceptance trigger follows; production rebuild remains disabled.

## 2026-12-15 — Historical registry reconciliation VERIFIED
- Commits ec4d770c5bcd4eca862a594176980528dbe2faaa and 6e0623f3586b360ea9556a1e656a06aaf80b51b5 extend strict readiness audit to download historical final-acceptance artifact (run 49427969649, artifact 16826749134), verify GitHub provenance and receipt content against `ci/active-production-generation.json`. The registry's scope is explicitly `verified_deployment_registry_not_runtime_pointer`, so its historical generation must not be silently overwritten or required to match the latest deployment.
- Readiness run 49445780695 emitted audit artifact 16835676148 digest sha256:e668b2a1f4a34c25a60097b58e061b634cf131d48ed6d97605d4a4b85d1d13bf. Logs: historical_registry_provenance_and_content_verified=true; latest operational/deployment receipt content/provenance all true. Historical registry generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf; latest independently attested generation 6804b585b1d01d2e6c4c11f5650908379559a110ab78c5e26399574b8da1b1f1. These are distinct accepted records, not proof of a broken runtime pointer. Run deliberately fails closed for missing strict acceptance prerequisites.
- Still OPEN: user-waived full-scale semantic equivalence (not passed), live rollback, enabled-mode dispatch E2E, independent strict migration acceptance receipt. Automatic production rebuild=false. No new tests, no candidate rebuild. Next address actual remaining acceptance criteria, not registry drift.

## 2026-12-15 — Strict receipt content VERIFIED, registry drift exposed
- Fixed missing `content_diagnostics` initialization after runs 49444912546/49444931129 failed unexpectedly; commit 2ae502db. Audits 49445172963 and 49445347043 identified that authenticated deployment and operational receipts BOTH attest generation `6804b585b1d01d2e6c4c11f5650908379559a110ab78c5e26399574b8da1b1f1`, while `ci/active-production-generation.json` records `375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf` (registry is not a runtime pointer). Do not silently mutate registry.
- Commit bb74f03b1cb90f564bba55c71ab9b585b4774800 independently validates pair of immutable receipts and separately checks registry alignment. Strict readiness run 49445421410 audit shows authenticated_deployment_artifact_content_verified=true, operational_artifact_content_verified=true, both provenance checks=true, registry_generation_matches_verified_deployment=false; blocked audit artifact 16835462671 SHA256 sha256:4ad37dc164c3c5971541792dd0a53a674fc6c187f86fe5b92ab03ba3d9333dbe. Workflow deliberately FAILS at acceptance gate; this is expected, not acceptance.
- Remaining blockers: reconcile deployment registry vs independently attested generation with provenance, semantic equivalence user-waived (not passed), live rollback not exercised, enabled dispatch E2E not verified, independent strict acceptance missing. Auto production rebuild remains disabled; no new tests/full suite/candidate rebuild. Next verify whether registry is intentionally older accepted deployment before changing it; never claim runtime pointer or strict acceptance.

## 2026-12-15 — Strict readiness audit artifact, not acceptance
- Existing scaffold CI verified: Stage 15 Trigger Contract 49443553326 SUCCESS (16 passed), Knowledge Lifecycle Validation 49443553134 SUCCESS (332 passed, 1 deselected, isolated differential 1 passed); artifact 16834783000 sha256:699cb75472c11d6373c7f8178316a82d33ba7258c1eb33cf27360edbaed4a4a2.
- Commits ff271d114025e060aed61a381346f23c11364a32 and 0a54302948f018aeab646bad622b81e7d16e538b add structured `strict-readiness-audit.json` with `status=blocked`, `scope=strict_migration_readiness_audit_not_acceptance`, explicit missing prerequisites, and a distinct `stage15-strict-readiness-blocked-*` artifact. Workflow still intentionally exits 1; it cannot issue strict acceptance. Test commit 277fec145f6c44113fede754606c51c53dc9d9d0 verifies audit labeling and fail-closed gate. CI for latest changes pending inspection.
- Strict acceptance OPEN, automatic_production_rebuild=false, user-waived full equivalence not PASSED. Next: verify latest CI and exercise manual readiness workflow when available; never confuse failed readiness audit with accepted migration.

## 2026-12-15 — Strict migration producer scaffold (NOT acceptance)
- Created dedicated manual workflow .github/workflows/stage15-strict-migration-acceptance.yml at 78ede781c85598fd5d7072982fd215eab797495e. It audits prerequisites and deliberately fails closed; it never emits an acceptance artifact, and is NOT a completed strict acceptance producer. Added static regression test at 9b68d6d7e822829edccd2e97740daec91587f64c.
- Remaining producer implementation must independently verify semantic compatibility/equivalence, authenticated remote deployment, live rollback, recovery and enabled-mode end-to-end behavior, and bind content/provenance before issuing any acceptance artifact. Full-scale equivalence was waived by user, not passed; do not rebuild all candidates to satisfy it or enable automatic production rebuild.
- Latest CI for these commits not yet observed at checkpoint; inspect triggered Stage 15 Trigger Contract and Lifecycle Validation. Strict acceptance OPEN; automatic_production_rebuild=false.

## 2026-12-15 — Unknown-mode strict evidence dereference regression VERIFIED
- Workflow fix 573ae1124e909107777d999833e57a5d869115ff and test 6a51dcb308003a3c7b329646331b523121d10b04 verified: Conservative Dispatch 49442990057 SUCCESS; Trigger Contract 49443012697 SUCCESS (15 passed); Knowledge Lifecycle Validation 49443012301 SUCCESS (331 passed, 1 deselected; isolated differential 1 passed). Artifact 16834672560 SHA256 sha256:30a578974061af3a02be3e22ed93a7edc5b3cf148453f0362e68b2f4cd208830 (unexpired at inspection).
- Strict acceptance remains OPEN: dedicated strict acceptance producer absent; full-scale semantic equivalence user-waived, not passed; live rollback not exercised; enabled-mode automatic dispatch end-to-end not verified. automatic_production_rebuild=false. No candidate rebuild or production dispatch.

## 2026-12-15 — Strict evidence metadata planner parity VERIFIED
- Commits e724bf7e7a47a8c83bbc040673cb3fe7e63debfc and 9c5ebea196a91fd6656bc26808c61d77ff656dd3 verified by Trigger Contract 49442423932 SUCCESS (14 passed), Knowledge Lifecycle Validation 49442423950 SUCCESS (330 passed, 1 deselected; isolated differential 1 passed). Artifact 16833961806 digest sha256:9d34e20913017c3cdaf07098e97e0fbd506faa8ba9d87dad6e42bb9bc548c5d6.
- Planner checks strict evidence metadata shape only; workflow independently checks remote run/artifact metadata. Strict producer absent; strict acceptance OPEN. User-waived full-scale equivalence is not PASSED; automatic_production_rebuild=false. No candidate rebuild or production dispatch. Next: do not enable production until independent strict producer, semantic compatibility proof and actual end-to-end enabled-mode evidence are available.

## 2026-12-15 — Strict-mode fixture recovery VERIFIED
- Commit fc46dc18d8ec2180b9d447621c2eb230f3cd8b5b repaired three pre-existing positive fixtures by explicitly setting acceptance_mode=strict. No production gate weakening.
- Stage 15 Trigger Contract 49441812693 SUCCESS, 13 passed. Knowledge Lifecycle Validation 49441812761 SUCCESS, 329 passed, 1 deselected; separate isolated differential 1 passed. Artifact 16833014239 digest sha256:a8feda3bdeb5419c5191a3a53fb96572f9935013b7aa4631a66e6a83fe515321, unexpired at inspection.
- Failure class from 49441684905 resolved; prior failure preserved in WORKFLOW_FAILURES.md. Strict migration acceptance OPEN; dedicated independently verifiable strict producer missing. User-waived full-scale equivalence is not passed. automatic_production_rebuild=false, no candidate rebuild or production dispatch.

## 2026-12-15 — Provenance ordering regression verified
- Conservative Dispatch 49440911837 SUCCESS (commit 5eccacb7), verifying fail-closed gate for validation-only. Added static regression contract commit 54dec124900cc9eebd54a8e6fc955d472ecf5c95 ensuring strict independent evidence checks precede createWorkflowDispatch.
- Trigger Contract run 49441061946 SUCCESS: 12 passed. Knowledge Lifecycle Validation 49441062011 SUCCESS: 328 passed, 1 deselected; separate isolated differential 1 passed. Validation artifact 16832609906 SHA256 sha256:774876270a41a66651d3557e82244f50d6b775559a6802d2db0bb45275d4f330.
- Strict migration acceptance remains OPEN: dedicated strict producer workflow absent; static contract is not an actual enabled-mode dispatch proof. Full-scale semantic equivalence waived by user, not passed. automatic_production_rebuild=false; no candidate rebuild or production promotion. Next: implement real independent strict producer only with independently verifiable semantic/compatibility acceptance; otherwise keep dispatch blocked.

## 2026-12-15 — Conservative dispatch checkpoint

Focused trigger contract 49432488478 passed at e17106f6f684f9577d93536b734364f68e8551c5. Validation-only operational acceptance passed; active deployment registry ci/active-production-generation.json recorded in 03fa4ab2b64c41d0b7759462b460f100fcbefbc0. Pure planner dispatch/deduplication tested, but actual automatic workflow dispatch, propagation of full fallback to Hardened, authenticated production run discovery and generalized deployment remain unverified. Automatic production rebuild remains false. Next: integrate pinned workflow dispatch and propagate fallback through the chain, test without candidate rebuild, then verify acceptance. No full-scale comparison required by user.

## 2026-12-15 — User-authorized validation-only acceptance

User explicitly waived full-scale equivalence in favor of validation. Policy commit 5cd4958bd5f250a239c87ffe90d3a51f157536f9 records operational acceptance PASS (run 49427969649, artifact 16826749134). Production generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf. Full-scale equivalence waived, not passed. Unknown compatibility still requires full rebuild. Isolated rollback passed; live rollback not exercised. Automatic dispatch remains disabled pending conservative dispatch integration and verification; original migration gate not bypassed. Next: implement validation-only dispatch path that forces full fallback for unproved compatibility and test focused gate.

## 2026-12-15 — Final artifact acceptance passed

Run 49427969649, job 152145277407, commit 38bf19e982e851a11de766061b4364c5db344063, artifact 16826749134, digest sha256:0b8d1630e768c9e1ebf7492134c9417fc65f89c554a3e869d7fc0278032ca71b. Verified exact producer metadata, both immutable generations, fresh authenticated remote identity, real artifact rollback and restoration in isolated store, planner noop and blocked. Production generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf; previous 2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917. Validation-only operational acceptance passed. Original migration acceptance remains OPEN: lifecycle compatibility unproved, full-scale equivalence and full regression not evaluated, live rollback not exercised. Do not fabricate compatibility or enable automatic rebuild. Next action: resolve explicit acceptance policy for these remaining gates; retain verified production deployment.

## 2026-12-15 — Current generation production deployment verified

Run 49427342789 SUCCESS, job 152143069092, commit 8cd75cc6ba0786d6eea27f5c805377c24f425807. Generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf from immutable artifact 16824809087. Railway deployment 436f70d6-d81e-4a64-9109-d07402c96993; rollback target 2ce9c8b2-24ea-4461-b9e7-7655515b8d26. Authenticated remote verification passed after one startup retry. Receipt artifact 16827825486 sha256:edb3ff42457892dd5fab3a52d9a5474091f65c9d824c06337f3a222d393bd669. No candidate rebuild. Validation-only and focused regression passed; original full-scale equivalence and full suite not evaluated, live rollback not exercised, automatic production rebuild remains disabled. Do not mark original Stage 15 acceptance complete without resolving these gates. Next: reconcile acceptance policy and verified active generation identity; no redundant rebuild.

## 2026-12-15 — Focused final regression passed

Run 49426990747, commit 3674234, job 152141831617: isolated real-source fixture 1 passed (0.47s), focused lifecycle 324 passed (15.29s), 1 deselected because already run separately. Historical integrity, graph restoration, planner and isolated rollback passed. Full suite and generation rebuild skipped. Artifact 16826364683 sha256:8c6d6e10f7360d9ae64ffa726c101bb771281c6fbb624c62628c8f23eb6c8c23. Next: parameterize explicit deployment to current immutable artifact 16824809087 and verify current generation; existing deployment workflow is pinned to previous generation. Production-scale differential not evaluated per user validation-only direction; automatic production rebuild disabled.

## 2026-12-15 — Production artifact validation verified

User directed validation-only acceptance, no expensive differential replay. Run 49426695690 at 308dc911 SUCCESS, job 152140944976 completed in 18 seconds, exact BPR producer 49423926307, artifact 16826327404 sha256:c3056a1c9f1972c9fb695c41ac3faa4a7bd4c68fb549cafa2ec24fbb35057e21. Zero candidate rebuilds. Full rebuild equivalence not evaluated; original differential gate not claimed passed. Obsolete run 49425739492 cancelled; older 49424858162 still running at inspection. Next: focused final regression and current generation deployment/remote acceptance, with automatic production rebuild disabled.

## 2026-12-15 — Verified zero-rebuild Hardened and downstream

Hardened 49423179275 SUCCESS: 785/785 manifests reusable, zero rejected, zero pending, bootstrap/workers skipped; aggregate passed (zero-work fast path not verified). Stage knowledge recovered immutable indexes from successful Incremental 49422746080 and validated fingerprints, checksums, SQLite integrity and local authenticated generation. Generation artifact 16824809087 sha256:0ac18c8d6779bb0b8a66afce061cb96dc70294198de2716c4806ef19b74d579b; receipt 16826425195. Exact downstream BPR 49423926307 SUCCESS, acceptance artifact 16826580079. Fixes d25a0f1, 9a39de5, 514472f; supersedes failed 49420869665 missing bootstrap indexes. Stage 15 remains open: production-scale equivalence failure Codeunit 103, final regression and remote/rollback acceptance for current generation. Automatic production rebuild disabled. Next: repair terminal no-trace handling in production equivalence harness without weakening acceptance.

### 2026-12-15 — Authorized production deployment and remote attestation PASS
- User authorized direct production deployment, no staging. Docker fingerprint parity 8/8 passed in run 49413176020; original Docker build rejected mixed reconstruction lineage. Pinned artifact image validation run 49413480585 SUCCESS. No historical candidate rebuild.
- Explicit deployment request commit 7e4e40f6; run [49414526525](https://github.com/ayabenz/nav2015-agent/actions/runs/49414526525) SUCCESS including authenticated remote health exact snapshot, initialize and get_datascrip_context. Railway deployment 2ce9c8b2-24ea-4461-b9e7-7655515b8d26 independently SUCCESS; prior rollback target 7c00ba9f-6a0a-4a21-96aa-b2a163b8cd1d.
- Generation 2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917; source artifact 16815952170; remote receipt artifact 16818089829 sha256:15b181b7e109f3fe2501bf63e539dd7701e41d8540e739b08443a57e1740fddb. Remote mismatch resolved. No separate filesystem active-pointer promotion or live rollback exercised.
- Stage15 OPEN: production-scale selective/full equivalence, current downstream acceptance, final regression and rollback/recovery acceptance remain. Automatic production rebuild disabled. NEXT: inspect differential harness and run production-scale equivalence with exact inputs; then downstream reconciliation and final acceptance. Do not redeploy merely for documentation.

### 2026-12-15 — Stage15 differential and rollback CI verified
- Commit `20c5b18c`; [run 49408845792](https://github.com/ayabenz/nav2015-agent/actions/runs/49408845792) SUCCESS, all steps passed. Current checkout real-source fixture selective/full differential and generation/remote guard regression passed before historical checkout. Historical pinned artifact replay reconciliation, corruption rejection and local promotion guard passed.
- Generation artifact `16817750507` (sha256:e20ddb76a3075f8aeef1f6ee41951443583bf125e47438b39f4c84446a7ee71a); receipt `16815949049` (sha256:293c4a44e64240b26dfd21d862243466a795cef45041f339d7cb969ff3fe1f6d).
- OPEN: production-scale selective/full equivalence and current-generation downstream acceptance not established by fixture/historical replay; authenticated remote exact-generation attestation pending. No production promotion or automatic rebuild. Next: validate current staged generation against remote endpoint using authenticated read-only attestation; do not deploy without authorization.

## Current checkpoint — Stage14 accepted (2026-12-13)

Stage14 **6/6 scoped gates complete**. Full-source CI [49005932443](https://github.com/ayabenz/nav2015-agent/actions/runs/49005932443): 1,071 passed, 0 skipped, 6,931 subtests; byte-identical audit for 4,696 objects, 20,293 procedures and 12,540 callsites. All 785 historical candidate report digests/terminal statuses verified. Source fixes, 14 explicit Query references, same-artifact Boolean review and nine differential cases accepted.

Live deployment `ef1c7a371fab6d27e6654c3b333b6f424be9b1f0` independently verified by Railway and exact authenticated health in [49006924522](https://github.com/ayabenz/nav2015-agent/actions/runs/49006924522), 32 focused tests; evidence-consuming requests 6.0895s/4.4845s. Sparse-suite [49006795028](https://github.com/ayabenz/nav2015-agent/actions/runs/49006795028): 1,074 passed, one opt-in ZIP test skipped (already passed in full-source CI). BPR49005932445: 87 passed, eight processes reused. Latest probe code `7406491bcb3c74032ffd81745ad3298a75445809`; tested source analyzer `d280e39bf2257531b945d9bc3eeeac97c1336786`. Later checkpoint-only commits do not change tested code.

[Complete evidence and remaining boundaries](reports/datascrip/runtime_validation/stage14/README.md) · [Machine-readable receipt](reports/datascrip/runtime_validation/stage14/verification-receipt.json). 193 dynamic targets, nine implicit Query members and NAV/SQL runtime are not verified. General semantic completeness and downstream dependency-index selective reuse are not proved. No whole-project 100% claim; do not repeat accepted work or launch a 785-candidate rebuild from stale checklists.

Earlier checkpoints below are historical.

---

## Stage14 checkpoint — 2026-12-13

Four of six Stage14 gates verified locally; independent CI and deployed evidence are next. Current source: 4,696 objects / 20,293 procedures / 12,540 exact callsite lines, zero mismatches. All 785 historical candidate reports pass integrity/terminal checks. 193 dynamic targets and nine implicit Query members remain explicitly unverified. Complete suite: 1,069 passed, two skipped; both skipped integration tests subsequently enabled and passed. See [Stage14 evidence](reports/datascrip/runtime_validation/stage14/README.md). New analyzer identity is explicitly versioned; old candidate identity remains historical. Runtime is not verified.

Earlier checkpoint sections below are historical.

---

# NAV 2015 Datascrip Agent — Master Plan

## Current checkpoint — ordered audit remediation accepted (2026-12-12)

All five authorized Stage13 follow-ups are verified within their bounded scope. Tested implementation `8549cc99645fd3463d910873621e685deec6063f`; [CI 49002532263](https://github.com/ayabenz/nav2015-agent/actions/runs/49002532263) **SUCCESS**: 73 orchestrator + 98 reader + 5 original-source/graph + 58 incremental + 15 MCP = **249 passed**. Benchmark, fingerprint preservation, inventory identity and MCP registration steps succeeded.

Canonical consolidation/manifest, structural phase classification, four bounded source paths, and controlled incremental/full equivalence are complete. [Detailed acceptance](reports/datascrip/business_process/STAGE13_ORDERED_REMEDIATION.md). Nine canonical report/narrative blobs match; source ZIP, graph, analyzer and 785-candidate outputs are unchanged. No wider selective reuse was enabled.

This completes the ordered audit follow-up, not the whole Nav2015 project. Remaining limits: broader candidate/branch/dynamic-dispatch coverage, semantic contradiction detection, exhaustive equivalence, optional independent deployment/HTTP evidence and matching authorized NAV runtime validation. Do not repeat the completed Stage13 batch or run full inventory solely for these documentation/retrieval changes. Next broader work is an explicit coverage-gap inventory for unresolved/dynamic paths before expanding reuse; runtime remains deferred.

Earlier checkpoint sections below are historical.

---


## Historical pre-remediation audit overlay — 2026-12-12

See [RBP end-to-end audit](reports/datascrip/business_process/RBP_END_TO_END_AUDIT_20261212.md). The bounded 12-stage RBP/MCP workstream has scoped acceptance; this master project is still in progress. Historical checklists below must be reconciled with later evidence before dispatching expensive analyses. Latest RBP CI is 48994027951 (181 tests), not a full current-head project suite.

Persisted candidate inventory is 785/785 under its recorded identity; no new full rebuild is justified solely by the old D checklist. Remaining coverage/branch/dispatch quality, selective candidate reuse and controlled full-versus-incremental equivalence still require acceptance evidence. NAV/SQL runtime cases remain externally gated. Current-head global quality metrics and all-workflow clean-state claims were not independently revalidated by this bounded audit.

## Objective
Complete the NAV 2015 Datascrip code-intelligence and validation project using source exports, dependency graph, reproducible tests, and explicitly supplied runtime evidence. Do not infer runtime behavior from static source references.

## Execution architecture
- ChatGPT/orchestrator: inspect repository and Actions, choose bounded work batches, diagnose failures, update checkpoints, and verify outputs.
- GitHub Actions: run regression tests and full-source validation jobs; preserve logs and ZIP artifacts.
- Implementation engine: changes are made through reviewed, small Git commits. No agent execution or external credentials are assumed unless a real integration is available.

## Evidence levels
1. Static source declaration.
2. Dependency-graph relationship.
3. Control-flow / branch mapping.
4. Data-flow / metadata provenance.
5. Explicit configuration or SQL snapshot.
6. NAV runtime execution evidence.
These levels must remain separate. Static evidence never proves a trigger fired, an event was raised, a Job Queue ran, a database commit occurred, or a posting completed.

## Workstreams and acceptance criteria

### A. Extended entry-point extraction — priority P0
Scope: typed Codeunit/Page/Report/XMLport/Query variables, dynamic RUN, Event Subscriber/Publisher, Job Queue, individual Table field triggers.
- [x] Implement conservative source extraction and preserve unresolved dynamic expressions.
- [x] Add fixture tests for typed variable scope, RUN target resolution, EventSubscriber mapping, Job Queue snapshot mapping, and individual Table field trigger parsing.
- [x] Add branch-specific call/effect mapping for Table field triggers.
- [x] Keep runtime flags false unless actual runtime evidence is provided.
- [x] Run the validator across the complete Datascrip TXT archive and existing dependency graph (Extended Validation run 47295311785; evidence artifact uploaded).
- [x] Review full-export unresolved/ambiguous cases and add regression fixtures for real source patterns (Stage14: 193 classified dynamic targets, nine implicit Query members; exact witnesses retained).
- [x] Confirm the generated report and ZIP artifact are complete and checksummed (run 47295311785; artifact SHA-256 recorded in HANDOFF.md). Reproducibility across a clean rerun remains pending.

### B. Static invocation graph — priority P0
- [x] Combine static CALL, typed object calls, resolved/unresolved dynamic RUN, event declarations, Job Queue roots, and Table field-trigger branch calls.
- [x] Preserve edge types, source evidence and bounded traversal.
- [x] Include indirect reachability as a distinct object-coverage evidence kind.
- [x] Validate full-source procedure-index parity: 4,696/4,696 objects and 20,293/20,293 procedures match the dependency graph (Extended Validation run 47295311785).
- [x] Record graph coverage baseline: 77,482 edges, 49,546 table-usage rows and 5,031 custom-to-standard references; per-entrypoint typed/dynamic unresolved calls remain a separate review.
- [x] Review unresolved dependency/call edge inventory and graph coverage gaps (Stage14 full-source parity and 12,540 exact callsite checks; this is gap review, not complete dynamic resolution).
- [x] Full-source extraction/audit reproduced byte-for-byte in clean CI49005932443; existing graph identity and all785 report digests verified. This does not prove a new full candidate retrace is identical.

### C. Regression and workflow reliability — priority P0
- [x] Latest verified regression suite: 290 passed, 1 skipped on commit 0e5e693 (run 47295388270). Includes 130 CASE arms, 130 OR operands, 130 Record.Field references and 130 ELSE IF branches.
- [x] Inspect all 888 workflow runs currently returned by repository history.
- [x] Classify historical failures by workflow and identify whether later successful runs supersede them.
- [x] Complete current full-source validation workflow and focused tests: Stage14 run49005932443, 1,071 passed/0 skipped plus70 focused; byte-identical source audit.
- [x] Resolve observed Stage14 failures: historical checklist fixture and transient deployment502 corrected; final workflows pass.
- [x] Publish canonical verification-receipt.json mapping full-suite baseline and focused follow-ups to exact tested commits; final checkpoint-only commits do not change code.

- [x] Verify IF/CASE parser scale: no fixed 20/128 branch cap; tests pass with 130 CASE arms, 130 OR operands, 130 Record.Field comparisons and 130 nested ELSE IF branches. The 500-node candidate trace cap is separate from condition parsing.

## D. Business-process inventory — priority P1
- [x] Generate candidate inventory and individual bounded trace reports.
- [x] Add checkpointed per-candidate progress and compact graph indexes.
- [x] Superseded historical fixed-500-node rebuild request: the later persisted 785-candidate inventory is complete with zero recorded truncation and adaptive traces. Stage14 verifies all report digests/terminal statuses; it does not relabel those historical outputs as current-analyzer results. A new analyzer mismatch must invalidate reuse before any future retrace.
- [x] Inspect persisted manifest/report digests and confirm all 785 candidates have terminal statuses (Stage14). Full archive payloads are independently validated by the reuse workflow before reuse.
- [x] Review current persisted catalog quality with exact historical identity: 785 terminal, zero recorded truncation, 206 zero-reachable, 43 metadata-only, 64 ambiguous domain hints, 96 unclassified. Stage14 source witnesses partition six report-trigger calls from 200 no-explicit-call cases. These are triage findings, not unique domain/semantic resolution; the historical fixed500-node request is superseded.
- [x] Distinguish source-declared entry points from heuristic candidates: existing evidence classes and Stage14 source witnesses preserve metadata/UI/structural/source distinctions.

### E. Stocktake NAV runtime validation — priority P1, externally gated
- [x] Prepare ST-001 through ST-008 plan, readiness checklist and static entry-point audit.
- [x] Record the approved Codeunit 50082 invoice-only exception.
- [ ] Obtain/read a safe non-production NAV environment and matching Datascrip build.
- [ ] Capture Table 50063 records, exact test/control Item and Location, Owner and opening balances.
- [ ] Execute ST-001 through ST-008 and negative/control scenarios.
- [ ] Compare before/after ledger, value, ownership, warehouse and posted-document evidence.
- [ ] Mark cases PASS/FAIL only from actual NAV runtime evidence.
- Constraint: this agent currently has no NAV client/server session or supplied current configuration snapshots. No production operation is authorized.

### F. Broader NAV runtime/SQL evidence — priority P2
- [x] Add read-only SQL snapshot extraction and lineage orchestration.
- [ ] Validate SQL extraction against an explicitly configured demo database with least-privilege SELECT access.
- [x] Keep SQL and NAV runtime evidence optional and separate from source-only CI; no runtime PASS inferred.

## Retry and recovery policy
- Maximum 3 automatic attempts per failure class.
- Do not blindly retry identical code failures; make a corrective change first.
- Retry infrastructure failures only when logs support transient infrastructure cause.
- Preserve old failures in WORKFLOW_FAILURES.md; a later passing run supersedes the affected revision but does not erase history.
- Continue independent work when an external blocker prevents a runtime-only task.

## Global completion criteria
- All source-analysis and validation tasks in scope are implemented and verified against the complete Datascrip export.
- Required tests pass on the final HEAD.
- No unexplained active or latest unsuperseded failed workflow remains.
- Inventory and validation artifacts are complete, checksummed, and archived.
- Runtime-only NAV tests are either backed by actual evidence or explicitly listed as externally blocked.
- Checkpoints and technical documentation reflect the actual state.


### G. Incremental downstream analysis — priority P0

- [x] Add conservative object-level invalidation planning from source-object deltas.
- [x] Preserve previous and current dependency graphs and union their reverse dependency closures, including removed-object dependents.
- [x] Fall back to full invalidation when prior state is missing, manifest/graph schema is incompatible, or parser version changes.
- [x] Add focused fixtures for old/new dependency closure, deleted dependents, case-insensitive identity, cold start and incompatible prior state.
- [x] Verify regression suite: NAV Agent Tests [47492417965](https://github.com/ayabenz/nav2015-agent/actions/runs/47492417965), **307 passed, 1 skipped**.
- [x] Validate the full Datascrip warm/no-change path: Incremental Source Analysis [47491040492](https://github.com/ayabenz/nav2015-agent/actions/runs/47491040492), 4,696 active objects, 4,696 reused, zero reparsed, zero changed/added/removed, zero affected in the plan. The 23.3 MB dependency DB and 23.7 MB symbol DB passed manifest SHA-256 checks.
- [x] Add candidate-root impact mapping using current/previous catalog evidence: candidate root, reachable procedures, table IDs, unresolved targets and truncated-catalog fallback.
- [x] Integrate conservative dependency-proven candidate reuse with Hardened manifest validation, matrix planning and ZIP merge; cross-revision reuse requires complete source dependencies and matching semantic identity. No unproved reuse is enabled.
- [x] Candidate-level source-dependency proof supplies the selective reuse gate. Generic closure remains a conservative fallback; the historical 763/785 versus 25/785 diagnostic is not a current execution measurement.
- [x] Prove controlled incremental/full trace equivalence: nine differential cases in Stage14, including cycle, root retarget and procedure rename. This is not exhaustive all-branch equivalence.
- [ ] Extend selective reuse to downstream symbol/dependency indexes only after equivalence tests pass.

**Current boundary (Stage14):** per-candidate cross-revision reuse is implemented behind complete dependency/semantic/artifact proofs; incomplete historical outputs, analyzer changes and unproved archive structural changes fail closed. Downstream index selective reuse and exhaustive semantic equivalence remain unproved. Earlier aggregate-recovery text below is historical.

**Aggregate recovery:** the Hardened zero-work path now successfully handles mixed ZIP-backed and durable-registry-backed candidates. Run [47493625221](https://github.com/ayabenz/nav2015-agent/actions/runs/47493625221) completed with 785/785 candidates, 648 checksum-verified reusable ZIPs, 137 registry/report-backed candidates, and a committed consolidated summary. Regression suite [47493433823](https://github.com/ayabenz/nav2015-agent/actions/runs/47493433823): 309 passed, 1 skipped. This closes the aggregate failure only; selective execution and full-vs-incremental equivalence remain open.


### H. NAV Agent MVP integration — priority P0

- [x] Add a deterministic read-only question router over the existing symbol index and dependency graph (`src/nav_ai/agent.py`).
- [x] Support symbol search, object/procedure detail, direct callers/callees, transitive CALL impact, and Table usage.
- [x] Return structured evidence, simple confidence, explicit limitations, and `runtime_executed=false`; do not mutate NAV data or trigger analysis rebuilds.
- [x] Add focused router tests and usage examples in README.
- [x] Keep the agent adapter out of Global Analysis and candidate-analysis fingerprints; preserve the published Global Analysis artifact identity.
- [x] Validate full regression suite on commit `ff8a8f5126016a58cac53105203aac0109680961`: NAV Agent Tests [47494917811](https://github.com/ayabenz/nav2015-agent/actions/runs/47494917811), **313 passed, 1 skipped**; after source retrieval, benchmark and interactive CLI additions, NAV Agent Tests [47495555331](https://github.com/ayabenz/nav2015-agent/actions/runs/47495555331), **317 passed, 1 skipped**; ZIP source-resolution and duplicate-export regression added and validated by [47495883094](https://github.com/ayabenz/nav2015-agent/actions/runs/47495883094), **319 passed, 1 skipped**.
- [x] Add bounded source-snippet retrieval from existing TXT/ZIP exports and stable file/line citations; unresolved/ambiguous source paths are explicitly marked, with identical duplicate exports safely deduplicated.
- [x] Add a seven-question Indonesian NAV benchmark with expected intent/evidence and pass/fail regression scoring.
- [x] Add an interactive read-only CLI session for multiple independent questions in one process.
- [x] Route condition explanation to the existing C/AL control-flow and assignment-flow analyzers for an indexed procedure.
- [x] Route process tracing to the existing bounded CALL-graph tracer (depth 5, max 5,000 nodes).

- [x] Validate all integrated routes and source-evidence cases: NAV Agent Tests [47496567859](https://github.com/ayabenz/nav2015-agent/actions/runs/47496567859), **321 passed, 1 skipped**.
- [x] Validate full incremental index rebuild and publish its fingerprinted artifact: [47495544299](https://github.com/ayabenz/nav2015-agent/actions/runs/47495544299), success.
- [x] Validate full Datascrip source with the six-worker extended-entrypoint engine: [47496110841](https://github.com/ayabenz/nav2015-agent/actions/runs/47496110841), success.
- [x] Verify autonomous orchestration after validation: [47496567858](https://github.com/ayabenz/nav2015-agent/actions/runs/47496567858), success.

- [x] Final integrated test suite: [NAV Agent Tests 47496567859](https://github.com/ayabenz/nav2015-agent/actions/runs/47496567859), **321 passed, 1 skipped**.
- [x] Final incremental source analysis and fingerprinted index publication: [47496655762](https://github.com/ayabenz/nav2015-agent/actions/runs/47496655762), success.
- [x] Final six-worker extended entry-point validation: [47497164129](https://github.com/ayabenz/nav2015-agent/actions/runs/47497164129), success.
- [x] Final autonomous pipeline orchestration: [47497485931](https://github.com/ayabenz/nav2015-agent/actions/runs/47497485931), success; no active workflow runs remain at verification.

**Current boundary:** this is a deterministic query router with an interactive CLI, not an LLM agent or web chat server. Each prompt is routed independently; multi-turn context is not retained. Source snippets are attached to symbol search and procedure detail when a unique TXT/ZIP source resolves. The seven-case benchmark covers routing/evidence, not semantic answer quality. NAV runtime validation and a true conversational/LLM interface remain follow-up work.


## Stage 15 — Fingerprint Lifecycle & End-to-End Knowledge Base Rebuild (P0, planned 2026-12-13)

User-approved priority: Zero-Touch Rebuild, Minimum Necessary Rebuild, Verified Cross-Fingerprint Artifact Reuse and Verified Equivalence. Selective candidate rebuild is a mandatory P0 gate, not an optional optimization. Extend existing dependency-proven cross-revision reuse; analyzer changes remain fail-closed until compatibility is independently proved. Preserve Stage14 acceptance and historical 785 candidate identities. Do not assume the candidate count stays fixed or relabel old reports.

- [x] 15.1 Audit existing fingerprint producers/consumers and reuse gates; preserve Stage14 baseline. Evidence: `reports/datascrip/runtime_validation/stage15/baseline.json`; all 785 report digests checked, historical compatibility remains unproved.
- [x] 15.2 Build granular fingerprints and artifact dependency registry, including analyzer semantic identities.
- [x] 15.3 Extend reverse dependency and transitive impact planning using old/new graphs, added/deleted roots, unresolved targets and trace limits.
- [x] 15.4 Implement fail-closed candidate compatibility proofs across fingerprint changes; preserve original provenance and digests.
- [ ] 15.5 Integrate selective candidate rebuild, discovery reconciliation, checkpoint/resume and full fallback into Hardened.
- [ ] 15.6 Orchestrate automatic gated source/cache/index/Global Analysis/Hardened execution with deduplication and bounded retries.
- [ ] 15.7 Reconcile BPR/RBP, canonical manifests and evidence lineage selectively.
- [ ] 15.8 Refresh UKR indexes/caches with dependency proof or full fallback.
- [ ] 15.9 Stage immutable knowledge base generations; prevent mixed-generation reads.
- [ ] 15.10 Prove selective/full equivalence for source and analyzer changes, new/deleted candidates, dynamic dependencies, schema changes and corrupt artifacts; measure actual reuse.
- [ ] 15.11 Implement atomic promotion, MCP deployment verification and rollback.
- [ ] 15.12 Run end-to-end automatic trigger, failure/recovery and documentation-only no-op acceptance; publish receipts and update state.

Acceptance: normal supported fingerprint changes automatically reach a verified MCP knowledge base without manual workflow chaining. Rebuild only impacted or unproved candidates; retain compatible results with explicit lineage. Full rebuild remains mandatory when proof is insufficient. Compare selective and full results on representative real-source and analyzer-change cases; record counts, digests, run IDs, and limits. Keep prior generation active on failure. No NAV runtime claim. No production rebuild authorized by this planning-only update. Broader dynamic/implicit Query resolution follows lifecycle acceptance.


### Stage 15 mandatory P0 gate — Fingerprint Preservation & Backward-Compatible Migration

- 15.1: Record exact baseline fingerprints, input files, artifact manifests/digests and workflow identities before implementation; audit all historical 785 candidate reports without assuming compatibility.
- 15.2–15.4: Add granular identities alongside legacy fingerprints; preserve original provenance, source ZIP, cache builder, parser and Global Analysis identities where inputs and semantics remain unchanged. Keep orchestration outside analyzer fingerprint inputs where safe; never exclude semantic changes merely to preserve a hash.
- 15.5: Validate legacy artifact reuse in isolation before integrating Hardened. Rebuild only impacted or unproved candidates; full rebuild is the conservative fallback, not a consequence of adding metadata alone.
- 15.6–15.9: Keep automatic production triggers disabled during migration; preserve existing artifacts and active generation. Unexpected fingerprint drift blocks production dispatch pending impact review. Use staging and backward-compatible schema migration where proven.
- 15.10–15.12: Prove baseline preservation, migration compatibility, selective/full equivalence, no-op documentation changes, failure recovery and rollback. Enable automatic production rebuild only after selective reuse and migration acceptance. Record intentional fingerprint changes and reasons, candidate reuse/rebuild counts, exact identities and receipts. Never relabel historical reports or claim compatibility without proof.

This gate is mandatory across the existing 12 steps, not a separate optional workstream. No production rebuild or fingerprint change is authorized by this planning update.


### Stage 15 lean implementation guardrails — essential scope only (P0)

Extend existing components before introducing new abstractions. Keep the existing 12 steps and fingerprint migration gate. Mandatory additions:
- 15.1–15.2: audit existing fingerprint contracts; separate implementation identity from semantic compatibility only where justified by evidence. Extend existing manifests/registry with explicit artifact dependencies and digests; no separate graph database or mandatory CAS migration.
- 15.3: deterministic machine-readable impact/build plan with read-only dry run, per-artifact/candidate reason, reuse/rebuild/unknown/retire counts and conservative fallback. Prefer existing CLI/workflow interfaces.
- 15.4–15.5: verified compatibility, durable checkpoints keyed by exact input snapshot and idempotent resume; reuse existing Hardened sharding and registry. No adaptive scheduler unless measured bottleneck warrants it.
- 15.6: immutable input snapshot, per-company concurrency guard, deduplication, stale-generation promotion protection and bounded retry (existing maximum three attempts per failure class; no blind semantic retries). Reuse existing GitHub Actions orchestration.
- 15.7–15.9: dependency-aware downstream reconciliation, consistent staged generation and existing durable artifact storage with checksum verification; protect active/previous/in-flight artifacts.
- 15.10: isolated selective/full differential validation on representative real-source changes and analyzer changes; integrity gate checks manifest/digests, dependencies, candidate completeness, citations, downstream consistency and generation identity. No mandatory duplicate full build on every normal change.
- 15.11–15.12: atomic promotion/rollback, authenticated MCP verification, minimal structured build receipt and GitHub Actions summary (counts, reasons, timings, failure/checkpoint, generation and exact fingerprints). Preserve existing retention policy; no automatic deletion during migration.

Defer dedicated CAS/backend migration, standalone dependency graph service, adaptive sharding, custom dashboard, automated garbage collection and advanced cost optimization until measured need and separate approval. Do not weaken compatibility proofs, fingerprint preservation, or end-to-end acceptance to reduce complexity. No new infrastructure by default. Planning only; no workflow dispatch or code change.


### Stage 15 acceptance contract reconciliation — 2026-12-15

The user's explicit waiver of **full-scale semantic equivalence reruns** applies to **operational validation only**. It is a scoped waiver of execution cost, **not** a positive equivalence result, an authorization to reuse unproved candidate artifacts, or a substitute for production promotion evidence. Existing representative real-source selective/full differential checks, conservative compatibility checks, historical candidate integrity, isolated checkpoint recovery, and authenticated staging cross-generation rollback retain their original verified scopes. Evidence inventory: `reports/datascrip/runtime_validation/stage15/STRICT_EVIDENCE_GAP_AUDIT.md`.

**Two independent acceptance decisions:**
- **Operational validation** may be recorded as `passed` with `full_scale_semantic_equivalence.disposition=waived_by_user` and `claim_proved=false`; its result never enables automatic production rebuild.
- **Strict production migration** remains **blocked** unless the independent strict acceptance producer proves its required content and provenance, the receipt matches the exact pinned artifact, and the production-specific rollback/recovery and compatibility requirements are met. No staging/sandbox result is relabeled as production proof. The current strict workflow intentionally fails closed; no strict acceptance receipt exists.

**Security invariants unchanged:** `automatic_production_rebuild=false`, `acceptance_mode=validation_only`, `migration_acceptance_receipt=null`. The `knowledge_trigger.py` and `stage15-conservative-dispatch.yml` gates are unchanged. A waiver never sets `selective_full_equivalence=true`, `conservative_dispatch_verified=true`, or any production authorization. Unknown compatibility still requires full rebuild. No production dispatch/promotion is authorized by this contract clarification.


### Stage 15 scoped operational acceptance decision — 2026-12-15

**ACCEPTED ONLY within bounded operational validation scope; Stage 15 strict production gate remains OPEN.** The operational decision in `ci/knowledge-lifecycle-policy.json` is `accepted_with_explicit_waiver`, with immutable operational acceptance (run 49436848264, artifact 16832375632), authenticated production attestation (run 49436433122), independently verified live *staging* cross-generation rollback (run 49453199998, artifact 16839830542), and blocked strict readiness (run 49454081335, artifact 16838597708). These sources are not equivalent in scope and must not be combined into a claim of production migration acceptance.

**Remaining strict blockers:** full-scale semantic equivalence explicitly waived and not proved; production-scoped live rollback unverified; enabled production dispatch E2E unverified (isolated nonproduction dispatch passed); independently verified strict migration receipt absent. Do not mark checklist 15.5–15.12 completed solely on bounded validation, or imply that operational acceptance authorizes production. `automatic_production_rebuild=false`, `acceptance_mode=validation_only`, `migration_acceptance_receipt=null` remain mandatory. Production promotion requires independent strict gate and appropriate production authorization; no silent promotion.


## Stage 16 — MCP Production Readiness & Functional Validation (P1, planned 2026-12-15)

**Goal:** verify that the deployed NAV2015 MCP tools provide correct, authenticated, source-grounded functionality—not merely an online container. This is the next independent workstream after Stage 15 *scoped operational* acceptance; Stage 15 strict production migration remains deferred and explicitly OPEN. Do not represent Stage 16 acceptance as closing Stage 15 strict migration.

### Execution checklist and acceptance evidence
- [x] **16.1 MCP inventory:** enumerate the actual production/staging MCP tools, tool schemas, HTTP endpoints and advertised capabilities using authenticated MCP discovery. Record tool names, required inputs and deployed generation/revision; do not assume repository registration proves remote availability.
- [x] **16.2 Functional contracts:** execute a bounded positive/negative case for every critical MCP tool, checking response shape, error behavior, result limits and provenance; identify unavailable tools explicitly rather than silently passing.
- [x] **16.3 NAV source/graph correctness:** validate object search, procedure resolution, call graph, dependencies and citation pointers against pinned actual NAV source and immutable fingerprints; distinguish static evidence from runtime proof.
- [x] **16.4 Business knowledge retrieval:** validate BPR/RBP, Global Analysis, canonical manifests, generation-scoped reconstruction and artifact-first retrieval; reject stale/mixed lineage and unsupported claims.
- [x] **16.5 Performance and cache:** measure cold/warm latency and cache hit/miss behavior for representative real queries; optimize only measured bottlenecks while preserving output/provenance equivalence and existing accepted baselines.
- [x] **16.6 Security and reliability:** validate bearer authentication, unauthorized access rejection, input bounds, timeout/error handling, deployment health and fail-closed corruption/missing-evidence behavior; never expose tokens in reports.
- [x] **16.7 ChatGPT MCP integration:** perform an authenticated end-to-end MCP tool discovery and tool invocation from the supported client/connector where available; if client authorization is missing, report this as BLOCKED and retain independently verified HTTP protocol evidence separately.
- [ ] **16.8 Final acceptance:** publish a reproducible tool-by-tool evidence matrix with exact source/deployment identities, focused test and workflow IDs, defects and fixes, security results, latency metrics, unresolved blockers, and documentation; mark COMPLETE only after all mandatory checks pass.

**Dependencies:** existing Stage 14/15 accepted immutable evidence, current deployed MCP, GitHub Actions and authorized authenticated access. **Execution order:** 16.1 → 16.2/16.3/16.4 → 16.5/16.6 → 16.7 → 16.8. Run focused tests in logical batches; do not rerun Hardened or full regression unless a real impacted contract requires it. Do not change accepted historical artifacts/fingerprints without exact provenance proof.

**Production safety:** Stage 15 strict acceptance remains deferred; `automatic_production_rebuild=false`, `acceptance_mode=validation_only`, `migration_acceptance_receipt=null`. Railway production source watch-pattern suppression remains in force. No production promotion, auto-rebuild enablement, production rollback, credential changes or destructive operation without separate authorization.

**Initial status:** PLANNED, 0/8 verified.

**Verified execution update (2026-12-15):** 16.1–16.6 accepted (6/8) using production/staging authenticated evidence and isolated cold/warm CI; 16.7 BLOCKED on supported ChatGPT MCP connector authorization; 16.8 OPEN. Evidence register: `docs/stage16-mcp-acceptance-evidence.md`. Railway deployed source commit `799c551335cf1c544e241cb0730b20ca1dff6c5e` in both environments; Stage15 strict acceptance still deferred and automatic production rebuild remains OFF. Do not interpret the historical initial-status line as current status. No Stage 16 tests or authenticated client checks executed by this planning update.


## 2026-12-15 — Stage16 native ChatGPT OAuth staging evidence
- Native connector exposes 31 tools; get_datascrip_context, get_object_source (Codeunit 80 lines 1–15), retrieve_business_evidence (sales order, limit=3, max_chars=2400) succeeded directly in ChatGPT after user OAuth authorization. 4696 indexed objects, 785/785 completed candidates. Initial retrieval limit=1/max_chars=500 returned invalid_limit; corrected request succeeded.
- Railway staging deployment 9e541e24-bc19-4f76-af64-96c352a7c8c8 SUCCESS, branch stage16-oauth commit b5089499de4d3b4debab0231419d6ad3a33e9c80. OAuth discovery/negative smoke run 49471271820 passed on earlier staging deployment. Auth0 callback and user-delegated API grant corrected; staging audience and exact client ID corrected. No secrets recorded.
- Native generation 692bedd3e96df7655c8ce1346005382f3437708bf62b65eb28d0a45a05a1f7e5 consistent across three tools; prior generation 383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a differs. Codeunit80 SHA256 5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198 and sales_order artifact SHA256 cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4 match baseline. ZIP SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86 matches. Lifecycle compatibility explicitly unproved; no full equivalence claim.
- 16.7 native staging client functional criterion PASS; 7/8 accepted in scoped staging integration. 16.8 OPEN: verify legacy bearer on latest staging deployment, review OAuth implementation and generation identity, reconcile final matrix; production OAuth not deployed or authorized. Preserve Stage15 strict gate and automatic production rebuild OFF. No Hardened/full regression.


## Stage 17 — Intelligent Retrieval, Reasoning & Answer Quality (2026-12-15)
User authorized independent answer-quality work while Stage 16 final acceptance remains open. Preserve Stage 15 strict gate, immutable artifacts and automatic production rebuild OFF. No Hardened rerun unless compatibility requires it; no production deployment without authorization.

- [ ] 17.1 Answer Quality Baseline: Record reproducible native MCP baseline, source/generation identities and scored representative questions.
- [ ] 17.2 Intelligent Query Planning: Route object, process, mutation, error, impact and comparison intents to appropriate evidence.
- [ ] 17.3 Hybrid Knowledge Retrieval: Combine existing exact symbols, canonical reports, candidates, graph and source; semantic index only if justified.
- [ ] 17.4 Evidence Fusion & Graph Correlation: Normalize object identities and correlate actual reachable callsites; distinguish unrequested graph from failed correlation.
- [ ] 17.5 Adaptive Recursive Reasoning: Bound targeted tracing by relevance, time and node budget; preserve partial diagnostics.
- [ ] 17.6 Automatic Gap Resolution: Resolve mandatory unanswered claims with bounded follow-up retrieval; never equate ready with complete.
- [ ] 17.7 Claim-Level Semantic Verification: Verify claim-specific source spans, branches and mutations; distinguish static from runtime.
- [ ] 17.8 Context-Aware Answer Generation: Produce concise relevant answers with citations and explicit unresolved claims.
- [ ] 17.9 Retrieval & Response Optimization: Measure latency and payload against baseline; preserve compatible artifacts and security.
- [ ] 17.10 Real-World NAV Question Acceptance: Score representative NAV questions >=90/100 with zero critical unsupported claims; focused CI and native staging E2E.

Baseline: native ChatGPT MCP six successful calls (context, symbol search, orchestration, retrieval, source, table usage); generation 692bedd3e96df7655c8ce1346005382f3437708bf62b65eb28d0a45a05a1f7e5; 4696 objects, 785 candidates. Sales Order query returned ready=true, partial=true, complete_process_coverage=false, graph not_requested, zero matching roots, zero semantically verified claims and step_budget_reached. Codeunit81 lines 38–71 independently retrieved; Table112 INSERT indexed for Codeunit80. No runtime or full process proof. Baseline scoring portfolio pending. Next: inspect orchestrator intent routing and graph-request gating; reproduce with representative queries before changes.


### Stage 17 posting intent correction — 2026-12-15
Native MCP reproduced Sales Order posting with source evidence incorrectly routed to object_or_source. Fix a669f99 routes posting/post without explicit numeric NAV object to business_process, preserving impact priority; d62bf42 extends existing classifier regression cases. Focused CI and native validation of the new revision pending. No Hardened, production deployment or acceptance claim. Next: inspect focused CI and validate staging output against exact deployed revision.


### Candidate pipeline optimization — isolated testing (2026-12-15)
Stage 17 paused. Branch optimize-candidate-pipeline from e7313e085e36. Standalone Hardened-derived workflow datascrip-candidate-inventory-testing.yml created at 30a33254c9b4: manual only, read-only repository, exact-fingerprint/checksum Global Analysis reuse from datascrip, independent candidate artifact discovery, no registry push, staging or downstream dispatch. Test-only candidate code changes do not require new Extended Validation; input provenance remains checked. Next: register/dispatch workflow if available, benchmark prepare/bootstrap/workers/aggregate; runtime validation pending. Production Hardened unchanged.


### Standalone candidate baseline — verified run 49551082539
All 785 candidates completed, 32/32 workers successful; aggregate and finalize successful. Prepare 67s, bootstrap 75s, worker wall span 522s, aggregate 373s, finalize 5s (1042s excluding inter-job gaps). Summary 283s, 0 cache hits/785 misses, ZIP download 34s (1,051,682,168 bytes verified). Shard 0 468s, Codeunit 80 candidate 378.86s, interprocedural CALL effects 66.9s/1480 edges. Primary optimization: parallel independent summary metrics with deterministic merge, then profile heavy candidate and scheduling. No production changes; equivalence and speedup not yet tested. Pinned source fetch fix f37ada1 verified.


### Codeunit 80 focused optimization
Fresh single-candidate push benchmark; depth 5, nodes 1000, interprocedural depth 2. Opt-in cProfile cumulative output (9f4f439). Pending runtime profile, hotspot fixes, independent parallelism, Kotlin evaluation, unprofiled baseline comparison. Production unchanged.


Codeunit 80 run 49561791807: worker success, aggregate lifecycle count mismatch. cProfile 603.02s, json.dumps 457.716s cumulative, report writer 287.602s. Standalone experiment: compact report JSON via runtime patch, scheduled reuse count from verified lifecycle plan, profiling disabled for timing. Output bytes will differ; semantic comparison pending. No production changes.


Isolated JSON benchmark: workflow datascrip-json-serialization-benchmark.yml, pinned artifact 16890683884 from run 49561791807, three iterations each stdlib pretty/compact, orjson pretty/compact, msgspec; round-trip equality. Trigger f64f9c5. Largest retained JSON may be compacted; no tracing or production changes. Results pending. Prior compact tracing run 49566193186 cancelled.


Verified JSON benchmark run 49567188598 job 152622521568 SUCCESS. Dataset objects/Codeunit_80.json 2175607289 bytes. Median seconds: stdlib pretty 55.877113, compact 10.484056, orjson pretty 1.709422, compact 1.210175, msgspec 1.396436. All three round trips per method equal. Compact 1156682513 bytes; pretty 2175607288 bytes. Recommend orjson compact for report output, preserve fingerprint serialization; runtime compatibility and end-to-end validation pending. No production changes. Next: test checkpoint JSON and actual writer compatibility, then one focused Codeunit 80 run.


Integrated orjson==3.11.5 compact bytes writer for business process report in standalone bootstrap runtime only (8595a5b); preserve newline, default=str and original fingerprint serializers. Trigger bb319b4 for fresh Codeunit 80 without cProfile. Checkpoint serialization unchanged. End-to-end timing, native type compatibility and semantic equivalence pending; experimental artifacts not approved for canonical reuse or production.


P1-P4 testing runtime batch 3e48b5b: compact orjson report/inventory/checkpoint writers with stdlib fallback, checkpoint read, shared fresh condition result, memoized immutable source_parse digest. External schema and digest format unchanged. Partial scope: on-disk normalization and other deepcopy/memoization sites not implemented; other pipeline scripts still stdlib. Focused Codeunit 80 validation pending; experimental output not canonical. P2 separate encoder comparison superseded by user direction.


P1-P4 batch run 49571677015: worker 152641973943 success, targeted smoke success; run status completed/success. Codeunit 80 duration 118.06s vs 378.86s baseline (3.21x), CALL effects 18.9s vs 66.9s, ZIP 32093563 vs 57836393 bytes. 128 objects, 998 procedures, 1628 edges, 1480 analyzed edges unchanged. Remaining uninstrumented post-CALL phase 80.5s. Artifact 16896541483. Phase timing only, no cProfile; semantic equality and full P1-P4 scope pending. Next: compare existing artifacts without tracing, inspect post-CALL hotspots. No production promotion.


Verified equivalence run 49574067436 SUCCESS: report streaming digest d593f08856e7f24a97c919200c4753c0c21ac67dbf7bfa8666c3c11996dad19f and checkpoint digest 1c5e7448319499ab8216f31771d4ee7d7dcd472f574d93366783d14a07c98108 match baseline exactly under streaming event normalization. P1-P4 implemented subset accepted for Codeunit 80 testing only. Remaining scope unchanged; next focused condition phase optimization. No production promotion.


Condition key optimization 7f45d0b: reuse exact stdlib encoded source/table context fragments, incremental SHA256 preserving original separators. Assumes context remains unchanged during condition loop; verify retained artifact equivalence before acceptance. Focused Codeunit 80 trigger 5e06b89, phase timing enabled. Record filter and parallel execution unchanged. No production changes.


Run 49574933034 in_progress/null: worker success, Codeunit 80 91.32s vs 118.06s (22.65% reduction), baseline 378.86s (4.15x). CALL effects 19s, post-CALL pre-condition interval 32.84s, condition 18.86s, cache validation 1.90s. Coverage 128 objects/998 procedures/1628 edges/1480 analyzed unchanged. Artifact 16897128401, ZIP 32093565 bytes. Latest semantic comparison pending. Next target filter analysis. No production changes.


Interprocedural memoization batch b47c988: reuse exact JSON fragments for direct_binding source descriptors, var_local source and filter_local table metadata; identity cache retains references. Assumes descriptors read-only; preserve existing digest bytes. Added separate record filter timing. Trigger d3dd563, Codeunit 80 only. Performance and semantic validation pending; no parallel execution or production change.


Combined optimization: 7e92296 parsed source reuse, batched procedure SQL, cached filter maps with defensive copies; 2c33b5c runtime bundle includes trace_filters. Shared top-level cache validation identity memo added. Parallel procedure/CALL analysis and further deepcopy elimination remain unimplemented; no claim of full five-point completion. Focused testing only, equivalence pending.


Optimization batch 2026-12-15: bounded two-thread ordered executor.map for direct CALL binding (thread-local parser caches), independent VAR local summaries and per-round propagation; Record filter local and per-round propagation; condition analysis tasks (isolated tree, protected parsed object cache, ordered merge); batched SQLite procedure rows; shared parsed-source reuse; per-key thread locks for memo cache; identity-safe checkpoint cache reuse. Full multi-process CPU acceleration is NOT claimed (Python GIL). Runtime patch files: scripts/workflows/apply_candidate_testing_optimizations.py and scripts/workflows/apply_candidate_parallel_testing.py; workflow bootstrap bundles patched trace_filters and trace_interprocedural. Tests/equivalence pending. Production and canonical untouched; worker count=2 to bound RAM. Acceptance gate: Codeunit 80 testing workflow success, report and checkpoint semantic equality, profiling improvement or reasoned rollback; stop if unsafe.


VERIFIED focused tracing run 49580307694 (commit ccc15fb): prepare/bootstrap/worker/aggregate/finalize success; targeted smoke confirms exactly one Codeunit 80 candidate, full inventory not published. Candidate tracing 55.22s versus 378.86s original baseline (6.86x, -85.42%) and 91.32s previous successful optimized run (39.53% faster). Interprocedural CALL 15.10s, interprocedural filters 6.90s, conditions 15.20s, checkpoint validation 1.69s. Trace coverage unchanged: 128 objects/998 procedures/1628 edges/1480 analyzed; truncated at existing max_nodes=1000. ZIP result artifact 16898999703, inner zip sha256 be523ec68082dad3852bd51ac737631e55861a336497b10d3820f1d7815533a7, targeted smoke artifact 16899008437. Streaming semantic equivalence run 49581366804 pending; no production changes or canonical promotion. Parallel analyzer runtime 2 threads, per-thread parsing caches and per-key locks; deterministic output check pending.


ACCEPTED — Candidate pipeline five-area focused optimization, 2026-12-15. E2E standalone candidate workflow run 49580307694, tested commit ccc15fb7a90117d53d1dffb9df5b9d9ad7393ab8: prepare/bootstrap/worker/aggregate/finalize SUCCESS; targeted smoke verified 1 candidate (Codeunit 80); no full inventory publication, no production changes. Tracing 55.22s vs baseline 378.86s (6.86x, -85.42%); vs previous success 91.32s (-39.53%). 128 objects/998 procedures/1628 edges/1480 analyzed, max_depth=5, max_nodes=1000 unchanged. Phases: CALL 15.10s, Record filters 6.90s, conditions 15.20s, checkpoint validation 1.69s. Result artifact 16898999703; targeted smoke artifact 16899008437. Semantic equivalence run 49581366804 success, two independently downloaded artifact ZIP checksums valid: objects/Codeunit_80.json baseline=optimized Merkle SHA256 8e9ef52683ec174eff097b0589d41110d2054b3a413e02c2ef67ec5528590935; checkpoints/Codeunit_80.json baseline=optimized SHA256 31193b38db9bb186b7d5cd03b49b1752b7f089bfcf793577a2450c65c8422479. Comparator ignores JSON object member order but preserves array ordering, values and types; avoids whole-2GB JSON in RAM. Five scoped areas implemented: bounded ordered two-thread local filter and propagation, direct CALL binding and VAR local/round analysis, per-procedure conditions, cached parsed source and batched SQLite procedure lookup, memoized cache validation. Source parser caches worker-local, per-key memo locks, parsed-object cache locked, no process copies; GIL limits general CPU throughput but actual workload speedup verified. Bootstrap syntax failures 49578943876 and 49579700888 resolved by commits 15f4202 and 9baeff5; final run and equivalence green. Acceptance LIMITED to Codeunit 80 focused testing; no 785-candidate E2E/full regression and no canonical/production promotion. Stage17 remains paused. Subsequent work only upon separately defined scope.


2026-12-15 prepare/bootstrap targeted optimization (testing branch only): baseline successful run 49580307694 prepare 70s (restore artifact cache 27s + post-save 8s), bootstrap 75s (pip environment build 23s, npm artifact uploader 13s). Commits 3971aa7 and 7c381de conditionally skip oversized download-cache restore for push-triggered Codeunit80 run while preserving GitHub artifact manifest validation/provenance, collapse duplicate pip commands into one solver pass without pip upgrade, overlap independent npm/pip installation, npm ignore scripts/audit/funding. Commit fcb88c6 triggers focused run 49584375571. Baseline Codeunit80 trace 55.22s and report/checkpoint semantic equivalence had passed previously. Goal reduce pre-tracing overhead with identical protections, no full 785-candidate rebuild or production modifications. Acceptance pending actual step timings and Codeunit80 workflow result; if failure debug root cause and correct.


Prepare/bootstrap speedup batch on testing branch. Run 49584375571 verified prepare 38s (was 70s), bootstrap 70s (was 75s): conditional artifact-cache bypass for targeted push; pip+node concurrent install and single solver pass. Worker/aggregate outcome pending at checkpoint. Second experiment commit 8bf0df8 switches Python bootstrap to pinned astral-sh/setup-uv action SHA 36300bab3f61b84e19f32b6bd26b7897f3c7e951 (v10.4.2), uv version 0.13.6, disables uv cache, retains editable .venv and pinned orjson; trigger commit 19cac80 run 49585305016, currently pending behind prior run due concurrency. Verify first run and second uv bootstrap plus worker before claiming acceptance; do not change production or rerun 785 candidates.


PREPARE/BOOTSTRAP OPTIMIZATION ACCEPTED (focused standalone testing, Dec 15 2026). Baseline successful candidate run 49580307694: prepare 70s, bootstrap 75s, combined 145s. Intermediate pip/npm-concurrent run 49584375571 succeeded: prepare 38s, bootstrap 70s, Codeunit80 generated 97.12s (run-to-run worker variability; do not attribute to installer); targeted aggregate passed. Final uv runtime run 49585305016 (commit 19cac80675fdf6962e3f4e67b3f0ba1a0398e5cb) completed SUCCESS with prepare 33s, bootstrap 58s, combined 91s = 54s/37.24% faster than baseline, 54.0%? calculate separately; Codeunit80 generated 63.59s and same coverage 128 objects,998 procedures,1628 CALL edges,1480 analyzed; aggregate targeted smoke validated exactly one candidate; full inventory NOT published. Artifact 16901069381 sha256:9e2fc7153e6ca7641504b719fedecadc2851d487b67f9367a5f1610b08fdcf62, smoke artifact 16902304093 sha256:6ab889c787a047e29afa533117b34554c418a52c76749e9742806f829943b7ff. Optimizations: skip expensive `.cache/nav-artifacts` restore/save on push-triggered targeted tests only (not manual production-style runs), one resolver pass for dev+orjson; npm install with safe flags and overlap independent pip/uv install, pinned setup-uv action SHA 36300bab3f61b84e19f32b6bd26b7897f3c7e951 (v10.4.2) with uv 0.13.6 and cache disabled. No changes to analyzer code or production hardened, no rerun 785. Fingerprint/provenance/lifecycle verification and worker aggregate smoke pass. Prior semantics-equivalence run 49581366804 applies to same analyzer implementation; no new full 2GB semantic comparison (dependency-install-only change). Note worker tracing varied across runs (55.22s prior /97.12s intermediate /63.59s uv), so claim is startup time improvement only. Further runtime build caching is deferred because cache restore cost/provenance changes might outweigh benefit for focused single-candidate runs.


### Targeted Codeunit 80 condition/CALL hotspot acceptance — 2026-12-16
- **Testing-only accepted:** cache parsed object procedure lookups, globals, table ID and per-worker direct caller binding/callsite candidates; retain exact CALL-edge ordering, bounded thread pools and source/fingerprint verification. Commits: `548e224e`, `ceb75587`, `7bce2f1a`, `1f1d31da`, `8bab6b86`, `eb5d0172` on `optimize-candidate-pipeline`.
- Baseline run `49624054574` vs accepted run `49626545094`: CALL effects **16.6 → 13.8s** (−2.8s, ~17%), condition analysis **16.84 → 15.66s** (−1.18s, ~7%), total trace command **65.0 → 62.6s** (one-run comparison; fluctuations possible). Intermediate run `49625517978` verified condition 15.51s, CALL 18.2s. All required jobs and targeted smoke succeeded.
- Semantic equivalence verified by downloading two candidate artifacts: 3,104 `local_analysis_cache` key→payload pairs are identical when canonicalized; all bytes outside that cache match in `objects/Codeunit_80.json` and `checkpoints/Codeunit_80.json`; metadata and both Markdown outputs match, while progress/inventory differ only in runtime seconds. Both candidate manifests match except run-specific ZIP ID/size/SHA; diagnostic timestamps/PIDs differ. Raw ZIP SHA256 **not equal** and is not being misreported as byte equivalence. Uncompressed payloads compared through streaming and bounded-memory canonicalization.
- No Hardened/full regression or production promotion was triggered. Further optimization only if measured critical path demands it; keep production protections and accepted stage baselines.


### Full candidate testing run requested — 2026-12-16
- User explicitly requested executing **all** Datascrip candidates using optimized candidate workflow (not Codeunit 80 smoke). GitHub connector lacks workflow_dispatch; implemented dedicated safe push trigger `.github/candidate-full-testing-request.txt` while leaving pre-existing `.github/candidate-testing-request.txt` Codeunit 80 semantics unchanged.
- Workflow change commit `19ed58d237bfe697e63ce81538b55c6594fa7ff4`: all-candidates push identified only via `github.event.head_commit.message` containing `[all-candidates]`; the 12 candidate selection/aggregation branches now select full catalog for this trigger, and `SKIP_COMPLETED_CANDIDATE` is explicitly true to preserve verified reuse. No Hardened or production triggers added; full branch aggregate only operates on testing branch.
- Trigger commit `0238c45b8ada3497b4afc20c4526ce48ddc39410`, actual GitHub Actions run `49629678319`, workflow `NAV Datascrip Candidate Inventory - Standalone Testing`; prepare job id `152847028064` running at latest check. Params: max_depth=5, max_nodes=1000, 25 candidates/shard, 24 max concurrent workers. Next: inspect prepare candidate_count, pending/reuse, bootstrap, all worker shards, aggregate/finalizer; record acceptance only after actual results. No claim of stage completion while running.


### Profile full-catalog optimized candidate testing run 49629678319 — 2026-12-16
- GitHub Actions API confirms run COMPLETED/SUCCESS, created 2026-12-15T19:38:30Z and completed 2026-12-15T19:50:36Z (~12m06s). 37 jobs: prepare, bootstrap, 32/32 successful worker shards, aggregate, finalize succeeded; report-failure skipped.
- Catalog 785 candidates; prepare 806 manifests found, 785 checked, 1 valid reusable, 784 rejected ALL for `Candidate analysis fingerprint mismatch; re-tracing is required`; 784 candidates scheduled for rebuild. Candidate source/fingerprint guard was enforced. Prepare 94s total, manifest-validation step ~59.6s. Bootstrap 48s; four parallel uploads 2.935s.
- 32 workers (25 or 24 candidates each), max-parallel=24; per-worker min 122s / median 151s / avg ~154s / max 194s. Entire worker window 19:41:03–19:46:38 UTC = 335s. All succeeded; concurrency slots caused multiple waves.
- Aggregate 221s. Critical phase `build_candidate_inventory_summary.py` lasted 186.78s with ZERO digest cache hits and 785 misses, 87 default heuristic clusters / largest component 127. Candidate merge streamed 785 ZIPs in ~1.1s; current-run artifact download ~15.5s. Aggregate inventory 785/785 completed, 0 remaining, snapshot artifact id 16924670241, digest sha256:6ab3d3c820ab5caa433c1fb18b306427971cb41043f4d040db764d436e0661b7 (7,860,084 bytes). This is testing-branch artifact only, not authenticated production publication.
- Next optimization priority: summary cache invalidation and efficient 785-candidate summary build (186.78s), then reduce manifest validation overhead (~59.6s); minimize worker waves only after checking GitHub runner saturation. No software changes in this profiling request; do not imply the full stage or production deployment is accepted solely from this workflow.

- 2026-12-16 Candidate tracing optimization experiment (Codeunit 80 ONLY): baseline run 49759632483 SUCCESS, condition=14.25s, CALL-effects=12.40s, candidate=53.21s. Test patch 0b9a0aef reused immutable table ID metadata per condition and filtered verbose per-edge/per-VAR logs, run 49761075504 SUCCESS, condition=18.04s, CALL-effects=14.60s, candidate=68.71s. Follow-up patch 4bcc027b cached parsed global Record variable declarations per object, run 49761985076 SUCCESS, condition=20.56s, CALL-effects=18.60s, candidate=83.98s. Both aggregate targeted smoke checks passed; 128 objects, 998 procedures, 1628 edges unchanged. Artifact byte-level comparison baseline versus follow-up: identical candidate_metadata.json, objects/Codeunit_80.md, process_inventory.md and every top-level object JSON field except traversal_checkpoint.local_analysis_cache; condition_cache (361389741 bytes) identical; 3104 cached local-analysis values have identical sorted (length, CRC32) multiset, but cache keys/order differ; process_inventory/candidate_progress differ only in duration. Raw candidate ZIP hashes are NOT identical. Performance IMPROVEMENT NOT VERIFIED; runs were progressively slower across all phases (including unmodified source catalog), potentially runner variance, not proof of causal regression or speedup. Changes remain TESTING-ONLY, not approved for production Hardened. Need controlled same-revision repeat or CPU profiling before asserting gain; no full 785-candidate acceptance. Trigger commits 8b918bdc and 3d7a13cd. Next: investigate CPU-level hot functions in condition and CALL effects using focused Codeunit 80 workload, then retain only proven improvements and verify artifact semantic fidelity.

- 2026-12-16 FINAL CHECKPOINT — Codeunit 80 condition/CALL optimization benchmark: additional targeted smoke runs 49763545392 (single-threaded CALL + condition) and 49764304685 (one CALL thread, two condition threads) both SUCCESS end-to-end; measured CALL 14.40s / 16.60s, condition 19.44s / 20.15s, candidate 71.57s / 80.74s respectively, versus baseline 49759632483 12.40s / 14.25s / 53.21s. All four experiment runs passed worker/aggregate but NONE demonstrated absolute wall-clock improvement. Semantic verification: identical published metadata and Markdown; objects/Codeunit_80.json top-level fields CRC-identical except traversal_checkpoint.local_analysis_cache, where 3104 values have identical sorted (size, CRC32) multiset; checkpoint condition_cache bit-identical (361389741 bytes); cache key/order and timing differ. No speed claim or promotion permitted. Safely REVERTED both experimental patch scripts to exact previously verified git blobs in commits 95ff992e and efe7262e (SHA equality independently verified against successful baseline commit b280419c). Global Analysis/production Hardened untouched. Remaining acceptance: measurable optimized condition/CALL performance on controlled comparable runners, full semantic provenance where needed; focused CPU-function profiling required, avoid blind increase in threads or repeated unchanged workflow trials. This experiment is CLOSED as no-gain with baseline restored, NOT completed speed optimization.

- 2026-12-16: VERIFIED thread-aware CPU per-function profiling for Codeunit 80 candidate tracing. Opt-in [cpu-profile] invocation, Yappi 1.7.3 installed only in profiling worker; code files scripts/workflows/profile_nav_intel.py, scripts/run_candidate_inventory_shard.py, candidate standalone testing workflow. First run 49765928948 failed because profiler absent from worker sparse checkout and worker launcher selected system Python; fixed in ad384fa and 3f36062. Final run 49766349667 SUCCESS, all prepare/bootstrap/worker/aggregate/finalization; output artifact candidate-worker-diagnostics-49766349667-shard-0 ID 16983177925 contains _profiles/Codeunit_80.json (1111 functions, 17 threads, profile completed=true, CPU clock). Hotspots: copy.deepcopy 21,207,709 calls, self CPU 43.292s, inclusive 88.269s; copy._deepcopy_dict 1,206,406 calls self 10.849s; source_discovery._json_cache_safe.native 15,164,003 calls self 9.427s and 32.036s cumulative; recursive generator 14,514,702 calls self 10.506s; semantic_conditions.parse_record_variables 5523 calls self 7.306s; record_filters.scan_statement 827550 calls self 4.685s. Inclusive: source_discovery.memoize_local 5154 calls 56.785s; record_filters.analyze_record_filter_paths 2053 calls 55.308s; source_discovery.analyze_condition_task 998 calls 51.968s; trace_interprocedural.analyze_trace_call_edges 50.505s. Profiling inflates duration and covers multiple threads; do not use profiled wall time 252.4s as performance regression vs ordinary baseline 53.21s. Targeted smoke aggregate verified; production Hardened unchanged. Next controlled experiments should reduce deep-copy on immutable cached snapshots, avoid repeated recursive checkpoint _json_cache_safe over same immutable container, and reuse per-object Record-variable parse while preserving complete semantic evidence; compare a no-profiler Codeunit 80 baseline and full artifact semantics. No speedup accepted yet.

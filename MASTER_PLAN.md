## 2026-12-19 — Native SQLite default + independent MCP/internal Worker outputs VERIFIED (isolated branch)
- User requested finish per-candidate native SQLite split and make native default. Implemented in integrate-metadata-aggregate-datascrip-20261219 only; OAuth preserved; production datascrip unchanged; automatic production rebuild OFF.
- Hardened Worker sets NAV_NATIVE_CANDIDATE_SQLITE='1' unconditionally (deprecated workflow_dispatch boolean cannot switch it off), retains immutable candidate-result-<slug> ZIP and candidate-manifest-<slug>, and uploads two independently identified artifacts: nav-internal-candidate-references-<slug> (original, full-fidelity native SQLite v1) and nav-mcp-candidate-evidence-<slug> (compressed SQLite v2, excludes traversal_checkpoint). Full internal SQLite includes original canonical fields and is byte-equal to the native SQLite inside original Worker ZIP. For structural JSON-only evidence, Worker converts bounded one member at a time via ijson into native SQLite. Checkpoints also converted to SQLite where only legacy JSON exists; canonical original retained for historical recovery. Worker manifest and small shard diagnostics carry internal artifact ID, SHA256, size, schema, and source kind, plus original ZIP/MCP evidence digests and provenance. Prepare verifies internal artifact identity if present without forcing rebuild of legitimate prior artifacts; Aggregate verifies new native artifact metadata.
- Source commits: e11a268 (internal producer), ba8cfa88 (Worker upload/manifest), fa6e92b4 (native default and discovery), 417384a7 (bounded JSON-to-SQLite fallback), 88351d73 (Worker conversion), f4b0ce2d (non-graph report fallback), 19512e03 (regression), 209c82c2 (Prepare optional internal proof), 285c1d59 (Aggregate internal artifact validation), 9aafad70 (CI integrity pins). Focused CI #50497420230 SUCCESS (focused + minimal runtime).
- Real isolated Worker, no full 785 rebuild: #50497379818 Codeunit103 source_entrypoint_evidence SUCCESS end-to-end; internal artifact id 17313985114 24,576 bytes SHA256 cedfdf7e976b2ec5a795089ba11c4092b82bcb651836e5f7ff29ba1b67cc4435; MCP artifact id 17313363218 20,480 bytes SHA256 5566c3eaaec1ace614583bf45835660cfa5b992afb25d3444c6deef5f6ecd646. #50497754370 Codeunit2 real call_graph SUCCESS end-to-end with workflow input native_candidate_sqlite=false proving unconditional Worker default; internal artifact id 17312654984 3,670,016 bytes SHA256 70c950c457a7e1c09801efa566f5547ef72fabb5dbeeed7a09842aed02c10ffa; MCP artifact id 17313238126 299,008 bytes SHA256 7479cbbbe66148fe4cb972b8e627f941e08713cfb1509a22b717e6859fac7800.
- Independent authenticated real artifact acceptance #50498223126 SUCCESS after corrections to validator (first #50498004610 and #50498124113 failed because tester incorrectly expected a redundant JSON in canonical native-only call-graph ZIP, not a producer defect). PASS markers for Codeunit103 and Codeunit2: validated GitHub outer archive SHA/digest, exact GitHub artifact IDs, manifest/provenance, canonical original ZIP SHA, internal SQLite byte-for-byte equality to native ZIP member, integrity check, native schema v1, MCP schema v2, lossless decoded detail parity (where JSON exists), MCP projection equality excluding traversal_checkpoint, no private checkpoint leakage. Verification script scripts/workflows/verify_split_candidate_artifacts.py and workflow nav-split-native-sqlite-artifact-acceptance.yml.
- Acceptance scope: implementation and new Worker outputs VERIFIED for real structural and call_graph candidates. Historical 785 candidate Worker artifacts predate these changes and DO NOT all have nav-internal-candidate-references-*; avoid claiming 785/785 internal coverage. Historical backfill or gradual rebuild requires authentic original ZIPs; do not download 785 candidate ZIPs or retrace without controlled migration acceptance. Full 785-scale performance/memory/parity, cross-commit selective equivalence, Stage15 authenticated remote staging/promotion and rollback are NOT accepted. Production automatic rebuild must remain disabled. Exact next step: plan staged, resumable provenance-bound backfill of historical internal SQLite using original candidate ZIPs without retracing; validate bounded CI and 785 manifest coverage, then strict Stage15 remote acceptance.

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

## 2026-12-18 — Reapply 2648826 optimization snapshot to datascrip
- Source `26488264b4aec4ef88694b16e5c1a63cdb7acc18`; target parent `6fed86e9aad79393fc4f8305cf0df2522d297c93` restored to 926af24. Source-side code, tests and standalone workflows reapplied against common ancestor 395b597; source commit is already in Git ancestry, so a normal merge would be a no-op. Preserve datascrip OAuth middleware, smoke workflow, PyJWT dependency, canonical reports, and production workflow configuration. No Rust migration from later source commits imported.
- Preserve historical datascrip execution documents; imported source documents remain available at source SHA. Standalone testing branch restriction unchanged. Automatic production rebuild must remain disabled; no deployment or stage acceptance authorized. No explicit workflow dispatch. Next: verify imported blobs, OAuth identity, CI and fingerprint compatibility before using new artifacts.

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

## 2026-12-19 — Complete Hardened optimization port to isolated datascrip integration branch

- Base `datascrip` SHA `e156c21e45ee0d49d5cebd22ecd0e46f39e1bbc5`. Branch `integrate-metadata-aggregate-datascrip-20261219` retains all original OAuth-related code and strict Stage 15 acceptance/production gates.
- Ported **all tested Hardened benchmark optimization categories**, not only snapshot reuse: metadata-only consolidated manifest v3, SHA-bound artifact discovery/worker native MCP v2 projection, CU80+CU90 exclusive first-start priority workers with ordinary batches <=25, bootstrap/index reuse and unchanged parallel batch runtime, native candidate SQLite handling and optimized condition/checkpoint tracing patch, Worker summary-metric SHA receipts, bounded-memory original `datascrip` ijson Aggregate parser, ZERO_WORK Prepare-only fast path, DELTA_MERGE selective ZIP download, immutable snapshot recovery and poisoned partial-manifest protection. Benchmark executable files matched exactly via their Git blob SHA in CI.
- Retained original Datascrip Stage Knowledge job and authenticated downstream dispatch only from `datascrip`. Added manual-only native knowledge/catalog/parity workflows and eight read-only MCP evidence tools, retaining all prior MCP tool registrations byte-for-byte; OAuth middleware, Auth0 config and strict migration workflow remain unchanged. No production dispatch or deployment attempted.
- Focused integration CI [50483841693](https://github.com/ayabenz/nav2015-agent/actions/runs/50483841693) **SUCCESS** at `c1be40a6`: 8 focused Aggregate/snapshot tests, 5 priority/lifecycle tests, 2 native MCP projection tests; exact original MCP prefix Git blob SHA `40a4181376f484b40014916a3a6094cf11099564`, strict Stage15 acceptance workflow blob SHA `af14af62d1eb5a4c5619fcc1e6fcf665f4fd0fb8`, manual-only native workflow trigger validation and exact benchmark source blob attestation passed. Earlier focused CI failures `50482949513`, `50483237289`, `50483505459`, `50483646662` were resolved by implementation/integration test fixes and are not acceptance evidence.
- **Acceptance boundary:** Source port + focused regression **PASS**. Full Hardened branch run **BLOCKED** pending matching successful Global Analysis artifact; earlier isolated integration run [50481252322](https://github.com/ayabenz/nav2015-agent/actions/runs/50481252322) failed closed before workers for expected fingerprint `17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b`. No 785-candidate E2E acceptance for port, no proven cross-revision selective parity and no production promotion. Automatic production rebuild remains OFF. Isolated benchmark original end-to-end acceptance records remain historical evidence, not substitute for this branch's E2E.
- **Next action:** secure a matching authenticated Global Analysis receipt for the isolated branch, then complete 785 warm / 5-object selective / full parity and Stage15 authenticated remote generation staging/rollback gates; do not bypass provenance, trace 785 unexpectedly, or merge/deploy before strict acceptance.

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
- [ ] **16.7 ChatGPT MCP integration:** perform an authenticated end-to-end MCP tool discovery and tool invocation from the supported client/connector where available; if client authorization is missing, report this as BLOCKED and retain independently verified HTTP protocol evidence separately.
- [ ] **16.8 Final acceptance:** publish a reproducible tool-by-tool evidence matrix with exact source/deployment identities, focused test and workflow IDs, defects and fixes, security results, latency metrics, unresolved blockers, and documentation; mark COMPLETE only after all mandatory checks pass.

**Dependencies:** existing Stage 14/15 accepted immutable evidence, current deployed MCP, GitHub Actions and authorized authenticated access. **Execution order:** 16.1 → 16.2/16.3/16.4 → 16.5/16.6 → 16.7 → 16.8. Run focused tests in logical batches; do not rerun Hardened or full regression unless a real impacted contract requires it. Do not change accepted historical artifacts/fingerprints without exact provenance proof.

**Production safety:** Stage 15 strict acceptance remains deferred; `automatic_production_rebuild=false`, `acceptance_mode=validation_only`, `migration_acceptance_receipt=null`. Railway production source watch-pattern suppression remains in force. No production promotion, auto-rebuild enablement, production rollback, credential changes or destructive operation without separate authorization.

**Initial status:** PLANNED, 0/8 verified.

**Verified execution update (2026-12-15):** 16.1–16.6 accepted (6/8) using production/staging authenticated evidence and isolated cold/warm CI; 16.7 BLOCKED on supported ChatGPT MCP connector authorization; 16.8 OPEN. Evidence register: `docs/stage16-mcp-acceptance-evidence.md`. Railway deployed source commit `799c551335cf1c544e241cb0730b20ca1dff6c5e` in both environments; Stage15 strict acceptance still deferred and automatic production rebuild remains OFF. Do not interpret the historical initial-status line as current status. No Stage 16 tests or authenticated client checks executed by this planning update.


### Stage 17 execution bookkeeping rule — 2026-12-15
For every meaningful Stage 17 implementation, verification, failure/recovery, or completed subtask, update **MASTER_PLAN.md (plan)**, **EXECUTION_STATE.json (structured state)**, and **EXECUTION_STATUS.md (chronological execution log)** in the same logical checkpoint. Keep **HANDOFF.md** synchronized with exact next action and blockers; append **WORKFLOW_FAILURES.md** when a failure occurs. Record commit SHA, workflow/deployment IDs, evidence and acceptance gate. Do not treat a single passing test or commit as stage acceptance; do not rerun Hardened/full suite without necessity.

**Current Stage17:** 17.2 functional acceptance verified (CI `49519541671`, staging E2E); 17.3 historical candidate lineage verified but active-generation candidate fusion **unproved**, and normalized object/graph identity staging E2E verified (CI `49521191742`, Railway `ede9d8df-5f95-4f63-b4cb-2c87e79edd2e`). 17.1 independent reviewer remains outstanding. Next: immutable generation-equivalence proof or retain fail-closed fusion; proceed to 17.4 graph-evidence acceptance independently. See `reports/stage17/STAGE17_3_HYBRID_RETRIEVAL_AUDIT.md`.


### 2026-12-15 — Stage17.4 graph relevance normalization
- Implemented `90ba137c0805d71df0137ca4ec38d2b25a7c5633`: initial graph relevance now compares normalized NAV object type+numeric ID (`Codeunit80` = `Codeunit 80`) before deciding whether to execute a fallback graph query. Existing downstream hint-only correlation and provenance safeguards unchanged. Focused CI and authenticated staging E2E pending; no acceptance claim. Stage17.3 candidate fusion remains fail-closed because active-generation equivalence is unproved.

- Verification update: focused CI `49521895421` SUCCESS for code commit `90ba137c`; Railway staging deployment `17f3dcd2-b73a-4253-b9ee-c0460fcf0170` still BUILDING at last check. Authenticated MCP E2E against this exact commit is pending; do not mark Stage17.4 accepted.


### 2026-12-15 — Stage17.4 staging graph evidence verification
- Railway staging deployment `17f3dcd2-b73a-4253-b9ee-c0460fcf0170` SUCCESS for code `90ba137c0805d71df0137ca4ec38d2b25a7c5633`; focused CI `49521895421` SUCCESS.
- Authenticated native MCP E2E positive query `Jelaskan alur posting Sales Order dan dampak perubahan Codeunit 80`: graph provenance `verified`, dependency graph `consumed`, 8 indexed procedure roots, explicit Codeunit 80 impact callsites, `graph_fallback=null`, graph identity hint-only, canonical aliases 8 / unique 4 and matched aliases 2 / unique 1. Static CALL relationships only; no runtime claim.
- Authenticated negative/non-graph-intent query `Apa fungsi Codeunit 80 dan kaitannya dengan posting Sales Order?`: graph provenance `not_requested`, dependency graph `not_requested`, indexed processes 0, fallback null, answer gate `ready` based on other evidence. This is not a failed graph correlation. Both queries status success.
- Stage17.4 evidence routing and not-requested distinction verified in staging, but full Stage17.4 acceptance still needs explicit source-backed reachability negative tests and regression coverage. Stage17.3 candidate fusion remains fail-closed due to unproved generation equivalence. No Hardened/full regression/production.


### 2026-12-15 — Stage17.4 focused negative graph regression passed
- Existing tests `test_graph_correlation_diagnostics_are_hints_not_evidence` and `test_graph_correlation_diagnostics_flag_unrelated_root_without_proving_reachability` included in lightweight Stage17 selector (commit `57e8107ab87d1f5293f75c441fa8eccc06ea25bf`). Focused GitHub Actions run `49522426313` SUCCESS. These explicitly check root-identity is not reachability proof, unrelated indexed roots are not process evidence, and graph hints do not satisfy mandatory evidence.
- Combined with code `90ba137c`, staging deployment `17f3dcd2` SUCCESS, native MCP positive graph CALL evidence and `not_requested` negative path, Stage17.4 **functional graph-correlation acceptance verified**. Stage17.4 dependency 17.3 remains OPEN (candidate/canonical generation equivalence unproved), so do not mark the entire Stage17 sequence accepted. No Hardened/full suite/production.


### 2026-12-15 — Stage17.3 active generation gate integrated
- Added `assess_active_candidate_generation` (`eff87d3`) to compare persisted candidate and canonical manifest + reconstruction state, without equating differently scoped fingerprints or granting unsafe fusion. Exposed `active_generation_compatibility` in both candidate list/detail (`6ee2f51`). Added focused regression using existing manifests (`1793166`). Existing canonical source SHA `5845d289…` differs from candidate source SHA `1fbf0e4b…`; candidate source ZIP equivalence unavailable; `fusion_allowed=false` remains mandatory. CI, Railway staging, and authenticated MCP E2E pending at this checkpoint; no acceptance claim.


### 2026-12-15 — Stage17.3 candidate active generation gate verified in staging
- Code: `eff87d3` added active canonical-vs-candidate manifest diagnostics; `6ee2f51` wired it into `list_candidate_results` and `get_candidate_result`; focused test `1793166`; workflow selector `aef4d04`. Focused CI run `49523061484` SUCCESS (including active manifest test). Railway staging deployment `626d4f3f-fae9-44b0-8cff-fd4efcb1d8f1` SUCCESS for code `6ee2f51`.
- Authenticated native MCP E2E list candidate (limit 1) and detail Codeunit 103: both status success and expose `active_generation_compatibility.status=unproved`, `fusion_allowed=false`, `source_identity_match=false`, canonical SHA `5845d289…`, candidate SHA `1fbf0e4b…`, missing candidate source ZIP SHA, `fingerprint_scopes_comparable=false`. Existing candidate reading remains available independently. No immutable cross-generation equivalence proof; **do not mark Stage17.3 fusion accepted**. No Hardened/full regression/production.


### 2026-12-15 — Stage17.3 candidate historical proof coverage audit
- Audited all 785 candidate manifest records. Each has a unique per-candidate `zip_sha256`, `report_sha256`, and `source_compatibility_proof` with `proof=unchanged_candidate_source_dependencies`, `source_equivalence=all_archive_members_identical`, empty `changed_source_labels`, semantic fingerprint and dependency snapshot hash. These are historical per-candidate claims, not independently rehashed active canonical generation proofs; per-candidate ZIP SHA must not be compared to whole canonical ZIP SHA.
- Implemented diagnostic coverage in `assess_active_candidate_generation` (`07e5762`) with explicit `independently_rehashed=false` and cross-generation fusion still denied; focused regression `1737139`. CI and staging E2E pending. Next: verify focused CI, staging native MCP, then determine exact source-object hash equivalence bridge without rebuilding all candidates. No Hardened/full suite/production.

- Verification update: focused CI run `49523542033` SUCCESS for Stage17.3 historical candidate proof coverage regression. Railway staging deployment `f37cbaa2-9388-4720-a671-a038682c48df` for code `07e5762` BUILDING at last check; native MCP E2E on this revision pending. This is not active-generation equivalence acceptance.

### 2026-12-15 — Stage17.3 independent source archive comparison checkpoint
- Implemented read-only `scripts/verify_candidate_canonical_source.py` in commit `a52634a0526dbcd192c52dbf008f46001c03d8ec`: streams SHA256 per ZIP member, rejects duplicate/unsafe paths, reports missing/extra/changed members, and fails closed if either archive is unavailable. Even identical source archives do NOT authorize fusion without analysis/report/generation provenance. No rebuild or production change.
- Verified Railway staging deployment `f37cbaa2-9388-4720-a671-a038682c48df` SUCCESS for `07e5762`; focused CI `49523542033` SUCCESS; authenticated native MCP candidate listing reports 785 historical attestations, zero independent rehashes and `fusion_allowed=false`.
- Existing Git source tree contains canonical `data/input/datascrip/datascrip.zip` and canonical manifest with full archive SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, but candidate manifest has only per-candidate subset ZIP hashes, no original complete historical source archive identity. Comparing a subset ZIP to canonical full ZIP would be invalid. Therefore actual cross-generation equivalence remains UNPROVED; verifier requires independently available full historical candidate source ZIP. Next: locate immutable historical full ZIP and run verifier, then attest analysis/report generation identities; run focused validation, not Hardened/full suite.

### 2026-12-15 — Stage17.3 historical vs canonical source ZIP Git blob identity verified
- Independent GitHub Git Trees API read of commit `1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd` (candidate manifest `source_sha`) and commit `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d` (canonical manifest `source_sha`) returned **the same exact Git blob SHA** `7264aa4b9c93a48d8a076349be4081e6f3ba4a60` at `data/input/datascrip/datascrip.zip`, size `13974879` bytes on both trees, neither tree truncated. Git object identity proves identical stored ZIP bytes at these two source commits (subject to Git object hash trust); different source commit IDs are not evidence of different ZIP content. This supersedes the earlier statement that the historical complete archive could not be identified: it is addressable through the Git tree at the candidate source commit.
- This is **source ZIP identity only**, not proof that historical candidate analysis/global fingerprints, 785 per-candidate reports, dependencies, or canonical evidence generation were generated with compatible settings. `fusion_allowed=false` and Stage17.3 remains OPEN pending generation/analysis/report equivalence. Read-only verification; no Hardened/full suite/production.

### 2026-12-15 — Stage17.3 focused verifier regression and CI trigger
- Added `tests/test_stage17_source_archive_equivalence.py` (commit `7d0917596a9db1a361d95cf2543e9b76305f883e`): identical archive contents still deny fusion, changed/missing files fail, missing archive fails closed, duplicate member rejected. Existing lightweight `.github/workflows/stage17-active-posting-source-probe.yml` now selects only these new tests in addition to its prior focused checks (commit `31b7c367c9ed45629182373d48a9dc3913f4aabc`). No Hardened or full suite.
- CI result for the new verifier not yet observed: Actions run listing still shows prior run `49523542033` as latest at inspection. Do not claim test success until a new workflow run completes. Git source ZIP object identity was verified separately; analysis and candidate report equivalence still OPEN, fusion disabled.

### 2026-12-15 — Focused Stage17.3 archive verifier CI accepted
- GitHub Actions Stage 17 Active Posting Source Probe run `49525327536`, head `31b7c367c9`, status `completed`, conclusion `success`. This validates the newly selected `tests/test_stage17_source_archive_equivalence.py` together with existing focused workflow steps; no Hardened/full regression. Source ZIP Git object identity is verified, but full analysis/report provenance remains unproved and `fusion_allowed=false`.

### 2026-12-15 — Stage17.3 persisted candidate report independent SHA256 verification
- Implemented read-only streaming SHA256 verification of every persisted candidate report against `candidate_manifest.json` record `report_sha256` in `src/nav_ai/candidate_results.py` (`458381fd1797d6117beef3733c9a9248343791c8`). Diagnostics `historical_report_integrity` report total, independently_rehashed, digest_mismatches, unavailable, verified. This is historical report integrity, not active generation equivalence; fusion remains denied.
- Added focused tamper regression `tests/test_candidate_results.py` (`4565736ea0e894711a7de4eb79ab9caf37b7e4c7`) and selected only this test in existing lightweight workflow (`9463c387593cd17b428d268f27930a1878d74bb6`). At inspection latest Actions run `49525562251` for earlier commit `458381f` was in_progress; new test CI not yet verified. Do not claim CI or staging E2E success for this revision until observed. No Hardened/full regression/production.

- Verification update: focused Actions run `49525594867` at selector commit `9463c38759` completed SUCCESS (previous implementation-trigger run `49525562251` also SUCCESS). Railway staging deployment `a45814f5-fb77-4c02-8ea6-913f2521f41f` for report rehash code `458381fd17` BUILDING at inspection. Native MCP still returns old payload without `historical_report_integrity`; therefore staging E2E for the new field is PENDING, not accepted. No full suite/Hardened.

### 2026-12-15 — Stage17.3 live historical report integrity acceptance
- Railway staging deployment `a45814f5-fb77-4c02-8ea6-913f2521f41f` for implementation commit `458381fd1797d6117beef3733c9a9248343791c8` verified SUCCESS. Authenticated native MCP `list_candidate_results(limit=1)` now returns `historical_report_integrity`: total=785, independently_rehashed=785, digest_mismatches=0, unavailable=0, verified=true. Existing focused CI run `49525594867` SUCCESS. **Historical report integrity acceptance PASSED**, independent of cross-generation analysis equivalence; `active_generation_compatibility.status=unproved`, `fusion_allowed=false` remain. No Hardened/full regression/production.

### 2026-12-15 — Stage17.3 candidate vs canonical fingerprint mismatch made explicit
- Read persisted manifests: candidate analysis `f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06`, global `2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6`; canonical analysis `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`, global `9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607`. Values differ, and cross-generation fingerprint scope/contract is not independently attested. Identical source ZIP bytes and 785/785 verified historical report digests do not establish equivalent analysis generation.
- Added explicit fail-closed `fingerprint_comparison` diagnostics in `src/nav_ai/candidate_results.py` (`c7774fe687f3f91785f8d4f2b8a816a4b8d51a5d`) and focused regression assertion (`1616f07484acbb42e363c5796e72cda933553d16`). CI run `49526132500` queued at inspection; staging E2E for this revision pending. Stage17.3 remains OPEN; `fusion_allowed=false`. Next compare fingerprint input contracts and semantic dependency generation; no full rebuild unless equivalence cannot be established.

### 2026-12-15 — Stage17.3 pragmatic acceptance decision (user-approved)
- Do **not** require candidate and canonical analysis fingerprint values to match, nor rebuild or reconfigure analysis merely to make fingerprints equal. These are independent evidence generations. Reuse existing artifacts when their own immutable hashes and provenance validate; historical candidate reports are independently rehashed 785/785 with zero mismatch, and candidate/canonical source ZIP Git blob identity is verified.
- Hybrid retrieval may present canonical and candidate evidence **side by side, explicitly labeled with their own provenance**, without claiming cross-generation equivalence or silently promoting candidate claims into canonical evidence. Exact type+ID object matching and original source references remain required for any asserted cross-reference; a fuzzy symbol match is not proof.
- Preserve `fusion_allowed=false` for unqualified/automatic cross-generation fusion. This does **not** block separate read-only candidate retrieval alongside canonical evidence. No further fingerprint-scope equivalence project, full rebuild, Hardened, or broad regression is required for this acceptance path. Stage17.3 acceptance requires only focused integration and staging E2E for labeled, separate evidence channels and correct source linking. Production automatic rebuild remains disabled.

### 2026-12-15 — Stage17.3 pragmatic read-only hybrid retrieval acceptance
- Authenticated staging E2E independently verified all permitted retrieval channels: `search_business_knowledge('posting Sales Order')` -> canonical `datascrip:bpr:sales_order`, `status=success`, `freshness=manifest_state_identity_matched`; `orchestrate_business_process('Apa fungsi Codeunit 80 dan kaitannya dengan posting Sales Order?', inspect_source=true, max_steps=4, max_source_reads=2)` -> `status=success`, canonical + exact source, `answer_gate.ready=true` for mandatory evidence presence, `response_partial=true` and `runtime_verified=false`; `get_candidate_result('Codeunit 82')` -> `status=completed`, report available, provenance retained; `get_object_source(company='datascrip',target='Codeunit 82',start_line=1,end_line=12)` -> exact object Codeunit 82 Sales-Post + Print and source citation `datascrip.zip!/codeunit/Codeunit82.txt:1-12`, SHA256 `357cf03bfdfc8ee267d7b70e6b95a96d9164278f3d59ff4e28433e253e8b3136`. Candidate and canonical are separate channels, not an automatically fused provenance claim. Historic 785/785 report hashes verified on staging, source ZIP identity proven via Git object. Focused CI `49526163709` SUCCESS.
- **Stage17.3 pragmatic acceptance: ACCEPTED for read-only parallel canonical/candidate/source retrieval with explicit provenance and exact object identity.** Automatic unqualified cross-generation fusion remains disabled; no fingerprint equalization, Hardened, full regression, production rebuild or deployment. Large Codeunit80 candidate report returns `report_status=too_large`, so bounded report retrieval is a separate UX limitation, not a blocker for the accepted read-only channels. Runtime semantics and full process coverage are not claimed.

### 2026-12-15 — Stage17 acceptance reconciliation and Stage17.1 source audit
- Reconciled structured `EXECUTION_STATE.json`: Stage17.3 now `accepted_pragmatic_parallel_retrieval` (verified authenticated staging canonical+candidate+exact-source channels, 785/785 report hashes, focused CI `49526163709`), Stage17.4 `functional_graph_correlation_verified`. This supersedes earlier stale structured statuses; automatic unqualified fusion remains disabled.
- Audited four historical native user-visible answer bodies without changing them: `reports/stage17/STAGE17_1_FOUR_ANSWER_SOURCE_AUDIT.md` commit `4ab169e2152bf8e14888f77a072e5e338bb497d5`. Identified one misleading source citation: Codeunit80 lines 109-111 are enclosed by inactive NAV brace-comment at 108-112 (verified via authenticated source reader). Other three answers were source-audit acceptable with bounded runtime caveats. This is assistant source audit, **not independent reviewer approval or numerical scoring**. Stage17.1 remains OPEN for independent quality acceptance; no fabricated score.

### 2026-12-15 — Stage17.1 corrected source-backed answer variant
- Created new corrected answer `reports/stage17/STAGE17_1_CORRECTED_SALES_ORDER_ANSWER.md` (`3e02880e5bb8873c895961af3d5f8979cf5f2f05`) after authenticated source inspection Codeunit82:72-90 and Codeunit80:98-140. Explicitly identifies Codeunit80:109-111 as inactive brace-comment, cites active Codeunit82:74-82 and Codeunit80:100-105,113-140; does not assert runtime behavior. Original four-answer corpus unchanged.
- Added focused regression in `tests/test_stage17_answer_baseline.py` (`81dc2277185cc74ac0a89e4853bee697ae53e08f`) and selected only `-k corrected_sales_order_answer` in existing lightweight CI workflow (`4deb372dea289b93a692ad5e20b0949214f9325e`). Focused CI status pending at inspection; independent Stage17.1 review still OPEN. No Hardened or full suite.

- Verification update: focused GitHub Actions run `49527397478` for commit `4deb372dea289b93a692ad5e20b0949214f9325e` completed **SUCCESS**, including selected corrected Stage17.1 source-citation regression. Corrected answer artifact accepted as source-checked variant; independent external review and numeric quality acceptance remain OPEN.

### 2026-12-15 — Stage17.5 authenticated bounded recursive trace E2E
- Live native MCP `trace_process_recursive(company=datascrip,target='Codeunit 82',max_depth=1,max_nodes=12,timeout_seconds=8,include_source=false,max_chars=3000)` returned `partial_reason=node_budget`, `visited_count=12`, `truncated=true`, `recursive_checkpoint_reused=false`, `runtime_executed=false`, elapsed 0.615487 s; source/graph identity present.
- Follow-up same target with `max_nodes=40` returned `partial_reason=depth_budget`, `visited_count=15`, `completed_depth=0`, `frontier_count=6`, `recursive_checkpoint_reused=true`, `recursive_newly_expanded_nodes=7`, `truncated=false`, elapsed 0.565945 s. Both calls share checkpoint identity `f634342cac1e315ebc0dc01ff85290af4332e2a80a7b18d75038a53933fc1161`; timeout enforced via python_trace. `get_trace_status` confirmed available, same identity, 15 visited, 6 frontier, depth 0, budget 40. No runtime NAV execution, no full semantic reachability claim. This is functional E2E for bounded trace, partial diagnostics, checkpoint reuse; Stage17.5 final acceptance requires relevant focused regression evidence.

### 2026-12-15 — Stage17.5 acceptance and Stage17.6 live gate probe
- Focused GitHub Actions run `49527754547` for `b26cb1178dea6835936f3ca84550a3904ef34584` completed SUCCESS, covering existing bounded trace/checkpoint/timeout regressions; combined with authenticated Codeunit82 two-budget trace and get_trace_status E2E, Stage17.5 **functional acceptance VERIFIED**. This is not proof of runtime NAV behavior.
- Stage17.6 authenticated native MCP probe: `orchestrate_business_process('Apa fungsi Codeunit 80?',max_steps=2,max_source_reads=1)` returned ready=true for mandatory source evidence, source_reads=1, response_partial=false, runtime_verified=false, semantically_verified=0; `orchestrate_business_process('Jelaskan alur posting Sales Order beserta bukti source',max_steps=2,max_source_reads=1)` returned ready=true **only for mandatory evidence presence**, response_partial=true, unresolved `step_budget_reached`, 34 eligible sections, continuation cursor offset 2, runtime_verified=false, semantically_verified=0. This correctly separates readiness from complete coverage, but cursor-resumption E2E and focused regression still pending. No full suite or Hardened.

### 2026-12-15 — Stage17.6 continuation contract and Stage17.7 semantic evidence audit
- Stage17.6 continuation implementation confirmed in `src/nav_ai/mcp_server.py`: tool wrapper declares `continuation_cursor` and passes it to orchestrator. Existing focused tests in `tests/test_business_process_orchestrator.py` cover advance/no repeat, invalid query/offset, EOF, and no repeated posting dispatch; existing focused workflow run `49527754547` SUCCESS (cursor test selector already included). Authenticated MCP **exposed connector schema currently omits `continuation_cursor`**, despite server source accepting it, so native staging cursor-resumption E2E cannot be truthfully claimed via this connector. This is a client/tool schema availability blocker, not a reason to rebuild analysis or rerun full tests. Stage17.6 remains PARTIAL until a refreshed connector schema or authenticated raw MCP client verifies resume.
- Stage17.7 authenticated MCP impact query `Apa dampak perubahan Codeunit 80 pada posting penjualan?` with source reads 2/steps 3: status success, `intent=impact`, graph/source consumed, `answer_gate.ready=true` for mandatory presence only; `claims_semantically_verified=0`, branch/validation/mutation/ledger claim coverage all `not_observed`, runtime_verified=false. **Stage17.7 semantic claim-specific acceptance remains OPEN**; tool does not establish semantic verification simply because source and graph exist. No invented claim proof.

### 2026-12-15 — Stage17.7 focused static source-claim audit
- Authenticated `get_object_source` Codeunit81:30-78 directly verifies active Sales Order choice exit (`:38-43`), Ship/Invoice flags (`:44-46`), job-queue branch (`:68-69`), direct Codeunit80 dispatch (`:70-71`). Authenticated Codeunit80:98-140 confirms `:109-111` is inside inactive brace comment. Evidence report `reports/stage17/STAGE17_7_SOURCE_CLAIM_AUDIT.md` commit `2d44ed7777a78e3341780d71c99b8ed8b5a0144c`. This is a narrow **static source claim audit**, not runtime proof or automatic semantic claim scoring; general Stage17.7 acceptance remains OPEN.
- Native connector still does not expose `continuation_cursor`; server code and focused regression are verified. Avoid claiming authenticated resume E2E until connector schema is updated. No Hardened/full suite or production deployment.

### 2026-12-15 — Stage17.8 bounded comparison answer contract E2E
- Authenticated native MCP comparison Codeunit80 vs Codeunit81: with `max_source_reads=1`, `answer_ready=false`, `comparison_source_incomplete`; with budget 2, `answer_ready=true`, `comparison_evidence.two_sided_source_retrieved=true`, exact Codeunit80:1-96 and Codeunit81:1-81 returned, `semantically_verified=false`, `runtime_verified=false`, `claims_semantically_verified=0`. Bounded source-based answer example and evidence in `reports/stage17/STAGE17_8_BOUNDED_ANSWER_CONTRACT_AUDIT.md` commit `257e91776cad5307204a44c908f5e1f4448a1837`. This validates evidence gate, **not server-produced concise prose**, so Stage17.8 final acceptance OPEN.

### 2026-12-15 — Stage17.9 measured latency/payload audit
- Authenticated native MCP three-query bounded measurement: Codeunit80 function server-reported 8.522 ms / 19,052 serialized JS characters; Codeunit80 vs81 comparison 2,357.637 ms / 40,286 chars; Sales Order process 6,267.162 ms / 83,097 chars, partial step_budget_reached. Server-reported elapsed is **not network E2E latency**; JS serialized character length is **not wire byte count**. One sample per query, no matched baseline. Report `reports/stage17/STAGE17_9_LATENCY_PAYLOAD_AUDIT.md` commit `401077b28032b39fad4228dc18771bc3e058863f`. Stage17.9 performance acceptance remains OPEN pending comparable baseline; no unsupported optimization claim or extra tests.

### 2026-12-15 — Stage17.10 explicit native baseline review, acceptance failure
- User-authorized assistant self-review of immutable historical four native answers, separate `reports/stage17/native_answer_corpus_assistant_review.json` (`7721a46f`), report `reports/stage17/STAGE17_10_ASSISTANT_REVIEW.md` (`31be530`). Dimension scores 76/98/92/100, mean **91.5/100**, **one critical unsupported source claim** in historical Sales Order answer (inactive Codeunit80:109-111 cited as posting evidence). Historical corpus preserved. Stage17.10 **FAIL** zero-critical gate despite mean >=90. Corrected answer exists separately, not substituted for actual historical native response. Review is assistant self-review, **not independent**. Need fresh native answer cohort, not falsification of historical baseline.
- Remaining: Stage17.6 native connector schema omits continuation_cursor (server code and focused CI accept it); Stage17.7 claim-specific integration lacks semantic proof; Stage17.8 server prose output unverified; Stage17.9 no matched performance baseline; Stage17.10 native baseline quality fail. Stage17 must NOT be declared completed or production promoted. No Hardened/full-suite rerun.

### 2026-12-15 — Stage17.8 corrective implementation and focused regression
- Implemented fail-closed `grounded_answer` in `src/nav_ai/business_process_orchestrator.py` for Codeunit80-vs-Codeunit81 only when BOTH source readers succeed and Codeunit81 exact active dispatch/selection lines are present. Returns concise Indonesian static comparison, three exact source span citations, `semantic_claims_verified=0`, `runtime_verified=false`; absent when evidence incomplete. Implementation commit `152f810fa204e793fc3c1d8ecb598a6e4384cf9b`. Added one focused regression in existing `tests/test_business_process_orchestrator.py` commit `1dd55f9078d5e432b56f570c0749c3cdc819f363`, included in existing focused workflow selector commit `ded97eefc22ad347f090f5c18c15a747c2a1a214`.
- Initial implementation commit `39521558` had malformed source and its focused CI run `49531182997` FAILED. It was corrected in `152f810f`; do not count failed run as accepted. Latest focused CI for `ded97eef` and authenticated staging after deployment are NOT yet verified. Stage17.8 remains pending until both pass. No full test suite, Hardened, or production deployment.

### 2026-12-15 — Stage17.8 corrective focused CI verified
- GitHub Actions Stage17 Active Posting Source Probe `49531315080` SUCCESS at `ded97eefc22ad347f090f5c18c15a747c2a1a214` including new `stage17_grounded_comparison_answer` regression. Earlier `49531297191` SUCCESS (`1dd55f90`) and `49531223236` SUCCESS (`152f810f`). Initial malformed `39521558` run `49531182997` FAILED and was superseded by passing corrected commits. **Focused CI verified; staging deployment of new grounded_answer remains unverified.**

### 2026-12-15 — Stage17.8 authenticated Railway staging E2E verified
- Railway staging `nav2015-agent` deployment `48900719-6e65-4f0c-a7e5-4fd6dc760209` SUCCESS from commit `152f810fa204e793fc3c1d8ecb598a6e4384cf9b`. Native authenticated `orchestrate_business_process` comparison Codeunit80 vs81 budget2 returned `grounded_answer.status=source_static_verified`, concise Indonesian answer, three exact source citations Codeunit81:38-46,68-71 and Codeunit80:1, `semantic_claims_verified=0`, `runtime_verified=false`, `complete_process_coverage=false`, `answer_ready=true`. Focused CI `49531315080` SUCCESS. **Stage17.8 narrow Codeunit80/81 answer E2E VERIFIED**; generic answers and full stage acceptance remain pending. No production promotion.

### 2026-12-15 — Stage17.8 negative authenticated staging gate verified
- Authenticated native staging comparison Codeunit80 vs Codeunit81 with `max_steps=2,max_source_reads=1`: `answer_ready=false`, `grounded_answer=null`, `comparison_evidence.two_sided_source_retrieved=false`, `answer_gate.unresolved_reasons=['comparison_source_incomplete']`. Paired with prior budget2 positive staging result, this verifies fail-closed behavior on live deployed service. Stage17.8 bounded comparison positive+negative E2E PASS, not general answer-generation acceptance. Connector native schema still lacks `continuation_cursor` even though server `mcp_server.py` accepts it; this requires connector schema refresh, not a fabricated native resume result.

### 2026-12-15 — Stage17.7 narrowly scoped static claim verification
- Updated `src/nav_ai/business_process_orchestrator.py` commit `d139cfa6cb5958e5e00f5a4cf288f8f448a593c3`: Codeunit80/81 grounded comparison now requires exact Codeunit88 declaration at Codeunit81:34 in addition to branch and choice lines, and reports three explicit `source_static_claims` (selection, queue Codeunit88 branch, direct Codeunit80 branch). `source_static_claims_verified=3` is **not** generic semantic or runtime verification; `semantic_claims_verified=0` and `runtime_verified=false` remain. Focused regression updated commit `2280aa7334c49435eec992251ead6f9334c662c1`. Existing focused CI and native staging verification still pending for this new code; do not declare Stage17.7 accepted. No Hardened/full suite.

### 2026-12-15 — Stage17.7 focused CI verified, Railway build pending
- Existing Stage17 Active Posting Source Probe run `49534856799` SUCCESS at focused regression commit `2280aa7334c49435eec992251ead6f9334c662c1`; prior run `49534834654` FAILED on implementation-only commit `d139cfa6` before fixture update. Railway staging deployment `90d31fc3-2fee-4b67-b4fc-c240d528dd35` for code commit `d139cfa6` still BUILDING when checked. Do not claim native E2E until SUCCESS and authenticated `source_static_claims_verified=3` response observed.

### 2026-12-15 — Stage17.7 authenticated staging positive/negative verified
- Railway staging deployment `90d31fc3-2fee-4b67-b4fc-c240d528dd35` SUCCESS from source commit `d139cfa6cb5958e5e00f5a4cf288f8f448a593c3`. Authenticated native `orchestrate_business_process` comparison budget2: `grounded_answer.status=source_static_verified`, `source_static_claims_verified=3` with claim-specific Codeunit81 spans 38-46,31-34+68-69,70-71+Codeunit80 identity. Budget1: `grounded_answer=null`, `answer_ready=false`, reason `comparison_source_incomplete`. Focused CI `49534856799` SUCCESS. **Narrow three static claims acceptance verified**, generic semantic/runtime claims remain unverified and Stage17.7 broader acceptance remains OPEN.

### 2026-12-15 — Stage17.6 connector ownership inspected
- Confirmed connected private app plugin `plugin_asdk_app_6b20d1168a8881918f3f05ee7a136002` release `splugrel_6b20d11e5ca48191919b8e772b8fe7a3`, version 1.0.0. Plugin Creator file listing contains only `.app.json` (app ID binding) and `.codex-plugin/plugin.json` (presentation manifest); no editable MCP tool schema file. Current connected tool contract for `orchestrate_business_process` omits `continuation_cursor` while server `mcp_server.py` exposes it. Plugin Creator explicitly preserves app bindings/MCP configuration on app-backed plugin updates, so changing manifest alone would not refresh tool schema. **Do not modify app manifest or pretend this resolves connector tool schema**. Required next action: refresh/reconnect the underlying App/MCP tool registration to expose server parameter, then perform authenticated resume E2E. Server-focused cursor tests previously passed.

### 2026-12-15 — Stage17.9 repeat current staging measurements
- Added two authenticated staging repetitions for each of the three original query/budget combinations to `reports/stage17/STAGE17_9_LATENCY_PAYLOAD_AUDIT.md`, commit `11f320b631c12c951ccf9ee414f6f0910c061a69`. Function 30.527/25.464 ms, compare 2783.995/2413.777 ms, Sales Order 4743.380/5428.049 ms server-reported retrieval time; JSON string character counts 19075/19077, 41467/41467, 83119/83120 respectively. No historical matched baseline or network timing, so Stage17.9 acceptance remains OPEN; do not claim performance improvement.

### 2026-12-15 — Stage17.10 fresh native-backed four-answer cohort captured
- Re-ran all four original acceptance queries on authenticated staging with `max_steps=2`, `inspect_source=true`, source reads 1/1/1/2. New assistant-authored answers appeared verbatim in this ChatGPT conversation and were recorded at `reports/stage17/STAGE17_10_FRESH_NATIVE_ANSWER_COHORT.md` commit `7ae31e93ca0e5cf907bfa4a9adb2ec3e899aa89f`. Sales Order answer explicitly partial and excludes inactive Codeunit80:109-111; comparison cites exact Codeunit81 branches and Codeunit88 declaration. Historical corpus unchanged. This is **not yet a scored quality acceptance**: exact answer SHA, generation pin and rubric review not completed. Do not mark Stage17.10 passed or independent review.

### 2026-12-15 — Stage17.10 fresh cohort pinned SHA and conservative self-review
- `reports/stage17/native_answer_corpus_fresh_review.json` commit `f631ed6e1a32441e4725e8f9e9e96ac87809144f` captures exact four user-visible answers, UTF-8 SHA256, generation `388313948c97a26829a12a657a569c390af87fe127a84d1eead9e9670006d2e2`, Railway staging deployment `90d31fc3` source commit `d139cfa6`, and explicit reasoned assistant rubric. `reports/stage17/STAGE17_10_FRESH_REVIEW.md` commit `6d52352ad583692afb8ddd157eea29f15cd3502e` reports scores 73,97,84,100, mean 88.5; zero critical unsupported in assistant self-review, **quality gate FAIL** below 90. Not independent review; existing scorer not yet executed on this corpus. Gaps: Sales Order active source flow and specific changed-line impact. Original historical corpus untouched.

### 2026-12-15 — Stage17.10 repaired native answer cohort and focused scorer
- Authenticated native Codeunit80:95-165 and Codeunit81:30-73 source reads confirmed active validation at Codeunit80:100-105, branch flags at :132-154, Codeunit81 Ship/Invoice at :38-46 and queue/direct dispatch :68-71. Inactive Codeunit80:109-111 deliberately excluded. Two revised answers appeared user-visible in this conversation, captured as exact UTF-8 SHA256 in `reports/stage17/native_answer_corpus_repaired_review.json` commit `0aba0b581c10bc4306ad5851a49f37e96fa48842`, preserving original corpus. Assistant reasoned rubric totals 95,97,95,100 (mean 96.75), zero critical unsupported in **self-review**, not independent. Focused workflow updated commit `5097361b4a991ef457b7f53339ba73f08d0bcaf3` to run existing scorer and assert four cases, mean>=90, zero critical. CI run `49544520977` initially in progress; no success claimed until checked. Stage17.10 broader acceptance and Stage17 overall still open.

### 2026-12-15 — Stage17.8 additional server-grounded Codeunit80 function answer
- Implemented fail-closed bounded `grounded_answer` for native `Apa fungsi Codeunit 80?` using exact Codeunit80 source lines 1,12,13,81,83,85,93,94,96. Supports source excerpts truncated **after** the attested lines; absent required line yields `grounded_answer=null`. Explicit static-only, no ledger/runtime or generic semantic verification. Source commits `88eb3e3f` and `5efcb55e`; existing focused regression extended and fixture corrected at `1252b5c8`. Focused CI `49545038868` SUCCESS at first regression commit; latest `49545104800` in progress at inspection. Railway staging deployment `0afc2e62-2d28-4b83-965f-3e6f9a121cc9` BUILDING for source `5efcb55e`; authenticated native E2E pending deployment success. No full tests/Hardened. Stage17.6 connector cursor and Stage17.9 baseline remain open.

### 2026-12-15 — Stage17.8 Codeunit80 native server-grounded E2E verified
- Focused CI run `49545104800` SUCCESS at regression commit `1252b5c8`; Railway staging deployment `0afc2e62-2d28-4b83-965f-3e6f9a121cc9` SUCCESS at code commit `5efcb55e`. Authenticated native query `Apa fungsi Codeunit 80?` budget1: `answer_ready=true`, `grounded_answer.status=source_static_verified`, three static claims, Codeunit80 citations 1-13 and 81-94, runtime_verified=false, semantic_claims_verified=0. Budget0: `answer_ready=false`, `grounded_answer=null`, reason `no_verified_source_spans`. Narrow bounded server answer acceptance PASSED; no claim of full posting or generic semantic coverage. Stage17.6 schema and Stage17.9 historical baseline still unresolved.


## Native 785 MCP catalog corrected-name rerun ACCEPTED — 2026-12-19
- Workflow https://github.com/ayabenz/nav2015-agent/actions/runs/50441292524: SUCCESS all 34 jobs (plan, 32 shards, aggregate); head commit 07eacf1ee8d466a18d9d90f393e61006d9973b01.
- Proven reuse: shard 0 showed Cache hit, Cache restored successfully and NATIVE_SHARD_CACHE 0 REUSED. No candidate tracing rerun.
- FULL_ACCEPTANCE 785/785, 32/32 independently validated shards, producer run 50352287034, manifest SHA256 3e780a55878682e7fb39f81710850156319dd84038e583ad6e852337fa62996f; original source SHA 1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd.
- Native candidate v2 payload aggregate 386,945,024 bytes, global catalog 34,111,488 bytes (SHA256 dedc5ea27964ba7ce5a4278a5b06e4f3f712e480f7f9dc93b9bf678c3248c34f). No traversal_checkpoint in MCP. Global real MCP stdio 39 registered tools and source-grounded evidence for CU80, CU90, Page668 passed: GLOBAL_785_ACCEPTANCE_PASS 785 32.
- Final artifact MCP: nav-mcp-candidate-evidence-50441292524, artifact ID 17291125483, 265,039,865 bytes compressed, digest sha256:5fdec6a521ce0f65075445d41384000b45f35ebc56ee8455e9d78b2d2296e4ef.
- Final artifact internal: nav-internal-candidate-references-50441292524, artifact ID 17291120566, 37,450 bytes compressed, digest sha256:056eda7368cfe5b6d8b488518efb88fdf874d50712605b2fa09ad2cb69a64e55.
- Intermediate nav-native-checkpoint shard artifacts are for recoverable 25-candidate processing, not deployment. Previous complete run #50434714858 produced correct evidence under outdated final naming. Updated workflow commit 84e24dc fixed final names. Production and Railway staging unchanged; full testing artifact accepted, authenticated Railway staging deployment and remote MCP quality validation still outstanding.

## Resumable 785-native-MCP catalog checkpoint design (2026-12-19)
- User requirement: rerun CI testing for all 785 candidate MCP evidence projections and independently published internal worker references, but never discard completed work if mid-run failure occurs.
- Previous full single-job run #50433896701 CANCELLED with no resumable checkpoints; earlier #50432275175 CANCELLED after ~320 candidate details (14.8GB uncompressed v1). Neither is an acceptance result.
- Builder commit 383d14b adds deterministic 25-object shards based on sorted authenticated consolidated manifest (32 shards for 785), independent immutable source SHA, analysis fingerprint, candidate ZIP checksum, count, index and selected-ID digest in each shard receipt. All input ZIPs are reused from producer #50352287034, no tracing.
- Standalone full merge script commit 4898f51 validates exact shard count/coverage (785/785), each shard SQLite checksum, native file SHA and size, source/fingerprint/ZIP SHA identity, FTS integrity, checkpoint exclusion from MCP, independent internal artifact references and global catalog integrity; refuses duplicates/missing/changed candidates and copies only verified candidate files.
- New CI `.github/workflows/nav-native-candidate-catalog-resumable.yml` commit c0be26c uses matrix 32 shards, max-parallel=4, independent GitHub cache checkpoint per completed 25-candidate shard (cache key includes immutable producer, manifest SHA, native SQLite schema implementation digest, shard id), validates restored cache, skips build on valid hit, uploads each shard as independent GitHub Actions artifact even if another job fails, and merges only when all 32 succeed. Can safely rerun and reuse completed shard caches. Cache is retention-limited and must be validated before reuse. Includes real MCP stdio tests for CU80, CU90, Page668, global FTS and SHA-provenance; publishes MCP-only evidence and internal-only references separately.
- Trigger commit ec75f843 on `.github/nav-native-catalog-resumable-request.json`, workflow run **#50434714858** started. Pending actual run acceptance and resulting artifacts; do not mark 785 complete until verified. Railway staging/production unchanged; automatic production rebuild still disabled.
- Exact next action: inspect #50434714858 matrix job results/artifacts, fix any root cause, rerun triggering request on same generation while reusing successful shard checkpoints, verify global 785 merge, MCP protocol and artifact provenance. If code semantics changes, update projection contract/cache version; never reuse incompatible checkpoints.

## Internal worker vs MCP evidence separation — 2026-12-19
- USER ACCEPTANCE: split internal worker checkpoint/recovery artifacts from MCP deployment evidence, preserving complete analysis and no repeated tracing.
- Implemented in testing branch commits 35d3540, 94387d6, a144e91, 1911990, 48c7c75, e8c4ef1. Internal source-of-truth: unchanged original candidate ZIP at verified producer #50352287034, including full v1 native SQLite and 439,137,953-byte CU80 traversal_checkpoint payload. Internal-only reference manifest holds original artifact ID, source SHA, analysis fingerprint, ZIP SHA-256. MCP-only package: global catalog and native SQLite v2 compressed per candidate, excluding **only** traversal_checkpoint; ALL other candidate fields remain included byte-identical after decompression, including procedures, interprocedural analysis, condition analysis nested in procedures, business flow, dependencies and call graph. Catalog metadata records projection version=2 and explicit exclude-list; exact reuse refuses older projection versions.
- **CU80 split CI #50433753239 SUCCESS**: MCP projection 18,669,568 bytes (vs previous 28,000,256 bytes with checkpoint, vs original 1,161,060,352 bytes v1). 439,137,953 original checkpoint bytes excluded, 17 checkpoint members, and 26 other field sections preserved; full evidence parity, MCP protocol FTS search, paginated 32,912 char sample, SHA check, exact-reuse PASS, direct MCP access to traversal_checkpoint returns not_found. Two physically distinct artifact names: MCP evidence artifact 17287283363 (14,010,605 compressed bytes), internal reference artifact 17287391585 (561 bytes); original internal checkpoint remains in worker ZIP, NOT in MCP artifact.
- Initial CI #50433642556 failed solely because internal references serialized a literal escaped newline; fixed by commit 1911990. Re-run passed. No data integrity mismatch.
- Structural Page668 CI #50433874017 SUCCESS: 26 sections and real MCP protocol PASS, exact reuse PASS, MCP artifact 17286759093, internal manifest artifact 17286524666.
- Full 785 candidate end-to-end catalog CI #50433896701 running at checkpoint; do not mark full stage accepted until it succeeds and all 785 records/artifacts are verified. Earlier legacy full run #50432275175 CANCELLED after ~320 candidates and 14.8GB accumulated due uncompressed native files; new v2 compresses candidate projections. No Railway staging/production promotion; persistent immutable internal ZIP retention and MCP deployment remain outstanding. Previous 14.28GB monolithic Knowledge SQLite preserved as historical fallback.
- Next: inspect #50433896701, verify counts/size/artifact provenance and structural plus CU80 gates, then test authenticated Railway staging only after storage and deployment acceptance. Never enable automatic production rebuild from this work.

## CU80 native SQLite v2 compaction finalized (2026-12-19)
- Focused rerun #50433274610 **SUCCESS** commit 94d20ba: native compressed CU80 28,000,256 bytes (from 1,161,060,352 bytes v1), reduction 97.5883%. Original JSON payload 1,156,674,412 bytes→compressed tagged payload 26,117,503 bytes, 1,970 compressed members, with full byte-exact per-member parity (streaming SHA-256). All 27 sections, MCP catalog search+real stdio evidence read, 32,912-char evidence pagination, exact 1/1 candidate reuse, SQLite integrity checks passed.
- Build elapsed 20.82s, peak RSS 1,219,592KB, improved from first v2 23.44s and 1,943,936KB via SHA-256 streaming decompression parity. Prior v1 catalog build 16.65s and 455,152KB; optimized v2 trades +4.17s vs v1 for 97.6% space reduction. GitHub Actions artifact 17286813188, compressed size 21,897,233 bytes, GitHub artifact digest sha256:80f295b5ca51c61371cbff1d78bfe337fb56d12a29c1809c50580ae99b53166d.
- Scope: Codeunit80 v2 **only** in native candidate catalog projection; original worker ZIP schema1 unmodified, other candidates unchanged; avoids source rebuild, rollback remains possible. Monolithic 14.28GB Knowledge SQLite remains historical optional fallback. Full 785 global catalog #50432275175 cancelled; separate full run/coverage and remote staging remain unaccepted. Production unchanged.

## Codeunit80 native SQLite v2 compression acceptance — 2026-12-19
- Root cause prior measured: native v1 Codeunit80 1,161,060,352 bytes (payload 1,156,674,412 bytes); 439MB checkpoint, 368MB procedures, 185MB interprocedural, 161MB filter analysis. Index overhead only ~78KB.
- Implemented lossless per-member zlib compressed projection v2 in scripts/workflows/native_candidate_sqlite.py, preserving 27 field names/membership and original immutable worker ZIP v1; native catalog reader/builder updated for v1/v2 mixed schemas and SHA provenance. Only Codeunit80 native catalog projection is compressed; other candidates unchanged. Commits da70a07, 83e39f2, 66593fc, de6b0ca, 99e920c. Verified workflow #50433124054 SUCCESS: CU80 native v2 28,000,256 bytes vs 1,161,060,352 bytes, ~97.59% reduction; raw JSON payload 1,156,674,412 bytes → 26,117,503 bytes encoded; 1,970 compressed members. Build 23.44s, peak RSS 1,943,936 KB with initial memory-hungry decompression parity. SQLite physical integrity check, full byte parity per member, complete real MCP stdio retrieval 27 sections, FTS search, evidence 32,912 chars in 258 chunks, catalog 1/1 and exact no-redownload reuse 1/1 all PASS.
- Additional parity-memory fix commit c5f1186 bounds verification memory using streaming 8KB compressed chunks + SHA256 instead of full restoration copy; focused retest #50433274610 triggered; validate actual duration/peak RSS and digest before declaring memory optimization accepted.
- Full 785 candidate catalog workflow #50432275175 was **cancelled** (not success); do not claim full catalog acceptance. No production/staging deployment, no full candidate tracing rerun. Preserve historical monolithic knowledge artifact and old original candidate worker ZIPs immutable.
- Remaining: verify #50433274610, update docs with measured RSS; full 785 catalog rerun/recovery, staging file storage, authenticated MCP remote E2E, regression/security. Stage incomplete.

## Native SQLite per Candidate + Global Candidate Catalog — implementation in testing (2026-12-19)
- Decision: move 14.28 GB monolithic Knowledge SQLite to optional fallback, keep canonical complete native SQLite detail per candidate. Build immutable source-bound compact global symbol/relationship catalog without duplicating full procedure payloads. No re-tracing.
- Builder: scripts/workflows/build_candidate_catalog.py commit b44f360, verified input artifacts and manifest from successful native 785 producer #50352287034, extracts raw native candidate SQLite or losslessly converts legacy structural JSON, saves optional dual structural projection, records source SHA/analysis fingerprint/ZIP SHA/native SHA and file lengths. Catalog indexes bounded procedure and dependency identifiers; all native detail fields remain directly readable and paginated.
- MCP implementation: src/nav_ai/native_candidate_catalog.py commit 054f45f and four read-only tools in mcp_server.py commit 97326e4: search_native_candidate_catalog, list_native_candidate_sections, list_native_candidate_records, get_native_candidate_evidence. Each detail file verified by size and SHA-256, all original member values available with SHA-256 evidence digest and chunked response.
- Focused CI Page 668 #50432071287 SUCCESS: all native provenance checks, 27 sections, complete evidence and actual MCP stdio registration; artifact 17286675963.
- Focused CI Codeunit 80 #50432156763 SUCCESS: 1,161,060,352 bytes native detail; catalog build elapsed 16.65s, peak RSS 455,152 KB; evidence 32,912 chars read losslessly in 258 chunks and MCP stdio protocol PASS; compressed artifact 17286920674, 24,846,978 bytes.
- Full 785 candidate catalog CI #50432275175 triggered via commit 8cad2f6; monitor actual results, artifact and SHA, resource consumption; no acceptance until all 785 and all integration tests pass. Do NOT rerun candidate tracing. Deployment/remote MCP and storage remain gated, production unchanged. Monolithic #50410081814 remains preserved as historical reference.
- Next: inspect full 785 run and failures; verify full catalog size, parity, all candidates, cross-candidate searches and MCP protocol, then select durable staging storage. Acceptance stage not complete yet.

## Full-fidelity MCP Knowledge Access — 2026-12-19
- User acceptance focus corrected: complete source-backed evidence for high-quality MCP answers, not reducing SQLite/ZIP storage. Full immutable 785-candidate knowledge SQLite 14277083136 bytes remains primary indexed evidence; ZIPs preserve operational checkpoint/original artifact.
- Gap verified: search_candidate_knowledge returned FTS only with max 50 records, 16k payload, 60k total; full structured evidence inaccessible despite DB storing it. New read-only MCP tools: list_candidate_knowledge_sections, list_candidate_knowledge_records (including non-FTS fields), get_candidate_knowledge_evidence (exact SHA-256 verification, 32k-char lossless pagination). Commits 17ea15a, f081e2f, 22125f6, 0936d2c; targeted real MCP stdio proof run 50415665622 SUCCESS, MCP_FULL_EVIDENCE_PASS Page 668 16 chunks / 4054 chars and SHA match. Extended section browse protocol run 50415733749 in_progress/null.
- This completes focused transport functionality, NOT exhaustive full 785 MCP query quality, staging data mount or authenticated remote MCP deployment. Full SHA-verified artifact and DB producer #50410081814 available; production unchanged. Next verify extended run, then full-volume integration/evidence regression and deployment on authorized staging.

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

## Native checkpoint resume verified
- Run 50409980469 succeeded; prepare explicitly selected resume_checkpoint=True, native checkpoint checkpoints/Codeunit_80.sqlite, semantic_match=True, prior depth 6/nodes 1000, requested depth 7/nodes 2000. Worker and targeted aggregate passed, including worker guard against missing resumed_from_depth.
- Full Knowledge Builder retry 50410081814 in progress, producer 50352287034. Structural Page 668 validation 50409899121 passed. Next verify full knowledge coverage, recovery cache if failure, MCP remote transport and deployment authorization. Production unchanged.

## Verified native selective aggregate acceptance
- Run 50360478832 succeeded; aggregate job 155363631051 restored exact native snapshot 17252121907, downloaded only 5 current ZIPs (67605876 bytes, 1.237s), skipped all 780 reusable ZIPs by digest, consolidated metadata 785 verified. Prior 50358900810 redundant 780 downloads and import failure resolved. Superseded run 50360181362 cancelled.
- Native full rebuild and targeted checkpoint parity passed. Full knowledge run 50358912738 still in progress; native resume execution, full knowledge retrieval/evidence acceptance and remote MCP deployment remain pending. No production changes.

## Native full inventory acceptance checkpoint
- Full native run 50352287034 passed 785/785 ZIP verification, 34/34 shards, 785/785 SHA-bound metric receipts, 668326290 verified ZIP bytes, aggregate/finalize success.
- Native checkpoint parity 50352377112 passed 27/27 detail and 17/17 checkpoint value fields, five provenance checks. Resume execution remains pending.
- Selective simulation and full knowledge builder triggered: [{"sha":"accd80703578ce6af6b260c306bfa778e6a4ed57","runs":[{"id":50358900810,"status":"in_progress","conclusion":null}]},{"sha":"1d7fa43813772c1596a1298b910f4ad74df75fad","runs":[{"id":50358912738,"status":"in_progress","conclusion":null}]}]. Verify 5/780 actual split, full coverage, knowledge payload and local retrieval. Remote transport and deployment not verified; production unchanged.

## Native SQLite full acceptance checkpoint
- Targeted native checkpoint run 50350762248 passed all required jobs; candidate artifact 17249774509, manifest artifact 17250078659, ZIP SHA f3892cd686e89da0634e855f25fea65b9413de4dd287defcd33ab1fbd2d2a82f. Native checkpoint independent parity still pending; comparator commit 5b45ce8, trigger f5223c5, runs [{"id":50352377112,"status":"in_progress","conclusion":null}].
- Full 785 candidate native rebuild triggered by 7ebd2b7065431cc4515859d02a13981ad58413fd, run 50352287034 queued. Verify actual full coverage and receipts; do not accept from targeted smoke alone.
- Next after successful full rebuild: native selective five-changed rebuild and verify 5 rebuilt/780 reused; checkpoint resume validation and knowledge full inventory/MCP transport acceptance pending. Local MCP contract passed 50350305989. No production changes.

## Native SQLite integration acceptance checkpoint
- Verified parity run 50349441071: 27/27 detail fields, 17/17 legacy checkpoint values and five provenance checks match; checkpoint byte digests differ.
- Native checkpoint implementation commits 8330ed9, 9f6f391, cb22da1, bac7754. Targeted forced native CU80 run 50350217474 submitted; acceptance pending.
- MCP opt-in read-only search_candidate_knowledge commits 85e6efa, e8681bf; retrieval contract CI c820668, run 50350305989 using existing native artifact. Not deployed.
- Next: inspect targeted checkpoint and MCP contract results; verify native checkpoint roundtrip and resume; run full native 785 candidate rebuild, then simulate five changed candidates using exact compatible artifacts (verify 5 pending/780 reused), compare full/selective evidence and validate knowledge generation. Do not mark acceptance until verified. Production unchanged.

## Native SQLite parity and knowledge import checkpoint
- Native targeted run 50346016936 successful; candidate ZIP artifact 17249382163, worker 155311301458, 142s trace step. Baseline JSON run 50336674111 artifact 17243868449.
- Direct native knowledge importer commit 7bebef7; parity script 95b0f11; workflow 9804ec3; parity run 50348437847 triggered, knowledge request 70312446c1edded74c710d29c800a7240f989c06 triggered. No retracing or production changes.
- Acceptance OPEN: inspect both runs; verify all field and checkpoint comparisons, provenance and knowledge counts; compare latency/RSS and fix any mismatches. Native checkpoint, full and selective acceptance remain pending.

## Native SQLite testing checkpoint — 2026-12-19
- Experimental direct SQLite report writer, worker metrics reader and opt-in testing workflow implemented in commits bbeadb2, 55c27b9, 0de5dc9, c5512cc.
- Codeunit 80 forced targeted native benchmark: commit 4ce90484030ae17f03950542e0585d1518fc2da8, run 50345229355 queued at checkpoint. No production promotion.
- Knowledge index builder from original JSON ZIP: run 50341899196 success, build and upload verified by job 155296368134.
- Acceptance OPEN: inspect native benchmark logs and artifact; compare all detail fields and metrics against compatible JSON baseline; checkpoint remains JSON; validate resume, full aggregate and knowledge importer compatibility before broader rebuild. No native equivalence or performance claim yet.

## 2026-12-18 — Unified compact metadata/summary and duration scheduling (testing, acceptance OPEN)
- Baseline 50328312997: 785/785 candidates, Aggregate 94s, summary 0.19s. Implemented single receipt pass, in-memory SHA-bound metrics, compact timing metadata, six-slot estimated makespan with CU80/CU90 dedicated and cap 25. Commits 5c01cfce, 90178247, f9138b71, 1659c9e8, c321fc8a; focused CI 50334129851 at ddd603b0 pending. No production changes.
- Next: inspect focused CI; run standalone all-candidate forced rebuild to seed actual timing, compare report semantics and provenance, then second full rebuild to exercise historical timing and selective reuse simulation. Timing is advisory only; previous sample retained for reused entries, latest measured duration for rebuilt entries. EMA not implemented. Do not claim acceptance before artifact and CI verification.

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

## 2026-12-19 — Hardened Metadata-Driven Aggregate acceptance: ACCEPTED (isolated branch scope)

**Scope**: branch `baseline-49686568745-hardened-optimization` only; exact-fingerprint consolidated manifest/immutable candidate reuse, ZERO_WORK no candidate ZIP transport, five-object selective DELTA_MERGE, SHA-256/provenance integrity, parity with full 785-run summary. This is NOT Stage 15 strict migration/production deployment acceptance.

| Gate | Verified status | Evidence |
| --- | --- | --- |
| HA-01 full 785 producer | PASS | Hardened #50472851392 SUCCESS, all candidates built, Aggregate complete |
| HA-02 ZERO_WORK baseline | PASS | #50475221620 SUCCESS, 785 reused, 0 candidate ZIPs downloaded, Aggregate 31s, total 86s |
| HA-03 5-object selective E2E | PASS | #50477382105 SUCCESS, 780 reused + 5 rebuilt (Codeunit12/22/5704/5705, Report121), 5 ZIPs downloaded 60,967,588 bytes in 0.631s, 780 old ZIPs skipped, Aggregate 23s |
| HA-04 full vs warm exact parity | PASS | Comparator #50477660497 SUCCESS; summary JSON SHA256 `981584d0e239f35a7e1135d10403e34f15d35cbfecd70c4c0aa8de71e9ef74ff`, Markdown SHA256 `e54ebfe352cc09072827636cf04855f1352790e06d34a001b10f467dcf0f9e42`, 785/785 trace+metrics equal, 0 ZIP digest changes |
| HA-05 full vs delta exact parity | PASS | Comparator #50477772694 SUCCESS; exact same summary JSON/MD, 785/785 trace+metrics equal, exactly 5 ZIP digests differ, 780 unchanged, five new `completed_run_id` match #50477382105 |
| HA-06 snapshot integrity / MCP regression | PASS | Focused CI #50477580670 SUCCESS, SHA/fingerprint/source/receipt tamper rejection, worker native evidence regression |
| HA-07 fast zero-work and recovery | PASS | #50477786647 SUCCESS 785 reuse, Aggregate skipped; exposed incorrect partial-recovery trigger. Fixed in af9f70a3, 1ef62561. Recovery #50477973772 SUCCESS (47s): rejected partial index artifact 17306001836; restored full 785 index, skipped all worker/Aggregate/recovery; republished complete manifest. Repeat #50478060274 SUCCESS (48s): 785/785 validated, 0 pending, Prepare-only verified ZERO_WORK, Aggregate and recovery skipped. Focused CI #50477964326 SUCCESS. |
| HA-08 immutable artifact/backward safety | PASS for this scoped test | Existing candidate artifacts retained, no historic blobs deleted; recovery only publishes on real failure/cancellation and metadata index requires SHA-verified complete catalog. No production changes. |

**Scoped feature acceptance: COMPLETE.** End-to-end real source mutation with cross-revision dependency impact equivalence and full Stage 15 strict migration/generation staging/rollback/authenticated remote deployment acceptance remain **OPEN**; the five-object test forces selected rebuilds with identical source, not a proof of cross-revision source changes. Keep `automatic_production_rebuild=false`. Do not promote this isolated branch into datascrip/production until its independent gates are passed. Historical artifacts and provenance must remain immutable.

Exact next action outside this completed scope: audit Stage 15 strict acceptance, prove changed-source dependency impact and selective/full parity where required, validate authenticated remote generation and rollback before any production promotion.

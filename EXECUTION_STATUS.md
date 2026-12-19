
## Native 785 MCP catalog corrected-name rerun ACCEPTED — 2026-12-19
- Workflow https://github.com/ayabenz/nav2015-agent/actions/runs/50441292524: SUCCESS all 34 jobs (plan, 32 shards, aggregate); head commit 07eacf1ee8d466a18d9d90f393e61006d9973b01.
- Proven reuse: shard 0 showed Cache hit, Cache restored successfully and NATIVE_SHARD_CACHE 0 REUSED. No candidate tracing rerun.
- FULL_ACCEPTANCE 785/785, 32/32 independently validated shards, producer run 50352287034, manifest SHA256 3e780a55878682e7fb39f81710850156319dd84038e583ad6e852337fa62996f; original source SHA 1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd.
- Native candidate v2 payload aggregate 386,945,024 bytes, global catalog 34,111,488 bytes (SHA256 dedc5ea27964ba7ce5a4278a5b06e4f3f712e480f7f9dc93b9bf678c3248c34f). No traversal_checkpoint in MCP. Global real MCP stdio 39 registered tools and source-grounded evidence for CU80, CU90, Page668 passed: GLOBAL_785_ACCEPTANCE_PASS 785 32.
- Final artifact MCP: nav-mcp-candidate-evidence-50441292524, artifact ID 17291125483, 265,039,865 bytes compressed, digest sha256:5fdec6a521ce0f65075445d41384000b45f35ebc56ee8455e9d78b2d2296e4ef.
- Final artifact internal: nav-internal-candidate-references-50441292524, artifact ID 17291120566, 37,450 bytes compressed, digest sha256:056eda7368cfe5b6d8b488518efb88fdf874d50712605b2fa09ad2cb69a64e55.
- Intermediate nav-native-checkpoint shard artifacts are for recoverable 25-candidate processing, not deployment. Previous complete run #50434714858 produced correct evidence under outdated final naming. Updated workflow commit 84e24dc fixed final names. Production and Railway staging unchanged; full testing artifact accepted, authenticated Railway staging deployment and remote MCP quality validation still outstanding.

## Artifact naming correction — 2026-12-19
- Clarification: `nav-native-checkpoint-50352287034-<shard>` is the intermediate resumable checkpoint for each of 32 shards, NOT an MCP deployment artifact. Its existence is deliberate for resume-on-error. Earlier resumable workflow mistakenly configured FINAL aggregate names `nav-mcp-native-785-<run>` and `nav-internal-native-785-<run>`, inconsistent with CU80 artifact contract.
- Commit 84e24dc changes aggregate OUTPUT names to `nav-mcp-candidate-evidence-<run>` and `nav-internal-candidate-references-<run>`, matching focused CI. Intermediate checkpoint names unchanged. Current run #50434714858 was launched before rename and uses its pinned workflow revision, so its future final artifacts may still have old names; new run required for corrected final naming. Never cancel verified shards to rename; after completion (or failure), new rerun should reuse exact SHA-bound 25-object caches. As of inspection 20 jobs success (plan + 19 shards), 4 in progress, 9 queued, no failures. Aggregate not yet accepted, production untouched.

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

## Codeunit80 native SQLite actual size profile — 2026-12-19
- Verified focused workflow #50432729999 SUCCESS: native SQLite file 1,161,060,352 bytes; 4096 page size, 283462 pages, zero free pages. All field JSON payload 1,156,674,412 bytes; physical members table 1,160,966,144 bytes, `member_names` index only 77,824 bytes. SQLite index overhead is NOT the culprit.
- Major fields: traversal_checkpoint 439,137,953 bytes / 17 members (largest 361,389,741); procedures 368,424,998 bytes / 998 members (largest 62,694,527); interprocedural_analysis 185,804,757 bytes / 10 members (largest 162,430,496); interprocedural_filter_analysis 161,081,065 bytes / 13 members (largest 112,369,325). Four fields account for ~99.8% of payload. Other fields only ~2.23MB.
- Cause: huge nested JSON evidence/checkpoint payloads within per-candidate native SQLite, not SQLite metadata, unused pages, or B-tree indexes. The full source ZIP is compressible; binary comparison to GitHub zipped artifact is not apple-to-apple. Potential optimization: retain operational checkpoint in immutable worker ZIP/cold storage, use smaller candidate detail projection for MCP, preserve lossless interproc/procedure evidence and exact fingerprints; only after parity and full-quality validation. Do not drop evidence arbitrarily.
- Same workflow confirmed exact native candidate reuse (NATIVE_CATALOG_EXACT_REUSE_PASS 1), no redundant ZIP download. Full 785 catalog #50432275175 ongoing; do not claim full acceptance yet.

## Native SQLite per Candidate + Global Candidate Catalog — implementation in testing (2026-12-19)
- Decision: move 14.28 GB monolithic Knowledge SQLite to optional fallback, keep canonical complete native SQLite detail per candidate. Build immutable source-bound compact global symbol/relationship catalog without duplicating full procedure payloads. No re-tracing.
- Builder: scripts/workflows/build_candidate_catalog.py commit b44f360, verified input artifacts and manifest from successful native 785 producer #50352287034, extracts raw native candidate SQLite or losslessly converts legacy structural JSON, saves optional dual structural projection, records source SHA/analysis fingerprint/ZIP SHA/native SHA and file lengths. Catalog indexes bounded procedure and dependency identifiers; all native detail fields remain directly readable and paginated.
- MCP implementation: src/nav_ai/native_candidate_catalog.py commit 054f45f and four read-only tools in mcp_server.py commit 97326e4: search_native_candidate_catalog, list_native_candidate_sections, list_native_candidate_records, get_native_candidate_evidence. Each detail file verified by size and SHA-256, all original member values available with SHA-256 evidence digest and chunked response.
- Focused CI Page 668 #50432071287 SUCCESS: all native provenance checks, 27 sections, complete evidence and actual MCP stdio registration; artifact 17286675963.
- Focused CI Codeunit 80 #50432156763 SUCCESS: 1,161,060,352 bytes native detail; catalog build elapsed 16.65s, peak RSS 455,152 KB; evidence 32,912 chars read losslessly in 258 chunks and MCP stdio protocol PASS; compressed artifact 17286920674, 24,846,978 bytes.
- Full 785 candidate catalog CI #50432275175 triggered via commit 8cad2f6; monitor actual results, artifact and SHA, resource consumption; no acceptance until all 785 and all integration tests pass. Do NOT rerun candidate tracing. Deployment/remote MCP and storage remain gated, production unchanged. Monolithic #50410081814 remains preserved as historical reference.
- Next: inspect full 785 run and failures; verify full catalog size, parity, all candidates, cross-candidate searches and MCP protocol, then select durable staging storage. Acceptance stage not complete yet.

## Full-fidelity MCP retrieval acceptance final
- Focused workflow 50415733749 SUCCESS: real MCP stdio session, section enumeration, non-FTS record discovery, SHA-bound lossless evidence pagination. MCP_FULL_EVIDENCE_PASS Page 668 16 chunks 4054 chars, MCP_STDIO_KNOWLEDGE_PASS Page 668 1; published targeted artifact. Earlier 50415665622 also passed evidence pagination and digest.
- Full knowledge 785/785 SQLite 14.28GB remains unchanged and sourced from immutable ZIP generation. This verifies focused representative candidate, NOT exhaustive cross-785 retrieval quality or remote authenticated MCP. Keep rollout gated, source ZIP canonical, full indexed SQLite active evidence, debug/checkpoint only in ZIP.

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

## Native full inventory acceptance checkpoint
- Full native run 50352287034 passed 785/785 ZIP verification, 34/34 shards, 785/785 SHA-bound metric receipts, 668326290 verified ZIP bytes, aggregate/finalize success.
- Native checkpoint parity 50352377112 passed 27/27 detail and 17/17 checkpoint value fields, five provenance checks. Resume execution remains pending.
- Selective simulation and full knowledge builder triggered: [{"sha":"accd80703578ce6af6b260c306bfa778e6a4ed57","runs":[{"id":50358900810,"status":"in_progress","conclusion":null}]},{"sha":"1d7fa43813772c1596a1298b910f4ad74df75fad","runs":[{"id":50358912738,"status":"in_progress","conclusion":null}]}]. Verify 5/780 actual split, full coverage, knowledge payload and local retrieval. Remote transport and deployment not verified; production unchanged.

## Native SQLite full acceptance checkpoint
- Targeted native checkpoint run 50350762248 passed all required jobs; candidate artifact 17249774509, manifest artifact 17250078659, ZIP SHA f3892cd686e89da0634e855f25fea65b9413de4dd287defcd33ab1fbd2d2a82f. Native checkpoint independent parity still pending; comparator commit 5b45ce8, trigger f5223c5, runs [{"id":50352377112,"status":"in_progress","conclusion":null}].
- Full 785 candidate native rebuild triggered by 7ebd2b7065431cc4515859d02a13981ad58413fd, run 50352287034 queued. Verify actual full coverage and receipts; do not accept from targeted smoke alone.
- Next after successful full rebuild: native selective five-changed rebuild and verify 5 rebuilt/780 reused; checkpoint resume validation and knowledge full inventory/MCP transport acceptance pending. Local MCP contract passed 50350305989. No production changes.

## Native checkpoint bootstrap recovery
- Run 50350217474 failed bootstrap F823 local shutil shadowing at worker line 113; aggregate failure consequential, no worker tracing. Fix c255b26 removes redundant local import. Retry c45e275a812a63cf3907330899de20e21631f069: [{"id":50350762248,"status":"in_progress","conclusion":null}].
- MCP knowledge run 50350305989 passed local retrieval contract, artifact 17249453877, 42.04s, RSS 1761704 KiB; same database SHA as previous run. Remote transport and deployment not verified.
- Next verify retry checkpoint, then native full rebuild and selective reuse. Acceptance open; no production changes.

## Native SQLite integration acceptance checkpoint
- Verified parity run 50349441071: 27/27 detail fields, 17/17 legacy checkpoint values and five provenance checks match; checkpoint byte digests differ.
- Native checkpoint implementation commits 8330ed9, 9f6f391, cb22da1, bac7754. Targeted forced native CU80 run 50350217474 submitted; acceptance pending.
- MCP opt-in read-only search_candidate_knowledge commits 85e6efa, e8681bf; retrieval contract CI c820668, run 50350305989 using existing native artifact. Not deployed.
- Next: inspect targeted checkpoint and MCP contract results; verify native checkpoint roundtrip and resume; run full native 785 candidate rebuild, then simulate five changed candidates using exact compatible artifacts (verify 5 pending/780 reused), compare full/selective evidence and validate knowledge generation. Do not mark acceptance until verified. Production unchanged.

## Native candidate parity recovery
- Run 50348437847: 27/27 canonical detail values and all five provenance checks match; standalone checkpoint byte SHA differs, value parity not yet verified.
- Run 50348465894: native knowledge import success, 36.79s vs JSON 472.84s; peak RSS 1762460 vs 2067568 KiB; all reported section counts equal; artifact 17250310733. Full retrieval payload parity pending.
- Commit 495b0b7 adds standalone checkpoint field equality verification, retains byte comparison as evidence. Retry trigger 3e4fd69642f9820c316ea8bd885bdcb416a11a87; runs [{"id":50349441071,"status":"in_progress","conclusion":null}]. No retracing. Acceptance open; inspect checkpoint mismatch and preserve immutable artifacts. No production change.

## Native SQLite parity and knowledge import checkpoint
- Native targeted run 50346016936 successful; candidate ZIP artifact 17249382163, worker 155311301458, 142s trace step. Baseline JSON run 50336674111 artifact 17243868449.
- Direct native knowledge importer commit 7bebef7; parity script 95b0f11; workflow 9804ec3; parity run 50348437847 triggered, knowledge request 70312446c1edded74c710d29c800a7240f989c06 triggered. No retracing or production changes.
- Acceptance OPEN: inspect both runs; verify all field and checkpoint comparisons, provenance and knowledge counts; compare latency/RSS and fix any mismatches. Native checkpoint, full and selective acceptance remain pending.

## Native SQLite import failure recovery
- Run 50345229355, worker 155308875123: ModuleNotFoundError nav_ai.analysis.native_candidate_sqlite after tracing; no candidate ZIP published.
- Fix commits 468cff0 and 513be43: resolve workflow module via explicit PYTHONPATH, preflight import before tracing.
- Retry trigger 7d616accc80145a974409ec28e3bc7c27946bb1e, native SQLite Codeunit 80 only. Acceptance remains open; inspect retry and compare canonical evidence. Production unchanged.

## Native SQLite testing checkpoint — 2026-12-19
- Experimental direct SQLite report writer, worker metrics reader and opt-in testing workflow implemented in commits bbeadb2, 55c27b9, 0de5dc9, c5512cc.
- Codeunit 80 forced targeted native benchmark: commit 4ce90484030ae17f03950542e0585d1518fc2da8, run 50345229355 queued at checkpoint. No production promotion.
- Knowledge index builder from original JSON ZIP: run 50341899196 success, build and upload verified by job 155296368134.
- Acceptance OPEN: inspect native benchmark logs and artifact; compare all detail fields and metrics against compatible JSON baseline; checkpoint remains JSON; validate resume, full aggregate and knowledge importer compatibility before broader rebuild. No native equivalence or performance claim yet.

## 2026-12-18 — Unified compact metadata/summary and duration scheduling (testing, acceptance OPEN)
- Baseline 50328312997: 785/785 candidates, Aggregate 94s, summary 0.19s. Implemented single receipt pass, in-memory SHA-bound metrics, compact timing metadata, six-slot estimated makespan with CU80/CU90 dedicated and cap 25. Commits 5c01cfce, 90178247, f9138b71, 1659c9e8, c321fc8a; focused CI 50334129851 at ddd603b0 pending. No production changes.
- Next: inspect focused CI; run standalone all-candidate forced rebuild to seed actual timing, compare report semantics and provenance, then second full rebuild to exercise historical timing and selective reuse simulation. Timing is advisory only; previous sample retained for reused entries, latest measured duration for rebuilt entries. EMA not implemented. Do not claim acceptance before artifact and CI verification.

## 2026-12-16 — Direct immutable analysis-index reuse accepted (Codeunit 80)
- E2E workflow 49682211143 SUCCESS: Prepare 38s, Bootstrap 26s, Worker Codeunit 80 126s, Aggregate 22s, Finalize 8s, all success. Immutable index source run 49434873295, Worker validated source/analyzer fingerprints, file SHA-256, SQLite integrity and required schema.
- Bootstrap published only three artifacts (source objects 16945917564, Python env 16945632772, tracing runtime 16944939920), parallel upload 1330ms; avoided redundant ~48MB index upload. npm cache hit; `@actions/artifact@6.3.1` reused. Compared to warm baseline Bootstrap 51s (run 49681291667), observed 25s reduction (49%). Runtime variability caveat.
- Downloaded baseline manifest artifact 16945917306 vs optimized manifest 16947367099. Parsed `candidate-manifest.json` (226521 bytes each) and recursively compared all fields: identical except `.zip_artifact_id`, `.zip_sha256`, `.zip_size_bytes` (expected run-specific candidate ZIP metadata). No analysis/manifests semantic fields differed. Both Aggregate verified targeted Codeunit 80 and final workflow success. Immutable ZIP payloads have different hashes; byte-level ZIP equality is NOT claimed. Source fingerprint and analyzer fingerprint validated.
- Acceptance PASSED for targeted Codeunit 80 bootstrap optimization with runtime artifact provenance verification; full Hardened/785 candidate rebuild deliberately not triggered. No production changes. Commits `9ea8de71c24ebcf27311c106ac84e9d0655571f5`, `ffa6fc40d3267c374bf8953ffdb762f5f6c0877b`; test trigger `a8a5fe968d519271001415c7efc17e8032006ec8`.

## 2026-12-16 — Bootstrap immutable analysis-index direct reuse (targeted test)
- Profiled warm-cache run 49681291667: Bootstrap 51s; npm cache hit (reused @actions/artifact@6.3.1), Python/npm build 7s, but four-artifact upload 13s; analysis-index upload 12.793s for ~48 MB vs 1.544s cold run 49681078661. Both previously completed end-to-end SUCCESS with Codeunit 80.
- Implemented direct Worker download of the same successful datascrip Incremental Analysis artifact (`nav-datascrip-analysis-indexes-<source fingerprint>`) verified by Bootstrap. Bootstrap skips redundant candidate-analysis-indexes upload if reference exists; Worker independently checks source/analyzer fingerprints, SHA256 of search/depgraph DBs, SQLite integrity and schema. If no immutable artifact and verified cache exists, fallback retains current-run artifact upload. Commits `9ea8de71c24ebcf27311c106ac84e9d0655571f5`, `ffa6fc40d3267c374bf8953ffdb762f5f6c0877b`.
- Targeted Codeunit 80 validation commit `a8a5fe968d519271001415c7efc17e8032006ec8`, workflow 49682211143. Must inspect actual Bootstrap upload list, Worker direct download and validation, candidate outputs, Aggregate and final workflow before acceptance. No full Hardened rerun or production change.

## 2026-12-16 — Bootstrap npm cache corrected; cold run passed
- Initial benchmark 49680805844 failed only in added Node validation (`ERR_PACKAGE_PATH_NOT_EXPORTED` from `require.resolve('@actions/artifact')`). Root-cause correction switched to supported ESM `DefaultArtifactClient` import; fix commit `e5556becdc305fa8319743fe5ae5acde82e9f4c7`.
- Corrected cold-cache run 49681078661: Prepare 33s, Bootstrap SUCCESS 33s (baseline 46s), pinned npm dependency cache saved, four bootstrap artifact uploads successful; shared runtime build 12s, source-object cache 2s, artifact upload 2s. Performance comparison is observational, not yet proof of cache benefit. Worker E2E had not completed when inspected.
- Warm-cache Codeunit 80 rerun triggered with commit `6a6c07caa74159a2c87bd5a2cf250dea5fbacd28`; concurrency cancel-in-progress=false. Acceptance requires cache-hit log, runtime validity, candidate worker and artifact provenance equivalence. Do not run Hardened full rebuild.

## 2026-12-16 — Bootstrap npm dependency cache optimization (testing)
- Profile baseline: Codeunit 80 workflow 49680262156; Bootstrap 46s, shared Python/npm build 14s. uv dependencies installed in ~2.4s; npm installed 253 packages and dominated the step. Bootstrap succeeded; worker E2E still running when this change was initiated.
- Implemented pinned `@actions/artifact@6.3.1` `node_modules` restore/save cache on Ubuntu runner with version validation and automatic npm install fallback. Existing four artifact names/uploads and Python environment packaging unchanged. Implementation commit `0eaef61ef57b9bc7da956f740dcad99dc07ea1a7`.
- Targeted Codeunit 80 cold-cache benchmarking triggered via `5cd00c0529b615dfe8a0b2dd3dd009128dd65424`; verify subsequent warm-cache run before claiming performance benefit. Acceptance PENDING: inspect bootstrap npm restore/hit, four artifact uploads, worker completion, SHA/fingerprint provenance, artifact equivalence; no full Hardened rebuild.

## 2026-12-15 — Strict readiness circular dependency fixed; live Railway deployment inspected
- Removed `strict_migration_acceptance_present` from prerequisites of its own strict acceptance *producer* (circular dependency); commit 2f2aacd33ac34b6112ce23b8a6c155a9c54d0eab. Final gate still deliberately fails closed and does not issue an acceptance receipt. Run 49446565409 produced blocked readiness artifact 16835617474 digest sha256:6cad50071b94aedc24c066588b8e3c7e3023890587262a8eb3d731b88cfb8236; only expected final `Enforce fail-closed strict acceptance` step failed.
- Independently inspected Railway project aef54bff-13b8-4e79-a3f2-71d13557010c, environment de699456-3058-43af-a356-def7c48477ef, service 63f5fbb7-b0e0-4398-9e09-a98854a8ed21 (nav2015-agent). Live deployment f7bac983-23bd-49f8-86e0-d7381adadff3 SUCCESS at 2026-12-15T01:15:27Z and Railway reports canRollback=true. This is NOT live rollback verification; no rollback performed. No staged changes. Service source linked to datascrip, watchPatterns include src/** and data/**. **Risk:** Railway's source-triggered deployment configuration may cause builds on source changes independently of Stage 15 GitHub dispatch policy. Do not assume `automatic_production_rebuild=false` in repo disables Railway-native deployment triggers. No Railway production configuration was changed; review/authorize disabling auto-deploy triggers before source changes.
- Strict acceptance OPEN: full semantic equivalence not proved (user waived candidate rebuild), live rollback/recovery not exercised, enabled-mode dispatch E2E not verified, strict acceptance receipt absent. No new tests, no candidate rebuild, no live rollback or production deploy. Next action: obtain authorization for live rollback or implement approved non-production equivalent; separately assess Railway source trigger policy before enabling production rebuild.

## 2026-12-15 — Operational generation metadata reconciled and verified
- Found and corrected a literal backslash-n delimiter in `.github/workflows/stage15-conservative-dispatch.yml` ZIP archive listing (commit 6cacdd1c164ed243d10e34132d2bd17b4a6d8e6b); dispatch run 49446315070 SUCCESS disabled path.
- `ci/knowledge-lifecycle-policy.json` operational_acceptance.generation was stale (historical 375a6884...) even though immutable authenticated deployment run 49436433122 and operational acceptance run 49436848264 both attest 6804b585b1d01d2e6c4c11f5650908379559a110ab78c5e26399574b8da1b1f1. Updated only policy generation/reason, commit 4e27c98d8ce3585ab556eb9558b9d7eaafa9d237. Historical `ci/active-production-generation.json` intentionally preserved; it is not a runtime pointer. Conservative dispatch run 49446351948 SUCCESS (no production dispatch).
- Strict readiness now explicitly checks policy_generation_matches_verified_receipts, commit 0d37bc10d1fa67dd2a44b1f095eab95fbe568a5a. Run 49446368618 audit artifact 16835936593 digest sha256:fdf0c1d16ee098134c299d811c64a767d902f37a089e9594079e49927a6b4bec; verified TRUE: policy generation alignment, historical registry provenance/content, operational receipt provenance/content, deployment provenance/content. Run FAILED intentionally at final fail-closed strict gate, because full-scale equivalence waived/unproved, live rollback not exercised, enabled dispatch E2E absent, strict migration receipt missing. No tests added, no candidate rebuild, no production deployment.
- Stage 15 strict acceptance OPEN; automatic_production_rebuild=false. Next requires independently acceptable semantic equivalence evidence and live rollback authorization before strict migration acceptance can be issued.

## 2026-12-15 — Conservative dispatch gate artifact content binding implemented
- Commit 78f051b455adf53a3b8f17e6b758383db4155f84 updates `.github/workflows/stage15-conservative-dispatch.yml`: when strict mode is requested, download independent strict acceptance artifact, require exactly `strict-migration-acceptance.json`, and compare its canonical JSON content with policy migration acceptance before permitting any production dispatch. Existing independent GitHub run/workflow/sha/artifact digest provenance checks remain. Removed redundant synthetic isolated dispatch-gate test step; no new tests or candidate rebuild.
- Stage 15 Conservative Dispatch run 49446113029 SUCCESS on commit 78f051b4; production policy remains validation_only with automatic_production_rebuild=false, so success proves the fail-closed disabled path only, NOT enabled-mode E2E. No production dispatch occurred.
- Strict migration acceptance OPEN: full-scale semantic equivalence waived/not proved, live rollback not exercised, enabled-mode dispatch E2E not verified, strict acceptance producer cannot issue acceptance. Historical registry and current deployment receipts previously independently verified. Next requires real strict acceptance evidence and authorization for live rollback before production enablement.

## 2026-12-15 — Historical registry reconciliation VERIFIED
- Commits ec4d770c5bcd4eca862a594176980528dbe2faaa and 6e0623f3586b360ea9556a1e656a06aaf80b51b5 extend strict readiness audit to download historical final-acceptance artifact (run 49427969649, artifact 16826749134), verify GitHub provenance and receipt content against `ci/active-production-generation.json`. The registry's scope is explicitly `verified_deployment_registry_not_runtime_pointer`, so its historical generation must not be silently overwritten or required to match the latest deployment.
- Readiness run 49445780695 emitted audit artifact 16835676148 digest sha256:e668b2a1f4a34c25a60097b58e061b634cf131d48ed6d97605d4a4b85d1d13bf. Logs: historical_registry_provenance_and_content_verified=true; latest operational/deployment receipt content/provenance all true. Historical registry generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf; latest independently attested generation 6804b585b1d01d2e6c4c11f5650908379559a110ab78c5e26399574b8da1b1f1. These are distinct accepted records, not proof of a broken runtime pointer. Run deliberately fails closed for missing strict acceptance prerequisites.
- Still OPEN: user-waived full-scale semantic equivalence (not passed), live rollback, enabled-mode dispatch E2E, independent strict migration acceptance receipt. Automatic production rebuild=false. No new tests, no candidate rebuild. Next address actual remaining acceptance criteria, not registry drift.

## 2026-12-15 — Strict receipt content VERIFIED, registry drift exposed
- Fixed missing `content_diagnostics` initialization after runs 49444912546/49444931129 failed unexpectedly; commit 2ae502db. Audits 49445172963 and 49445347043 identified that authenticated deployment and operational receipts BOTH attest generation `6804b585b1d01d2e6c4c11f5650908379559a110ab78c5e26399574b8da1b1f1`, while `ci/active-production-generation.json` records `375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf` (registry is not a runtime pointer). Do not silently mutate registry.
- Commit bb74f03b1cb90f564bba55c71ab9b585b4774800 independently validates pair of immutable receipts and separately checks registry alignment. Strict readiness run 49445421410 audit shows authenticated_deployment_artifact_content_verified=true, operational_artifact_content_verified=true, both provenance checks=true, registry_generation_matches_verified_deployment=false; blocked audit artifact 16835462671 SHA256 sha256:4ad37dc164c3c5971541792dd0a53a674fc6c187f86fe5b92ab03ba3d9333dbe. Workflow deliberately FAILS at acceptance gate; this is expected, not acceptance.
- Remaining blockers: reconcile deployment registry vs independently attested generation with provenance, semantic equivalence user-waived (not passed), live rollback not exercised, enabled dispatch E2E not verified, independent strict acceptance missing. Auto production rebuild remains disabled; no new tests/full suite/candidate rebuild. Next verify whether registry is intentionally older accepted deployment before changing it; never claim runtime pointer or strict acceptance.

## 2026-12-15 — Strict readiness receipt content verification in progress
- Commit 6b098fd470e3633cf23a158e04d7abd90463d3b9 downloads immutable deployment run 49436433122 and operational acceptance run 49436848264 artifacts and checks receipt JSON content against pinned generation and expected scope, in addition to previously authenticated GitHub metadata. Readiness run 49444815683 intentionally FAILED at final gate; both artifact downloads and SHA256 verification succeeded, but content checks returned false. Audit artifact 16834118524 sha256:0292a618073ead401c191e4d073e0e945a0f0e7c6a2c07638adf34af0eb0876e. Do not claim content verification passed.
- Commits cf250023e018ae1cb2568e6d9e00b035e2c172fd and 2edff54172dbb573348902712028295ee3e5315b add nonsecret receipt key/generation diagnostics and guard malformed receipts. Latest readiness run 49444931129 in progress at checkpoint. No additional tests/full suite or candidate rebuild. Strict acceptance OPEN, automatic_production_rebuild=false. Next inspect latest audit diagnostics and correct mismatched receipt field assumptions, then verify.

## 2026-12-15 — Authenticated strict readiness audit EXECUTED
- Workflow `.github/workflows/stage15-strict-migration-acceptance.yml` now checks actual GitHub Actions run and artifact provenance for authenticated production deployment and operational acceptance (correct workflow path, success, branch, artifact run binding, digest, unexpired); commits 4c30adb776578102e1c25417595f6418b50574ce and 6ebbb5a6368c883941f9f64870ecf9b628ec9372.
- Run 49444549836 uploaded blocked-readiness artifact 16835436804 SHA256 sha256:0641c8051ba698e5a814190b1071a3c0f5f306221497d31d745da51de6e0c08f. Logs: operational_artifact_provenance_verified=true, authenticated_deployment_artifact_provenance_verified=true, operational_receipt_passed=true; semantic equivalence=false (user waived), live rollback=false, strict migration receipt=false, enabled dispatch E2E=false. Run intentionally FAILED at final fail-closed step; readiness audit exists, strict acceptance artifact NOT issued. No candidate rebuild or new tests.
- Next: strict acceptance still OPEN, auto production rebuild DISABLED. Genuine evidence gaps require an agreed alternative to waived full-scale equivalence, live rollback verification, enabled-mode dispatch E2E. Never interpret this audit as production acceptance.

## 2026-12-15 — Latest readiness audit CI verified; strict acceptance remains blocked
- Trigger Contract run 49443945587 SUCCESS. Knowledge Lifecycle Validation run 49443945498 SUCCESS: 332 passed, 1 deselected; isolated differential 1 passed. Artifact 16834122771 SHA256 sha256:36efdf84d11070ed124a34473e7c94c9917f88a88118768942bdd8302e981402.
- No new tests, no full suite, no candidate rebuild, no production dispatch. Dedicated strict readiness workflow remains manually dispatched, not exercised, and intentionally cannot issue acceptance. Remaining genuine acceptance blockers: independent semantic equivalence proof (full-scale waived, not passed), live rollback evidence, enabled-mode E2E dispatch evidence, and fully implemented independently verified strict acceptance producer. automatic_production_rebuild=false.
- Next executable action requires strict acceptance evidence strategy compatible with user waiver; do not mark acceptance passed or enable production from metadata-only validation.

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

## 2026-12-15 — Unknown acceptance-mode dereference fix
- Audit found workflow strict evidence lookup guarded by `acceptance_mode !== validation_only`, which incorrectly dereferenced absent evidence for unknown/null modes despite downstream fail-closed block. Fixed to explicit `=== strict` at 573ae1124e909107777d999833e57a5d869115ff; Conservative Dispatch run 49442990057 SUCCESS.
- Added focused regression assertion at 6a51dcb308003a3c7b329646331b523121d10b04; Trigger Contract 49443012697 and Lifecycle Validation 49443012301 in progress at checkpoint, not yet verified. No production dispatch or candidate rebuild. Strict migration acceptance OPEN; automatic_production_rebuild=false.

## 2026-12-15 — Strict evidence metadata planner parity VERIFIED
- Commits e724bf7e7a47a8c83bbc040673cb3fe7e63debfc and 9c5ebea196a91fd6656bc26808c61d77ff656dd3 verified by Trigger Contract 49442423932 SUCCESS (14 passed), Knowledge Lifecycle Validation 49442423950 SUCCESS (330 passed, 1 deselected; isolated differential 1 passed). Artifact 16833961806 digest sha256:9d34e20913017c3cdaf07098e97e0fbd506faa8ba9d87dad6e42bb9bc548c5d6.
- Planner checks strict evidence metadata shape only; workflow independently checks remote run/artifact metadata. Strict producer absent; strict acceptance OPEN. User-waived full-scale equivalence is not PASSED; automatic_production_rebuild=false. No candidate rebuild or production dispatch. Next: do not enable production until independent strict producer, semantic compatibility proof and actual end-to-end enabled-mode evidence are available.

## 2026-12-15 — Planner strict evidence metadata parity pending CI
- Commit e724bf7e7a47a8c83bbc040673cb3fe7e63debfc adds fail-closed requirement for migration_acceptance_evidence metadata (positive run/artifact IDs, SHA-256 digest, pinned commit SHA) in Python planner, matching GitHub workflow's independent provenance metadata contract. Planner itself does not authenticate remote provenance; workflow checks that separately.
- Commit 9c5ebea196a91fd6656bc26808c61d77ff656dd3 updates positive fixtures and adds missing/invalid evidence regression. Trigger Contract 49442423932 and Lifecycle Validation 49442423950 pending completion at checkpoint. Earlier baseline 49441812693 (13 passed) and 49441812761 (329 passed, 1 deselected plus isolated differential passed) SUCCESS.
- Strict migration acceptance OPEN; no strict evidence producer exists. User waived full-scale equivalence; not PASSED. automatic_production_rebuild=false. No production dispatch or candidate rebuild. Next: inspect CI 49442423932/49442423950; repair any failure before acceptance.

## 2026-12-15 — Strict-mode fixture recovery VERIFIED
- Commit fc46dc18d8ec2180b9d447621c2eb230f3cd8b5b repaired three pre-existing positive fixtures by explicitly setting acceptance_mode=strict. No production gate weakening.
- Stage 15 Trigger Contract 49441812693 SUCCESS, 13 passed. Knowledge Lifecycle Validation 49441812761 SUCCESS, 329 passed, 1 deselected; separate isolated differential 1 passed. Artifact 16833014239 digest sha256:a8feda3bdeb5419c5191a3a53fb96572f9935013b7aa4631a66e6a83fe515321, unexpired at inspection.
- Failure class from 49441684905 resolved; prior failure preserved in WORKFLOW_FAILURES.md. Strict migration acceptance OPEN; dedicated independently verifiable strict producer missing. User-waived full-scale equivalence is not passed. automatic_production_rebuild=false, no candidate rebuild or production dispatch.

## 2026-12-15 — Explicit strict-mode parity and regression recovery
- Conservative Dispatch 49441470405 SUCCESS (commit 0c285bff); rejects unknown/null acceptance modes. Planner commit 4e7e361e now blocks any mode other than explicit `strict`, with regression test commit ed514068.
- Trigger Contract 49441684905 FAILED: 3 existing positive fixtures omitted explicit strict mode, 10 passed. Root cause: fixtures relied on old implicit mode; no production dispatch or rebuild occurred. Fixed all three fixtures at fc46dc18d8ec2180b9d447621c2eb230f3cd8b5b without weakening gate.
- Recovery validation Trigger Contract 49441812693 and Knowledge Lifecycle Validation 49441812761 triggered; both not yet verified at checkpoint. Do not mark fixed until CI passes. Strict acceptance remains OPEN, automatic_production_rebuild=false; no candidate rebuild.

## 2026-12-15 — Provenance ordering regression verified
- Conservative Dispatch 49440911837 SUCCESS (commit 5eccacb7), verifying fail-closed gate for validation-only. Added static regression contract commit 54dec124900cc9eebd54a8e6fc955d472ecf5c95 ensuring strict independent evidence checks precede createWorkflowDispatch.
- Trigger Contract run 49441061946 SUCCESS: 12 passed. Knowledge Lifecycle Validation 49441062011 SUCCESS: 328 passed, 1 deselected; separate isolated differential 1 passed. Validation artifact 16832609906 SHA256 sha256:774876270a41a66651d3557e82244f50d6b775559a6802d2db0bb45275d4f330.
- Strict migration acceptance remains OPEN: dedicated strict producer workflow absent; static contract is not an actual enabled-mode dispatch proof. Full-scale semantic equivalence waived by user, not passed. automatic_production_rebuild=false; no candidate rebuild or production promotion. Next: implement real independent strict producer only with independently verifiable semantic/compatibility acceptance; otherwise keep dispatch blocked.

## 2026-12-15 — Independent strict provenance gate (fail-closed)
- Conservative Dispatch run 49440803707 SUCCESS at commit 7693a8fd; job 152189449106 confirmed isolated gate tests passed and strict dispatch remained blocked. Added immutable artifact/run provenance requirement for strict migration acceptance.
- Follow-up commit 5eccacb71e20e6c1116baf92748081137975dde7 pins strict acceptance evidence to dedicated workflow path and commit SHA; run 49440911837 was in_progress at checkpoint (not yet acceptance evidence).
- BLOCKER: `.github/workflows/stage15-strict-migration-acceptance.yml` does not currently exist. Consequently strict automatic dispatch intentionally remains fail-closed; this new provenance gate is NOT an implemented strict acceptance producer. Implement a separately reviewed strict acceptance workflow with verifiable semantic evidence and explicit authorization before considering enabling dispatch. Do not fabricate an acceptance receipt or repurpose the operational validation-only artifact.
- User waived expensive all-candidate semantic equivalence; full-scale equivalence WAIVED, not PASSED. Preserve artifacts, no full rebuild, automatic_production_rebuild=false.

## 2026-12-15 — Strict dispatch parity gate verified
- Commits 0cf629505d73cc37b9faf6de4f9b390e6c624536 and ad86f1470f4f1628bd2652e53afa6ff31693f258 make strict Python planner require conservative_dispatch_verified=true, matching GitHub Actions conservative dispatch gate. Negative and positive fixtures covered.
- Stage 15 Trigger Contract run 49440177033 SUCCESS: 11 passed. Knowledge Lifecycle Validation run 49440177149 SUCCESS: 327 passed, 1 deselected; separate isolated differential 1 passed. Artifact 16832993202 digest sha256:e37fdccfaa5b7ba68045bc047b19f2820ce15d2d990efa70e930280b45321fc7, head ad86f147.
- No full candidate rebuild, no production dispatch. User waiver of full-scale semantic equivalence remains in force; it is WAIVED, not PASSED. Strict migration acceptance remains OPEN and automatic_production_rebuild remains false. Next: isolate independent authenticated migration evidence and dispatch behavior without full candidate rebuild, or retain explicit strict gate block.

## 2026-12-15 — Python/Actions fail-closed parity CI verified
- Python trigger change 9517c0b4 and regression tests a35fc1b7 passed Stage 15 Trigger Contract run 49439066950 (10 passed) and Knowledge Lifecycle Validation run 49439067063 (326 passed, 1 deselected; isolated real-source differential separately passed). Both SUCCESS.
- Lifecycle audit verified integrity of 785 existing candidates without rebuilding them. Historical/current identity equivalence remains false; audit explicitly recorded source/fingerprint drift and production_dispatched=false. Validation artifact 16832986267 SHA256 bc627d91c38a0d5b9f55835f7be77a96dbc8d7a3f5a9adcf48172df072cbc5af.
- User declined full-scale semantic equivalence requiring all-candidate rebuild; waived, not passed. No production rebuild/promotion. Automatic production rebuild remains disabled. Remaining strict acceptance: independent bounded compatibility evidence and controlled end-to-end enabled-mode, without pretending fixture validation proves production behavior.

## 2026-12-15 — Isolated automatic enabled-mode gate contracts verified
- Commit c85dfb84457d824603ba304766727e0784b74240; GitHub Actions Conservative Dispatch run 49438737932 SUCCESS, job 152182428386. Both `Exercise isolated enabled-mode dispatch gate contracts (no dispatch)` and production gate succeeded. Job logs contain `Isolated positive/negative dispatch gate contracts passed; no workflow dispatched` and `Strict migration acceptance is absent; automatic production dispatch blocked`.
- Covers positive synthetic eligibility and rejection for validation_only, disabled rebuild, disabled dispatch verification, mismatched receipt, missing migration receipt, missing migration, and missing equivalence flag. This is isolated decision testing, NOT a live enabled-mode end-to-end workflow or semantic equivalence proof.
- User waived full-scale semantic equivalence if all candidates must be rebuilt. Do not rerun full candidate build to meet this gate. Automatic production rebuild remains false; strict migration acceptance still OPEN. Next: independently verify remaining acceptance requirements with selective evidence, or explicitly document bounded validation-only completion without asserting strict migration acceptance.

## 2026-12-15 — User-authorized full-scale equivalence waiver
- User explicitly declines full-scale semantic equivalence if it requires rebuilding all candidates from scratch. Do not dispatch all-candidate Hardened rebuild, full-scale differential, or full regression merely to satisfy this gate.
- Preserve accepted candidate artifacts. Prefer exact fingerprint/dependency/digest/provenance reuse, selective impacted-candidate tests, and isolated fixture contracts. If compatibility is unproved, block reuse/promotion for that scope or use conservative fallback only with separate authorization; never claim semantic equivalence from integrity alone.
- Full-scale semantic equivalence is WAIVED, not PASSED. Strict migration acceptance remains OPEN for other required evidence, particularly safe automatic enabled-mode behavior. Automatic production rebuild remains false; no implicit production dispatch.

## 2026-12-15 — Conservative dispatch strict-gate verification
- GitHub Actions 49438052046 SUCCESS at c4a4f694; notice: `Strict migration acceptance is absent; automatic production dispatch blocked`. Prior 49437460375 SUCCESS. No automatic production rebuild triggered.
- Dispatch gate now requires non-validation-only mode, canonical SHA256 matching migration_acceptance_receipt, status passed, and five migration proof flags. Policy remains validation_only, automatic_production_rebuild=false, migration_acceptance_receipt=null.
- Blocked/no-dispatch path verified; positive enabled-mode, full-scale analyzer-change equivalence and live production rollback not verified. Strict Stage 15 OPEN. Next: independent semantic migration evidence and controlled enabled-mode end-to-end validation without promoting unproved generation.

## 2026-12-15 — Stage 15 validation-only operational final acceptance verified
- Consolidated analysis chain NAV 49434730478, Source Cache 49434801150, Incremental 49434873295, Extended 49435088592, Global 49435213686, Hardened 49435317106, BPR 49435921706, Artifact Validation 49436032837: all SUCCESS.
- Explicit production deployment 49436433122 SUCCESS; exact immutable generation artifact 16831436957 digest sha256:fbd9e24da99e7d1cb4660f3117a976fcb58a0ab5c7b2ee37433b5d4aea45b33d; authenticated remote generation verification step SUCCESS; production attestation artifact 16832001200 digest sha256:3fadfc399e6aced6326059f4cd2bf40f9be889823801a9f5afdb42d0d8d2e5f6.
- Final Artifact Acceptance 49436848264 SUCCESS, including producer provenance/digests, exact remote generation verification, isolated rollback/re-promotion and receipt upload. Acceptance artifact 16832375632 digest sha256:f87cb038e90f0d33f0c2a17cae7fd34181b3e95671185b9e7e1dccdef8cc787e (unexpired).
- ACCEPTED scope: user-authorized validation-only operational acceptance with authenticated production deployment and isolated rollback. NOT CLAIMED: full-scale analyzer-change differential equivalence, live production rollback exercise, automatic rebuild enabled-mode acceptance. Keep automatic_production_rebuild=false; strict migration gate remains unaccepted. Do not conflate artifact-integrity acceptance with semantic compatibility.

## 2026-12-15 — Consolidated Stage 15 pipeline verified through artifact validation
- Trigger commit 1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd; NAV 49434730478 SUCCESS; Source Cache 49434801150 SUCCESS; Incremental 49434873295 SUCCESS; Extended 49435088592 SUCCESS; Global 49435213686 SUCCESS; Hardened 49435317106 SUCCESS; BPR 49435921706 SUCCESS; production artifact validation 49436032837 SUCCESS.
- Hardened prepare/aggregate/stage-knowledge SUCCESS, bootstrap/workers SKIPPED (reuse path). Immutable generation artifact 16831436957 sha256:fbd9e24da99e7d1cb4660f3117a976fcb58a0ab5c7b2ee37433b5d4aea45b33d; receipt 16831626713; lifecycle plan 16831615386. Downstream acceptance 16831810770 sha256:afe24c520449b0fd3816388d7676399bb131a17367a1f8dbac9aefcb6b53d615; validation 16831651994 sha256:0718388014d785e232ea9f16967ef307656da94e0e9327345b7d2dedaee8a10c. All inspected artifacts unexpired.
- Earlier Incremental 49434363306 failed 2 outdated workflow text assertions; corrected in dad929e510df1b2f80eab52de9c7c684b92fa8f9, and consolidated rerun passed.
- Acceptance boundary: production artifact validation is NOT remote production deployment. Automatic dispatch enabled-mode and authenticated promotion of this new generation remain unverified; automatic_production_rebuild=false. Do not rebuild candidates or redeploy merely for acceptance documentation. Next: inspect final receipt and decide whether direct production promotion of this exact generation is required by plan, then verify authenticated remote evidence.

## Stage 15 explicit deployment parameterization (2026-12-15)
- Production deploy workflow commits f1ce29e427f1a127f7b70e6834c469a379ebe9c8, 93371c18c134f31797d1498610ebe4140b9b0ea2, 50fd4018d28449fbf9a3c9458ffe1f9444ece8d6 remove fixed historical run IDs and read explicit request source/BPR/validation/regression IDs; check successful datascrip producer workflow paths, unexpired source artifact provenance and staged generation artifact naming including retry attempts.
- Existing deployment remains request-file triggered and requires authenticated remote verification. No deployment triggered by workflow-only changes.
- Conservative Dispatch fail-closed run 49433548155 SUCCESS; enabled-mode end-to-end dispatch and production automation acceptance remain unverified. automatic_production_rebuild=false; Stage 15 NOT COMPLETE.

## Stage 15 conservative dispatch integration checkpoint (2026-12-15)
- Implemented immutable NAV workflow_dispatch snapshot guard at commit e5f2065751d36e29849f6705238d82051b2ef4c2.
- Added authenticated acceptance provenance gate at commit 5d313a4f196021498a9f986581d230c24e420359; initial gate run 49433251223 SUCCESS with automatic production rebuild disabled.
- Wired source/analyzer push changes through provenance-gated focused NAV Tests with exact-head dedup at commit 999fde45f869465c688cbbe630f1a26573942047. Policy/workflow-only changes do not rebuild.
- NOT ACCEPTED: downstream fallback and production promotion remain unverified; automatic_production_rebuild=false. Validate changed-source dispatch and no-op workflow paths, then propagate full_if_compatibility_unproved through Hardened and authenticated deployment before enabling production automation. Never trigger a full 785-candidate rebuild solely for acceptance comparison.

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

## 2026-12-15 — User-directed validation-only pipeline

Commit 308dc911 replaces automatic production differential rebuild with exact successful BPR receipt validation, no candidate rebuild. Existing expensive differential test retained outside automatic workflow. Full rebuild equivalence is explicitly not evaluated by this receipt; do not claim it passed. Automatic production rebuild remains disabled. CI verification pending.

## 2026-12-15 — Verified zero-rebuild Hardened and downstream

Hardened 49423179275 SUCCESS: 785/785 manifests reusable, zero rejected, zero pending, bootstrap/workers skipped; aggregate passed (zero-work fast path not verified). Stage knowledge recovered immutable indexes from successful Incremental 49422746080 and validated fingerprints, checksums, SQLite integrity and local authenticated generation. Generation artifact 16824809087 sha256:0ac18c8d6779bb0b8a66afce061cb96dc70294198de2716c4806ef19b74d579b; receipt 16826425195. Exact downstream BPR 49423926307 SUCCESS, acceptance artifact 16826580079. Fixes d25a0f1, 9a39de5, 514472f; supersedes failed 49420869665 missing bootstrap indexes. Stage 15 remains open: production-scale equivalence failure Codeunit 103, final regression and remote/rollback acceptance for current generation. Automatic production rebuild disabled. Next: repair terminal no-trace handling in production equivalence harness without weakening acceptance.

### 2026-12-15 — Authorized production deployment and remote attestation PASS
- User authorized direct production deployment, no staging. Docker fingerprint parity 8/8 passed in run 49413176020; original Docker build rejected mixed reconstruction lineage. Pinned artifact image validation run 49413480585 SUCCESS. No historical candidate rebuild.
- Explicit deployment request commit 7e4e40f6; run [49414526525](https://github.com/ayabenz/nav2015-agent/actions/runs/49414526525) SUCCESS including authenticated remote health exact snapshot, initialize and get_datascrip_context. Railway deployment 2ce9c8b2-24ea-4461-b9e7-7655515b8d26 independently SUCCESS; prior rollback target 7c00ba9f-6a0a-4a21-96aa-b2a163b8cd1d.
- Generation 2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917; source artifact 16815952170; remote receipt artifact 16818089829 sha256:15b181b7e109f3fe2501bf63e539dd7701e41d8540e739b08443a57e1740fddb. Remote mismatch resolved. No separate filesystem active-pointer promotion or live rollback exercised.
- Stage15 OPEN: production-scale selective/full equivalence, current downstream acceptance, final regression and rollback/recovery acceptance remain. Automatic production rebuild disabled. NEXT: inspect differential harness and run production-scale equivalence with exact inputs; then downstream reconciliation and final acceptance. Do not redeploy merely for documentation.

### 2026-12-15 — Remote exact-generation attestation blocked
- [Run 49412395312](https://github.com/ayabenz/nav2015-agent/actions/runs/49412395312), request `23caefb1`: pinned artifact provenance, download and layout passed; authenticated health returned HTTP 200 but verifier rejected remote generation or snapshot mismatch. No success receipt emitted. No deployment or promotion performed.
- Do not retry unchanged endpoint or weaken exact-generation guard. Next: authorized deployment of staged generation `2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917` to isolated remote staging endpoint, then authenticated health and tool attestation. Production remains unchanged. Production-scale differential and current downstream acceptance remain open.

### 2026-12-15 — Stage15 differential and rollback CI verified
- Commit `20c5b18c`; [run 49408845792](https://github.com/ayabenz/nav2015-agent/actions/runs/49408845792) SUCCESS, all steps passed. Current checkout real-source fixture selective/full differential and generation/remote guard regression passed before historical checkout. Historical pinned artifact replay reconciliation, corruption rejection and local promotion guard passed.
- Generation artifact `16817750507` (sha256:e20ddb76a3075f8aeef1f6ee41951443583bf125e47438b39f4c84446a7ee71a); receipt `16815949049` (sha256:293c4a44e64240b26dfd21d862243466a795cef45041f339d7cb969ff3fe1f6d).
- OPEN: production-scale selective/full equivalence and current-generation downstream acceptance not established by fixture/historical replay; authenticated remote exact-generation attestation pending. No production promotion or automatic rebuild. Next: validate current staged generation against remote endpoint using authenticated read-only attestation; do not deploy without authorization.

### 2026-12-15 — Hardened warm-cache reuse and native Stage15 staging verified
- Hardened [49395937233](https://github.com/ayabenz/nav2015-agent/actions/runs/49395937233): prepare SUCCESS; zero pending candidate and `Verified zero-work fast path: True`; bootstrap/workers/aggregate SKIPPED, no rebuild. Fixed provenance allowlist for isolated recovery workflow in `6168434e` after failed prepare [49332190504](https://github.com/ayabenz/nav2015-agent/actions/runs/49332190504).
- Native staging [49405886916](https://github.com/ayabenz/nav2015-agent/actions/runs/49405886916): prepare and stage-knowledge SUCCESS, workers/aggregate SKIPPED; immutable generation `2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917` verified; production active pointer unchanged; local-only MCP receipt correctly rejected for promotion. Generation artifact `16815952170`; receipt artifact `16813474764`.
- New explicit request-file trigger `.github/hardened-stage-knowledge-request.txt` and folded YAML condition enable native staging after reuse. First request [49405717812](https://github.com/ayabenz/nav2015-agent/actions/runs/49405717812) failed before jobs due to invalid YAML, fixed in `3f608f58`; subsequent request succeeded.
- Stage15 OPEN: selective/full differential equivalence, downstream reconciliation, rollback/recovery and authenticated remote deployment acceptance remain unverified. Automatic production rebuild and promotion disabled.

### 2026-12-14 — Hardened aggregate publication recovered without worker rebuild
- Original Hardened run [49320616995](https://github.com/ayabenz/nav2015-agent/actions/runs/49320616995) failed only at aggregate publication due to unallowlisted documentation drift. Original aggregate snapshot artifact ID `16771953740` remained immutable.
- Artifact-only recovery workflow [49330737022](https://github.com/ayabenz/nav2015-agent/actions/runs/49330737022) SUCCESS; validated snapshot drift allowlist, JSON aggregate outputs and 785 nonempty candidate evidence files. Published four changed report/registry files as commit `d8ff1e90`; no Hardened worker rerun.
- First recovery attempt [49330547656](https://github.com/ayabenz/nav2015-agent/actions/runs/49330547656) failed due to assuming candidate evidence files were `.json`; corrected evidence discovery and successful retry.
- Stage15 acceptance still OPEN pending full integration, selective/full equivalence, immutable generation staging, rollback/recovery, and authenticated remote evidence. Production rebuild remains disabled.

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

### 2026-12-14 — Native Hardened aggregation failure gate corrected
- Audited Stage15.5 native Hardened `aggregate` job. Existing condition `needs.workers.result != 'skipped'` allowed aggregation after worker failure/cancellation. Changed to require `needs.workers.result == 'success'` whenever `pending_count > 0`; zero-pending branch retains its existing separate path. Commit 623624d37e16bb6074dbc7346238e83e653373cc. This is a direct Stage15.5 integration correctness fix, not an extra test.
- Inspected Stage15.6 chain: `nav-stage15-validation-request.yml` validates exact NAV Test run and dispatches Source Cache; Source Cache dispatches Incremental Analysis. The chain requires exact-commit NAV Test attestation for executable changes, so prior NAV Test runs cannot authorize the current changed workflow. No new full-suite test or production rebuild was launched.
- Stage15 OPEN. Native end-to-end Hardened run and Stage15.6 automatic orchestration acceptance pending. Next: complete the remaining downstream dispatch/attestation path with exact commit and execute one consolidated acceptance suite, not repeated per-commit full tests. Automatic production rebuild disabled.

### 2026-12-14 — Stage15.5 full lifecycle snapshot verifier integrated into native worker
- Worker now sparse-checks out `scripts/workflows/plan_candidate_matrix.py` and invokes `verify_archived_lifecycle_plan()` before tracing, validating source/catalog/reuse-index input snapshot, decision checksum and original artifact provenance, followed by exact shard membership and trace policy checks. Replaces prior membership-only guard. Commit ca6b338841adc1fa0bfa73846aef4beecd382b7c.
- [Focused replay 49313385109](https://github.com/ayabenz/nav2015-agent/actions/runs/49313385109), job 151736673741 SUCCESS: 106 existing tests passed (18 native planner and 88 focused Stage15). Immutable generation artifact 16766820185 ZIP SHA256 ff76c7b1287330b21b7e7ad92a94b276fb002c69c4cfd6a587b6beb2533f48c3 (34,670,191 bytes); receipt artifact 16766585416 ZIP SHA256 62582238eb75209a143f519a6b8a36768906862f12de8030816a0d0875c7a4a6 (2,810 bytes).
- No new tests added and no full NAV or 32-worker Hardened rebuild. Focused replay does not execute native Hardened worker; Stage15.5 and Stage15 remain OPEN pending actual runtime integration and E2E, checkpoint/resume and selective/full equivalence. Automatic production rebuild disabled. Next action: execute native opt-in Hardened with compatible artifacts, then complete Stage15.6–15.8 orchestration.

### 2026-12-14 — Stage15.5 worker shard lifecycle receipt binding verified by focused CI
- Native Hardened worker now downloads immutable `candidate-lifecycle-plan-${{ github.run_id }}` before tracing, verifies each shard's IDs are unique and contained in the plan's rebuild decisions, verifies shard size and source SHA/Global fingerprint/analyzer identity/depth/node policy. Commit e2f763c71359cf937a005f095fbd8d214d4885db. Prepare and aggregate plan verification remain enabled.
- [Focused CI 49312458436](https://github.com/ayabenz/nav2015-agent/actions/runs/49312458436), job 151733416734 SUCCESS: 106 existing tests passed. Immutable generation artifact 16765091177 ZIP SHA256 49e37e835e32ca008aeaf600bc5034f20e73da3cedb55576422c9926063fcd27 (34,670,191 bytes); receipt artifact 16763842442 ZIP SHA256 5d131495637f225072366ec774474af362d1e145dead2652fb84b712bd6b37d1 (2,811 bytes).
- This CI does not execute native Hardened workers or aggregate end-to-end; Stage15.5 OPEN pending native runtime acceptance, checkpoint/resume and selective/full equivalence. Stage15 overall OPEN; automatic production rebuild remains disabled. Next action: obtain actual opt-in native run or execute a bounded source-backed scheduling integration path, then Stage15.6 lifecycle orchestration.

### 2026-12-14 — Stage 15.5 lifecycle plan now enforced across prepare, worker, aggregate
- Added worker-side immutable `candidate-lifecycle-plan-${{ github.run_id }}` download and pre-trace shard assignment verification. Each worker checks scheduled rebuild membership, unique shard IDs, shard count, Global source SHA/fingerprint, legacy analyzer fingerprint and exact depth/node policy. This complements prepare's plan verification and aggregate's receipt/output revalidation. Commit e2f763c71359cf937a005f095fbd8d214d4885db.
- Focused replay requested by commit e44b04bb417ddce5a2504aaa7b12fa81dde390d1 (request revision 24), outcome pending at checkpoint. No new standalone tests, no automatic production rebuild.
- Stage15.5 and Stage15 OPEN until actual native Hardened prepare/worker/aggregate E2E and selective/full equivalence pass. Next action: inspect focused CI result, then exercise opt-in native workflow with compatible artifacts or record blocker and continue Stage15.6 orchestration.

### 2026-12-14 — Hardened prepare-to-aggregate lifecycle plan handoff, focused CI verified
- Native Hardened `aggregate` now downloads exact `candidate-lifecycle-plan-${{ github.run_id }}`, checks snapshot and source/catalog/reuse provenance against current downloaded inputs, then compares rebuilt candidate IDs, pending/reuse counts and source SHA with `needs.prepare.outputs` before aggregation. Commits 8fe6eaa9ede35183de54f3cd3b3b9de1df1819de, 354e2406c6774a3792c48270736f22d96a493048.
- [Focused CI 49311777128](https://github.com/ayabenz/nav2015-agent/actions/runs/49311777128) job 151730969844 SUCCESS: 106 existing tests passed (18 native candidate planner, 88 focused Stage15); staged generation artifact 16765725284 SHA256 f7bc8366a5980bd19b93fd3f6d23dfd55add50c14c99c9cef83ffe2b820cc480 (34,670,191 bytes); receipt 16763268767 SHA256 1e113cccad70863035cce76aa23357cc43710745675b1c83121f7330e47e162a (2,812 bytes). No new standalone tests and no full NAV or 32-worker Hardened rebuild.
- Native Hardened prepare/aggregate runtime still unverified end-to-end (focused replay does not execute those jobs). Stage15.5 and Stage15 OPEN; automatic production rebuild disabled. Next action: native opt-in run with real production-compatible Global/candidate artifacts, then Stage15.6–15.8 orchestration and downstream reconciliation.

### 2026-12-14 — Stage 15.5 native aggregation lifecycle receipt consumption integrated (acceptance pending)
- Native Hardened `aggregate` now downloads the exact `candidate-lifecycle-plan-${{ github.run_id }}` emitted by `prepare`, revalidates live Global manifest/catalog and reusable index, and checks pending candidate IDs, rebuild/reuse counts and source commit against `needs.prepare.outputs` before consuming aggregate evidence. Commits 8fe6eaa9ede35183de54f3cd3b3b9de1df1819de and 354e2406c6774a3792c48270736f22d96a493048.
- Existing prepare-side mandatory plan verification remains. This closes the previous missing handoff between archived plan and downstream aggregation, but is not yet a full native execution proof.
- Focused CI requested by commit 9d63de467d461a9e4b712be01c10712a2395a8c8 (request revision 23). Stage15 remains OPEN; automatic production rebuild remains disabled. Next: inspect focused CI, validate native prepare/aggregate runtime using actual source/manifest inputs, then continue lifecycle orchestration Stage15.6–15.8.

### 2026-12-14 — Native Hardened lifecycle scheduling gate integrated (Stage 15.5 partial)
- Wired the existing `candidate-lifecycle-plan.json` receipt into actual `.github/workflows/datascrip-candidate-inventory-hardened.yml`: immediately after `plan_candidate_matrix.py` and before artifact publication, a mandatory `VERIFY_ARCHIVED_LIFECYCLE_PLAN=true` invocation verifies the live Global manifest, candidate catalog, source SHA, selected IDs, run policy, reuse index SHA/provenance, decision coverage/counts and deterministic decision checksum. The native planner implements `verify_archived_lifecycle_plan()` (commits 703dd414233582639acf8c0fc1d96acaeb731d0c, 5ea780b01a9154b9284d9a66a72b17702ec83cbf, d8edeb2d0f07c5eb5e6c6041ac587ba2c50ad351, 272322bc597880854428b819b0de093de4e1e173, 1e8c61bb8f6aecb1f077800f166ce256c4c85f5a). No new standalone test files added.
- First focused CI [49310499342](https://github.com/ayabenz/nav2015-agent/actions/runs/49310499342) failed due to missing `PYTHONPATH=scripts/workflows` in newly added existing-planner test invocation; not an implementation failure. Fixed in commit 1d7f622795cda9dd50c688a6f7527cab98769e26.
- [Focused replay 49310677888](https://github.com/ayabenz/nav2015-agent/actions/runs/49310677888), job 151727075862 SUCCESS: 106 tests passed (18 existing native planner, 88 existing Stage15 checks), syntax compile passed. Immutable generation artifact 16762009654 ZIP SHA256 5f200426931513969767f379cfe731a9f865591b765a6ef22dc341dbb478f9b2 (34,670,191 bytes); receipt artifact 16763751151 ZIP SHA256 2a17d188a7eaf7318a2ed663ab03b3e754ae3de3f3ec4e463cec03b00cdd63f4 (2,810 bytes).
- IMPORTANT: focused replay does not execute the native full Hardened planner job end-to-end; integration is committed and existing tests pass, but Stage15.5 and Stage15 overall remain OPEN pending actual native execution, checkpoint/resume and selective/full equivalence. Automatic production rebuild remains disabled. Next action: execute native plan/zero-work path with production-compatible artifact inputs, then proceed with Stage15.6–15.8 lifecycle orchestration.

### 2026-12-14 — Persisted lifecycle plan stale-input and payload verification VERIFIED
- Added `verify_plan(plan, spec)` and `knowledge_lifecycle.py verify-plan --input ... --output ...`: recomputes the full candidate plan and source/input snapshot, rejects stale source/policy/catalog evidence, modified decisions and altered payload bytes before an archived plan may be trusted. Commits 5ef835855f7cdb8384bee8bae8ce9e3b4d592dee and a3a529100cf6b31c2c70d74d9592d15972825a17.
- [Focused replay 49308713941](https://github.com/ayabenz/nav2015-agent/actions/runs/49308713941), job 151720124130 SUCCESS: 88 tests passed (native contract 1, persisted plan 6, snapshot/input 17, malformed impact 11, aggregate guard 1, Extended SHA guard 1, concurrency 2, native shell 1, generation 25, dynamic/schema 23, real-source differential 5). Generation artifact 16763171707 ZIP SHA256 a544b12e15b364ca51cb98ecb69653a5e588a71ce5bc233ba5691b87c26d73ab, 34,670,191 bytes; receipt artifact 16763087191 ZIP SHA256 72d5a1613587095c0a9fbfc817fd3d72850fdee6a6a1b54cf4f3d1aa2db10daa, 2,810 bytes.
- This is an executable verification primitive, not yet wired as a mandatory native production planning gate. Stage15 OPEN: integrate planner/execution, native opt-in Hardened runtime, production-scale selective/full equivalence, authenticated remote MCP deployment/promotion/rollback and E2E. Automatic production rebuild remains disabled. Next action: wire persisted-plan verification into native candidate scheduling and test stale-plan denial end-to-end.

### 2026-12-14 — Input-bound lifecycle decision receipt VERIFIED
- `scripts/workflows/knowledge_lifecycle.py` now computes deterministic `input_snapshot_sha256` from previous candidate provenance, current catalog IDs, old/new source member digests, analyzer semantic fingerprint, run policy and graph-impact evidence; rejects malformed previous/source/policy inputs rather than producing ambiguous reuse plans. Preserves supported depth=0. Commits 396dcc5e06f5b4de0686a4f3fd9a2da24305cf43 and b68a9b4146b74a91f0a9f29bfeaff1314bb8956e, tests af1bbbd9841a9f4212ebfbae3b1266c222d64629.
- [Focused replay 49307981277](https://github.com/ayabenz/nav2015-agent/actions/runs/49307981277), job 151717509975 SUCCESS: 82 tests passed (1 native contract, 12 snapshot/input, 11 malformed impact, 1 aggregate gate, 1 SHA guard, 2 concurrency, 1 native shell, 25 generation, 23 schema/dynamic, 5 real-source differential). Generation artifact 16762777657 SHA256 77cb4ad21faf41fda8ee8328a3dcad3f9bafc0178d795aec1a36bcc0223eb80b (34,670,191 bytes); receipt 16761489653 SHA256 7718e196638806bc07e63d9c6208c0a5f160bb824cc0bc5921e737b073d9b0e7 (2,812 bytes).
- Remaining Stage 15 acceptance: integrate input-bound decisions into native production planner and checkpoint/resume, full-scale selective/full equivalence and measured reuse, native opt-in Hardened runtime, authenticated remote MCP deployment/promotion/rollback, end-to-end. Stage OPEN, automatic production rebuild disabled. Next action: wire input snapshot identity into persisted lifecycle plan and reject stale plan execution.

### 2026-12-14 — Fail-closed selective reuse planner malformed-impact hardening VERIFIED
- `candidate_plan` now permits graph-impact selective reuse only with an explicit `requires_full_analysis is False` and a list of nonempty string affected object IDs; missing/malformed impact falls back to rebuild, rather than accepting a string as iterable or throwing on malformed impact (commit 74b80452da26eb8f4698e314aafe76de4477bc3c). Eleven negative cases added (commit b6e2e8d377b5c2468c4179d49264a3157df4c702).
- [Focused replay 49305632149](https://github.com/ayabenz/nav2015-agent/actions/runs/49305632149), job 151709185154 SUCCESS: 70 tests passed (native contract 1, malformed-impact 11, native aggregate guard 1, Extended SHA guard 1, concurrent generation 2, native shell 1, generation 25, schema/dynamic 23, real-source selective/full 5). Generation artifact 16762046018 ZIP SHA256 a26782182961147d74bb6ce17d08724ef629a72647c682c029dd17ed293cab7e (34,670,191 bytes), receipt 16761696742 ZIP SHA256 98c34bcf4b1c72957754c905642f9edd71b8193caaae5a48e513e65236f3710a (2,811 bytes).
- Stage 15 OPEN: complete native opt-in staging runtime, full-scale selective/full equivalence, authenticated remote deployment, rollback and E2E acceptance. Automatic production rebuild remains disabled. Next action: integrate exact input-bound lifecycle planning and verify real production-scale reuse without unneeded 32-worker rebuild.

### 2026-12-14 — Hardened aggregate/staging fail-closed orchestration gate VERIFIED
- Fixed native `stage-knowledge` gate: `aggregate.result == 'success'` OR (`aggregate.result == 'skipped'` AND `zero_work_verified == 'true'`). Previously `zero_work_verified` alone allowed staging despite a failed aggregate. Fix commit e2a47989e090c0eb70fb2665a872cd6b1721ca46; focused regression commit 6975139a3123c6a94825028a76636306694cb771.
- [Focused replay 49304767514](https://github.com/ayabenz/nav2015-agent/actions/runs/49304767514), job 151706162687 SUCCESS: 59 passed (native contract 1, aggregate fail-closed gate 1, Extended SHA guard 1, concurrency 2, native shell 1, generation/attestation 25, schema/dynamic 23, real-source differential 5). Generation ZIP artifact 16761430788 SHA256 2a0fa124b7cb2bdf09e80e5d2b8c04cefbb6bf7a2042dcabf63b41314b1a6d33 (34,670,191 bytes); receipt 16760566274 SHA256 9e3a0fe9bf41bdc6d3830f361de81e56b3f52c597b7359a00e74350994194772 (2,810 bytes).
- Stage15 remains OPEN. Native opt-in Hardened runtime, real selective/full production-equivalent reuse, authenticated remote deployment and E2E still outstanding; automatic production rebuild disabled. Next action: integrate lifecycle planning/recovery and verify full-scale reuse without unnecessary full NAV/Hardened rebuild.

### 2026-12-14 — Extended Incremental provenance exact-commit guard VERIFIED
- Found missing exact commit SHA check in `.github/workflows/nav-extended-entrypoint-validation.yml` Incremental attestation: a successful run on the correct branch/workflow could satisfy an unrelated requested source SHA. Added `run.head_sha !== expectedSha` fail-closed condition (commit a34b0ebe0454ebab8927bc1c146ccbc002752d91) and focused YAML contract regression (e07803de11c10f0d6f97ae96c0d609f5fcdacb0b). This preserves analyzer/source fingerprints and leaves production automatic rebuild disabled.
- [Focused replay 49303751943](https://github.com/ayabenz/nav2015-agent/actions/runs/49303751943), job 151702594303 SUCCESS: 58 tests passed (native contract 1, exact-source guard 1, concurrency 2, native shell 1, generation/attestation 25, dynamic/schema 23, real-source differential 5). Generation artifact 16759279306 ZIP SHA256 06e54d56a54bfb79f2a32851c62ef3000acd22d6a660fc036d52e93c22eba09f (34,670,191 bytes); receipt 16761455244 ZIP SHA256 bb69cf8e78104e0c4ad110a3e3eeab2399636c08ebdfadfee93cf54d3d8b796c (2,811 bytes).
- Remaining Stage 15 acceptance: 15.5–15.8 automated lifecycle and selective/full production-equivalent reuse; native opt-in Hardened job runtime; authenticated remote deployment/promotion/rollback; E2E. Stage OPEN. Next: implement and validate orchestration rather than repeating isolated staging replay; production auto rebuild stays disabled.

### 2026-12-14 — Native Hardened immutable upload layout verified against actual store
- [Focused replay 49303041167](https://github.com/ayabenz/nav2015-agent/actions/runs/49303041167), job 151700136825 SUCCESS, 57 passed (1 native contract, 2 concurrency, 1 native shell/upload path, 25 generation/attestation, 23 fail-closed schema/dynamic, 5 real-source differential). The native shell integration test now asserts actual `GenerationStore` output contains `datascrip/generations/<id>/generation.json`, native upload path matches that directory and upload is fail-closed when missing (commit 65b49386b2ba6bc75de5ca16f559a89d332e20d3).
- Generation ZIP artifact 16760586257 SHA256 4665664dc0ac80288f54229360215c64792662e80e72c4ea7f055b84554affa7 (34,670,191 bytes); receipt artifact 16759808667 SHA256 059bf704db0537ec84b14bf92991f842f48504542e1edfbdf00816afc859a55f (2,810 bytes).
- Remaining: actual native Hardened opt-in runtime, 15.5-15.8 orchestration/UKR, 15.10 full-scale reuse proof, 15.11 authenticated remote deployment, 15.12 E2E. Stage15 OPEN, production auto rebuild disabled.

### 2026-12-14 — Concurrent generation reader isolation regression SUCCESS
- [Focused staging replay 49302215081](https://github.com/ayabenz/nav2015-agent/actions/runs/49302215081), job 151697209120 SUCCESS: 57 tests passed (1 native contract, 2 concurrent/corrupt generation, 1 native shell runtime, 25 generation/attestation, 23 schema/dynamic, 5 real-source differential). Concurrent pinned reader observed original immutable payload during promotion and rollback, and corrupt new generation was refused without changing active pointer. This is isolated in-process concurrency proof, not remote deployment or full native job.
- Generation artifact 16759573507 ZIP SHA256 a7c5d59fe6a44e0c5dfc2186f342fb2b70c25edf999dc876135b9032d992811c, 34,670,191 bytes; receipt artifact 16759993506 ZIP SHA256 5067dfeb50355993945a5f13b31bfbd942460165dfac7a1db049e3b3fc7e6c51, 2,811 bytes.
- Tests introduced by commit 8863f357343f7d80c7c685ed54c754f3f15da2c3, CI wired by 61ee087f4cb2efcf580cbfde04d7f8a9b1af56b2. Stage15 OPEN: 15.5-15.8, 15.10 full-scale reuse, 15.11 authenticated remote deployment, 15.12 E2E still pending. Automatic production rebuild disabled.

### 2026-12-14 — Fail-closed native staging MCP receipt integrity hardening
- Native Hardened `stage-knowledge` now requires receipt `status=passed`, `authenticated_mcp is True`, `integrity is True`, and exact `scope=local_authenticated_http_not_remote_deployment` **before** publishing generation; previous guard only checked status (commit `5b6a545615407615a1bff26c82fcd775f537eda2`). Runtime native-shell test now exercises 3 forged receipt variants (authentication false, integrity false, remote scope) and verifies unchanged active pointer (commit `cd8196f337f7c0682c8078cc57d776effb53ab88`).
- Request commit `b049f92737ba213bc99310683e088a193b4d9fb2` triggered [focused run 49301137676](https://github.com/ayabenz/nav2015-agent/actions/runs/49301137676), IN PROGRESS at checkpoint. No full NAV test or 32-worker Hardened rerun. Stage15 OPEN; production auto rebuild disabled.
- NEXT: inspect focused run, then continue actual selective planner/orchestration integration and authenticated remote deployment acceptance.

### 2026-12-14 — Native Hardened shell runtime acceptance (isolated) SUCCESS
- [Focused run 49300468410](https://github.com/ayabenz/nav2015-agent/actions/runs/49300468410), job 151691133808 SUCCESS: actual native Hardened `stage-knowledge` integrity and promotion-denial shell steps executed against a real synthetic immutable generation (1 passed, 14 deselected); native YAML contract (1 passed, 31 deselected); 25 generation/attestation, 23 dynamic/schema, 5 real-source differential. **55 tests passed total**. This validates native step scripts in isolation, not the full native job with 32-worker upstream.
- Immutable staging artifact 16759086854 SHA256 77436bd7c0afd10c0c25079e4ebbe98fb5a2e3a5f5804d724f4e137a7b790cf4 (34,670,191 bytes); receipt 16758956786 SHA256 18c9bf7844dcc5fbe8d95a2db7565f14e5cccdb6181f53549960d49ba6f8b347 (2,810 bytes).
- Prior focused run 49300311820 failed because isolated test cwd made relative PYTHONPATH invalid; fixed test path in commit 901436a6a6d38b5b2b254f411dbb67e4a8f13c63, verified by this successful run. Native full job, full-scale selective reuse, orchestration, authenticated remote deployment, and E2E still OPEN. Production rebuild disabled.

### 2026-12-14 — Native staging promotion guard focused CI SUCCESS
- [Replay 49299453576](https://github.com/ayabenz/nav2015-agent/actions/runs/49299453576) job 151687568157 SUCCESS: native workflow contract 1 passed, generation/attestation 25 passed, dynamic/schema fail-closed 23 passed, real-source selective/full 5 passed (54 passed total). Immutable generation artifact 16760110274 SHA256 176f2f85f51c33c117e6796a3c652da4d8bd983fb42cffeff994f6a8f41f5058 (34,670,191 bytes); receipt artifact 16759080528 SHA256 0dd5a2209c01e2d973afaf9b6c2b2dd2f8effbb4f07ed8bf0fabec007b85f76c (2,811 bytes).
- Native `stage-knowledge` now validates integrity, denies local-only promotion and uploads immutable generation with 90-day retention. Static workflow contract and standalone pinned-source staging are verified; **native job runtime acceptance still pending**. No 32-shard Hardened or full NAV rerun.
- NEXT: implement/verify automatic gated lifecycle dispatch and full-scale selective reuse equivalence; then native opt-in runtime, authenticated remote deployment/rollback, E2E failure recovery. Stage15 OPEN; production rebuild disabled.

### 2026-12-14 — Native Hardened staging now enforces promotion denial
- Native Hardened `stage-knowledge` job now explicitly tries `GenerationStore.promote` using its actual local authenticated MCP receipt and **requires rejection with unchanged active pointer before uploading immutable generation** (commit `7d1ac013ddc823bb3fcdebe081a8eb3ba630f316`). Test contract extended to assert rejection step and ordering (commit `f8b23d34cdd879fc3bc36d3beb303714c98ce55f`).
- Request commit `bde7724f2f6bf542f27a5d2e9f66e200f386e384` triggered [focused staging replay 49299453576](https://github.com/ayabenz/nav2015-agent/actions/runs/49299453576), QUEUED at checkpoint. The replay tests current native workflow contract before checking out pinned Hardened source and executes local staging negative checks; **native Hardened job itself still requires separate runtime acceptance**.
- NEXT: verify CI result and artifacts, then complete native runtime and 15.5-15.12 orchestration/remote deployment gates. Stage15 OPEN, production auto rebuild disabled.

### 2026-12-14 — Native Hardened contract retry SUCCESS
- [Staging replay 49298899478](https://github.com/ayabenz/nav2015-agent/actions/runs/49298899478) job 151685590187 SUCCESS after correcting historical checkout order. Test results: native staging workflow contract 1 passed (31 deselected), rollback/remote attestation 25 passed, fail-closed dynamic/schema 23 passed (8 deselected), real-source selective/full differential 5 passed (26 deselected). Total 54 passed. Corrupted copy rejected; local-only MCP promotion refused without changing active pointer.
- Immutable generation artifact 16759075056 ZIP SHA256 03da149051cd878e04f3766b0be630bd079412d523c0564ab7d8d7c735f4e903, size 34,670,191 bytes; receipt artifact 16756931808 ZIP SHA256 18ba0462b914de12e52c0a57244b175bb574cf03ebbeafdebd248baeb6a8eb75, size 2,810 bytes. Historical Hardened run inputs pinned; native Hardened stage job itself has **not** run with the new artifact upload.
- NEXT: native stage-knowledge runtime validation with compatible inputs or focused non-worker path, followed by orchestration/UKR/remote attestation acceptance. Stage15 OPEN; automatic production rebuild disabled.

### 2026-12-14 — Native Hardened staging contract targeted CI
- Added `test_native_hardened_staging_publishes_verified_immutable_generation` in commit `3973988bb2a1aa34665570057736a3f4b37e9f16`, asserting the native opt-in stage includes `GenerationStore.validate`, unchanged active pointer, immutable artifact retention 90 days, and finalize dependency. Focused replay workflow includes it as a separate test step (commit `6145c98ca04530c69de08ed08a0b03c7a1025e0a`).
- Request commit `a824c0eb75362438480ba59a1cdc9c43d6510ffc` triggered [run 49298565262](https://github.com/ayabenz/nav2015-agent/actions/runs/49298565262), IN PROGRESS at checkpoint. This is static native workflow contract validation plus real-source staging replay, **not native Hardened stage job execution**.
- NEXT: inspect CI result and fix any contract mismatch. Native opt-in Hardened job still needs actual run evidence, and full-scale reuse/E2E orchestration acceptance remains open. Production rebuild disabled.

### 2026-12-14 — Dynamic/schema fail-closed SUCCESS; native Hardened staging artifact gate added
- [Staging replay 49297917805](https://github.com/ayabenz/nav2015-agent/actions/runs/49297917805) job 151682149321 SUCCESS: 25 generation/attestation tests, 23 fail-closed dynamic/schema/compatibility tests (8 deselected), and 5 real-source selective/full differential tests (26 deselected). Corrupt-copy and local-only promotion negative checks passed. Immutable generation artifact 16757785215 ZIP SHA256 14077f534a33950e04703b781b379c4e45282b24d75d46214d97997a895ee99b, receipt artifact 16757835171 ZIP SHA256 9dea775615786eb18f036d50126b86bba4d60a6135847cbf0304a2c953e6debd.
- Native Hardened `stage-knowledge` previously uploaded only a receipt; commit `8ccd6d8e93d2d64711c18dbf16aa3e84ef1aa73b` adds `GenerationStore.validate`, explicit active-pointer unchanged assertion, and immutable staged generation artifact upload with 90-day retention. This path is opt-in and **not yet exercised in a native Hardened CI run**; previous standalone staging replay validated equivalent generation packaging. No 32-worker rerun initiated.
- NEXT: verify native workflow YAML and execute opt-in staging only when reusable pinned Hardened inputs exist; finish orchestration, production remote attestation and E2E acceptance. Stage15 OPEN, auto production rebuild disabled.

### 2026-12-14 — Stage 15 dynamic/schema fail-closed regression queued
- Existing source/analyzer/addition/deletion/corruption selective/full fixture differential [run 49297279927](https://github.com/ayabenz/nav2015-agent/actions/runs/49297279927) SUCCESS, 5 passed and 25 rollback/attestation tests passed. Generation `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd` preserved.
- Added targeted dynamic-dependency coverage, incomplete frontier, source resolution, unsupported dependency schema, missing/malformed proof, and valid unrelated reuse checks to staging workflow commit `c12782b1d33d43a75730c856db5716b19a902e43`. Request commit `3968ece84ef7d344580ca278bf628b15f4908c71` triggered [run 49297917805](https://github.com/ayabenz/nav2015-agent/actions/runs/49297917805), QUEUED at checkpoint. No full NAV or Hardened rebuild.
- NEXT: inspect focused fail-closed test counts, source differential and artifact receipts; then investigate full-scale compatible reuse and orchestration E2E. Stage15 OPEN; production auto rebuild disabled.

### 2026-12-14 — Real-source selective/full differential and staged generation verified
- [Staging replay 49297279927](https://github.com/ayabenz/nav2015-agent/actions/runs/49297279927) job 151679930952 SUCCESS: `25 passed in 0.16s` generation/remote-attestation focused tests; `5 passed, 26 deselected in 1.03s` real-source differential parametrized source, analyzer, corruption, addition, deletion. This proves selective/full trace equality for the representative 2-codeunit fixture; **not** equivalence for all 2,355 Hardened candidates or dynamic/schema cases.
- Local authenticated MCP reconciliation status passed, immutable generation `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd`; corrupted copy rejected and local-only production promotion refused. Generation artifact 16754738072 SHA256 7640c9d9e6d0b0b7e0a30d5fd8fbdfa3ffffd4976a9f77aa520c3389f56da02b (34,670,191 bytes). Receipt artifact 16757055043 SHA256 444e0b096ca7310acafcf000331ffd09789afccf05fbd72d96075375db07df3c.
- Remaining acceptance: 15.5 Hardened integrated selective candidate reuse proven on compatible real snapshot, 15.6 orchestration and no-op, 15.7/15.8 lineage and UKR completeness, 15.9 mixed-generation reader concurrency, 15.10 dynamic/schema and measured reuse, 15.11 authenticated remote deployment + rollback, 15.12 end-to-end recovery and docs. Do not mark Stage 15 accepted; production rebuild remains disabled.
- NEXT: run targeted dynamic/schema and mixed-generation read regressions, inspect acceptance ledger and harden orchestration; avoid unnecessary full NAV/Hardened reruns.

### 2026-12-14 — Focused rollback/attestation SUCCESS; real-source differential submitted
- [Staging replay 49296845520](https://github.com/ayabenz/nav2015-agent/actions/runs/49296845520) job 151678393122 SUCCESS: `25 passed in 0.17s` for `tests/test_knowledge_generation.py` and `tests/test_verify_remote_generation.py`; corruption rejection and local-only promotion rejection both logged; generation `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd` passed. Generation artifact 16756142015 SHA256 4d32948f0ae118405f89f77ccae16b36ddfaac77ed1141b85087b586352924be; receipt 16754602879 SHA256 b392b4203455d30ae898888c1f3214f065e3177783f2a0c10ce9ab91307d91ab.
- Added real-source selective/full differential in staging workflow commit `8d422d7b64e5bd4588da29d0c41ac15bd56b9a66`, using pinned source ZIP before focused pytest. Test parametrizes source changes, analyzer changes, corruption, candidate addition, deletion; compares actual selective and full trace outputs, and asserts reuse/fallback counts. Trigger commit `6446ea67c93b580bcbf3831db181fe736f242485`. Run not yet confirmed at checkpoint. No full NAV suite or 32-shard Hardened rerun.
- NEXT: inspect differential CI, fix if failed, verify artifact generation and receipt, then broader Stage15 15.5-15.12 acceptance, remote attestation gated. Stage15 OPEN.

### 2026-12-14 — Local-only promotion guard verified; focused rollback and attestation tests queued
- [Staging replay 49296523363](https://github.com/ayabenz/nav2015-agent/actions/runs/49296523363) job 151677284835 SUCCESS. Actual logs: `Corrupted copy rejected; original generation integrity preserved` and `Local MCP receipt rejected for production promotion; active pointer unchanged`. Local authenticated MCP generation `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd` status passed. Generation ZIP artifact 16754219981 SHA256 28ab1800f49d3bad5f55c08279ab5e1c99a1558ff95b2b8205e8c82485d6a7d2; receipt 16756620030 SHA256 3ed110addcef4617d95676883e01327dd69e65331d405b82d1db889afb9ba500.
- Added focused `pytest -q tests/test_knowledge_generation.py tests/test_verify_remote_generation.py` in staging workflow commit `14eafe7e6736dd7464c591c4e0ff98bc76f4f28a`; pinned request commit `e66af222ffe239697c1f4415dab52e5528f96005` queued [run 49296845520](https://github.com/ayabenz/nav2015-agent/actions/runs/49296845520). This checks rollback/stale writer and remote attestation contracts without running the expensive full suite or Hardened workers.
- NEXT: inspect focused test results and artifact receipts, then same-snapshot selective/full equivalence and E2E failure/recovery. No remote production deployment or auto rebuild. Stage15 OPEN.

### 2026-12-14 — Immutable corruption rejection verified; local-only promotion rejection submitted
- Pinned replay [49294547952](https://github.com/ayabenz/nav2015-agent/actions/runs/49294547952) job 151670376223 SUCCESS. Actual job log: `Corrupted copy rejected; original generation integrity preserved`; local MCP generation `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd` status passed. Immutable generation artifact 16754671937 SHA256 ad77717b5677815bb50a8a7426dd2bd0ce58cc96dcb812a8a894d7db5fdc67a2; receipt artifact 16753929683 SHA256 a4fd6d6b1c429245a3aba100d1f3d6324398ccfac6ce68b37953a1f3e16013c1.
- Added real-staged-generation negative promotion gate commit `b04e31f61ed2ae2c1c247a76a57f35c45806069b`: local authenticated MCP receipt has scope `local_authenticated_http_not_remote_deployment`, must be rejected by GenerationStore.promote, active pointer must remain unchanged. Request commit `134c8052ab3bd252a06675540d94a4aa2a5a9684` triggered [run 49296523363](https://github.com/ayabenz/nav2015-agent/actions/runs/49296523363), IN_PROGRESS at checkpoint. Do not claim negative promotion test passed until logs verified.
- NEXT: inspect job result and negative-promotion log; validate remote authenticated attestation requirements, same-snapshot selective/full equivalence, rollback and failure recovery. Stage15 OPEN; production rebuild disabled.

### 2026-12-14 — Stage 15 fail-closed immutable corruption regression submitted
- Added isolated negative-path test to staging replay workflow commit `47fac7b5670a3df3307943706ce92fa7b206b4c8`: copy verified generation into temporary store, mutate one payload, require GenerationStore.validate to reject checksum mismatch, then revalidate original immutable generation. Does not modify published generation, rebuild Hardened workers or deploy.
- Pinned replay request commit `536e94cc208c641bf7e00bd6ca8b51556582c8d9` triggered [run 49294547952](https://github.com/ayabenz/nav2015-agent/actions/runs/49294547952), job 151670376223 IN_PROGRESS at checkpoint. NEXT inspect negative test actual outcome and artifact digests; fix if failure, rerun only focused staging replay.
- Existing successful immutable replay 49294002022 artifact 16754227124 remains authoritative until new replay verified. Stage15 OPEN; remote production auto rebuild disabled.

### 2026-12-14 — Immutable Stage 15 replay generation independently validated and published
- [Staging replay run 49294002022](https://github.com/ayabenz/nav2015-agent/actions/runs/49294002022) job 151668479218 SUCCESS. Local authenticated MCP generation receipt `status=passed`; GenerationStore validated immutable manifest and payload. Generation ID `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd` matches earlier successful replay 49285480734.
- Generation ZIP artifact [16754227124](https://github.com/ayabenz/nav2015-agent/actions/runs/49294002022/artifacts/16754227124), SHA256 `d31f086818beef623056100d6234dd0a8c1f139ee95fc7a12f4e537e28b616e7`, 34,670,191 bytes, unexpired. Receipt ZIP artifact [16754082323](https://github.com/ayabenz/nav2015-agent/actions/runs/49294002022/artifacts/16754082323), SHA256 `04593c7c0ccebcf7455ab4203db347ebb37ccb45127b085beab143a12dbdd3b6`, unexpired. Source Hardened 49279255332; no worker rebuild for replay.
- **15.9 immutable staging demonstrated**, but Stage 15 remains OPEN: no proof of selective/full equivalence for the exact current snapshot and all required perturbations; no remote authenticated deployment, promotion, rollback or complete trigger/recovery acceptance. Do not mark 15.9 fully accepted without mixed-generation read and failure-path evidence. Production auto rebuild remains disabled.
- NEXT: verify exact generation manifest against same-source full rebuild, negative-path replay (tampered artifact, missing/expired index, source SHA mismatch), and remote attestation/rollback only after authorization.

### 2026-12-14 — Stage 15 staging replay SUCCESS; immutable payload publication follow-up
- Standalone pinned replay [49285480734](https://github.com/ayabenz/nav2015-agent/actions/runs/49285480734) job 151638905925 SUCCESS. Actual log: authenticated Hardened 49279255332 and both ZIP digests; restored graph, reconciled all 8 business process groups; local authenticated MCP receipt status passed; generation `6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd`. Receipt artifact 16748768881 SHA256 ec421a4cc6ac76b19cd9acad83cc3c5ef5f34485c54557c78b3c252d65a53927.
- Initial replay uploaded receipt only, not immutable generation payload. Fixed workflow commit `615cef15f88e0485ebd59d02144373f4e7b773a9`: validate receipt + GenerationStore manifest/payload, publish generation artifact with 90-day retention; pinned request rerun commit `83c4b41f053575314482a44bb876a8b4ae4b765f`. GitHub run ID not yet indexed at checkpoint. Do not claim immutable generation upload until successful run/artifact verified.
- NEXT: inspect rerun, artifact SHA256 and generation manifest integrity; compare selective/full equivalence under same source identity; test rollback/recovery and remote attestation only with proper authorization. No Hardened worker rerun, no production deployment. Stage15 OPEN, auto production rebuild disabled.

### 2026-12-14 — Standalone immutable knowledge staging replay submitted
- Added `.github/workflows/stage15-staging-replay.yml` commit `263e19a1929ea8d71a0832281a0db8360f00040f`, and pinned request `.github/stage15-staging-replay-request.json` commit `cf206b1ac3efef73feb011e691609a6d275c3fc7`. This does not trigger Hardened worker rebuild or production deployment.
- Workflow [49285480734](https://github.com/ayabenz/nav2015-agent/actions/runs/49285480734) job 151638905925 IN_PROGRESS at last inspection. It authenticates completed Hardened 49279255332 (head 1133b299e86e06199fbd4789e1e595fa6f6e243b), exact aggregate ZIP sha256 162e71862addd26e1a94cee2abad896e71a547aacba53bbcd0277261e0540f70 and analysis indexes ZIP sha256 789d981963641f68b905930e4b330e707072478af411a20036c75d6299b04886, then restores source from 0557c3790ffdad8ecd60eef57d9ca4c166b2d09d, validates graph, reconciles and probes local authenticated MCP. Artifact digest checks are performed before downloading.
- Not yet proven: workflow success, source commit compatibility, staging receipt, generation integrity, selective/full equivalence, authenticated remote deployment and rollback. No promotion authorized. NEXT: inspect job 151638905925 and logs; diagnose failures, fix focused issue and rerun only staging replay; validate generated receipt and compare against exact full-build provenance.
- Stage 15 OPEN, automatic production rebuild disabled.

### 2026-12-14 — NAV pipeline full upstream + Hardened end-to-end VERIFIED; Stage 15 remains OPEN
- Explicit operator request on datascrip (source commit `0557c3790ffdad8ecd60eef57d9ca4c166b2d09d`) passed NAV Agent Tests run [49278012741](https://github.com/ayabenz/nav2015-agent/actions/runs/49278012741): 1250 passed, 1 skipped, 6931 subtests passed. Gated dispatch confirmed in actual job log.
- Upstream chain all SUCCESS on pinned source commit: Source Object Cache [49278687551](https://github.com/ayabenz/nav2015-agent/actions/runs/49278687551), Incremental Analysis [49278762607](https://github.com/ayabenz/nav2015-agent/actions/runs/49278762607), Extended Validation [49278918571](https://github.com/ayabenz/nav2015-agent/actions/runs/49278918571), Global Analysis [49279130547](https://github.com/ayabenz/nav2015-agent/actions/runs/49279130547). Global artifact ID `16748666136`, fingerprint `2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6`, ZIP digest `d05965d48373677541b57c595c450f0d66015e8afb3559290204a96a5ab16c29`, unexpired.
- Hardened Candidate Inventory [49279255332](https://github.com/ayabenz/nav2015-agent/actions/runs/49279255332) completed SUCCESS on commit `1133b299e86e06199fbd4789e1e595fa6f6e243b`; GitHub jobs API confirmed 38 jobs: 36 SUCCESS including 32 worker shards, aggregate and finalizer; report-failure and stage-knowledge SKIPPED. Aggregate snapshot artifact ID `16748639360`, ZIP digest `162e71862addd26e1a94cee2abad896e71a547aacba53bbcd0277261e0540f70`. Inventory publication pushed commit `9a13b7b00b899f2834b4705902c05cbd6f0e2a4e`.
- This is verified upstream/Hardened execution, **not Stage 15 acceptance**: stage-knowledge was skipped because opt-in `stage_knowledge_generation` was false. Existing independently validated immutable generation artifact `16735877154` does not prove equivalence with this newer Hardened snapshot. Do not rerun all 32 shards just to enable staging; first implement/validate safe immutable staging from exact existing aggregate artifact, with provenance/fingerprint checks. Remote authenticated generation, promotion and rollback remain unverified. Automatic production rebuild stays disabled.
- NEXT: validate exact aggregate snapshot and dependency-index compatibility for standalone stage-knowledge replay, perform selective/full equivalence for the same snapshot, then gated remote attestation and rollback verification. No production promotion without explicit authorization.

### 2026-12-14 — Stage 15.5 focused CI VERIFIED; acceptance still gated
- Corrected GitHub Actions query: `fetch_commit_workflow_runs` defaults to `pull_request`, while validation is triggered by `push`. Explicit `event=push` finds successful runs `49265627379` (commit `0372741`) and `49266768300` (commit `a92162a`). Links: https://github.com/ayabenz/nav2015-agent/actions/runs/49265627379 and https://github.com/ayabenz/nav2015-agent/actions/runs/49266768300.
- Inspected run `49266768300` job `151574415351`: real-source selective/full differential **1 passed**; focused lifecycle/differential contracts **288 passed, 1 deselected**; historical integrity and orchestration guard steps succeeded. Full integration regression correctly **skipped**. Validation artifact ID `16739559943`, SHA256 `af2cb595b95d896bd335d030907da2c0fb48be0fb043b1bfae30c376948d7433`, available from run artifact page.
- Stage 15.5 planner receipt and existing focused contracts verified in CI; **do not claim actual full Hardened execution/production acceptance from focused tests alone**. Next: review exact remaining 15.5 acceptance, run targeted Hardened only if justified and feasible; preserve production rebuild disabled. Earlier claims of missing CI runs were caused by wrong API event filter, not GitHub failing to trigger.

### Stage 15.5 focused batch — 2026-12-14
- Reviewed `datascrip-candidate-inventory-hardened.yml`, `plan_candidate_matrix.py`, `download_reusable_zips.py`, and existing `tests/test_plan_candidate_matrix.py` (18 tests, including mixed reuse/rebuild, zero work, malformed checkpoints, depth extension/resume, source compatibility, and sharding).
- Existing Hardened prepare step calls planner and archives `candidate-lifecycle-plan.json`; workers and aggregator already consume validated artifact indexes. Avoided new orchestration/test framework.
- Code commits `1050174a7fff69d1296c61669502a24e70fd2a99`, `de0c5f054a29b4c7334cde34035b3614e82b9928`: additive auditable immutable planner input snapshot. Focused existing-test assertion commit `f5bb20735b8cb8757e4c567adb292410e7e939ae` checks digest, source, catalog and selected IDs.
- No full Hardened rebuild, Docker or Railway run. Commit-specific GitHub Actions runs not visible through the connector at inspection; tests are NOT claimed passed. 15.5 OPEN pending focused CI and verification of actual resume/fallback behavior. No automatic production rebuild.

## Stage 15.5 — Hardened planning input receipt (2026-12-14)
- Scope restricted to Stage 15.5 per execution plan. Existing `plan_candidate_matrix.py` already selects verified reusable artifacts, rebuilds unproved candidates, schedules trace-budget extensions and writes a candidate lifecycle receipt; existing Hardened workflow archives that receipt and preserves immutable artifact identities.
- Commits `1050174a7fff69d1296c61669502a24e70fd2a99` and `de0c5f054a29b4c7334cde34035b3614e82b9928` add `input_snapshot_sha256` and auditable `input_snapshot` to that existing receipt (Global Analysis manifest and catalog hashes, source SHA, selected IDs, policy, skip flag, validated reuse-index digest). This is an additive planning receipt; **it does not by itself enforce checkpoint resume compatibility**.
- No Docker/Railway/deployment/full Hardened run was dispatched for this batch. No new test suite added. At inspection, commit-specific workflow runs had not appeared; **15.5 remains NOT ACCEPTED**. Next: verify existing focused lifecycle CI for the changed planner, then inspect exact checkpoint resume/fallback behavior and close only proven gaps. Do not claim Stage 15.5 completion from receipt changes alone.

## README documentation checkpoint — 2026-12-13

User-guide refresh complete and locally validated: all 31 MCP tools, CLI setup/examples, glossary, evidence boundaries, current Stage14 summary, workflow/cache operations and troubleshooting. Local links and 26 single-line PowerShell blocks validated; CLI help checks and whitespace check passed. Documentation-only change; no pipeline dispatched. Existing Stage14 acceptance and runtime-deferred limits below remain unchanged. Commit: resolve with `git log -1 -- README.md`. No remaining action for this README request.

---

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

## Current checkpoint — ordered audit remediation accepted (2026-12-12)

All five authorized Stage13 follow-ups are verified within their bounded scope. Tested implementation `8549cc99645fd3463d910873621e685deec6063f`; [CI 49002532263](https://github.com/ayabenz/nav2015-agent/actions/runs/49002532263) **SUCCESS**: 73 orchestrator + 98 reader + 5 original-source/graph + 58 incremental + 15 MCP = **249 passed**. Benchmark, fingerprint preservation, inventory identity and MCP registration steps succeeded.

Canonical consolidation/manifest, structural phase classification, four bounded source paths, and controlled incremental/full equivalence are complete. [Detailed acceptance](reports/datascrip/business_process/STAGE13_ORDERED_REMEDIATION.md). Nine canonical report/narrative blobs match; source ZIP, graph, analyzer and 785-candidate outputs are unchanged. No wider selective reuse was enabled.

This completes the ordered audit follow-up, not the whole Nav2015 project. Remaining limits: broader candidate/branch/dynamic-dispatch coverage, semantic contradiction detection, exhaustive equivalence, optional independent deployment/HTTP evidence and matching authorized NAV runtime validation. Do not repeat the completed Stage13 batch or run full inventory solely for these documentation/retrieval changes. Next broader work is an explicit coverage-gap inventory for unresolved/dynamic paths before expanding reuse; runtime remains deferred.

Earlier checkpoint sections below are historical.

---

# Execution Status — Nav2015

Updated: 2026-12-12. Branch: datascrip.

Overall project: **IN PROGRESS**. Bounded RBP/MCP acceptance is complete with explicit scope limits. All 12 stage records have been audited; this is not 100% project or business-process coverage.

## Authoritative audit

[RBP end-to-end audit](reports/datascrip/business_process/RBP_END_TO_END_AUDIT_20261212.md) reconciles the original plan, later scope decisions, current code/artifacts and selected CI evidence.

- Stages 1–9: accepted within documented static/CI scope.
- Stage 10: recorded client-level integration accepted; 10.12 locally verified. Independent raw HTTP/build identity and precise client timing remain unverified. Organic positive tracing is N/A for zero eligible gaps.
- Stage 11: 7/7 static scope accepted; 11.8 NAV runtime deferred and not run.
- Stage 12: 8/8 bounded Feedback source/MCP scope accepted.
- Eight canonical report blobs plus one narrative match the manifest (9/9). Persisted candidate count remains 785/785; this is not exhaustive business-process coverage.

## Validation evidence

Latest implementation snapshot f53d5fcbd8eb470e9bd4d61c168bd736db6ed2d8: [48994027951](https://github.com/ayabenz/nav2015-agent/actions/runs/48994027951), 72 orchestrator + 94 reader + 15 MCP tests passed. [48992410485](https://github.com/ayabenz/nav2015-agent/actions/runs/48992410485): 14 Feedback source tests passed. Subsequent pre-audit changes are tracking/docs only. Audit reused valid results; no full pipeline or new test run.

## Next work

1. Consolidate superseded assertions inside retrieval-visible canonical reports/narrative, update manifest and validate focused reader/citation/MCP behavior.
2. Separate structural/history sections from executable phases; keep semantic and graph coverage limits explicit.
3. Extend remaining Sales Return undo, Purchase receipt INSERT, P2B ledger and custom WMS paths; reconcile broader MASTER_PLAN incremental-equivalence and inventory quality work.
4. Obtain independent production attestation only if required beyond accepted client-level scope. NAV/SQL runtime tests remain externally gated.

Keep runtime_verified=false and complete_process_coverage=false. The full project completion percentage is intentionally unspecified.

## Stage 13.3 — report section classification (2026-12-12)

- Prior consolidation CI 49001189816 on dba21c428727205513d22793fae3fb2600f2b058 succeeded: 72 orchestrator + 95 reader + 15 MCP tests.
- Structural, historical and explicit disclaimer sections retain original report citations but no longer inflate process phase/gap/claim counts. Unknown prose remains counted; classification is not execution proof.
- Focused local suite: 145 passed. Real local MCP suite: 15 passed. Remote CI pending for this batch.
- Next: verify CI, then bounded Sales Return undo receipt, Purchase receipt INSERT, P2B ledger handoff and custom WMS source paths; then controlled incremental/full equivalence. Runtime remains unverified.

## Stage 13.4 — four bounded source paths (2026-12-12)

- Stage13.3 CI 49001723579 on 279b83e6c6e87e1f1c5ace58dd9d939576cf4cf4 succeeded; structural context is excluded from phase/gap/claim counts, with original report citations retained.
- Added original-ZIP and pinned-graph contracts for Sales Return undo receipt, WITH-scoped warehouse receipt INSERT, P2B manual journal/ownership handoffs, and custom WMS persistent ownership writes. Missing exact Page6661 graph edge is explicitly retained as a graph limitation.
- New source assertion exposed legacy Purchase callsite anchors pointing at continuation lines: corrected 1210/1285 to 1209/1284 after reading original source. Initial suite 149 passed/1 failed; corrected source+reader suite 77 passed; MCP 15 passed. Orchestrator 73 passed before the isolated anchor correction.
- Updated four canonical reports and all affected manifest blob hashes; no source ZIP, analyzer, or inventory outputs changed. Remote batch CI pending.
- Next: verify this CI, then controlled incremental/full equivalence. Runtime remains unverified.

## Stage 13.5 — controlled incremental/full differential proof (2026-12-12)

- Four bounded source paths accepted after CI 49002148482 on 09ce0665ae113f2d0ca1537f9a7c34b19edbceda succeeded.
- Added real parser → generated dependency graph → old/new impact planner → selective trace/reuse versus fresh full trace tests for leaf body edit, unrelated edit, edge retarget, object addition, object deletion. Compare procedures, CALL edges, business flow, process summary, table dependencies and unresolved/truncation diagnostics. Require real reused outputs and observable changed outputs.
- Added original Datascrip per-object parser equivalence for disposable copies of Codeunit50000, Codeunit50002 and Page130; only changed Codeunit50002 reparses, two unchanged files reuse; incremental inventory equals fresh full inventory. Original ZIP remains untouched.
- Local incremental regression suite 57 passed before the extra real-export case; final differential suite 6 passed. CI now includes the complete 58-test incremental suite before MCP.
- Existing incomplete-coverage, parser/schema mismatch and source-member addition/deletion fail-closed rules are unchanged. No wider selective reuse enabled; no full 785-candidate rerun. Remote CI pending.

Final canonical sweep also removed obsolete Purchase Open/active/INSERT-gap prose and linked Warehouse custom validation to accepted evidence. Updated manifest and regression: 78 source/reader tests passed. Final incremental suite: 58 passed.


## Stage 15 planning — 2026-12-13

P0 planned, 0/12 accepted. User prioritized selective candidate rebuild and verified cross-fingerprint reuse as mandatory gates for automatic end-to-end knowledge base rebuild. See EXECUTION_PLAN.md Stage 15. Existing Stage14 acceptance remains unchanged; no implementation, workflow dispatch or fingerprint change performed by this planning update. Next: 15.1 audit existing fingerprint and reuse contracts.


### Stage 15 migration guardrail — 2026-12-13

User-approved mandatory P0 Fingerprint Preservation & Backward-Compatible Migration gate added to existing 12 steps. Baseline capture, legacy provenance, historical candidate compatibility audit, additive identities, unexpected-drift dispatch block, isolated validation, rollback and delayed automatic production activation are required. Planning only; no implementation or rebuild dispatched. See EXECUTION_PLAN.md.


### Stage 15 lean scope decision — 2026-12-13

User requested essential improvements only, avoiding overengineering. Mandatory lean guardrails integrated into existing 12 steps; reuse existing manifests, planner, Hardened and GitHub Actions. Dry run, idempotent recovery, concurrency safety, differential/integrity gates and minimal receipts required. Dedicated CAS migration, separate graph service, adaptive sharding, custom dashboard, automatic GC and advanced cost optimization deferred pending measured need. Planning only; see EXECUTION_PLAN.md. Stage15 remains 0/12.


## Stage 15 integrated CI follow-up — 2026-12-13

Integrated lifecycle CI 49018651660 on 9dbc655 SUCCESS: 107 focused, 1111 full passed, 1 skipped, 6931 subtests; 785 historical digests and fingerprint preservation passed; staged generation 58b23df009b98d5988291d8138ff99b2981e041cda9f2db58507c6d106df3d78 consumed. Recursive CI 49018651674 failed only on missing Stage14 receipt in sparse checkout (135+41+934 passed). Fixed sparse checkout in both recursive and NAV Agent Tests workflows (f90fc7b, d62d0ab), without weakening tests. Replacement recursive run 49020239005 in progress at inspection. Stage15 remains 4/12; 15.2–15.4 now independently corroborated; 15.5 integration acceptance and production triggers remain gated.


## Stage 15 dispatch safety follow-up — 2026-12-13

Replacement recursive CI 49020239005 SUCCESS (135+41+935 = 1111 passed, 1 skipped, 6931 subtests). Audit found legacy NAV Agent Tests automatic push dispatch could bypass the disabled Stage15 policy. Added explicit fail-closed production push hold (8f6fba9), regression assertion (2fc1e9c), and sparse policy checkout (fdd2609). Explicit manual recovery path retained. New CI pending; this is a temporary safety hold, not completed trigger integration. Stage15 remains 4/12; Hardened downstream publication and automatic orchestration acceptance open.


## Stage 15 stale publication guard — 2026-12-13

Stage15 Hardened publication audit: rebase success did not prove pinned input compatibility. Added conservative ancestry and tree-diff guard before every publication rebase/push (2e0985d); only explicit planning/checkpoint documentation paths may differ. Other changes block publication pending a fresh compatible run. Added structural regression assertion (e5efa96); CI pending. Existing manual recovery retained; no production run dispatched. Stage15 remains 4/12. Downstream staging publication and full orchestration acceptance still open.


## Stage 15 conditional publication — 2026-12-13

User-approved fingerprint-aware Hardened publication: direct push when pinned snapshot equals remote; conditional rebase only for proven documentation-only tree differences and only when remote is not already ancestor of HEAD. All other changes fail closed pending replanning. No force push. Implementation ab67b58, structural regression ae509d3; CI pending. Granular cross-snapshot compatibility and automatic replanning remain open; no production rebuild dispatched.


## Stage 15 aggregate retention — 2026-12-13

User approved completing existing Stage15 scope without new infrastructure. Hardened now uploads aggregate manifest, reports, summary/cache and digest receipt before guarded publication (21f36b7); artifact name binds run and attempt, retention 14 days. Structural regression ae6c597. This preserves outputs on stale publication failure, not automatic cross-run reuse proof. CI pending; automatic replanning, downstream generation publication and remote acceptance remain open. No production rebuild dispatched.


## Stage 15 publication regression follow-up — 2026-12-13

CI 49021014223 and 49021023851 succeeded. Later lifecycle runs 49022282287 and 49022516044 failed on obsolete unconditional rebase string assertion only (latest 1114 passed, 1 failed, 1 skipped, 6931 subtests). Updated contract to require pinned remote SHA, ancestry, tree comparison, conditional rebase and no force push (ffac6d8). Added lifecycle CI path triggers for Hardened and fingerprint contract changes (04f35ec). Replacement CI pending. Stage15 remains 4/12; production automation disabled.


## Stage 15 downstream staging — 2026-12-13

Lifecycle CI 49023445358 SUCCESS: 111 focused, 1115 full passed, 1 skipped, 6931 subtests; baseline identities and historical integrity preserved, real-source staging passed. Added opt-in Hardened stage-knowledge job (f77d3b5) for complete aggregate or verified zero-work, pinned checkout and aggregate restore, BPR reconciliation/search refresh/local authenticated generation verification, receipt upload; no promotion or deployment. Structural test 72f8b6c pending CI. Changed-source graph compatibility and actual workflow execution remain unproved; automatic production remains disabled. Stage15 4/12.


## Stage 15 graph restoration validation — 2026-12-13

CI 49023963040 passed (112 focused, 1116 full, 1 skipped, 6931 subtests). Graph restoration ae93be6/b9a8f30 now verifies pinned source/analyzer, checksum, SQLite integrity and schema before staging. Five regression cases added 8ac07c7; lifecycle CI now triggers on restore script and exercises --reconcile (43390bb). Actual Hardened graph bundle and zero-work paths remain unproved. No production dispatch; Stage15 remains 4/12.


## Stage 15 consolidated validation — 2026-12-13

CI 49026162736 passed: 117 focused, 1121 full, 1 skipped, 6931 subtests; graph restoration tests and reconciliation passed. User requested one workflow where possible. Existing Knowledge Lifecycle Validation now additionally exercises historical real-source graph fixture restoration and uploads scoped receipt (6f7c254). Fixture is not actual producer attestation; actual Hardened bundle, zero-work, cross-run reuse, orchestration and remote acceptance remain open. Production disabled; 4/12.


## Stage 15 orchestration and checkpoint — 2026-12-13

Consolidated graph fixture CI 49026732099 and pinned orchestration no-op CI 49027187914 passed. Added checkpoint recovery validation against actual staged receipts in same workflow (7535896), exact snapshot rejection, bounded transient retries and semantic failure stop. This is isolated recovery, not actual cross-run resume. Step 15.6 in progress; 4/12 accepted. Actual Hardened bundle/zero-work, cross-run replanning and production dispatch/promotion remain open.


## Stage 15.5 candidate reuse contract CI — 2026-12-13

Knowledge Lifecycle Validation run 49104692766 SUCCESS at commit 7a9a41a: 1139 full tests passed, 1 skipped, 6931 subtests; historical 785-candidate audit passed, isolated checkpoint recovery and local staging checks passed. Candidate reuse index now checks identity, GitHub artifact IDs, ZIP checksum, cross-revision source/semantic proof, and exact agreement between verified ID list and index (through 8be7759). Planner and checkpoint fixture regressions corrected (122a0af, b4be640); CI triggers and focused coverage expanded (318ab17, c9c96e6, a2d6b50, 7a9a41a). These are isolated validation results, NOT a real Hardened selective/full rebuild equivalence or cross-run resume acceptance. Stage 15.5 remains OPEN; no automatic production dispatch, deployment or promotion.


## Stage 15.5 dependency proof binding — 2026-12-13

Knowledge Lifecycle Validation #49105435540 SUCCESS: 175 focused, 1141 full tests passed, 1 skipped, 6931 subtests; historical 785-candidate audit passed. Cross-revision candidate reuse now rejects incomplete versioned provenance and verifies the claimed dependency snapshot SHA-256 against canonical serialized validated snapshot (17d5a16, 4f746d4, 0837604, 88d8dfc). This is an isolated lifecycle CI contract proof, not an actual Hardened selective/full comparison or cross-run checkpoint recovery. Stage 15.5 remains OPEN; production dispatch and promotion remain disabled.


## Stage 15.5 bounded manifest discovery reconciliation — 2026-12-13

Knowledge Lifecycle Validation #49106865722 SUCCESS: 177 focused tests, 1143 full tests, 1 skipped, 6931 subtests; historical 785-candidate audit preserved. Hardened reusable manifest discovery now considers up to three newest-first manifest versions per candidate (configurable 1–5), retries older evidence after invalid newer manifests, and stops after first independently validated compatible manifest (c3807fe, 52996f9, 47555b8, 4253491, 4a2606f). Invalid history limits now fail explicitly (55b7d96; CI pending). This improves reuse discovery without bypassing checksum, provenance, source compatibility or ZIP artifact verification. Real Hardened cross-run selective/full equivalence and checkpoint recovery remain unaccepted; Stage 15.5 OPEN, production disabled.


## Stage 15.5 configuration validation and discovery audit — 2026-12-13

CI #49107846426 SUCCESS and #49107922194 SUCCESS. Latest #49107922194: 178 focused, 1144 full passed, 1 skipped, 6931 subtests; 785-candidate historical audit. Manifest history configuration now has strict range validation (1–5) and boundary/invalid-input regression tests (b3989a2, a37b040). Audit confirmed `download_artifacts_parallel` returns successful manifest downloads even when individual artifact downloads fail, logging failed IDs; the caller's per-manifest try/except rejects missing payloads and continues to older versions. This is static code-path verification, not a live GitHub artifact outage test. Hardened cross-run selective/full equivalence and checkpoint/resume acceptance remain OPEN. No production rebuild or promotion enabled.


## Stage 15.5 discovery reconciliation receipt — 2026-12-13

CI #49119661173 SUCCESS: 178 focused, 1144 full passed, 1 skipped, 6931 subtests, 785 historical candidates audited. Hardened now writes and archives `candidate-discovery-receipt.json` (30-day retention), recording manifest selection/validation/rejection counts and bounded rejection reasons (02c5c3c, 5e2d4da, 634d220). Contract regression added (236b533; CI pending). CI success validates repository regression, not execution of the manual Hardened workflow or actual receipt artifact upload. Stage 15.5 remains OPEN pending cross-run selective/full equivalence and checkpoint recovery; production promotion disabled.


## Stage 15.5 batched integration checkpoint — 2026-12-14

Scope: Hardened selective candidate reuse, source provenance, bounded discovery, checkpoint recovery and full fallback. The selective/full candidate-coverage subprocess integration passed in Knowledge Lifecycle Validation #49140604481 (196 focused; 1162 full; 6931 subtests; 785 candidate audit). This does not prove content equivalence. Exact-source reuse now requires source_commit_sha matching the pinned Global Analysis revision; cross-revision reuse binds the proof's previous_source_commit_sha to the original artifact source_commit_sha (0b239e4, 590a556). CI #49141864179 and #49142514141 identified older test fixtures missing these required source identities; fixtures were corrected in d45c7e2 and 196f444. CI #49143039839 was running at documentation time. Stage 15.5 remains OPEN until actual Hardened worker/aggregate and cross-run checkpoint recovery are accepted; stage 15.10 owns comprehensive content equivalence. No automatic production rebuild, deployment or promotion authorized.


## Hardened throughput optimization — 2026-12-14

Performance changes: pending candidate groups now target up to 24 balanced shards rather than 6; Hardened worker matrix max-parallel is 24; upload of already-compressed candidate ZIP payloads uses compressionLevel 0 (d870590, 2da6d5d, 43ddcd7). Existing six-worker balancing behavior remains explicitly regression-tested, while new 24-worker coverage tests preserve the candidate set (04164d0, c7a8fef). CI #49143327842 failed on initial max-parallel indentation mismatch and outdated default-six assertion; both were corrected. No measured 10x wall-clock speedup yet, and output equivalence still requires same-input baseline/optimized benchmark and digest comparison. Production promotion and auto-dispatch remain disabled.


## Hardened throughput batch — 2026-12-14

Optimization commits d870590, 2da6d5d, d69b4ee, ca98f26: Hardened planner explicitly balances pending candidates across up to 24 shards, worker matrix allows 24 concurrent jobs, and artifact upload uses compression level 0 for precompressed ZIP payloads. Knowledge Lifecycle Validation #49143969443 SUCCESS. Discovery optimization cd756b4, 76ebb63: candidate manifests are fetched newest-first in rounds, and older versions are downloaded only for candidates whose newer manifest has not validated; retains bounded fallback and validation/receipt contract. Benchmark of actual Hardened end-to-end wall-clock and output equivalence remains pending; 10x is a goal, not a measured result. Manual Hardened dispatch and production promotion remain disabled by default.


## Risk-based full regression policy — 2026-12-14

Knowledge Lifecycle Validation now classifies changed paths with a conservative allowlist in scripts/workflows/regression_scope.py: reviewed documentation, isolated orchestration and scoped knowledge tests can run focused validation without full pytest; unknown paths, semantic/provenance changes and missing diff information force full regression. Scheduled and manual workflow_dispatch events force a fresh full regression, bypassing the exact regression cache; focused tests always run. CI policy tests are included in focused suite (294d128, 84268c6, 9b3303d, 4f45075, b6eae16). A daily schedule is declared at 19:17 UTC / 02:17 WIB, but GitHub schedules run from the repository default branch only; verify the default branch contains this workflow before treating the nightly run as active. Milestone/promotion acceptance still requires an explicit passing full regression on the intended immutable commit; this CI change does not independently implement a deployment gate. No production promotion enabled.


## Hardened lazy manifest discovery observability — 2026-12-14

Lazy history rounds now use a separately testable selector to download historical manifest versions only for unresolved candidates, with regression coverage for valid-newest, rejected-newest/older-fallback and exhausted history (41897de, ada499b). Discovery receipt includes download_requested_manifest_count and avoided_historical_download_count to quantify network-request savings against bounded eager historical discovery. This is a request-count optimization, not a demonstrated 10x wall-clock improvement. Existing provenance, manifest verification and ZIP integrity gates remain unchanged. Full Hardened performance benchmark and artifact equivalence acceptance still outstanding.


## Hardened aggregation throughput — 2026-12-14

Current-run candidate artifact downloader defaults to 24 concurrent verified downloads (formerly 10) with bounded CURRENT_RUN_DOWNLOAD_WORKERS=1..32 (ec88850). Existing artifact-count, outer ZIP size, GitHub SHA-256 digest and nested ZIP validation remain unchanged. Focused downloader regression tests added (5f0d904) and added to Knowledge Lifecycle Validation paths/test invocation (068efea). CI outcome and measured end-to-end speedup pending; larger concurrency may encounter GitHub API throttling, so tune downward if necessary. This is not evidence of 10x or output equivalence, and no production promotion is authorized.


## Hardened discovery comparison acceptance guard — 2026-12-14

The `scripts/workflows/compare_hardened_discovery.py` comparator now only reports a discovery-stage elapsed speedup when both receipts have the same requested candidate count, selected manifest count, history limit, and exact validated candidate identities. Missing identity lists or mismatched scope result in `elapsed_speedup: null` and `performance_comparable: false`. A matching candidate list is **not** evidence of identical candidate ZIPs or end-to-end output. Run `python scripts/workflows/compare_hardened_discovery.py baseline.json current.json --output comparison.json` on two real instrumented receipts. Actual Hardened end-to-end timing and output-digest acceptance remain outstanding.


## Stage 15.5 discovery receipt validation hardening — 2026-12-14

Commits `4110ac5` and `f250423` on `datascrip` add fail-closed validation for manifest history integer range 1..5, validated candidate count not exceeding requested count, and nonblank candidate IDs. Three regression test groups cover malformed history, impossible counts, and blank identities. These changes are committed but CI outcome and actual Hardened execution are not yet verified. Stage 15.5 remains OPEN; cross-run worker/aggregate recovery, selective/full output equivalence, measured end-to-end speedup, and production promotion remain gated. Next: verify Knowledge Lifecycle Validation on `f250423`, fix any failures, then capture comparable real Hardened benchmark artifacts without enabling automatic production rebuild.


## Hardened 10x throughput checkpoint — 2026-12-14

Discovery run-history artifact enumeration concurrency increased from 6 to 12 in commit `029f1a8`, preserving complete per-run pagination, retries, and provenance validation. Hardened timing script and tests landed in `a0dc7ca`, `5122bbd`, `3e52e39`, `6fd7352`, `81a9120`, `414d471`, and `bc44703`. Timing report explicitly distinguishes parallel runner-seconds, critical worker wall time, and observed job span; no E2E or equivalence claim. Lifecycle CI #49187346105 succeeded on earlier timing instrumentation; #49188433630 was cancelled and #49188466147 was pending at last inspection. The discovery concurrency change is NOT verified by passing CI, and 10x performance is NOT verified. Next: inspect #49188466147 to completion, verify or fix CI, acquire real comparable Hardened runs and exact artifact digests, then measure end-to-end wall time and output equivalence. Stage 15 remains 4/12; production rebuild disabled.

## Extended entrypoint cache verification — 2026-12-14

- Immutable cold reference: GitHub Actions #49202019650, 193.941 s, 4,696 source objects, procedure parity passed.
- Strict warm-cache acceptance: #49203623089, 30.431 s, all 6/6 shard cache hits, zero source archive reads, procedure parity passed (4,696/4,696; no missing/extra procedures).
- All three cold/warm reports passed canonical JSON SHA-256 equivalence: extended_entrypoints.json 0b95fbc8a604e412ee3e7a054c3d8f4827d5101c49fdcae27d89d17cd7865a14; runtime_validation_summary.json 30802b991f8993330a463656058277527d9f1367c87e597d8d074845c24d56e3; procedure_index_validation.json 8a88ad3f9d06979512d838bbb4e7b774713c721d2f751ebfbef668983007878a.
- Extended entrypoints JSON raw bytes differ despite identical canonical content; other two reports are byte-identical. Warm/cold speedup ~6.37x, NOT 10x. Warm-cache reuse only, not cold-path speedup or full Hardened end-to-end equivalence.
- Next: profile cold extraction and move to per-object incremental cache with exact fingerprints; verify selective/full equivalence and artifact provenance; integrate into Hardened only after full integration/regression and end-to-end acceptance. Stage 15 remains OPEN. Automatic production rebuild stays disabled.

## Warm-cache fast-path acceptance — 2026-12-14

- Commit 530e967 removes ProcessPoolExecutor startup/IPC only when all six content-addressed shard files are present; cold path unchanged. Trigger dce52ae.
- Verified GitHub Actions #49203895557 SUCCESS: validator 22.791 s, 6/6 cache hits, 4,696 objects, procedure parity passed, all three canonical JSON digests match immutable cold run #49202019650; 8.51x versus 193.941 s cold. Extended report differs in raw byte serialization; canonical semantic equivalence passes. This is isolated warm-validator speedup, NOT 10x Hardened end-to-end.
- Bottleneck profiling from #49203895557: source cache reading 0.183 s, snapshot parsing to 14.2 s, shared catalogs to 16.2 s, cached extraction+merge to 19.3 s, final validation 22.8 s. Next optimize source snapshot/procedure parsing with fingerprinted verified cache; keep exact procedure parity and semantic evidence acceptance. Stage 15 remains OPEN, production rebuild disabled.

## Fingerprinted parsed-source snapshot cache — 2026-12-14

- Commit a328e59 introduced content-addressed parsed-source procedure snapshot reuse, keyed by all 4,696 source-object text contents and parser.py bytes, integrity SHA-256 checked before use; cold miss parses then saves atomically. Extraction shards remain independently integrity-checked and procedure parity remains mandatory.
- CI #49204213132 SUCCESS: cache MISS then SAVED; 16.542 s validator, zero source ZIP reads, 6/6 extraction cache hits, procedure parity passed, all three canonical cold/warm JSON evidence digests equal. 11.72x relative to 193.941 s cold isolated reference, not Hardened E2E speedup. Warm parsed-snapshot HIT run triggered by commit 4451f7c; outcome pending.
- Next: verify warm parsed snapshot cache hit, inspect measured timing and canonical parity, then integrate and run complete Hardened acceptance including provenance and selective/full equivalence. Stage 15 OPEN; automatic production rebuild disabled.

## Verified 19.4x isolated warm validator — 2026-12-14

- GitHub Actions #49204343055 SUCCESS (commit 4451f7c): SOURCE_SNAPSHOT_CACHE_HIT for all 4,696 NAV objects; 6/6 extraction cache hits; zero ZIP reads; procedure parity passed; validator total 10.006 s vs immutable cold #49202019650 at 193.941 s (19.38x). All three reports canonical JSON SHA-256 identical to cold. Extended report raw serialization differs, so raw-byte equivalence NOT established for that file.
- Integration discovery: production .github/workflows/nav-extended-entrypoint-validation.yml uses a distinct layered v9 validation report cache and invokes validate_extended_entrypoints.py without --extraction-cache. Isolated benchmark success does NOT prove production workflow speedup. Next implement verified content-addressed cache integration without weakening v9 fingerprint/provenance checks, then run production workflow and complete Hardened E2E selective/full regression. Stage 15 OPEN, production rebuild disabled.

## Production extended-validation cache integration — 2026-12-14

- Commit 29150a4 integrates the verified extraction-shard and parsed-source snapshot cache into `.github/workflows/nav-extended-entrypoint-validation.yml` on `datascrip`. The existing fingerprinted v9 report cache remains first priority; on a report-cache miss, restore `extended-extraction-v1-${runner.os}-*` and invoke `validate_extended_entrypoints.py --extraction-cache .cache/extended-entrypoint-extraction`; save the cache only after successful validation. Per-shard digest and parsed snapshot fingerprint/integrity checks are enforced by validator; missing cache falls back to full extraction. Existing graph provenance, focused tests, procedure parity, evidence attestation and Global Analysis dispatch are retained.
- Production integration is COMMITTED but NOT YET CI VERIFIED: production workflow is `workflow_dispatch`-only and requires a successful exact-commit Incremental Analysis run plus NAV Agent Tests. No matching production run has been verified for 29150a4. Isolated cache benchmark #49204343055 succeeded at 10.006 s / 19.38x; do not extrapolate to Hardened E2E. Next: obtain matching successful Incremental Analysis and NAV Agent Tests for the pinned commit, dispatch production Extended Validation, inspect artifact SHA/provenance, then verify downstream Global Analysis and Hardened acceptance. Stage 15 OPEN; automatic production rebuild disabled.

## Stage 15 lifecycle focused validation — 2026-12-14

- **Verified SUCCESS:** Knowledge Lifecycle Validation run [#49213966472](https://github.com/ayabenz/nav2015-agent/actions/runs/49213966472), commit `21ad25846421b687a7c45f5a74d4084c1f7e4a9a`. Focused lifecycle/differential contracts, authenticated local MCP HTTP integration, historical/current candidate audit, blocked production planner, graph restoration and active generation planner all passed. The preceding run #49213796355 recorded **237 passed** focused tests and verified exact historical/current divergence (379 report digests, 785 source SHA and 785 analysis fingerprint changes).
- Historical baseline remains immutable; historical candidate reports restored only in temporary worktree for verification. New Hardened generation remains intact. Planner action `blocked`, reason `migration_acceptance_incomplete`; `production_dispatched=false`.
- **Acceptance remains OPEN:** run #49213966472 was focused push validation, not full integration regression. Full regression, selective/full equivalence, Hardened 10x end-to-end target, remote authenticated deployment evidence and final acceptance are not verified. Automatic production rebuild/promotion stays disabled.
- **Next:** run full Knowledge Lifecycle regression via explicit `workflow_dispatch(full_regression=true)` or scheduled full run, verify receipts and failure logs, then complete remaining Stage 15 acceptance evidence.

## Stage 15 full regression verified — 2026-12-14

- **SUCCESS** Knowledge Lifecycle Validation #49214916880 (commit `0ee0307700496f6bfe906ef1c2a818c9b0b2fc36`): 237 focused tests passed; **1198 full-suite tests passed, 1 skipped, 6931 subtests passed** in 118.00s. Full regression executed (not merely restored), receipt generated. Historical/current candidate audit verified exact drift and integrity; planner remained fail-closed (`migration_acceptance_incomplete`, production disabled).
- **SUCCESS** Datascrip Business Process Reconstruction #49214897820 (commit `81d6482eed4e987ae68d8ddacc0f7d82c0edc6b9`): reconstruction workflow passed following independent Stage 9/current fingerprint contract fix.
- Remaining Stage 15 acceptance: real-source selective/full output equivalence, Hardened 10x full E2E proof, remote authenticated deployment and final promotion/rollback/recovery acceptance. Do not treat full regression green as Stage 15 complete; automatic production rebuild/promotion remains disabled.


## Stage 15 recovery source verification — 2026-12-14
- **Verified from authenticated GitHub API:** Hardened run #49222851037, source head SHA daab33fe6be2a81feab1e390c9039b71bed5d6b2. Latest job list: prepare SUCCESS, bootstrap SUCCESS, 32 worker shards SUCCESS totaling 785 candidate assignments, aggregate FAILURE, stage-knowledge SKIPPED.
- **Verified complete source artifact metadata:** 1610 artifacts paginated, 785 candidate results and 785 matching candidate manifests, 1 Global Analysis artifact, zero missing/expired/empty/digest-less artifacts. This does **not** verify downloaded ZIP bytes or fingerprints.
- **Verified focused CI:** Knowledge Lifecycle Validation #49239352966 SUCCESS and #49239730277 SUCCESS. #49240002462 IN_PROGRESS at latest inspection.
- **Implemented but not executed:** read-only cross-run preflight workflow with nonpromotion receipt, corrected JSON newline in commit 7c453e9 and test in ad43fd7. No dispatch capability in current GitHub connector.
- **Acceptance OPEN:** current-code cross-run aggregate replay, authenticated source fingerprint attestation, selective/full equivalence, immutable generation, rollback, remote deployment evidence. Production automatic rebuild remains disabled. Next action: execute preflight with source_run_id=49222851037, source_sha=daab33fe6be2a81feab1e390c9039b71bed5d6b2, expected_pending_count=785; verify its receipt, then implement and run isolated aggregate replay.


### 2026-12-14 — Stage 15 cross-run aggregate recovery verified (nonpublishing)
- Actual GitHub Actions NAV Hardened Cross-Run Aggregate Replay run #49244246587, event push, head_sha 5cad578aae7212c6ea4e2c4dbfc9af48188a00ad, COMPLETED SUCCESS. All job steps successful; job ID 151498053316.
- Source failed Hardened run #49222851037: authenticated source head SHA daab33fe6be2a81feab1e390c9039b71bed5d6b2; NAV source SHA f565289c909261ae48bf228cb8eb781d135b1f46; 32 successful worker shards, 785 candidates. Replay downloaded and verified candidate ZIPs, original Global Analysis and lifecycle plan, merged 785 records and built inventory summary. Actual job logs: "Updated candidate records: 785"; "Consolidated candidate inventory: 785 candidates; 785 completed; 87 default heuristic clusters; largest component=127"; summary took 420.31s.
- Nonpublishing receipt artifact #16731546848 cross-run-replay-receipt-49244246587, authenticated GitHub ZIP digest sha256:5d79f68cfff47dbe636abcfa76bbac4af749f949850fd26a9e54de2c82a12fa2. Receipt downloaded for local inspection; receipt explicitly declares equivalence_verified=false, production_promoted=false. No production mutation.
- Stage 15 recovery execution VERIFIED, but stage acceptance remains OPEN: selective/full equivalence, immutable generation staging/rollback, authenticated remote deployment, and final acceptance not proven by this run. Automatic production rebuild remains disabled.


### 2026-12-14 — Source-aware equivalence gate and full replay evidence
- Compared authenticated reference successful Hardened aggregate snapshot run #49226170845 against replay #49244246587: both have 785 completed candidates, matching global fingerprint 2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6 and legacy analysis fingerprint f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06; HOWEVER reference source_sha=3ca2ade89f2c3592c358b2bee61fffa6cd46a9f9 vs replay source_sha=f565289c909261ae48bf228cb8eb781d135b1f46. Equivalence is NOT established, even though aggregate recovery execution succeeded. No proof of source tree equivalence and replay #49244246587 uploaded receipt only, not full report set.
- Commit ea29ed3 adds nonpublishing 30-day replay evidence upload of candidate manifest, candidate reports, summary and cache; f077e33 adds focused guard; a07a9f1 triggers new isolated replay. Actual run #49245937234 QUEUED at inspection. Focused Knowledge Lifecycle Validation #49245905244 IN_PROGRESS.
- NEXT: monitor #49245937234 through completion, inspect complete aggregate evidence and compare candidate/report hashes with source-aware proof. Stage 15 equivalence and deployment/rollback acceptance OPEN; production automatic rebuild disabled.


### 2026-12-14 — Cross-run replay report-content equivalence independently verified
- GitHub Actions replay #49245937234 COMPLETED SUCCESS. Artifact #16731926611 cross-run-replay-aggregate-evidence-49245937234 ZIP SHA-256 794aba0fa211db472478b68e64d84f4c06a2fc2398402273379afa6924c280bc, independently verified against downloaded bytes. Receipt artifact #16731212849 ZIP SHA-256 94572b4ca31b64302f40a616354bdb657a2af8f0844b631cece70c27c91d3720.
- Independently downloaded successful Hardened aggregate reference #49226170845 artifact #16724197475 ZIP SHA-256 5b48d7b13d21801e1921285ea0fcb0149f563e236d0a96dba9bc1d619b256156, verified against bytes.
- Compared ZIP member SHA-256: all **785/785 candidate Markdown reports byte-identical** between replay and reference. 786 shared ZIP members identical total; only 3 shared files differ: candidate_manifest.json, candidate_inventory_summary.json, candidate_summary_cache.json. Reference alone contains candidate_zero_work_receipt.json. Both manifest completed_candidate_count=785, remaining_candidate_count=0 and matching Global Analysis and legacy analyzer fingerprints.
- IMPORTANT provenance divergence: replay source_sha f565289c909261ae48bf228cb8eb781d135b1f46, reference source_sha 3ca2ade89f2c3592c358b2bee61fffa6cd46a9f9. This is VERIFIED report-content equivalence only, NOT source/provenance compatibility proof, selective-vs-full semantic equivalence, immutable generation promotion, rollback or authenticated deployment. Do not mark Stage 15 accepted; production automatic rebuild disabled.
- NEXT: verify source-tree/provenance differences and inspect differing summary/manifest fields; run selective-vs-full representative acceptance, staging/rollback and remote authenticated checks.


### 2026-12-14 — Bounded source-change compatibility audit
- Authenticated GitHub compare f565289c909261ae48bf228cb8eb781d135b1f46...3ca2ade89f2c3592c358b2bee61fffa6cd46a9f9 reports status=ahead, ahead_by=4, behind_by=0, total_commits=4, exactly four changed files: .github/stage15-validation-request.json (request metadata); .github/workflows/datascrip-candidate-inventory-hardened.yml (publication ancestry/tree guard exclusions for request and generated batch metadata); ci/nav-test-batch.json (batch label); reports/datascrip/business_process/batch_state.json (progress source SHA and run ID). No NAV source archive, parser, analyzer, candidate report or Global Analysis source file changes in this compare. Source archive digest remains pinned in batch_state; fingerprints match.
- Paired with independently verified 785/785 byte-identical candidate Markdown reports across replay #49245937234 and reference #49226170845, this provides bounded report-content and source-input preservation evidence for this specific pair. It does NOT establish exact source commit identity (different), nor prove selective/full rebuild equivalence for arbitrary source/analyzer changes, or validate publication guard runtime behavior, immutable promotion, rollback, remote MCP deployment.
- Stage 15 remains OPEN. Automatic production rebuild disabled. Next: acceptance scenarios for selective/full rebuild and failure/rollback, authenticated deployment evidence before production promotion.


### 2026-12-14 — Stage 15 real-source selective/full test evidence
- Knowledge Lifecycle Validation #49247862404 SUCCESS, job #151510229146. Actual logs: isolated real-source differential test `tests/test_incremental_full_equivalence.py::test_real_datascrip_source_mutation_selective_trace_matches_fresh_full` **1 passed in 0.60s**; focused lifecycle/differential suite **267 passed, 1 deselected in 14.77s**. This establishes bounded real Datascrip mutation selective/full parity and focused lifecycle contract validation; it is not a 785-candidate full rebuild equivalence proof.
- The existing controlled differential oracle also covers leaf/unrelated/edge-retarget/addition/deletion/cycle/root-retarget/procedure-rename cases in `tests/test_incremental_full_equivalence.py`. Their presence and focused suite passing do not substitute for a complete Stage 15 acceptance matrix on real source and analyzer changes.
- Stage 15 remains OPEN; production automatic rebuild disabled. Next: prove representative real analyzer-change full/selective equivalence, immutable generation staging/atomic rollback, authenticated remote deployment, and end-to-end trigger acceptance.


### 2026-12-14 — Fail-closed staging/rollback CI verified; analyzer trigger regression added
- Knowledge Lifecycle Validation #49248661040 COMPLETED SUCCESS, job #151512889481: isolated real-source differential **1 passed in 0.69s**, focused lifecycle/differential contracts **269 passed, 1 deselected in 18.99s**. This includes the two negative GenerationStore cases added in 82405d2 (tampered previous-generation rollback rejection; input checksum drift during staging leaves active pointer unchanged).
- Commit 6dca3eff2769a7147dfabb81e847d919b573283d adds analyzer-fingerprint-change trigger contract: migration gate blocks unaccepted production rebuild, completed validation does not deduplicate production, only an exact accepted production run deduplicates, retries bounded to three. Test was NOT yet CI-verified at this checkpoint; do not claim acceptance.
- No real remote authenticated generation deployment was performed or verified. Stage15 OPEN; automatic_production_rebuild remains false.


### 2026-12-14 — Analyzer-change fallback accepted in focused CI; receipt/pin hardening pending
- Knowledge Lifecycle Validation #49249464045 SUCCESS, job #151515603616: real-source selective/full **1 passed in 0.82s**; lifecycle/differential **270 passed, 1 deselected in 22.21s**. Includes bounded real Datascrip source/analyzer/corrupt/addition/deletion plan assertions from ba1fb787.
- Commit f55553780739d9620b2fe543e9dd97bb94b02ee0 adds six negative exact-generation promotion receipt field tests and pinned-reader rollback/re-promotion test. CI #49249878151 QUEUED at inspection, unverified. These tests do not authenticate a real external deployment.
- Stage15 OPEN. No 785-candidate full analyzer-change rebuild/equivalence or authenticated remote generation promotion yet. Automatic production rebuild remains disabled.


### 2026-12-14 — Full integration regression actually executed and passed
- Knowledge Lifecycle Validation #49250271228 SUCCESS, job #151518287962, SHA c8aecb094f7a43805737825e2ee5fd44fcb30ae2. Focused suite **277 passed, 1 deselected**; isolated real-source differential **1 passed**. Full integration regression **1239 passed, 1 skipped, 6931 subtests passed in 124.01s**. GitHub Actions logs confirm exact cache key `full-regression-v1-5b29f8c52745e8f103cea850037ffb49065a83d5bfe651d958c96cc8092b0818` initially NOT FOUND; `Full integration regression` and `Record full regression evidence` steps both SUCCESS; cache saved afterward. This was a fresh full-suite execution, not a reused receipt.
- Explicit request commit c8aecb094f7a43805737825e2ee5fd44fcb30ae2; production_dispatched=false. This validates tests and lifecycle controls, NOT authenticated remote deployment or 785-candidate full analyzer-change equivalence. Stage15 remains OPEN and automatic production rebuild disabled.


### 2026-12-14 — Authenticated remote tool-consumption attestation hardening
- CI #49251720329 SUCCESS, job #151523191422: real-source differential **1 passed in 0.56s**, focused lifecycle **284 passed, 1 deselected in 18.47s**. Initial remote verifier mock tests accepted.
- Security review identified gap: remote health banner plus MCP initialize did not prove tool consumption of exact generation. Commit f74cb8d079cde9d07f6711d2cfa34c7ae5d3db86 now requires authenticated `get_datascrip_context` tool response with exact `knowledge_generation`; records tool response digest. Commit 3a06f3171c1f1b2caaa92afea356542f3999abd4 extends mocked success and negative mismatch/tool-error cases.
- CI #49252136248 PENDING and #49252118992 IN_PROGRESS at last inspection; verify final job logs before credit. This still does not constitute a live remote authenticated deployment. Stage15 OPEN; automatic production rebuild disabled.


### 2026-12-14 — Exact-generation remote attestation CI entrypoint
- CI #49253582041 job #151529502320 SUCCESS: real Datascrip differential 1 passed (0.43s), focused lifecycle 288 passed / 1 deselected (14.33s). This closes the response-ID guard test-fixture failure class.
- Added manual-only `.github/workflows/stage15-remote-generation-attestation.yml` commit 56608f46e01c05a543190b0e95b3f8e9cfa778dc. Inputs require source workflow run ID, exact immutable generation artifact name, 64-char generation digest, and HTTPS endpoint; action downloads staged generation store, checks authenticated health + JSON-RPC initialize + exact generation reported by MCP tool, and uploads receipt. No promotion or automatic production rebuild. The downloaded artifact must contain a store root compatible with GenerationStore, and its actual shape must be verified before use.
- Live remote attestation NOT EXECUTED; no verified staged generation artifact/remote generation pair has been supplied. Stage15 OPEN; acceptance 15.5-15.12 pending full integration and end-to-end evidence.


### 2026-12-14 — Full validation requested for immutable generation artifact handoff
- Lifecycle CI #49254208415 job #151531617003 SUCCESS: 288 focused passed / 1 deselected (17.43s), real Datascrip differential 1 passed (0.53s). This was a focused push run, so the full-only staged-generation export step was not exercised.
- Explicit full-validation request commit aaa5c02a9af0ac22adf856edc551e5b6c8eb889c, request_id stage15-full-regression-2026-12-14-06, reason verify_immutable_generation_artifact_export_and_remote_attestation_handoff. Workflow #49254684470 job #151533241054 IN_PROGRESS at inspection.
- NEXT: inspect full job and generation artifact `stage15-generation-store-49254684470`, verify manifest/digests and provenance. Remote attestation requires an actually deployed matching generation; do not dispatch mismatched production verification as success. Production auto rebuild remains disabled; Stage15 OPEN.


### 2026-12-14 — Full regression and immutable generation artifact independently verified
- GitHub Actions #49254684470 job #151533241054 SUCCESS: real Datascrip selective/full differential 1 passed (0.60s), focused lifecycle 288 passed / 1 deselected (15.08s), fresh full integration 1250 passed / 1 skipped / 6931 subtests passed (124.97s).
- Published immutable generation artifact ID 16735877154, name `stage15-generation-store-49254684470`, ZIP SHA256 `704e8c107647664de5a12a1f4776d7f51f857c22201c5f02f513ca7c6fc5f8f4`, 34,670,159 bytes. Downloaded and independently inspected: 814 ZIP entries, one generation `745f9a258f5953e117cd5c6c05e0a62250f984d0b6c7f4cfe1cdd4a951a81548`, 813 declared payload files; 813/813 SHA256 matches; dependency references match declared digests; schema_version=1, candidate_count=785. Snapshot explicitly says `lifecycle_compatibility=unproved`; not production-reuse approval.
- Remote verifier workflow remains manual-only, no authenticated live verification performed. Need matching deployed generation and secret, plus full stage acceptance. Automatic production rebuild remains disabled; Stage15 OPEN.


### 2026-12-14 — Isolated Docker generation succeeds, equivalence remains open
- Draft PR #54 Docker workflow #49259444958 job #151549400219 **SUCCESS**. Dockerfile production image built, `--reconcile` completed, local generation receipt status passed; `docker run` read staged generation `0f8c2aff25374903328285dae15d89eb04468d1330e1e806f5b7ea7e3d231cd3` from image. Focused workflow #49259444912 SUCCESS. Full pytest #49259444914 still IN_PROGRESS at last check.
- This Docker generation differs from full lifecycle CI #49254684470 generation `745f9a258f5953e117cd5c6c05e0a62250f984d0b6c7f4cfe1cdd4a951a81548`; commits and input layouts differ. **No equivalence claim** until exact manifests and input provenance are compared. Ephemeral image Git tree is not upstream commit provenance. Railway `RAILWAY_GIT_COMMIT_SHA` availability and authenticated deployed generation still unverified.
- Draft PR #54 must remain unmerged, production rebuild disabled; Stage15 OPEN. NEXT: verify full pytest, source identity/fingerprint equivalence, authenticated remote MCP and recovery gates before production authorization.


### 2026-12-14 — Docker image build success and exact-source fingerprint comparison gate
- Draft PR #54 commit `5a9d63596f79c8180c27c1102169679e03e628d0`: Docker workflow #49259444958 job #151549400219 SUCCESS; staged generation `0f8c2aff25374903328285dae15d89eb04468d1330e1e806f5b7ea7e3d231cd3` passed local authenticated MCP image build. Focused #49259444912 SUCCESS. Full pytest #49259444914 job #151549424059 SUCCESS: 1256 passed, 1 skipped, 6931 subtests passed in 220.57s.
- PR branch commit `bb0d0ecc1d0974a4b7dd2dbd2d47bd949dcfae2b` adds isolated Docker CI comparison of exact checkout-vs-image `source` and `analyzer` fingerprints using existing verifier. CI #49260237367 (Docker), #49260237318 (focused), #49260237412 (pytest) IN_PROGRESS at checkpoint. Compare results before accepting any equivalence. Image generation digest differs from earlier lifecycle generation, so cross-build equivalence remains unproved.
- No production deploy, no PR merge, no authenticated remote attestation; Stage15 OPEN and automatic production rebuild disabled. NEXT: inspect comparison CI and any mismatch, verify source SHA build ARG contract, then remote generation acceptance only after explicit authorization.


### 2026-12-15 — Railway staging deployment and same-build recovery verified
- Staging environment `8ed95478-c85a-4a7e-8665-2538d72eda3b`, service `63f5fbb7-b0e0-4398-9e09-a98854a8ed21`. Initial deployment `e2a7414c-e2e3-422f-973d-630ea90cbc0b` FAILED mixed candidate/BPR reconstruction lineage. Commit `9d5409eead80a95ee46a1d7aaeb4e3cd721ade45` preserves separate historical candidate lineage without rewriting artifact fingerprints or report checksums.
- Second deployment `c0e4a21b-6c80-481c-9ac5-59be66863894` FAILED: Docker has no Git executable/metadata for Git-backed semantic identity. Commit `d5873b43044ee544d5fb33cb2819e542aef5c8ae` explicitly records `unavailable_no_git_metadata` rather than claiming identity/equivalence.
- Staging deployment `8e48bbba-2aaf-44bf-8fe9-f431cf6735c3` SUCCESS; runtime Uvicorn startup complete, 1/1 replica online. Same-build recovery deployment `03375c19-7153-4840-8395-a6727c628de1` SUCCESS on the same commit, 1/1 replica online, zero active warning/critical issues. Staging domain `nav2015-agent-staging.up.railway.app`; authenticated remote MCP tool verification was NOT performed in this session.
- Recovery evidence covers redeploying the same successful image, NOT rollback to a distinct previous generation, generation pointer rollback, cross-version equivalence, or strict Stage15 acceptance. Production not changed; automatic production rebuild remains disabled. NEXT: verify authenticated staging MCP generation/receipt, exercise genuine previous-generation rollback only with valid historical generation, inspect enabled-mode dispatch and strict acceptance gates. Avoid Hardened/candidate/full-scale rebuild without evidence-driven need.


### 2026-12-15 — Focused lifecycle regression repaired and verified
- Previous lifecycle run `49448123107` FAILED one brittle test counting 2 strict guards; current conservative dispatch has 3 independent fail-closed guards. Existing assertion corrected in commit `434ad2d7318aacce5ab28160eaf1babed9bb2067`; no new tests or Hardened rebuild.
- Actual GitHub Actions evidence on that commit: `Stage 15 Trigger Contract` run `49448848786` SUCCESS (job `152216949585`); `Knowledge Lifecycle Validation` run `49448848694` SUCCESS (job `152216949606`), focused lifecycle 332 passed / 1 deselected in 14.02s. This is focused CI acceptance, not strict Stage15 migration acceptance or full regression.
- Staging same-image recovery remains SUCCESS; exact staging generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b` lacks matching verified downloadable immutable store artifact and authenticated remote tool receipt. Strict migration gate remains OPEN, auto production rebuild disabled; do not rebuild Hardened or promote.


### 2026-12-15 — Strict acceptance execution boundary confirmed
- Reviewed actual `knowledge-lifecycle-validation.yml`: on focused push, `Build and consume a real-source staged generation` and immutable `stage15-generation-store-<run>` publication are conditional on full scope; focused run `49448848694` publishes only validation receipts. Therefore it cannot supply the exact staging Docker generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b`. Do not claim that running focused CI generated a matching immutable store.
- Railway staging service variables include `NAV_MCP_BEARER_TOKEN` (values redacted under OAuth); this does not establish that the GitHub Actions secret exists or matches. Existing remote verifier explicitly requires a matching generation-store manifest and authenticated health/initialize/tools-call results.
- Workflow request endpoint fix `42c2ad6e213c5743e24582f24759dfa396d9bc55` permits only exact staging/production URLs and does not itself deploy or attest. No verified remote receipt or cross-generation live rollback yet; strict acceptance remains OPEN. NEXT: acquire independently verified matching generation-store evidence or an authorized immutable export from staging; confirm Actions secret; run attestation with staging URL, then verify live rollback against a compatible historical generation. Avoid unnecessary full-scale Hardened rebuild and do not relax fail-closed strict gate.


### 2026-12-15 — Corrected acceptance evidence inventory (do not rebuild)
- Re-audited existing `.github/workflows/stage15-final-acceptance.yml` and GitHub artifacts. Production remote authenticated verification and two DISTINCT immutable real generation stores already have acceptance evidence: prior store run `49423179275`, artifact `16824809087` SHA256 `0ac18c8d6779bb0b8a66afce061cb96dc70294198de2716c4806ef19b74d579b`; current store run `49435317106`, artifact `16831436957` SHA256 `fbd9e24da99e7d1cb4660f3117a976fcb58a0ab5c7b2ee37433b5d4aea45b33d`.
- Authenticated production MCP attestation run `49436433122`, artifact `16832001200`, SHA256 `3fadfc399e6aced6326059f4cd2bf40f9be889823801a9f5afdb42d0d8d2e5f6`; previous attestation run `49427342789`, artifact `16827825486`. Production validation run `49436032837`, artifact `16831651994`, SHA256 `0718388014d785e232ea9f16967ef307656da94e0e9327345b7d2dedaee8a10c`.
- Final acceptance workflow run `49436848264` SUCCESS, artifact `16832375632`, SHA256 `f87cb038e90f0d33f0c2a17cae7fd34181b3e95671185b9e7e1dccdef8cc787e`. Workflow verifies live authenticated production MCP current generation, promotes previous/current real generations in isolated store, rolls back to previous and re-promotes current, then verifies conservative dispatch decisions. This ALREADY proves authenticated production and isolated REAL generation rollback; do not incorrectly label them missing or demand staging artifact to repeat them.
- The workflow explicitly records `live_rollback:false`, `full_scale_equivalence:not_evaluated`, `automatic_production_rebuild:false`. User waived full-scale rebuild. Outstanding strict acceptance is narrower: live remote rollback and enabled-mode E2E plus strict producer gate; these are not proven by isolated rollback. Preserve existing successful operational acceptance and avoid new Hardened/full regression.


### 2026-12-15 — Isolated enabled-mode E2E GitHub Actions dispatch PASSED
- Driver workflow `.github/workflows/stage15-enabled-dispatch-e2e.yml` run **49451344513** completed **SUCCESS** at commit `0406059500e818ad13c9628607149cf260afb996`.
- Driver issued real GitHub Actions `createWorkflowDispatch` to `.github/workflows/stage15-enabled-dispatch-target.yml`, target run **49451356349**. Target job `verify` completed **SUCCESS** with exact pinned `expected_commit_sha` and nonce checks.
- Scope is **isolated nonproduction enabled dispatch E2E**; this does **not** establish enabled production dispatch or independently accepted strict migration. `automatic_production_rebuild=false` remains unchanged; do not promote to production.
- Railway staging runtime rollback/recovery previously passed: old deployment `04e271c2-f40a-48de-a8df-a13ca5365455`, restored new deployment `65cde74f-21d0-4bb3-922b-1b9504107b8e`. Authenticated remote MCP generation identity before/after rollback remains unverified.


### 2026-12-15 — Authenticated remote MCP live staging rollback probe: 3/3 PASSED; cross-generation NOT proved
- Before rollback: Railway deployment `65cde74f-21d0-4bb3-922b-1b9504107b8e`; GitHub Actions run `49451736764` SUCCESS; authenticated MCP health, initialize and `get_datascrip_context` passed.
- Rollback: Railway deployment `deda18e7-4814-43b4-9385-ea828bedc43a` SUCCESS; GitHub Actions run `49451848167` SUCCESS; authenticated MCP health, initialize and tool passed.
- Restored: Railway deployment `7c54872a-427c-4330-a753-159e41f4d422` SUCCESS; GitHub Actions run `49451966543` SUCCESS; authenticated MCP health, initialize and tool passed. Staging online, 1/1 replica. Production untouched.
- **Critical finding:** all three live MCP responses report **the SAME generation** `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b`. The two Docker revisions differ, but their knowledge generation identity does not. Therefore authenticated **runtime rollback/recovery verification PASSED**, while **cross-generation knowledge rollback remains NOT VERIFIED**. Do not set strict `live_rollback_verified=true` if it requires distinct generation rollback.
- `automatic_production_rebuild=false` remains unchanged.


### 2026-12-15 — TRUE live cross-generation staging rollback and authenticated MCP recovery PASSED
- Core trust fix commit `799c551335cf1c544e241cb0730b20ca1dff6c5e`: runtime receipt must have exact local authenticated HTTP scope and integrity=true before generation binding. Docker/Railway staging deployment `c352700c-ab4d-4e48-96f0-74b6e2247f27` SUCCESS. New generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a` authenticated MCP probe run `49452670058` SUCCESS; artifact `16838357953` digest `sha256:c7acedb8130dc2c18a794b7b51e1b2dd507bb069157c985c0648a734c15e3fcd`.
- **Live rollback to DISTINCT old generation:** Railway deployment `358105d3-3c53-4eef-a5ef-22e9797b814f` SUCCESS, authenticated MCP run `49452821620` SUCCESS, generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b`; artifact `16838288503` digest `sha256:3c904be0289f1ab8d00d52ec72770de3bdca951ebaafd802272b9a704abe2bd9`.
- **Live recovery to exact newer generation:** Railway deployment `40f75ce3-c8f5-4a32-8cbd-90e18c0eb772` SUCCESS, authenticated MCP run `49452941456` SUCCESS, generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`; artifact `16838611477` digest `sha256:79237bcbc89c4996ad9e51c0f6a21343769fd0b5597257dcd37c890d3609a48e`.
- All three probes checked bearer-authenticated HTTPS health, MCP initialize and real `get_datascrip_context` generation identity. Railway staging final state online 1/1. **Cross-generation live rollback/recovery PASSED** at staging scope. Production untouched, automatic production rebuild OFF. This is independent of the historical operational acceptance artifact; do not rewrite historical receipts or claim strict acceptance already issued.
- NEXT: independently verify the three artifact contents and GitHub provenance in a consolidated acceptance producer; reconcile the user's explicit full-scale equivalence waiver with mandatory strict migration gate without fabricating selective/full proof; keep production dispatch fail-closed pending independent acceptance.


### 2026-12-15 — Independent provenance gate for cross-generation rollback PASSED
- New minimal verification producer `.github/workflows/stage15-cross-generation-evidence.yml` commit `6bfba6191c697543bba1bb155f3fedbbc7ff47e9` completed run **49453199998 SUCCESS**, immutable artifact **16839830542**, digest **sha256:3ba6c79cd3cd63dbf3f259e7d2faeaf017ab0b1b7ad17ed135bdbe68c097eb3e**. It downloaded all three real authenticated staging MCP receipts, verified originating successful run/path/branch, artifact ID/digest/nonexpiry, exact receipt phase/deployment/generation, and distinct new→old→new transition. This is independent immutable evidence for **staging live cross-generation rollback**, not production promotion.
- Policy commit `b79546b3b8daea42efc4d67b941be7c395ef0373` records this proof separately from historical operational acceptance, and records isolated enabled-mode dispatch E2E driver run `49451344513` / target `49451356349`. `automatic_production_rebuild=false`, `acceptance_mode=validation_only`, `migration_acceptance_receipt=null` deliberately preserved.
- Strict acceptance still OPEN: current strict gate requires full-scale equivalence marked passed despite explicit user waiver and an independent production migration receipt not issued. Do not silently equate waiver with passed, or treat staging proof as production proof. NEXT: reconcile acceptance criteria and gate in authoritative plan, validate required selective compatibility and failure recovery evidence against existing immutable artifacts, then issue only a truthful scoped receipt if criteria are satisfied. Do not rerun Hardened/full semantic rebuild without evidence it is necessary.


### 2026-12-15 — Strict compatibility/selective reuse/failure recovery evidence audit
- Audited immutable workflow jobs, source differential tests, recovery logs, and strict gate; report: `reports/datascrip/runtime_validation/stage15/STRICT_EVIDENCE_GAP_AUDIT.md` (commit `bf9500f3dbb89b4b15d653f2ba1acf557ca2ca8b`). No new tests or Hardened rebuild.
- Historical 785-candidate integrity PASS (49426990747); conservative compatibility fail-closed PASS and bounded real-source selective/full differential 5/5 PASS (49297917805); isolated checkpoint recovery PASS (49140604481); corrupt-generation refusal PASS (49297917805); authenticated staging cross-generation rollback independently PASS (49453199998).
- Strict migration remains BLOCKED: bounded fixture equivalence is not production-scale selective/full equivalence, and isolated recovery is not production fault-injection. Full-scale equivalence explicitly waived by user and must not be labeled passed. Current strict producer intentionally exits 1 and issues no receipt. No production automatic rebuild, no production promotion. Next: reconcile scoped waiver with authoritative strict acceptance requirements before any gate change.


### 2026-12-15 — Waiver-aware acceptance contract aligned without weakening production gates
- Policy commit `0e3e9871018c22f46d68119502781377d3b39c93` adds `acceptance_contract` distinguishing bounded operational validation from strict production migration; full-scale semantic equivalence is explicitly `waived_by_user`, `claim_proved=false`. Scoped compatibility/selective reuse/recovery evidence is not promoted to production-scale proof.
- `MASTER_PLAN.md` commit `32c6cfcd96e5f103832ef6e9a73abab1c31ea244` records the waiver boundary and immutable security invariants. No test outcomes or existing artifact provenance modified. Trigger decision code and conservative dispatch workflow deliberately unchanged; `automatic_production_rebuild=false`, `acceptance_mode=validation_only`, `migration_acceptance_receipt=null`.
- Strict production migration still BLOCKED pending independent strict producer and production-scoped acceptance. Next: inspect focused policy-only CI and strict gate fail-closed result; do not dispatch production.

- Post-change production guard verified: Stage 15 Conservative Dispatch run `49453779423` SUCCESS; job `152233523842` log explicitly says `Strict migration acceptance is absent; automatic production dispatch blocked`. This is a successful fail-closed gate, not production rebuild acceptance.


### 2026-12-15 — Strict waiver-aware readiness audit executed (no production authorization)
- Workflow `.github/workflows/stage15-strict-migration-acceptance.yml` commit `676aa13d01690b021e637d2d56eac878d5dea662` now downloads independently produced authenticated staging cross-generation rollback evidence, verifies immutable artifact provenance/content, and reports scoped waiver semantics alongside historical strict prerequisites. It **does not** convert staging evidence to production proof, mark full-scale equivalence passed, issue strict acceptance, or change dispatch gates.
- Actual GitHub Actions run `49454081335`: all four artifact downloads SUCCESS; independent prerequisite verification SUCCESS; blocked-readiness artifact upload SUCCESS; final fail-closed enforcement intentionally FAILURE (overall run failure expected). Artifact `16838597708`, digest `sha256:0c33b26ec06265af561209234b796db0134b89fc9de2c12496cfbdce4d5afb99`.
- Verified emitted JSON: `waiver_contract_consistent=true`, `staging_cross_generation_rollback_independently_verified=true`, `staging_evidence_does_not_authorize_production=true`, `production_dispatch_still_disabled=true`; historical registry, operational receipt and authenticated production deployment provenance/content all true. Missing strict gates remain `full_scale_semantic_equivalence_proved=false` (explicit user waiver), `live_rollback_verified=false` (production scope), `enabled_mode_e2e_verified=false` (sandbox passed only). No strict acceptance receipt issued. Production untouched and `automatic_production_rebuild=false`.
- NEXT: evaluate whether Stage15 can close with *operational scoped acceptance* and explicitly deferred production promotion under user waiver; if strict production promotion remains mandatory, obtain production-scoped evidence and explicit authorization before modifying production. Do not repeat bounded tests or full Hardened merely to satisfy the waiver.


### 2026-12-15 — Scoped Stage 15 operational acceptance decision recorded; strict production gate still OPEN
- Policy commit `f39c1f2dd5f2d6229bacffaef2674947d32c1db1` records `acceptance_contract.operational_validation.decision=accepted_with_explicit_waiver` with exact immutable evidence IDs, and `acceptance_contract.strict_production_migration.decision=not_accepted` with four explicit blockers. This is a **scoped decision**, not a new test result, stage-completion claim, or strict production acceptance receipt. `MASTER_PLAN.md` commit `0eee67677f413ee4047a4ec87f0e354873f5b927` explains boundary. Existing 15.5–15.12 checklist remains open.
- Exact blockers: waived/unproved full-scale semantic equivalence, production-scoped live rollback not verified, enabled production dispatch E2E not verified (only sandbox), independent strict receipt absent. Automatic production rebuild OFF; validation-only mode; no production dispatch/promotion, no Hardened rebuild.
- NEXT ACTION: verify conservative production dispatch remains blocked after policy commit; then stop production changes until explicit authorization and genuine production-scope evidence can be obtained. Continue independent nonproduction work only if required by plan.


### 2026-12-15 — Production Railway source-trigger exposure independently confirmed (read-only)
- Railway `describe_service` for production environment `de699456-3058-43af-a356-def7c48477ef`, service `63f5fbb7-b0e0-4398-9e09-a98854a8ed21`: live source `ayabenz/nav2015-agent` branch `datascrip`, `source.checkSuites=false`, Dockerfile builder, `build.watchPatterns=[src/**,data/**,Dockerfile,pyproject.toml,requirements*.txt,uv.lock,.dockerignore,railway.json,railway.toml]`; latest deployment `1155b722-6830-4ef3-ac5f-d78be3ba040a` SUCCESS. No staged Railway changes.
- **Important independent control plane:** GitHub policy `automatic_production_rebuild=false` blocks the Stage15 GitHub dispatch workflow but does NOT itself disable Railway's source-connected production deployments. Changes matching Railway watch patterns may still trigger production deployments independently of Stage15. Do not claim globally disabled production auto-deploy. Do not change Railway production source/watch configuration without explicit authorization and an approved safe deployment plan.
- Scoped operational acceptance remains recorded; strict production migration NOT ACCEPTED. Next production-relevant action requires explicit authorization to disable/isolate Railway source auto-deploy before further changes affecting watched paths, and independent production-scoped acceptance before enabling promotion.


### 2026-12-15 — Authorized Railway production auto-source deploy suppression APPLIED and VERIFIED
- User explicitly authorized disabling automatic Railway production source deployments. Applied live **production-environment-only** `Railway.update_service(watchPatterns=['__stage15_manual_only__/no_auto_deploy.trigger'], staged=false)` to service `63f5fbb7-b0e0-4398-9e09-a98854a8ed21`, environment `de699456-3058-43af-a356-def7c48477ef`, project `aef54bff-13b8-4e79-a3f2-71d13557010c`. Previous watch patterns: `src/**, data/**, Dockerfile, pyproject.toml, requirements*.txt, uv.lock, .dockerignore, railway.json, railway.toml`.
- Independent `describe_service` readback confirmed exact sentinel-only watch pattern and same source repo/branch. `environment_status` reports online, 1 running / 0 crashed / 1 total; unchanged active deployment `1155b722-6830-4ef3-ac5f-d78be3ba040a` SUCCESS. No Railway config staging or new deployment occurred.
- **Scope caveat:** this is a watch-pattern suppression of ordinary source pushes, **not** a native global 'auto-deploy disabled' toggle or disconnected GitHub source. A commit touching the sentinel path may still trigger; manual Railway redeploy and other authorized deployment channels remain possible. Keep sentinel path uncreated. GitHub `automatic_production_rebuild=false` and strict acceptance gates unchanged. Do not assert global deployment impossibility.
- NEXT: maintain production freeze and independently verify remaining strict production acceptance criteria; no production migration or promotion without explicit approval and independently accepted receipts.


## 2026-12-15 — Stage 16 planned: MCP Production Readiness & Functional Validation
- Next active workstream: Stage 16, tasks 16.1–16.8 as defined in `MASTER_PLAN.md`; **PLANNED, 0/8 verified**, no tests or deployments triggered by this planning checkpoint.
- Stage 15 scoped operational acceptance remains ACCEPTED; Stage 15 strict production migration remains OPEN/DEFERRED at user's request. Do not conflate these states or reopen completed Stage 15 scoped checks.
- Starting evidence: Railway production and staging last observed ONLINE 1/1; this is service health, **not** fresh authenticated MCP tools/list or tools/call proof. Reconfirm at Stage 16 execution.
- Queue: 16.1 inventory [P0, pending, depends: authenticated endpoint]; 16.2 tool contracts [P0, pending, depends:16.1]; 16.3 source/graph [P0, pending, depends:16.1]; 16.4 BPR/RBP/Global Analysis [P0, pending, depends:16.1]; 16.5 latency/cache [P1, pending, depends:16.2-16.4]; 16.6 security/reliability [P0, pending, depends:16.1]; 16.7 client E2E [P0, pending, depends:16.2,16.6 and client authorization]; 16.8 final acceptance [P0, pending, depends:16.1-16.7]. Attempts: 0; new Stage 16 workflow/artifact IDs: none.
- Safety: production automatic rebuild OFF, strict acceptance receipt absent, Railway source watch-pattern suppression retained; no promotion or rebuild authorized.
- Exact next action: inventory live MCP tools and source tool registrations, then run bounded authenticated functional probes; checkpoint tool-by-tool evidence and blockers before proceeding.


## 2026-12-15 — Stage 16.1 MCP source inventory checkpoint
- Enumerated 31 actual `@tool` registrations from `src/nav_ai/mcp_server.py`, grouped by context, business evidence, NAV object/graph, trace, agents, candidate reports. Source and Railway configuration evidence published at `reports/datascrip/runtime_validation/stage16/MCP_TOOL_INVENTORY.md`, commit `74e8725d2b9608c95f3740cb0769a95c0a37af5e`.
- Verified `src/nav_ai/mcp_http.py` stateless Streamable HTTP `/` and bearer middleware contract; Railway production/staging active SUCCESS deployments and source repo/branch, `NAV_MCP_BEARER_TOKEN` variable name (not secret value). These are **not** authenticated live `tools/list` proofs.
- Stage 16.1 PARTIAL: source inventory VERIFIED; remote authenticated discovery, exact tool schemas and deployed/source parity PENDING. Stage 16 overall 0/8 fully accepted. No test, workflow, Hardened, deployment or production config changes.
- NEXT: authenticated initialize/tools/list in both environments through an approved secret-safe execution path; then compare remote tool schemas and generation identities. Keep Stage 15 strict migration deferred and production auto-rebuild OFF.


## 2026-12-15 — Stage 16.1 remote MCP inventory automation submitted, trigger not observed
- Added `.github/workflows/stage16-mcp-tool-inventory.yml` commit `90fe9e87e0b018d2033ce28c56d57bf1167bd393`, bounded authenticated MCP initialize + tools/list for production/staging using existing GitHub Actions secret (no token values printed), compares names with 31 actual source registrations and captures inputSchema in artifact.
- Created `.github/stage16-mcp-inventory-request.json` trigger commit `87bb8f866861f234fd1f147f9fd2bdf28df83bdd`, retried with attempt marker commit `1ed25827b631c36f4e5a5c65cf9d9af7db5dae94` after first commit showed no runs. `fetch_commit_workflow_runs` returned **zero** push runs for both inspected trigger commits. Cause not yet established (workflow registration, branch policy or delayed indexing). Do not claim workflow execution or remote inventory acceptance.
- Stage 16.1 remains PARTIAL, 31 repository tools registered; authenticated remote tools/list and schema parity UNVERIFIED. No Hardened, full test suite, Railway deployment or production config change.
- Exact next action: inspect GitHub Actions workflow registration and push trigger restrictions, then obtain a real run ID, inspect logs and artifact. Avoid repeated blind triggers.


## 2026-12-15 — Stage 16.1 ACCEPTED: authenticated production/staging MCP tool discovery
- Verified actual GitHub Actions run `49456109438` SUCCESS, job `152241409406` SUCCESS: remote authenticated initialize + tools/list; production 31 tools source-name parity true; staging 31 tools source-name parity true. Input schemas present and object-typed. No source-vs-remote schema equivalence or per-tool functional result claimed.
- Artifact `16840412657` digest `sha256:c4c9e16c19d601e1b2eaf6d6bbefa3ab5d73db00ec22c1fb240f063f616962e8`, source SHA `1ed25827b631c36f4e5a5c65cf9d9af7db5dae94`. Inventory report updated in `reports/datascrip/runtime_validation/stage16/MCP_TOOL_INVENTORY.md` commit `23bb33ba3aa56f337bd75a92ffdb6e5c38a6a36e`.
- Stage 16 progress: **1/8 accepted**. 16.2 next: validate schema details and bounded positive/negative tool calls, prioritize retrieval, source/graph and failure modes; batch focused checks, no Hardened/full regression unless impacted.
- Stage 15 strict production migration remains deferred, production auto-rebuild OFF. No Railway deployment or production configuration change.


## 2026-12-15 — Stage 16.2 bounded authenticated functional-contract probe SUCCESS, coverage partial
- Added `scripts/workflows/stage16_mcp_functional_contracts.py`, `.github/workflows/stage16-mcp-functional-contracts.yml`, trigger `.github/stage16-functional-contracts-request.json`; CI run `49456564241`, job `152242950368` SUCCESS, source SHA `76e72c736687606fb74ea16bece610dab05fc2ae`.
- Production and staging each: 31/31 tool JSON input schemas structural validation; 9/9 representative tools/call returned non-error content; required-argument rejection verified; unauthorized HTTP 401 verified. Log evidence inspected. Artifact `16839839963`, digest `sha256:c8919e3b95a6bed3210685a65a01168ff1f95d945af7cad4c7547cb0bc64422a`.
- Important limitation: remaining 22 tools not functionally invoked; two positive tool-call envelopes intentionally used invalid process identifiers and did not prove valid business artifact retrieval; full schema semantic equality not proven. **Stage 16.2 PARTIAL**, Stage 16 overall **1/8 accepted**.
- Report `reports/datascrip/runtime_validation/stage16/MCP_FUNCTIONAL_CONTRACTS.md` commit `fba600e750aa14f25551a98f0e80e8c0e6c2da52`. NEXT: complete bounded direct calls for untested tools with source-grounded parameters; avoid full Hardened or unneeded full suite.


## 2026-12-15 — Stage 16.2 remaining 22 tools bounded validation dispatched
- Extended `scripts/workflows/stage16_mcp_functional_contracts.py` with the remaining 22 tools (31 total) using existing Datascrip Codeunit 80/Table 36 source identifiers, canonical BPR artifact ID, bounded graph depth/nodes and result sizes. Commit `5aa4b66317177dbc6226e609d31d20cd5d088cec`; trigger commit `ae7a20e0b121d1abdbe531cf9091ee6da309e47b`.
- Actual GitHub Actions run `49456834411`, job `152243864036`, observed **IN_PROGRESS**; no pass/fail result or artifact yet. It runs production and staging sequentially with 31 read-only tool calls each; no Hardened, production rebuild, deployment or config change.
- Known caveat: `get_candidate_result` uses a deliberately missing ID and some procedure tools use an object target, so a business-level unavailable status is not equivalent to successful source retrieval. Inspect actual response statuses and report precisely; do not mark Stage 16.2 accepted solely on HTTP/MCP envelope success.
- NEXT: inspect run completion, logs and artifact, classify per-tool responses and fix only actionable failures. Stage 16 remains 1/8 accepted pending 16.2 verification.


## 2026-12-15 — Stage 16.2 31-tool expansion failure diagnosed; focused recovery underway
- Run `49456834411` completed FAILURE; job `152243864036`; artifact `16841426790`, digest `sha256:c83ee1dc4a47a77e909b2cb220c7a55ffc7e2bcbb35fb8470b4226d46e86ae43`. Logs show production 24/31 MCP calls with non-error envelopes and staging 24/31; same seven failures: `get_procedure_details`, `get_object_source`, `get_procedure_source`, `explain_condition`, `trace_process`, `run_code_intelligence`, `investigate_nav_issue`. 31/31 schema structure checks passed both. A non-error envelope is not semantic success; some cases intentionally use missing/invalid IDs.
- Diagnostic script isolated these seven; first diagnostic run `49458114215` failed due introduced Python syntax error (literal escaped newline); corrected in commit `23eec1ccdd2d26dafd87bf1ecbd49a6cef98ff05` after diagnosis, without altering application MCP source.
- Corrected focused diagnostic run `49458191101`, source trigger commit `b11efca3da14ef0df628954679737ee12100198e`, last observed IN_PROGRESS; job `152248398350`. No result claimed yet. NEXT: inspect its sanitized error output, identify actual source procedure IDs and valid object targets, correct cases and rerun bounded verification. No Hardened or production rebuild.
- Stage 16.2 PARTIAL, Stage 16 1/8 accepted. Stage 15 strict migration deferred, automatic production rebuild OFF.


## 2026-12-15 — Stage 16.2 focused failure diagnosis evidence
- Seven-tool diagnostic run `49458191101` FAILED after completing requests: five tools returned MCP `isError` and two timed out (`trace_process`, `investigate_nav_issue`) in BOTH production and staging. Artifact `16842247835` digest `sha256:736af292263a97701d965d716c2d8cb203ae46d1ce3dead63788855b43e0880c`. The diagnostic run itself failed because production had a timeout, while staging reached diagnostic completion.
- Focused five-fast-tool diagnostic run `49459484812` SUCCESS (diagnostic workflow only, **NOT functional acceptance**), commit `db3cd7d521165a3e4a5818fb95e032c72b306adb`. Logs: production and staging both returned MCP tool-level `Error executing tool <name>` for `get_procedure_details`, `get_object_source`, `get_procedure_source`, `explain_condition`, `run_code_intelligence`; error details are suppressed by MCP wrapper. No proof whether invalid target identity, missing index/source or implementation fault.
- NEXT: derive exact valid canonical object and procedure identifiers from authenticated search results or pinned source index, then run focused positive calls. Investigate timeout root causes separately with strict budgets. Do not rerun all 31 or Hardened. Stage 16.2 PARTIAL, Stage 16 1/8 accepted.


## 2026-12-15 — Stage 16.2 canonical target discovery underway
- Root-cause evidence from run `49459484812`: five tools return MCP tool-level `Error executing tool ...` identically in production/staging with Codeunit 80 / invalid procedure target; trace_process and investigate_nav_issue previously timed out at 100 seconds. No application bug conclusion yet.
- Updated bounded diagnostic to query live `search_symbols` for Sales-Post, `search_object_source` for Sales-Post, `get_object_details` for Codeunit 80, and `list_candidate_results` with limit 1, storing sanitized response excerpts in workflow artifact. Script commit `b4fe5c98428ae1c105442e396e8261766ef085e1`, trigger commit `608f15c6661a5dd766f70b0ba34de4bd22c527d7`.
- GitHub Actions run `49459849011`, job `152253908847` observed IN_PROGRESS; no completed result asserted. NEXT: inspect discovery output and derive real canonical procedure ID, then test only affected tools with bounded calls. Do not rerun Hardened or full test suite.
- Stage 16.2 PARTIAL, Stage 16 1/8 accepted. Production auto-rebuild OFF.


## 2026-12-15 — Stage 16.2 verified source target discovery and focused retry
- Canonical discovery run `49459849011` job `152253908847` FAILED overall because staging request failed. Production `search_symbols` returned actual `Codeunit 80 Sales-Post`, source `codeunit/Codeunit80.txt` lines 1-7846; `get_object_details` returned 150 procedures and concrete procedure ID `Codeunit 80.AdjustFinalInvWith100PctPrepmt` at line 3350. Production `search_object_source` returned MCP tool-level isError; `list_candidate_results` returned 785 completed candidates, 0 remaining and pinned generation path `/app/knowledge/datascrip/generations/383f95c0a428c9693a5e31bef`. These are discovery results, not proof of source retrieval.
- Updated focused five-tool test to use source-verified procedure `Codeunit 80.AdjustFinalInvWith100PctPrepmt` for procedure detail/source and condition; retained object identity `Codeunit 80` for object source and agent. Script commit `87138a78a8e6c092cb72ffb0b9b0ff327c012f9a`; trigger commit `e203cee82e819e1387ac962cbe51acd91a74499a`.
- GitHub Actions run `49460355307`, job `152255594820` observed IN_PROGRESS. NEXT inspect per-tool success/error and staging response, then address actual failures separately. No Hardened, deployment or production rebuild. Stage16.2 PARTIAL, Stage16 1/8 accepted.


## 2026-12-15 — Stage 16.2 source-backed retry outcome
- Run `49460355307`, job `152255594820` completed FAILURE. Production using verified `Codeunit 80.AdjustFinalInvWith100PctPrepmt`: `get_procedure_details` and `explain_condition` returned `status=answered` with source-index evidence. `get_object_source`, `get_procedure_source`, and `run_code_intelligence` still returned MCP `isError=true` / generic `Error executing tool`. Staging failed before per-tool calls; no staging acceptance. Artifact `16842595653`, SHA256 ZIP `7fd6ca76a5784d9e128462e79dd31cf1b3e9d5d8212a24dae61a6787077211ff`.
- Confirmed `mcp_server.py` dispatches source calls via `agent_contract.call_tool`, while source-index details and conditions work. Failure may involve source file access, snapshot paths or implementation; **not established**. The tool error is generic; investigate Railway service logs and knowledge generation source paths before changes. Two timeout tools remain unverified.
- NEXT: inspect deployment logs for exceptions and verify immutable knowledge generation includes actual source files; repair underlying source access if proven, then run only failing source tools and bounded timeout cases. Do not run Hardened, full regression or production rebuild. Stage 16.2 PARTIAL; Stage 16 1/8 accepted.


## 2026-12-15 — Stage16.2 five failing tools recovered using Railway root cause
- Railway production runtime traceback confirmed test inputs invalid: `get_object_source` and `get_procedure_source` require `max_chars` in 1000..16000 (tests used 600); `run_code_intelligence` requires intent `object_details` (tests used `get_object_details`). No source file access issue was evidenced. Verified supported intent in `src/nav_ai/agent_tools.py` CODE_INTENTS.
- Focused run `49461525174` completed SUCCESS; job output shows all five source-backed calls `get_procedure_details`, `get_object_source`, `get_procedure_source`, `explain_condition`, `run_code_intelligence` returned non-error with actual Codeunit 80 source and procedure evidence on BOTH production and staging. Source script commit `1f6fe8329c6168cb6bc195040f1abf66fd5768c4`, trigger commit `11c1f2c678532dccb544b329f909c6cfd3a68e87`.
- Remaining Stage16.2 gaps: `trace_process` and `investigate_nav_issue` timed out in previous 100-second probes; original 24/31 pass means only MCP envelope, not all semantic acceptance. Need bounded focused timeout diagnosis and semantic validation of previously weak/negative cases. Stage16.2 PARTIAL, Stage16 1/8 accepted. No Hardened or production rebuild.


## 2026-12-15 — Stage16.2 seven failed tools recovered, semantic gate remains
- Focused run `49461795991` completed SUCCESS on production and staging for both previously timed-out tools: `trace_process` and `investigate_nav_issue`, using canonical `Codeunit 80.AdjustFinalInvWith100PctPrepmt` instead of tracing the entire Codeunit 80. `trace_process` returned answered/high confidence, 1 procedure, 0 edges, truncated=false; `investigate_nav_issue` returned success/answered with static audit evidence (not runtime root-cause proof). Script commit `46852931fe244194ce089b78e45ced54a0de3aca`, trigger `a7a3df1cfd7228c367488e4715ba68bd82b460a4`.
- Combined with successful five-tool run `49461525174`, all seven initially failing MCP calls have now returned source-backed successful results in BOTH environments with corrected parameters. The original 24/31 had envelope-level success only; some used intentionally invalid IDs and therefore do NOT satisfy full semantic contracts. Stage16.2 remains PARTIAL pending validation of positive source/artifact cases and consistent report; do not count this as 31/31 semantic acceptance.
- NEXT: consolidate cases into one canonical contract matrix; for 24 earlier tools distinguish answered vs error/empty and use existing candidate/artifact IDs from registries, then acceptance report. Continue Stage16.3 afterward. No Hardened/full regression or production rebuild.


## 2026-12-15 — Stage16.2 consolidated semantic matrix in execution
- Confirmed Stage16 acceptance requirements from MASTER_PLAN.md: 16.2 needs bounded positive/negative contracts, response shape, result limits and provenance for every critical MCP tool; envelope-only success insufficient. Previous seven failures resolved in both environments by runs `49461525174` and `49461795991`.
- Consolidated authenticated 30-tool read-only matrix (`CASES` + `REMAINING`, except `get_candidate_result` pending real candidate ID) using canonical sales_order process, Codeunit 80 object/procedure, corrected 1200-char source bounds, supported agent intent and 30s per-tool request timeout. Captures semantic status, provenance hints and sanitized response excerpt, with schema/auth negative checks. Script commit `3515bbd639eb0b22a9102a159588606689dd0111`, trigger `a561f4b160fa3f28d925c3d04abc61a8c496ed65`, workflow `49462419606`, job `152262500116` observed IN_PROGRESS.
- NEXT: inspect completed report, classify actual semantic success/unavailable/error; derive valid candidate ID from registry and validate get_candidate_result. Repair only evidenced defects, then advance Stage16.3/16.4. No Hardened or full regression. Stage16.2 PARTIAL.


## 2026-12-15 — Stage16.2 functional-contract acceptance (composite evidence)
- Consolidated run `49462419606` SUCCESS (artifact `16841619867`, digest `sha256:b11597026fba1d0364c072666da5a39ae6a1fc7d4d69e13e57db91f8219626cc`): all 31 remote tool schemas match source in production and staging; 30 tools invoked with real bounded inputs, 28 returned semantically positive/available in both, 2 returned explicit semantic errors despite HTTP success. `get_analysis_coverage` returned expected `partial` because max_citations=5 of 119, 5 verified and 0 unverified; NOT a data corruption failure. Authentication 401 and invalid required arguments rejected in both.
- Focused run `49462719093` SUCCESS: `search_symbols` with query `Sales-Post` returned intent `symbol_search`, 20 symbol candidates, including source `codeunit/Codeunit80.txt` in both environments. `search_object_source` with canonical `Codeunit 80` returned one match and exact source SHA256 `5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198` in both. Previous `sales` query was correctly rejected as ambiguous, not a source failure. `list_candidate_results` revealed real candidate `Codeunit 103`, completed.
- Focused run `49462815287` SUCCESS: `get_candidate_result` for registry-confirmed `Codeunit 103` returned actual completed candidate report `candidates/Codeunit_103.md`, generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`, source SHA `1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd`, analysis fingerprint `f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06` identically in production/staging.
- Earlier focused runs `49461525174` and `49461795991` verified seven originally failing source/agent/trace tools on both environments with corrected canonical procedure `Codeunit 80.AdjustFinalInvWith100PctPrepmt`, max_chars >=1000, supported specialist intent. Together these runs supply positive tool-level functionality for **31/31 registered tools** across production/staging, with schema, bounded results, provenance, invalid argument rejection and 401 auth checks. This is COMPOSITE evidence, not a single 31/31 green semantic suite.
- Stage16.2 functional contracts ACCEPTED based on composite evidence. Stage16.3 source/graph correctness ACTIVE; 16.4-16.8 pending. Stage16.1 previously accepted. Stage15 strict migration remains OPEN; automatic production rebuild disabled. NEXT validate pinned object source line spans, procedure graph edges, SHA/fingerprint consistency and source citations; then BPR/RBP artifact lineage. Do not run Hardened or full regression.


## 2026-12-15 — Stage16.3 source SHA and citation boundary verification
- Workflow `49462977032` completed SUCCESS in both production and staging. The five authenticated tools `search_object_source`, `get_object_source`, `get_procedure_source`, `get_procedure_details`, `trace_process` were cross-checked, not merely envelope-tested. Exact source SHA256 matches across source search/object/procedure: `5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198`; source `datascrip.zip!/codeunit/Codeunit80.txt`; object lines 1-7847; procedure `Codeunit 80.AdjustFinalInvWith100PctPrepmt` lines 5807-5832, citation `datascrip.zip!/codeunit/Codeunit80.txt:5807-5832`; graph trace target canonical and answered. Both environments report immutable knowledge generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`. Script commit `25617b9608cc2275b8d8c5b16fcf898dbaef9fbb`, trigger `b61a18b3260928fe41215625696f5aea246d887a`.
- Stage16.2 ACCEPTED via composite 31/31 functional evidence from runs `49462419606`, `49462719093`, `49462815287`, `49461525174`, `49461795991`. Stage16.3 ACTIVE/PARTIAL: need representative nonzero call edges/dependency cross-check and source fingerprint/graph consistency before acceptance. Stage16.4+ pending. No Hardened/full regression or production rebuild.


## 2026-12-15 — Stage16.3/16.4 accepted, Stage16.5 measured
- Stage16.3 ACCEPTED: run `49463305964` SUCCESS both production/staging; actual `Codeunit 80` graph has 131 direct callees, 12 callers, `Table 36` 723 usage records, known CALL edges `Codeunit 22.CollectValueEntryRelation` and caller `Codeunit 5760.PostSourceDocument`; exact graph digest `ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6`, source fingerprint `ed9d032b21575d6ae0737fa806c74940d2827383f038b380292f68bac8d7557a`, checkpoint identity `60a86ae243347758aeb462375f87d6a8ae12bff7dc72e87f4f37cf785ee440ac`, generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`; runtime_verified=false. Earlier source pointer SHA/line citation validation run `49462977032` SUCCESS.
- Stage16.4 ACCEPTED: run `49463478635` SUCCESS both environments; canonical `datascrip:bpr:sales_order` digest `cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4`, source SHA `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`, zip SHA `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, analysis fingerprint `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`; 119/119 citation spans verified, 0 unverified, exact BPR reader equality, invalid artifact ID fail closed, identical generation, no runtime proof claimed. Stage16 accepted 4/8 (16.1-16.4).
- Stage16.5 run `49463579273` SUCCESS both env for 4 read-only query pairs. Production first/repeat ms: reconstruction search 43.3/48.6 (cache_hit=true both); evidence retrieval 45/71.5; object source 38.7/53.1; recursive trace 73.1/88.8 (checkpoint_reused=true second). Staging first/repeat ms: search 47.4/65.1 (cache_hit=true); retrieval 86.3/94.2; object source 53.3/43.2; recursive trace 93/87.1 (checkpoint_reused=true second). Exact generation/fingerprint consistent across repeats. These are warm-ish repeated remote measurements, NOT true cold-cache proof; Stage16.5 PARTIAL pending cold measurement/baseline decision. No measured bottleneck warrants optimization or rebuild.
- NEXT Stage16.5 establish whether cold cache can be measured without disruptive cache reset; if not record limitation. Stage16.6 security/reliability tests and Stage16.7 client E2E. Preserve automatic production rebuild OFF, no Hardened/full regression.


## 2026-12-15 — Stage16.5/16.6 measured, 16.7 client access blocked
- Stage16.6 security/reliability ACCEPTED on authenticated HTTP MCP: workflow `49463718739` SUCCESS both environments. Invalid bearer and absent bearer both HTTP 401; missing source `Codeunit 999999` returns semantic `error` / `NAV_SOURCE_UNAVAILABLE`; invalid source max_chars=1 rejected at MCP input validation; invalid process returns `invalid_process`; missing artifact returns `invalid_artifact_id`; valid read remains success. Existing Railway production/staging endpoints are live and responding, no credentials leaked.
- Stage16.5 PARTIAL: run `49463579273` SUCCESS on 4 representative read-only query pairs in both environments, source/generation identity invariant and recursive checkpoint reuse true. Run `49463814283` SUCCESS on new query key: production 200.1/202.6 ms and staging 216.4/209.2 ms, both calls `cache_hit=true`, same artifact digest/source SHA/generation and result count=2. This does NOT establish a truly cold cache; no production cache reset performed. No measured regression or source divergence; no optimization warranted. Need a safe cold-cache metric or explicit documented limitation before 16.5 acceptance.
- Stage16.7 BLOCKED for ChatGPT-client E2E: authenticated GitHub Actions HTTP MCP discovery and invocation already verified, but no NAV2015 MCP client/connector tool is exposed in this chat's available tools; cannot assert native ChatGPT MCP E2E. Requires supported connector installation/authorization. No credentials should be pasted into chat.
- Stage16.8 final acceptance OPEN pending 16.5 cold-cache criterion and 16.7 client E2E authorization. Stage16.1-16.4 and 16.6 accepted (5/8); 16.5 partial, 16.7 blocked, 16.8 open. Stage15 strict migration remains OPEN and auto production rebuild OFF. No Hardened/full regression, deployment, or production rebuild.
- NEXT: check whether existing Railway/app metrics can distinguish cold cache without mutating production; document measured limitation if not. Seek supported ChatGPT MCP connector authorization for 16.7; then publish final acceptance matrix with evidence and blockers. Preserve immutable generation.


## 2026-12-15 — Stage16 acceptance evidence published; remaining gates explicit
- Published authoritative evidence matrix `docs/stage16-mcp-acceptance-evidence.md` (commit `3f6aa1b30f65506d4ffaa555a3a41c4fe3903d19`), covering all 31 tools, exact focused workflow IDs, source/graph and BPR identities, bounded latency samples, security outcomes, missing evidence and blockers. Corrected diagnostic script's top-level report status to `diagnostic_complete` rather than incorrect `partial_or_failed` when both environments pass (commit `52dc2f543641d39ca75419fac133f45549f2a3cb`); this is report-only, no deployment/rebuild.
- Railway service resource metrics inspected read-only for last hour: production CPU current 0.001299 avg 0.136630, memory current 0.265 GB avg 0.338 GB; staging CPU current 0.001554 avg 0.264389, memory current 0.281 GB avg 0.499 GB. These metrics cannot establish cold cache. New-key repeat probe `49463814283` still showed `cache_hit=true` both calls, both environments; Stage16.5 PARTIAL.
- Plugin directory search for custom MCP server connector returned no matching NAV2015 connector; current ChatGPT tool inventory has no NAV2015 MCP client action. Stage16.7 BLOCKED pending supported custom connector registration and explicit user/admin authorization. HTTP protocol E2E from GitHub Actions is separately verified; do not claim native ChatGPT E2E.
- Current acceptance: Stage16.1,16.2,16.3,16.4,16.6 ACCEPTED (5/8); 16.5 PARTIAL, 16.7 BLOCKED, 16.8 OPEN. No production rebuild, cache reset, deployment, or secret exposure. Exact next action: user/admin authorize NAV2015 custom MCP client connector; perform native ChatGPT tool discovery/invocation; obtain safe true cache-miss measurement or explicit criterion waiver, then final acceptance. Stage15 strict acceptance remains deferred and auto production rebuild OFF.


## 2026-12-15 — Stage16.1–16.6 verified; native ChatGPT client authorization is sole remaining acceptance blocker
- Railway production deployment `1155b722-6830-4ef3-ac5f-d78be3ba040a` and staging deployment `40f75ce3-c8f5-4a32-8cbd-90e18c0eb772` both SUCCESS from exact source commit `799c551335cf1c544e241cb0730b20ca1dff6c5e`, independently read from Railway deployment metadata. Later docs/CI commits SKIPPED for Railway deployment; no rebuild.
- Stage16.5 isolated cache run `49464761958` SUCCESS: first `cache_hit=false`, second `cache_hit=true`, 35 sections, digest/source SHA and search output identical. Run `49464904747` SUCCESS: isolated cold 13.73ms and warm 0.35ms; production cold latency NOT inferred. Prior authenticated remote repeat-query latency and cache provenance runs `49463579273`, `49463814283` SUCCESS. 16.5 ACCEPTED scoped to measured representative queries, no cache reset.
- Stage16.4 portfolio expansion run `49464995430` SUCCESS both environments: all eight canonical process artifact IDs (sales_order, purchase_order, warehouse, sales_return, p2b, purchase_return, general_journal, cross_cutting) retrieved with status success and identical source SHA `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d` / generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a`; completed candidate Codeunit 103 positive. No runtime semantics claimed.
- Authoritative MASTER_PLAN.md 16.1–16.6 checked, 16.7/16.8 unchecked; evidence matrix `docs/stage16-mcp-acceptance-evidence.md` updated with deployment, full process portfolio, isolated cache latency. **6/8 accepted**, Stage16.7 BLOCKED because native NAV2015 MCP connector unavailable/unauthorized in this ChatGPT session; 16.8 OPEN. HTTP MCP E2E through GitHub Actions remains separately verified, cannot substitute for native client.
- Exact next action requiring user/admin: register and authorize a supported custom MCP connector to `https://nav2015-agent-production.up.railway.app/` with secret bearer configured outside chat, expose it to this conversation, then invoke `tools/list`, `get_datascrip_context`, `get_object_source` Codeunit 80 and `retrieve_business_evidence` sales order and compare pinned source SHA/generation. Until authorization, STOP condition external blocker. Keep Stage15 strict migration OPEN, automatic production rebuild OFF, no deploy or secret disclosure.


## 2026-12-15 — Stage16 native ChatGPT OAuth staging evidence
- Native connector exposes 31 tools; get_datascrip_context, get_object_source (Codeunit 80 lines 1–15), retrieve_business_evidence (sales order, limit=3, max_chars=2400) succeeded directly in ChatGPT after user OAuth authorization. 4696 indexed objects, 785/785 completed candidates. Initial retrieval limit=1/max_chars=500 returned invalid_limit; corrected request succeeded.
- Railway staging deployment 9e541e24-bc19-4f76-af64-96c352a7c8c8 SUCCESS, branch stage16-oauth commit b5089499de4d3b4debab0231419d6ad3a33e9c80. OAuth discovery/negative smoke run 49471271820 passed on earlier staging deployment. Auth0 callback and user-delegated API grant corrected; staging audience and exact client ID corrected. No secrets recorded.
- Native generation 692bedd3e96df7655c8ce1346005382f3437708bf62b65eb28d0a45a05a1f7e5 consistent across three tools; prior generation 383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a differs. Codeunit80 SHA256 5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198 and sales_order artifact SHA256 cc87edaf41f9ca5800159db57a7d2806ee9f6f41302183933b68bed125808fd4 match baseline. ZIP SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86 matches. Lifecycle compatibility explicitly unproved; no full equivalence claim.
- 16.7 native staging client functional criterion PASS; 7/8 accepted in scoped staging integration. 16.8 OPEN: verify legacy bearer on latest staging deployment, review OAuth implementation and generation identity, reconcile final matrix; production OAuth not deployed or authorized. Preserve Stage15 strict gate and automatic production rebuild OFF. No Hardened/full regression.


## 2026-12-15 — Stage 17 initialized; native MCP baseline observed
Record reproducible native MCP baseline, source/generation identities and scored representative questions.
- [ ] 17.2 Intelligent Query Planning: Route object, process, mutation, error, impact and comparison intents to appropriate evidence.
- [ ] 17.3 Hybrid Knowledge Retrieval: Combine existing exact symbols, canonical reports, candidates, graph and source; semantic index only if justified.
- [ ] 17.4 Evidence Fusion & Graph Correlation: Normalize object identities and correlate actual reachable callsites; distinguish unrequested graph from failed correlation.
- [ ] 17.5 Adaptive Recursive Reasoning: Bound targeted tracing by relevance, time and node budget; preserve partial diagnostics.
- [ ] 17.6 Automatic Gap Resolution: Resolve mandatory unanswered claims with bounded follow-up retrieval; never equate ready with complete.
- [ ] 17.7 Claim-Level Semantic Verification: Verify claim-specific source spans, branches and mutations; distinguish static from runtime.
- [ ] 17.8 Context-Aware Answer Generation: Produce concise relevant answers with citations and explicit unresolved claims.
- [ ] 17.9 Retrieval & Response Optimization: Measure latency and payload against baseline; preserve compatible artifacts and security.
- [ ] 17.10 Real-World NAV Question Acceptance: Score representative NAV questions >=90/100 with zero critical unsupported claims; focused CI and native staging E2E.
No source changes, CI or deployment performed in this checkpoint. Stage 16 final acceptance remains open.


### Stage 17 posting intent correction — 2026-12-15
Native MCP reproduced Sales Order posting with source evidence incorrectly routed to object_or_source. Fix a669f99 routes posting/post without explicit numeric NAV object to business_process, preserving impact priority; d62bf42 extends existing classifier regression cases. Focused CI and native validation of the new revision pending. No Hardened, production deployment or acceptance claim. Next: inspect focused CI and validate staging output against exact deployed revision.


### Candidate pipeline optimization — isolated testing (2026-12-15)
Stage 17 paused. Branch optimize-candidate-pipeline from e7313e085e36. Standalone Hardened-derived workflow datascrip-candidate-inventory-testing.yml created at 30a33254c9b4: manual only, read-only repository, exact-fingerprint/checksum Global Analysis reuse from datascrip, independent candidate artifact discovery, no registry push, staging or downstream dispatch. Test-only candidate code changes do not require new Extended Validation; input provenance remains checked. Next: register/dispatch workflow if available, benchmark prepare/bootstrap/workers/aggregate; runtime validation pending. Production Hardened unchanged.


### Standalone candidate baseline — verified run 49551082539
All 785 candidates completed, 32/32 workers successful; aggregate and finalize successful. Prepare 67s, bootstrap 75s, worker wall span 522s, aggregate 373s, finalize 5s (1042s excluding inter-job gaps). Summary 283s, 0 cache hits/785 misses, ZIP download 34s (1,051,682,168 bytes verified). Shard 0 468s, Codeunit 80 candidate 378.86s, interprocedural CALL effects 66.9s/1480 edges. Primary optimization: parallel independent summary metrics with deterministic merge, then profile heavy candidate and scheduling. No production changes; equivalence and speedup not yet tested. Pinned source fetch fix f37ada1 verified.


### Codeunit 80 focused optimization
Fresh single-candidate push benchmark; depth 5, nodes 1000, interprocedural depth 2. Opt-in cProfile cumulative output (9f4f439). Pending runtime profile, hotspot fixes, independent parallelism, Kotlin evaluation, unprofiled baseline comparison. Production unchanged.


Codeunit 80 profiling run 49560975806: prepare passed, bootstrap job 152601540196 failed Ruff F823 (local shutil import shadowed module import). Removed local imports; retry fresh single candidate. Profile and optimization remain pending.


Codeunit 80 run 49561791807: worker success, aggregate lifecycle count mismatch. cProfile 603.02s, json.dumps 457.716s cumulative, report writer 287.602s. Standalone experiment: compact report JSON via runtime patch, scheduled reuse count from verified lifecycle plan, profiling disabled for timing. Output bytes will differ; semantic comparison pending. No production changes.


Run 49565317424 worker 152617482479 failed stale lifecycle input evidence: scheduled reuse count incorrectly controlled index download. Restore discovered count for downloads, use separate scheduled count for aggregate validation. Retry compact JSON benchmark; no tracing executed in failed run.


Isolated JSON benchmark: workflow datascrip-json-serialization-benchmark.yml, pinned artifact 16890683884 from run 49561791807, three iterations each stdlib pretty/compact, orjson pretty/compact, msgspec; round-trip equality. Trigger f64f9c5. Largest retained JSON may be compacted; no tracing or production changes. Results pending. Prior compact tracing run 49566193186 cancelled.


Verified JSON benchmark run 49567188598 job 152622521568 SUCCESS. Dataset objects/Codeunit_80.json 2175607289 bytes. Median seconds: stdlib pretty 55.877113, compact 10.484056, orjson pretty 1.709422, compact 1.210175, msgspec 1.396436. All three round trips per method equal. Compact 1156682513 bytes; pretty 2175607288 bytes. Recommend orjson compact for report output, preserve fingerprint serialization; runtime compatibility and end-to-end validation pending. No production changes. Next: test checkpoint JSON and actual writer compatibility, then one focused Codeunit 80 run.


Integrated orjson==3.11.5 compact bytes writer for business process report in standalone bootstrap runtime only (8595a5b); preserve newline, default=str and original fingerprint serializers. Trigger bb319b4 for fresh Codeunit 80 without cProfile. Checkpoint serialization unchanged. End-to-end timing, native type compatibility and semantic equivalence pending; experimental artifacts not approved for canonical reuse or production.


P1-P4 testing runtime batch 3e48b5b: compact orjson report/inventory/checkpoint writers with stdlib fallback, checkpoint read, shared fresh condition result, memoized immutable source_parse digest. External schema and digest format unchanged. Partial scope: on-disk normalization and other deepcopy/memoization sites not implemented; other pipeline scripts still stdlib. Focused Codeunit 80 validation pending; experimental output not canonical. P2 separate encoder comparison superseded by user direction.


P1-P4 batch run 49571677015: worker 152641973943 success, targeted smoke success; run status completed/success. Codeunit 80 duration 118.06s vs 378.86s baseline (3.21x), CALL effects 18.9s vs 66.9s, ZIP 32093563 vs 57836393 bytes. 128 objects, 998 procedures, 1628 edges, 1480 analyzed edges unchanged. Remaining uninstrumented post-CALL phase 80.5s. Artifact 16896541483. Phase timing only, no cProfile; semantic equality and full P1-P4 scope pending. Next: compare existing artifacts without tracing, inspect post-CALL hotspots. No production promotion.


Equivalence run 49573841179 job 152646338918 failed orjson allocation parsing 2.176 GB report. Retry with ijson streaming event digest (order-sensitive; mismatch requires investigation, not proof of semantic inequality). No retracing. Baseline archive SHA verified. Condition phase instrumentation a59f056 pending next focused run.


Verified equivalence run 49574067436 SUCCESS: report streaming digest d593f08856e7f24a97c919200c4753c0c21ac67dbf7bfa8666c3c11996dad19f and checkpoint digest 1c5e7448319499ab8216f31771d4ee7d7dcd472f574d93366783d14a07c98108 match baseline exactly under streaming event normalization. P1-P4 implemented subset accepted for Codeunit 80 testing only. Remaining scope unchanged; next focused condition phase optimization. No production promotion.


Condition key optimization 7f45d0b: reuse exact stdlib encoded source/table context fragments, incremental SHA256 preserving original separators. Assumes context remains unchanged during condition loop; verify retained artifact equivalence before acceptance. Focused Codeunit 80 trigger 5e06b89, phase timing enabled. Record filter and parallel execution unchanged. No production changes.


Run 49574933034 in_progress/null: worker success, Codeunit 80 91.32s vs 118.06s (22.65% reduction), baseline 378.86s (4.15x). CALL effects 19s, post-CALL pre-condition interval 32.84s, condition 18.86s, cache validation 1.90s. Coverage 128 objects/998 procedures/1628 edges/1480 analyzed unchanged. Artifact 16897128401, ZIP 32093565 bytes. Latest semantic comparison pending. Next target filter analysis. No production changes.


Interprocedural memoization batch b47c988: reuse exact JSON fragments for direct_binding source descriptors, var_local source and filter_local table metadata; identity cache retains references. Assumes descriptors read-only; preserve existing digest bytes. Added separate record filter timing. Trigger d3dd563, Codeunit 80 only. Performance and semantic validation pending; no parallel execution or production change.


Combined optimization: 7e92296 parsed source reuse, batched procedure SQL, cached filter maps with defensive copies; 2c33b5c runtime bundle includes trace_filters. Shared top-level cache validation identity memo added. Parallel procedure/CALL analysis and further deepcopy elimination remain unimplemented; no claim of full five-point completion. Focused testing only, equivalence pending.


Optimization batch 2026-12-15: bounded two-thread ordered executor.map for direct CALL binding (thread-local parser caches), independent VAR local summaries and per-round propagation; Record filter local and per-round propagation; condition analysis tasks (isolated tree, protected parsed object cache, ordered merge); batched SQLite procedure rows; shared parsed-source reuse; per-key thread locks for memo cache; identity-safe checkpoint cache reuse. Full multi-process CPU acceleration is NOT claimed (Python GIL). Runtime patch files: scripts/workflows/apply_candidate_testing_optimizations.py and scripts/workflows/apply_candidate_parallel_testing.py; workflow bootstrap bundles patched trace_filters and trace_interprocedural. Tests/equivalence pending. Production and canonical untouched; worker count=2 to bound RAM. Acceptance gate: Codeunit 80 testing workflow success, report and checkpoint semantic equality, profiling improvement or reasoned rollback; stop if unsafe.


Bootstrap failure run 49578943876 job 152666144220: generated source_discovery.py SyntaxError line 957 near safe_cache after parallel transformation. No candidate tracing was started. Added precise generated-code diagnostics in commit 966020c and triggered focused retry commit 4d34947, run 49579700888. Acceptance still blocked pending source syntax fix, run success and report/checkpoint semantic equivalence; production unaffected.


Run 49579700888 bootstrap job 152668321179 failed generated Python syntax: a 12-space substring removal matched inside the 16-space `condition_analysis_count` line, preserving four stray spaces before `except` (generated source line 957). Fixed removal order in 15f4202 and removed duplicate original `procedures.append(item)` in 9baeff5. Focused retry ccc15fb triggered. No tracing was executed in either failed bootstrap; no artifacts produced. Verify syntax and worker results before acceptance.


VERIFIED focused tracing run 49580307694 (commit ccc15fb): prepare/bootstrap/worker/aggregate/finalize success; targeted smoke confirms exactly one Codeunit 80 candidate, full inventory not published. Candidate tracing 55.22s versus 378.86s original baseline (6.86x, -85.42%) and 91.32s previous successful optimized run (39.53% faster). Interprocedural CALL 15.10s, interprocedural filters 6.90s, conditions 15.20s, checkpoint validation 1.69s. Trace coverage unchanged: 128 objects/998 procedures/1628 edges/1480 analyzed; truncated at existing max_nodes=1000. ZIP result artifact 16898999703, inner zip sha256 be523ec68082dad3852bd51ac737631e55861a336497b10d3820f1d7815533a7, targeted smoke artifact 16899008437. Streaming semantic equivalence run 49581366804 pending; no production changes or canonical promotion. Parallel analyzer runtime 2 threads, per-thread parsing caches and per-key locks; deterministic output check pending.


ACCEPTED — Candidate pipeline five-area focused optimization, 2026-12-15. E2E standalone candidate workflow run 49580307694, tested commit ccc15fb7a90117d53d1dffb9df5b9d9ad7393ab8: prepare/bootstrap/worker/aggregate/finalize SUCCESS; targeted smoke verified 1 candidate (Codeunit 80); no full inventory publication, no production changes. Tracing 55.22s vs baseline 378.86s (6.86x, -85.42%); vs previous success 91.32s (-39.53%). 128 objects/998 procedures/1628 edges/1480 analyzed, max_depth=5, max_nodes=1000 unchanged. Phases: CALL 15.10s, Record filters 6.90s, conditions 15.20s, checkpoint validation 1.69s. Result artifact 16898999703; targeted smoke artifact 16899008437. Semantic equivalence run 49581366804 success, two independently downloaded artifact ZIP checksums valid: objects/Codeunit_80.json baseline=optimized Merkle SHA256 8e9ef52683ec174eff097b0589d41110d2054b3a413e02c2ef67ec5528590935; checkpoints/Codeunit_80.json baseline=optimized SHA256 31193b38db9bb186b7d5cd03b49b1752b7f089bfcf793577a2450c65c8422479. Comparator ignores JSON object member order but preserves array ordering, values and types; avoids whole-2GB JSON in RAM. Five scoped areas implemented: bounded ordered two-thread local filter and propagation, direct CALL binding and VAR local/round analysis, per-procedure conditions, cached parsed source and batched SQLite procedure lookup, memoized cache validation. Source parser caches worker-local, per-key memo locks, parsed-object cache locked, no process copies; GIL limits general CPU throughput but actual workload speedup verified. Bootstrap syntax failures 49578943876 and 49579700888 resolved by commits 15f4202 and 9baeff5; final run and equivalence green. Acceptance LIMITED to Codeunit 80 focused testing; no 785-candidate E2E/full regression and no canonical/production promotion. Stage17 remains paused. Subsequent work only upon separately defined scope.


2026-12-15 prepare/bootstrap targeted optimization (testing branch only): baseline successful run 49580307694 prepare 70s (restore artifact cache 27s + post-save 8s), bootstrap 75s (pip environment build 23s, npm artifact uploader 13s). Commits 3971aa7 and 7c381de conditionally skip oversized download-cache restore for push-triggered Codeunit80 run while preserving GitHub artifact manifest validation/provenance, collapse duplicate pip commands into one solver pass without pip upgrade, overlap independent npm/pip installation, npm ignore scripts/audit/funding. Commit fcb88c6 triggers focused run 49584375571. Baseline Codeunit80 trace 55.22s and report/checkpoint semantic equivalence had passed previously. Goal reduce pre-tracing overhead with identical protections, no full 785-candidate rebuild or production modifications. Acceptance pending actual step timings and Codeunit80 workflow result; if failure debug root cause and correct.


Prepare/bootstrap speedup batch on testing branch. Run 49584375571 verified prepare 38s (was 70s), bootstrap 70s (was 75s): conditional artifact-cache bypass for targeted push; pip+node concurrent install and single solver pass. Worker/aggregate outcome pending at checkpoint. Second experiment commit 8bf0df8 switches Python bootstrap to pinned astral-sh/setup-uv action SHA 36300bab3f61b84e19f32b6bd26b7897f3c7e951 (v10.4.2), uv version 0.13.6, disables uv cache, retains editable .venv and pinned orjson; trigger commit 19cac80 run 49585305016, currently pending behind prior run due concurrency. Verify first run and second uv bootstrap plus worker before claiming acceptance; do not change production or rerun 785 candidates.


PREPARE/BOOTSTRAP OPTIMIZATION ACCEPTED (focused standalone testing, Dec 15 2026). Baseline successful candidate run 49580307694: prepare 70s, bootstrap 75s, combined 145s. Intermediate pip/npm-concurrent run 49584375571 succeeded: prepare 38s, bootstrap 70s, Codeunit80 generated 97.12s (run-to-run worker variability; do not attribute to installer); targeted aggregate passed. Final uv runtime run 49585305016 (commit 19cac80675fdf6962e3f4e67b3f0ba1a0398e5cb) completed SUCCESS with prepare 33s, bootstrap 58s, combined 91s = 54s/37.24% faster than baseline, 54.0%? calculate separately; Codeunit80 generated 63.59s and same coverage 128 objects,998 procedures,1628 CALL edges,1480 analyzed; aggregate targeted smoke validated exactly one candidate; full inventory NOT published. Artifact 16901069381 sha256:9e2fc7153e6ca7641504b719fedecadc2851d487b67f9367a5f1610b08fdcf62, smoke artifact 16902304093 sha256:6ab889c787a047e29afa533117b34554c418a52c76749e9742806f829943b7ff. Optimizations: skip expensive `.cache/nav-artifacts` restore/save on push-triggered targeted tests only (not manual production-style runs), one resolver pass for dev+orjson; npm install with safe flags and overlap independent pip/uv install, pinned setup-uv action SHA 36300bab3f61b84e19f32b6bd26b7897f3c7e951 (v10.4.2) with uv 0.13.6 and cache disabled. No changes to analyzer code or production hardened, no rerun 785. Fingerprint/provenance/lifecycle verification and worker aggregate smoke pass. Prior semantics-equivalence run 49581366804 applies to same analyzer implementation; no new full 2GB semantic comparison (dependency-install-only change). Note worker tracing varied across runs (55.22s prior /97.12s intermediate /63.59s uv), so claim is startup time improvement only. Further runtime build caching is deferred because cache restore cost/provenance changes might outweigh benefit for focused single-candidate runs.


### 2026-12-15 — Targeted prepare/bootstrap optimization (testing branch)
- Scope: `optimize-candidate-pipeline`, Codeunit 80 standalone testing only; no production or `datascrip` promotion.
- Baseline: run `49585305016` success; prepare 33s, bootstrap 58s; install/uploader step 20s.
- Patch: commit `8064e20e9b70d2b28771d3dafca94bcf7c96132c` replaces `python -m venv --copies` with pinned `uv venv` in bootstrap.
- Test trigger: commit `c899878ebefc9e4ff4cb275673254a1b8cb80844`; run `49596126057` in progress at checkpoint.
- Acceptance pending: inspect prepare/bootstrap timing, Codeunit 80 worker, final job status, candidate manifest and artifact equivalence; no unverified performance claims.
- Next: collect run `49596126057` evidence and improve prepare using measured slow steps; do not run full hardened or unrelated regression.


### 2026-12-15 — Prepare source-fetch removal / dual benchmark
- Patch commits `58a47456047f3cda327eec838a7d6951655ad071` (planner SHA format validation) and `562f85eba0356685d3b4032bc997832228d73742` (remove redundant prepare `git fetch`). Verified upstream Global Analysis manifest/checksums remain mandatory, and bootstrap still fetches the source commit for extraction.
- Earlier run `49596126057`: prepare completed success in 43s, bootstrap completed success in 60s; environment build step 18s. No wall-time improvement established against previous 33s/58s baseline.
- Combined test trigger `fd8a1ec4ac02ca816e95298195c5e147c627eb80`; run `49596635152` pending at checkpoint.
- Pending gate: confirm combined prepare/bootstrap success and timings, Codeunit 80 candidate equality, complete worker/aggregate/final status. Keep changes on testing branch until evidence is sufficient.


### 2026-12-15 — Combined startup optimization validation result
- Combined testing workflow `49596635152` on commit `fd8a1ec4ac02ca816e95298195c5e147c627eb80` **SUCCESS**: prepare, bootstrap, Codeunit 80 worker, aggregate targeted smoke, and final status all completed successfully.
- Measurements: prepare 38s (17:02:54–17:03:32 UTC), bootstrap 69s (17:03:36–17:04:45 UTC); Python env/uploader build 17s. Historical baseline run `49585305016`: prepare 33s, bootstrap 58s, env build 20s. No end-to-end startup speed improvement established; observed prepare slowdown is influenced by checkout/API latency.
- Artifact evidence: retained `candidate-result-Codeunit_80` (16908586591), `candidate-manifest-Codeunit_80` (16906363906), `targeted-smoke-evidence` (16908865456), all unexpired. Aggregate targeted smoke passed; raw cross-run SHA256 comparison was not independently performed in this checkpoint.
- Changes validated on testing branch only. Production/Hardened remains unchanged.
- Next: profile checkout, exact-source archive restore, and environment dependency install; reduce startup critical path without rerunning existing tracing or full regression unless changes require bounded Codeunit 80 integration verification. Confirm artifact equality with digest comparison before claiming canonical equivalence.


### Startup transport optimization — pending CI
- Commit `5b75becff26b5ce08f4b009c877c160b7996ea65`: reuse checked-out source archive only if its Git blob matches the pinned producer commit; fetch commit metadata with blob filtering; fallback to exact source extraction and verify blob. Fast gzip for Python environment and disable redundant outer compression on three gzip transport artifacts.
- Trigger `2efaffd2bc8141b730fd2fd6e2e2e835a4e13dec`: targeted Codeunit 80 only. Pending timing and artifact equivalence; no production promotion.
- Next: inspect CI and compare against 33s prepare / 58s bootstrap baseline; investigate dependency caching only if measured beneficial.


### Sparse bootstrap checkout experiment — pending targeted validation
- Run `49601780680`: prepare and bootstrap completed successfully for source archive blob reuse and transport compression; Codeunit 80 worker was still running at inspection; final artifact equivalence not yet established.
- Commit `0b19ff0a101261e9ae43aa7b3634d2b42c373253`: bootstrap checkout uses partial clone (`filter: blob:none`) and sparse working tree for `.github/actions`, `scripts`, `src`, `pyproject.toml`, `data/input`. All Git tree fingerprints and pinned source archive Git blob verification remain unchanged.
- Trigger commit `3ad7b32d36d180fca2c7e6591d91fac98e5fd9f0` requests targeted Codeunit 80 run. Acceptance: bootstrap checkout shorter than approximately 9 seconds and output artifacts checksum-equivalent; check CI before promotion. No Hardened/full regression/production promotion.


### Codeunit 80 critical-path reduction (targeted; pending validation)
- Run `49601780680`: prepare/bootstrap/worker/aggregate/finalizer all succeeded. Worker trace step 17:25:31–17:27:07 UTC (~96s); aggregate restore artifact cache 17:27:24–17:27:40 UTC (~16s); bootstrap npm+uv installation ~14s. Measured bottleneck is worker tracing, not only bootstrap.
- Run `49602440083`: sparse bootstrap checkout step improved from ~9.4s to ~2.0s in its logs; complete acceptance and artifact SHA equivalence still pending.
- Commit `1027a8dc268cbc7fe0fdf3736faf5a308c7c4bd7`: skip heavyweight cross-run NAV artifact cache for Codeunit 80 targeted aggregate, use partial-clone sparse aggregate checkout. Retains current-run ZIP download, exact lifecycle validation, candidate checksums, smoke validation, and upload evidence.
- Trigger `9757447deb8359232ad657d8727ca853d7f833fc`: targeted Codeunit 80 comparison run. Next: inspect run, verify smoke artifacts/checksums; optimize trace hot spots through profiling only if exact output is preserved. Do not run Hardened/full regression for startup experiments.


### Prepare/bootstrap critical-path optimization (2026-12-16)
- Verified prior targeted run `49603321885`: all required jobs succeeded. From job logs prepare checkout 17:33:46–17:33:54 (~8.7s), prepare last upload starts 17:34:08 (~25s of steps). Bootstrap checkout 17:34:23–17:34:24 (~1.2s); Python+Node dependency build 17:34:29–17:34:36 (~7.4s), bootstrap last upload begins 17:34:45 (~23s after checkout).
- Commit `a3f956acc9fb700c83db1e8e7582fae5a32f49d5`: prepare partial clone/sparse checkout for `scripts`, `src`, `pyproject.toml`, published report directory. The Git commit tree remains available for fingerprint calculation; zero-work report files remain in checkout. Bootstrap installs project runtime, `ruff>=0.11`, and pinned `orjson==3.11.5`, excluding unused pytest/dev extras; static lint still runs. No tracing semantics modified.
- Trigger `4a29b6339affad1e0bc3f0bb53663ac0a646ffb3` tests Codeunit 80 on dedicated testing branch. Acceptance pending: prepare/bootstrapping wall clock, checksums/equivalence with baseline, targeted smoke. Do not promote to production without verification. Avoid unnecessary Hardened/full suite.


### Concurrent candidate prepare and dependency bootstrap (2026-12-16)
- Commit `2fa9b301977c06c618eeb0b216a31e31d9cc30fd` creates independent `runtime-prepare` job alongside `prepare`. Its sparse checkout installs Python 3.11 runtime + pinned uv/project dependencies, Ruff, orjson and npm uploader concurrently, verifies CLI and archives immutable dependency bundles under current workflow run ID.
- `bootstrap` now waits for both jobs, restores the same tarred Python venv and npm dependencies, retains exact pinned source blob, source-object cache, index provenance, tracing instrumentation, and existing worker artifact contracts. Removed redundant `setup-uv`/pip/npm install from sequential bootstrap. `runtime-prepare` runs even for a zero-pending planning result; verify impact before enabling for all workflows.
- Trigger `b6652e259a8eee7ba8d702e8600f28d9da3dbe7e`, CI run `49618216783` queued at inspection. Validation pending: job DAG parallel overlap; restored venv and node modules; smoke candidate artifacts SHA256/provenance equivalence; true end-to-end critical-path timing. No production changes or full Hardened rerun.


### Rollback parallel prepare experiment — user requested
- User reported that splitting `runtime-prepare` from `prepare` made startup slower; the experimental parallel workflow is rejected for now.
- Commit `07c391d79e8de882e08fa31170f1b9721e726d5d` restores `.github/workflows/datascrip-candidate-inventory-testing.yml` byte-for-byte to the tested pre-parallel blob `8cc33b5fb51bf837d2875b8ec215193cd495b283` (ref `4a29b6339affad1e0bc3f0bb53663ac0a646ffb3`). Sequential prepare -> bootstrap -> workers returned; previously implemented sparse checkout, minimal dependencies, and targeted aggregate optimizations preserved.
- No new heavy Codeunit 80 run triggered for this exact rollback. Prior targeted validation `49607566742` is the reference workflow; the parallel run `49618216783` is historical evidence only. Next action: use restored sequential design; if optimizing, measure critical path and avoid extra runner/artifact transfers.


### Sequential prepare/bootstrap profiling — 2026-12-16
- User-requested fresh run triggered via `.github/candidate-testing-request.txt`, commit `818a949b99a1448e41a2128b5017660c29cc9200`; targeted run `49619087766`.
- Observed successful prepare job `152809087723`: 18:47:00.945 to last action 18:47:28.608 (~28s action path, ~31s until post-cleanup); checkout ~8.05s, candidate artifact discovery 18:47:14.409–18:47:19.900 ~5.49s, reusable manifest validation 18:47:19.900–18:47:25.054 ~5.15s.
- Observed successful bootstrap job `152809540710`: 18:47:40.016–18:48:20.530 (~40.5s action path); pip/npm/venv build 18:47:49.005–18:48:00.956 ~11.95s; 4 artifact upload actions 18:48:09.331–18:48:20.530 ~11.20s; source cache restore/verify and compression and tracing instrumentation fill the remainder. Combined sequential steps ~69–72s excluding runner scheduling.
- At checkpoint the worker and aggregate were not yet confirmed complete; do not mark artifact equivalence verified. No additional changes to build logic in this profiling run. Next: inspect final run status, candidate manifests/artifacts; measure each costly substep and optimize only evidence-backed bottlenecks.


### Concurrent four bootstrap artifact uploads — targeted experiment
- Workflow commit `19b7a2f36929a8a8b1b89bb6e803423a322cdebd`: replace four sequential `actions/upload-artifact@v7` steps with one Node `@actions/artifact@6.3.1` Promise.allSettled uploader on the same bootstrap runner. Preserve names `candidate-source-objects`, `candidate-tracing-runtime`, `candidate-analysis-indexes`, and `candidate-python-env`, each suffixed by the current run ID, with retention 1 day and compression 0. Directory input expanded as stable sorted regular-file paths; empty inputs fail; any failed upload fails the job. Worker download contracts unchanged.
- Test trigger commit `f97aca83846ad67e6d5637c7ab3792c28fd345b6`, workflow run `49620116349`. At checkpoint prepare still in progress; bootstrap timing, artifact listing and Codeunit 80 targeted equivalence not yet verified. Baseline sequential upload segment ~11.2s in run `49619087766` and baseline workflow remains runnable via git rollback.
- Next: confirm bootstrap upload logs and four matching artifact IDs; inspect worker and aggregate success, verify artifact digest equivalence; compare wall-clock bootstrap upload segment and fallback if regression.


### Parallel bootstrap upload validation — confirmed 2026-12-16
- First test run `49620116349` failed bootstrap before any upload because plain Node shell lacked `ACTIONS_RUNTIME_TOKEN`; root cause verified in job logs. Fix `e082b7621c091efe5bf510434bea523d4abfd352` exports scoped `ACTIONS_RUNTIME_TOKEN` and `ACTIONS_RESULTS_URL` through masked github-script step, matching the existing worker credential pattern.
- Targeted Codeunit 80 re-test run `49620553517`, trigger `b111b63b0b0fa1071bc0bb413cb730c1025f09ad`: prepare and bootstrap succeeded. Four concurrent upload IDs: tracing-runtime `16917484941`, source-objects `16917769557`, analysis-indexes `16918177004`, python-env `16916134883`; all present and not expired in GitHub artifact listing. `BOOTSTRAP_UPLOAD_TOTAL_MS=2422`; baseline four sequential upload steps ~11.2s (`49619087766`), ~78% reduction for this step. Worker successfully downloaded and restored all four uploads, passed cache/index/venv validation; at checkpoint trace running and aggregate/semantic equivalence pending.
- No Hardened or production promotion. Next: verify worker and aggregate success, smoke artifact checksum identity, and mark full targeted acceptance only after evidence.


### Worker checkout partial clone benchmark — 2026-12-16
- Audited `datascrip-candidate-inventory-testing.yml`: exactly one checkout each in prepare, bootstrap, workers, and aggregate, while finalize/report-failure require none. Prepare/bootstrap/aggregate already use blob:none sparse checkout; worker previously used sparse non-cone checkout without blob:none.
- Commit `568ff8b62567504eb9b94b941a7fb89a3d97b023`: worker adds `fetch-tags: false` and `filter: blob:none`, preserving all existing exact sparse patterns, target commit SHA, and analysis code paths.
- Targeted Codeunit 80 trigger commit `bc86925301bf0024fd877dd2b43870210bef948b`, run `49621998767`. Baseline successful run `49620553517`: worker checkout started 18:55:35.513 and next step 18:55:40.013 (~4.5s). New worker elapsed/benchmark and final output equivalence pending at checkpoint. No Hardened/full regression/production deployment.


### Measured worker partial clone profiling — completed 2026-12-16
- Compared successful targeted Codeunit 80 GitHub Actions runs `49620553517` baseline and `49621998767` worker `blob:none` experiment; all prepare, bootstrap, worker, aggregate, finalizer succeeded, with aggregate `Verified 1 targeted candidates`.
- Checkout action elapsed (group to next step) baseline vs experiment: prepare 7.23s vs 9.42s; bootstrap 3.64s vs 2.22s; worker 4.50s vs 4.31s; aggregate 7.69s vs 8.86s. Worker-only gain ~0.19s; total checkout across jobs worse by ~1.76s, likely run variance on unchanged jobs. No evidence of meaningful improvement from worker blob filter.
- Workflow time runner prepare start to aggregate end: 18:54:12.691–18:58:09.536 (~236.85s) baseline vs 19:01:15.263–19:04:57.861 (~222.60s) experiment; unrelated run variance, cannot attribute 14.25s benefit to checkout.
- Exact source archive SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86` and global fingerprint `2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6` unchanged, 4,696 source objects verified. Candidate result ZIP SHA256 changed (`75c1168e...` vs `bc045bf1...`) and targeted smoke artifact ZIP digest changed; semantic or normalized artifact equivalence NOT independently verified. No production promotion or Hardened rerun. Next step: avoid broader checkout rewrites; use stable run comparisons and inspect content-normalized candidate output if exact equivalence is needed.


### Worker artifact transfer coalescing — 2026-12-16
- Commit `6f2b9c344408c7b94fec336a1fed78a171837ddc` replaces six sequential current-run worker `actions/download-artifact@v8` steps with one digest-validating `pattern: candidate-*-${github.run_id}` download step (`merge-multiple: false`), then symlinks the original expected directories. The existing reusable-checkpoint download, SHA-256 source verification, lifecycle plan validation, Python runtime restore, and tracing remain unchanged. Artifact names and producer upload format unchanged.
- Targeted Codeunit 80 trigger `c486bb6d83783720b8195f4c2914e4623655f65f`, run `49624054574`. Last observed prepare succeeded and bootstrap in progress. Acceptance pending: worker batch download digest verification, source/index/runtime restore, Codeunit 80 tracing, targeted smoke aggregate success, elapsed download comparison and output checks. Baseline run `49621998767` worker bootstrapping used six separate current-run downloads between 19:02:45 and 19:02:55 UTC, with further restore steps; do not claim improvement before log comparison.


### Worker artifact download coalescing — validated 2026-12-16
- Targeted workflow run `49624054574` finished SUCCESS for prepare/bootstrap/worker/aggregate/finalize; smoke aggregate log states `Verified 1 targeted candidates; full inventory not published`. Test commit `c486bb6d83783720b8195f4c2914e4623655f65f`, implementation `6f2b9c344408c7b94fec336a1fed78a171837ddc`.
- Baseline worker run `49621998767`: checkout-to-trace ~14.79s (19:02:40.726 to 19:02:55.514 UTC), post-checkout-to-trace ~10.48s. Optimized worker run `49624054574`: checkout-to-trace ~6.44s (19:12:23.550 to 19:12:29.994 UTC), post-checkout-to-trace ~5.27s; ~8.34s total worker initialization reduction, of which ~5.21s is post-checkout artifact setup. Checkout alone was variable (~4.31s vs ~1.17s), not attributable to artifact downloader change.
- Worker restored all 4 bootstrap bundles, immutable Global Analysis, lifecycle plan, and reuse index through one digest-verifying `actions/download-artifact@v8` pattern download. Source cache verified 4696 NAV objects and exact source SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`; fingerprint `2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6`. Worker traced and uploaded candidate result/manifest; aggregate validated Codeunit 80. ZIP bytes differ across reruns due to run-specific packaging; normalized semantic equivalence has not been independently established. No production deployment, no full Hardened rerun.
- Next: retain measured worker optimization; focus future optimizations on trace condition analysis and interprocedural phases, avoid peripheral checkout rework. Any production promotion requires acceptance evidence.


### Codeunit 80 condition/interprocedural hot-path experiment — 2026-12-16
- Baseline successful targeted run `49624054574`: interprocedural CALL effects ~18.4s, record filters ~8.31s, condition analysis ~17.65s. Existing executor uses 2 bounded threads and preserves ordered results.
- Commits `548e224e537e33bd47b99b75eb156b28759591d6` and `ceb75587999a2189fbcea9a6ae1bbcb83f07ab9e` cache immutable parsed-object procedure-name indexes in condition tasks, parsed global-variable declaration strings and default source table IDs once per object; interprocedural VAR analysis similarly reuses a source-procedure index across seed/composition rounds. Duplicates remain lists for the preexisting strict uniqueness validation; locks protect condition-index initialization and ordered-map semantics are unchanged.
- Commit `7bce2f1a7e55b2280ff421beb4a916c1b8b5a0c1` carries patched `var_mutation.py` into shared tracing-runtime bundle used by the worker. No production branch, full Hardened rerun, or tracing contract change.
- Targeted workflow test trigger `100dbb6b05a676600d0eca9e55d9aeb4ae1c9603`, run `49625517978` in progress (prepare running at inspection). Acceptance pending: bootstrap patch anchors/compile/lint, Codeunit 80 phase elapsed comparison and worker/aggregate smoke validity; inspect semantic results if available. If regression or failure, repair then rerun targeted only.


### Codeunit 80 CALL-binding caching follow-up — 2026-12-16
- Targeted test run `49625517978` completed SUCCESS for prepare/bootstrap/worker/aggregate/finalizer after condition/VAR lookup indexing. Worker measured CALL effects 18.2s (baseline 18.4s), interprocedural filters 8.15s (baseline 8.31s), condition analysis 15.51s (baseline 17.65s), 998 condition tasks. Condition index is a verified 2.14s / ~12.1% improvement in one run; CALL effects remained essentially unchanged.
- Commits `1f1d31da0dbbcdb0db7c16addc27b128033499dc` and `eb5d01724010bdb88825446027cdf929f7463816` cache direct-call binding caller receiver types, parsed candidates, callee procedure-name lookup, and same-object unqualified calls per worker-private cache. Exact callee spelling remains in cache key to preserve emitted evidence; prior call-binding semantics, ordering, source checks and procedure uniqueness validation are retained.
- Commit `8bab6b866c97af52998fff4682196b40e5f06ab1` includes patched `interprocedural.py` in shared worker runtime. Targeted Codeunit 80 retest trigger `39e8ae5e99347b59f66f0c669ba8fe1e8291453c`, run `49626545094` started (prepare in progress at checkpoint). Acceptance pending: patch anchor compile, worker/aggregate successful, measured CALL/condition phases and semantic equivalence; keep full Hardened and production disabled for test.


### Completed: targeted condition analysis + interprocedural CALL optimization — 2026-12-16
- Testing branch `optimize-candidate-pipeline`. Implemented cache reuse per parsed object for procedure name resolution, variable globals and source table ID; per worker for caller `_record_types`, direct call candidates and qualified/unqualified callsite parsing, with exact callee spelling preserved. Worker runtime bundle includes modified `var_mutation.py` and `interprocedural.py`. Bounded ordered concurrency and immutable result semantics retained; no new unbounded global caches.
- Run `49625517978` (trigger `100dbb6b05a676600d0eca9e55d9aeb4ae1c9603`): all required jobs success; CALL 18.2s, condition 15.51s, filters 8.15s.
- Run `49626545094` (trigger `39e8ae5e99347b59f66f0c669ba8fe1e8291453c`): all required jobs success, targeted aggregate validated Codeunit 80; CALL **13.8s**, condition **15.66s**, filters 8.36s, trace command 62.6s. Baseline `49624054574`: CALL 16.6s, condition 16.84s, filters 7.37s, trace 65.0s. Procedure count 998, CALL edges 1628, analyzed edges 1480, 128 objects and truncation unchanged; note one-run runtime noise.
- Direct artifact comparison: baseline result ID `16919248807`/manifest `16919118851`; optimized result ID `16921616519`/manifest `16919029324`. Normalized semantic equivalence VERIFIED: 3,104 local cache entries same key and canonical-value hashes; non-cache portions of both large JSON payloads byte-identical; candidate progress and process inventory only changed elapsed duration; candidate metadata and Markdown exact SHA match. Manifest only differences: ZIP artifact ID, bytes and ZIP SHA256. Debug metadata varies by timestamps/PID. Raw ZIP digests remain different, appropriately not claimed equal.
- Pending none for this scoped testing experiment. Production promotion not requested/performed; stage-level full acceptance remains governed by project authoritative plan. Evidence exported in this conversation as `nav2015_codeunit80_optimization_evidence.json`.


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

### 2026-12-16 — Summary aggregation optimization in validation
- Baseline: 49629678319 success, 785/785 candidates, summary 186.78s / aggregate 221s; zero cache hits, 785 misses.
- Implemented on `optimize-candidate-pipeline`: bounded four-thread independent ZIP checksum/decompression/JSON metric parsing with ordered deterministic fold (commit `36b2d54597cfcb61c2e199b05cb4cc608cc066e3`).
- Trigger commit `50e943595879ede7fc3a50ff58b569e07c28053b`; full candidate testing run `49634307905` started; verification pending. NOT yet proven faster/equivalent, no Hardened/production publication.

### 2026-12-16 — Summary aggregation performance acceptance VERIFIED
- Baseline all candidates: run `49629678319` success, summary ~187s, aggregate 221s. Bounded four-thread run `49634307905` success, summary 174s. Four-thread + native JSON decoder run `49636407348` success, summary 142s (~24% faster than baseline).
- Compared all 790 snapshot files for baseline and both optimized runs. Final candidate summary JSON and Markdown are byte-for-byte equal (summary JSON SHA-256 `981584d0e239f35a7e1135d10403e34f15d35cbfecd70c4c0aa8de71e9ef74ff`). Cache metrics/clusters equal; exact fingerprint unchanged; coverage 785 completed, 0 remaining. Changed files limited to registry provenance/receipt and script cache identity.
- Aggregate-only `orjson` setup passed; native JSON parser retains stdlib fallback outside the workflow. Verified production rebuild remains disabled. Artifact download 64–170s is a separate remaining bottleneck.


### Persistent reusable ZIP bundle — pending acceptance (2026-12-16)
- Standalone testing only: workflow commit `bbff7caa`, bundle implementation `56f1abb3`, import fix `4abdd0d5`, full-catalog seed trigger `7ecd7538`.
- Restore prior bundle into existing result cache only after exact validated index size/SHA-256 match; individual fallback retained. Build ZIP_STORED bundle only with complete local registry digest coverage.
- Next: verify seed run and bundle artifact, trigger second all-candidate run, inspect restored count and timings, compare summary hashes with baseline. No production or Hardened changes; acceptance pending.

- 2026-12-16: User requested rollback of single/sharded bundle transport to per-candidate downloads. Workflow adb76d42, downloader 7dd8b5aa (retains shared rate-limit cooldown), inventory utilities 48e36974. Existing bundles retained as historical artifacts; no production change. CI verification pending.

- 2026-12-16: Consolidated raw manifest cache in standalone testing (3019ba81, 711a6984). Seed triggered at 22762918; subsequent full reuse benchmark and lifecycle equivalence pending. Result ZIP transport remains individual. No production change.

### 2026-12-18 — Worker-side candidate summary metrics, exact-output performance acceptance (testing branch)
- Implementation: shared deterministic condition metrics from `build_candidate_inventory_summary.py` computed once in `run_candidate_inventory_shard.py`, bounded 2 concurrent detail parses/shard. Aggregate matches SHA-bound per-worker metrics to verified candidate ZIP metadata, uses deterministic summary cache/receipt with legacy ZIP fallback. Core commits: `8eb4418`, `c424056`, `7d68f08`.
- Focused parity/syntax CI [#50328203544](https://github.com/ayabenz/nav2015-agent/actions/runs/50328203544) SUCCESS.
- Full 785-candidate optimized rebuild [#50328312997](https://github.com/ayabenz/nav2015-agent/actions/runs/50328312997) SUCCESS: all 34 workers, 785/785 metric receipts authenticated, consolidated metadata 785 entries, summary 785/785 completed. Compact manifest artifact `17241588691`; immutable aggregate snapshot `17242555154`.
- A/B comparison [#50330455416](https://github.com/ayabenz/nav2015-agent/actions/runs/50330455416) SUCCESS versus baseline #50322864220: summary JSON SHA256 `981584d0e239f35a7e1135d10403e34f15d35cbfecd70c4c0aa8de71e9ef74ff` identical; Markdown SHA256 `e54ebfe352cc09072827636cf04855f1352790e06d34a001b10f467dcf0f9e42` identical; 785/785 trace/metric cache values equal and clusters identical. All 785 candidate ZIP digests differ between runs, so bytewise candidate ZIP equivalence was NOT asserted.
- Timing baseline to optimized: Build Summary 166s -> 1s (candidate loop wall 165.468s -> 0.150s); Aggregate 231s -> 94s; full workflow 669s -> 600s (~10.3% faster), despite worker span 366s -> 426s (60s longer, including worker metrics). Summary still reports 785 cache misses by existing accounting, but 785 worker metrics avoid decompression/reparse. No observed workflow OOM; peak RSS not yet measured.
- Acceptance: VERIFIED for testing-branch summary exact equivalence and measured speed. Not production deployment; production promotion still gated by authoritative Stage 15 acceptance and authenticated remote evidence.

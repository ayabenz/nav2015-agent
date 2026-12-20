## 2026-12-21 — Universal unseen-question AQ: transitive VAR, source-grounded answer and quoted anchors (SCOPED VERIFIED / AQ NOT ACCEPTED)
- GENERAL ROOT CAUSE: generic questions referring to exact but unnamed source literals were diluted by short query tokens/OR FTS ranking. A new independent reverse-cause holdout without object or procedure IDs initially returned 5/8; 3 misses classified as retrieval, not CFG/synthesis. Added generic quoted-phrase AND FTS anchor over existing contentless SQLite index followed by mandatory original source ZIP exact phrase verification; no per-question or object-ID mappings, no new Hardened index rebuild.
- GENERALIZED CODE CAPABILITY: src/nav_ai/transitive_var_lineage.py traces positional VAR actual→formal across bounded multi-CALL paths with source citations, cycle/depth limits and fail-closed unresolved CALL. src/nav_ai/interprocedural_bindings.py captures source-cited field assignment target and RHS text as unverified value expression; src/nav_ai/source_graph_walk.py and universal_orchestrator.py expose bounded graph lineage. src/nav_ai/graph_answer_synthesis.py renders query-relevant partial IF→ERROR/TESTFIELD and multi-hop VAR source observations with explicit static/runtime caveats; original-source provenance and only exposed graph citations required.
- Regression: focused AQ #50688344463 SUCCESS 87/87, including graph answer synthesis, transitive VAR, false scope, negative calls, field assignment and exact phrase FTS. Earlier source-file syntax patch failed; fixed fully before acceptance. Original Datascrip #50688685709 SUCCESS: 4696 objects / 3333131 source statements; 523/523 independent target method checks, 67/67 independently verified field assignment citations, 20/20 procedure recall, 7/8 procedure-name local causal holdout, 8/8 NEW unseen error-message causal source-answer holdout with NO object/procedure names, across Codeunit/Table/Page/Report/XMLport/Query, against preset >=75% threshold.
- Evaluation honesty: initial 20261226 Codeunit-only no-ID error-message cohort 5/8; after fix 8/8 on SAME cohort is regression not generalization. Excluded exact previous cohort and expanded independent 20261227 holdout across object families, 8/8. Earlier separate syntactic causal holdout 8/8 not full business truth. The independent benchmark checks source-conditional expected lines and cited answer observations, not runtime feasibility, end-to-end business semantics or completeness.
- GHCR pinned public runtime image CI #50688344475 SUCCESS, sha256:e85551f91f231c77a8187d79b672aad7314e65216946e5c983c08ba67efb054b. Railway STAGING deployment a8c38a51-ffc2-4e03-883c-c600b3d9f04d SUCCESS healthy, OAuth and source volume unchanged. Authenticated staging E2E #50687823812 latest attempt SUCCESS 7/7 existing citation/retrieval and 3/3 source-first graph/citation/VAR/CFG answer schema; artifact 17391571903. Production remains on datascrip, automatic production rebuild OFF.
- ACCEPTANCE GATES OPEN: comprehensive IF/ELSE/CASE/loops CFG and branch feasibility, transitive VAR with proven value origins and field effects beyond possible syntactic writes, unrelated business-domain semantic gold accuracy, unknown/unanswerable abstention and actual configuration membership, staging negative/rollback. AQ PARTIAL / NOT ACCEPTED; do not promote to production.
- NEXT: independent broad multi-domain unseen semantic answers without source phrase/procedure hints; full CFG and field flow proof with negative controls and untouched holdout. Reuse verified existing source generation; do not rerun Hardened for question issues.

---
## 2026-12-20 — Universal source-first reasoning generalization checkpoint (PARTIAL / NOT ACCEPTED)
- OBJECTIVE: answer unseen arbitrary NAV questions using original source, typed symbol/call graph, local control-flow, VAR dataflow and verified claims. BPR is disabled by default and remains an optional explicit historical artifact.
- GENERAL ROOT CAUSES fixed: legacy canonical BPR fallback changed API contracts (21 old tests failed; restored legacy API and routed new default through universal source-first entrypoint); tool-inventory fixture lacked an added public tool; old report heading was not stable artifact contract. Legacy regression #50635249822 PASS 115 tests (1 deselected), not merely ignored failures.
- GRAPH ROOT CAUSES fixed: object-wide receiver declarations leaked between procedures; target Codeunit method existence was guessed; one large object consumed entire 120-edge budget after two visited objects; cited claims sometimes lost supporting references when source citation projection truncated at 120. Implemented scope-aware symbol resolution incl VAR parameters, target-method declaration from original source, fair bounded BFS with Codeunit priority, and claim-first citation projection.
- REASONING CAPABILITIES added: bounded positional VAR actual/formal bindings and syntactic possible-write witnesses, with no runtime execution assertions; conservative local IF→ERROR/TESTFIELD/write source witnesses. CASE/ELSE used to suppress later valid standalone IF evidence; generic recovery now resets inherited unproven scope but allows independent IF→effect, with relevance-ranked candidate selection instead of first-N-only source rules.
- Focused AQ #50636905113 PASS 74/74; original Datascrip #50636925201 PASS: 4696 objects, 3,333,131 statements, 20/20 procedure discovery, independent exact target-procedure oracle 523/523. Prior development/debug causal sample 20261222 was 3/8 and MUST NOT count as holdout. NEW untouched 20261224 procedural adjacent IF→ERROR/TESTFIELD causal evidence holdout 8/8, above fixed 75% threshold. This measures narrow causal source fact recall, NOT holistic business-semantic accuracy.
- Public runtime image #50636905116 SUCCESS digest sha256:b818f2cc56ba088217b88700184fff951c7628a23d5c6f8ec29e63e25865c0a2. Railway STAGING deployment ec1bf45f-5cf0-4938-b9bb-2615a82e7c3c SUCCESS 1/1 online, sealed private source volume and OAuth unchanged. Authenticated staging #50637314654 SUCCESS: 7/7 existing citation/retrieval regression + 3/3 source/graph/CFG/VAR metadata and claims-citation contract, 12 visited objects per case (86,94,100 edges), artifact 17370891467.
- OPEN AQ GATES: complete C/AL CFG (CASE/loops/ELSE feasibility), transitive VAR propagation and field lineage, independent semantic gold answers on unseen business workflows, negative/unanswerable tests, runtime-vs-source truth. AQ1-AQ10 NOT ACCEPTED. No production deployment; automatic rebuild OFF. No hardcoded question/object answer mappings.
- NEXT: implement scope-safe complete CFG and transitive parameter/value mutation lineage, source-backed independent broader cross-domain semantic correctness evaluation, production remains unchanged until acceptance and authorization.

---
## 2026-12-20 — AQ semantic relevance/cited-answer stabilization (SCOPED VERIFIED, stage OPEN)
- Root cause of green-but-wrong responses: source ranking accepted single generic tokens and answer synthesis enumerated literals even when the question requested validation conditions; earlier 7/7 staging checks did not require relevant claims. Independent staging check before fixes showed 5/7 with cited relevant claims and two zero-claim Purchase Order questions. An older image showed 0/7 relevance-gated claim coverage despite 7/7 source retrieval.
- Implemented general bilingual concept grouping and discriminative domain anchors, FTS + procedure discovery by question concepts (no hardcoded object IDs or WMS values), rule-vs-value enumeration, source question-relevance classification and guarded validation observations, citation-only claim synthesis. Every claim remains static and CFG/runtime unverified. Error/TESTFIELD printed inside MESSAGE literals is rejected as executable evidence.
- Focused GitHub CI #50624947001 SUCCESS 45 tests (includes wrong-domain Sales/Purchase negative controls, bilingual concept differentiation, rule/code enumeration, quoted/comment decoys). Real Datascrip full source #50624732348 SUCCESS: 4696 objects, 3,333,131 statements, 20/20 procedure retrieval; index 74,596,352 bytes, build 74.129s, p95 929.06ms. This is source recall, not semantic business accuracy.
- Public runtime GHCR image #50624947067 SUCCESS sha256:2cb9955246eb3bcbf697929925fd28a3d780373bb9b5f4901ecb16d8ac2e8fbc. Railway STAGING deployment 465ec242-8ead-48d8-8989-25388fd45456 SUCCESS 1/1 running, sealed knowledge volume unchanged. Production branch datascrip remains deployment 1155b722-6830-4ef3-ac5f-d78be3ba040a, no production promotion or OAuth mutation.
- Authenticated staging #50624898781 attempt2 SUCCESS 7/7 with mandatory nonempty question-aligned answer claims and citation verification against original ZIP evidence; per-question relevant source rule counts 16,16,16,16,15,13,4; cited claims 8,8,8,2,8,8,4; artifact ID 17365921503. Cold request 40.82s, warm 0.73-1.61s. This validates source-bounded relevance, **not independent semantic truth**, exhaustive business entity membership, or actual runtime control flow.
- Full AQ1-AQ10 acceptance OPEN: independent human/semantic oracle on unseen real business questions; verified interprocedural CALL/VAR and CFG branch feasibility; live business configuration and runtime result proof; strict rollback/E2E error recovery. Do not inflate total stage acceptance.
- NEXT: build independent semantic truth/contradiction oracle with held-out real business questions, then integrate exact-generation CFG/VAR lineage and measured answer correctness; production rebuild remains OFF.

---
## 2026-12-20 — Generic NAV AQ scoped acceptance verified; full AQ1–AQ10 open
- Source-grounded generic improvements: dynamic intent enumeration/reverse/forward, FTS5 and optional LLM semantic query variants, typed symbol resolution, string/numeric/Option extraction with field alignment and exclusion polarity, static condition/assignment observations, local reaching-definition hints, one-hop original-source cross-object navigation, bounded ZIP fallback on FTS errors, citation-bound answer draft with no unsupported runtime membership.
- Critical bugs found and repaired: real-source enumeration initially raised KeyError('assignment') for non-executable comments, and original query planner missed 'apa saja'. Commits 3a6c986, 6f4ef61, b6c3e46; targeted regression included in suite. No domain-specific hardcoded WMS codes or business answers.
- Focused CI [#50622761753](https://github.com/ayabenz/nav2015-agent/actions/runs/50622761753) SUCCESS 34 tests. Real source [#50622761749](https://github.com/ayabenz/nav2015-agent/actions/runs/50622761749) SUCCESS 4,696 objects, 3,333,131 statements, 20/20 exact procedure recall@12 and 2/2 real-source enumeration no-error; contentless index 74,596,352 bytes. These are source retrieval/integrity scores, NOT human-rated semantic answer correctness.
- Public runtime-only image [#50622761779](https://github.com/ayabenz/nav2015-agent/actions/runs/50622761779) SUCCESS, digest ghcr.io/ayabenz/nav2015-agent-mcp@sha256:99aa0e0e913ab85a0ca5e60dde2076ce690b386deda59aa6cfb396605f0db7f9. Pinned to Railway STAGING ONLY, deployment 1b0118d4-110b-41fb-b964-ba5ea7367b4a SUCCESS, 1/1 online, existing 500 MB sealed knowledge volume preserved. Production stays repo ayabenz/nav2015-agent branch datascrip with unchanged deployment 1155b722-6830-4ef3-ac5f-d78be3ba040a.
- Authenticated seven-case [#50622515802](https://github.com/ayabenz/nav2015-agent/actions/runs/50622515802) attempt 2 SUCCESS 7/7, artifact ID 17365305109. Source lines=3,333,131 all seven, first-cold 41.17s, six warm requests 0.67–0.88s. Coverage: inventory, purchase conditions, shipping location, WMS-related enumeration, Sales Order reverse cause, Transfer Order forward effect and Purchase Order status. This verifies MCP contract/evidence availability/intent, not factual completeness or production runtime execution.
- Full AQ1–AQ10 acceptance remains OPEN: independently graded answer truth for arbitrary questions, feasible CFG/control-flow, transitive VAR/field data lineage, provable semantic relationship of values to live entity membership, exhaustive enumeration, authenticated rollback and failure-injection E2E still need acceptance evidence.
- Next action: implement/verify semantic answer oracle, CFG/VAR lineage, multi-hop causal reasoning and monitored recovery/rollback in staging only; keep production rebuild OFF.

---
## 2026-12-20 — Verified universal retrieval milestones (scope-limited)

- Branch source index is a SHA-256 keyed contentless FTS5 index with exact original ZIP source line citations, byte SHA verification, generic CamelCase tokenization, source/graph/native/BPR hints, and explicit incomplete semantic gates.
- Real original source [CI #50617607067](https://github.com/ayabenz/nav2015-agent/actions/runs/50617607067) SUCCESS: 4,696 objects, 3,333,131 indexed statements; 19/20 independent unique procedure holdout recall@12, 74,539,008-byte FTS index, 44.904-second build, p95 query 125.47 ms, peak process RSS 57,612 KB. This is exact procedure retrieval only, not semantic business accuracy.
- First large index [#50617045566](https://github.com/ayabenz/nav2015-agent/actions/runs/50617045566) SUCCESS reached 20/20 but 843,714,560 bytes; compact v3 [#50617326401](https://github.com/ayabenz/nav2015-agent/actions/runs/50617326401) FAILED 0/20 due identifier token loss, recovered in v4/v5. Keep observed recall tradeoff explicit.
- Public runtime image build [#50617597774](https://github.com/ayabenz/nav2015-agent/actions/runs/50617597774) SUCCESS produced ghcr.io/ayabenz/nav2015-agent-mcp@sha256:b96eb793dbecdd7582ad723989ceaa756906244016a3f6f44d8971f2c85192e4, with no private NAV knowledge embedded.
- Railway staging-only deployment ae5d1ab4-08ab-4f4d-bbae-3687b16d0bd1 SUCCESS and 1/1 online. Existing OAuth and sealed 500MB knowledge volume preserved; production untouched; automatic Hardened production rebuild remains OFF.
- Initial authenticated staging AQ E2E [#50617828076](https://github.com/ayabenz/nav2015-agent/actions/runs/50617828076) FAILED because knowledge restoration was not ready immediately after deployment. A bounded readiness retry was added at 93ff72b. Subsequent run [#50617893296](https://github.com/ayabenz/nav2015-agent/actions/runs/50617893296) awaiting inspection when recorded.
- AQ1-AQ10 overall acceptance OPEN: real free-form user-question semantic correctness, full CFG/branch feasibility, graph/lineage integration, independent semantic scoring and staging E2E acceptance remain unproven. Citation integrity and unique-symbol recall cannot establish answer completeness.

---
# Universal NAV Answer Quality (AQ1-AQ10)

Branch: stage-trial-public-mcp-20261220. Evidence is source-static, not runtime execution.

## Scope and acceptance

The existing BPR-first generator provides bounded literal source attestation but has not measured semantic answer correctness. This stage introduces question-agnostic retrieval without hardcoded user questions, answers, NAV object names, or warehouse codes.

| ID | Deliverable | Current verified scope | Remaining acceptance |
| --- | --- | --- | --- |
| AQ1 | Audit source/graph/native/BPR coverage | Existing handoff reports 4696 source objects, 20293 procedures, 77482 edges, 785 native candidate files, 8 BPR; deployment receipts historical | Verify current full generation and source/index row coverage remotely |
| AQ2 | Universal source/structural index | SHA-256-bound source archive FTS5 index with object, procedure, original line and statement | Performance/resource measurements on full original archive; source exclusion accounting |
| AQ3 | Hybrid retrieval | FTS5 lexical + procedure name + structural statement scoring + bilingual NAV domain terms | Verified native catalog/graph/semantic dense retrieval fusion |
| AQ4 | Dynamic query planner | Token discovery, limited bilingual expansion, enumeration/causal cues | Adaptive evidence-type routing for arbitrary questions with calibrated thresholds |
| AQ5 | Multi-hop | Bounded original query then expanded-term retrieval, source neighbor context | Graph-backed iterative cross-object traversal and convergence policy |
| AQ6 | Cross-object reasoning | Diversified source evidence across object files | Verified cross-object CALL, variable, filter and field lineage |
| AQ7 | Completeness | Original archive line audit and explicit incomplete-coverage gates | Independent semantic evidence evaluation before answer complete |
| AQ8 | Recovery | Bounded expansion and no-evidence/unavailable status | Verified fallback to graph/native/BPR on primary index failure |
| AQ9 | Generalization | Synthetic unseen-domain, changed-source and FTS-injection regression fixtures | Independently held-out real user questions with measured semantic accuracy |
| AQ10 | Staging integration | MCP tool registered and focused branch CI defined | Pinned public GHCR build, authenticated Railway staging E2E, health/latency/rollback evidence |

No item is to be represented as fully accepted until its *remaining acceptance* has passed. Never infer semantic accuracy from citation integrity. Preserve existing OAuth env, immutable Hardened receipts, private NAV data isolation, and automatic production rebuild OFF.

## Interface

MCP tool: retrieve_universal_evidence(query, data_dir="data", limit=12, max_hops=2, max_candidates=160)

Returns query_plan, index provenance (archive SHA), indexed source count, original-line-verified cited evidence with bounded statement context, score, hops, and explicit limitations. Requires the source ZIP; automatically generates an index under the source archive directory or NAV_UNIVERSAL_INDEX_DIR. No source evidence is embedded in GHCR image.

## Operational risks

- FTS indexes source statements, not arbitrary graph transitive paths or runtime behavior.
- Source processing may require additional ephemeral space/time; full deployment footprint remains unbenchmarked.
- When index build is missing, the response fails closed rather than inventing an answer.
- Source verification is line-exact; compressed archive integrity is verified by SHA-256 before index reuse.
- Never publish private source strings in public CI logs or artifacts.
- The index is generation-specific. Never use the index for a different source ZIP SHA.

## Next actions

1. Verify focused CI and fix failures using targeted changes.
2. Benchmark full real-source index/recall and memory with current immutable source generation.
3. Integrate source, graph, native catalog, BPR retrieval with cross-generation provenance checks.
4. Add independent semantic oracle, held-out dataset and latency budget.
5. Build only runtime public GHCR, deploy to Railway staging using existing OAuth names and existing sealed archive.
6. Run authenticated E2E and rollback checks, record exact SHA, image digest, workflow run, artifact receipts.
7. Keep AQ1-AQ10 acceptance OPEN if semantic completeness and staging evidence remain absent.

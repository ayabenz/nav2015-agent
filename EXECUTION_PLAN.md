## 2026-12-16 — Hardened candidate C/AL tokenizer Rust integration verified in focused CI
- New module in actual candidate tracing: `src/nav_ai/analysis/control_flow.py` now supports `NAV_CONTROL_FLOW_TOKENIZER=rust` backed by `_nav_entrypoint_scan.tokenize_cal_ascii` in `native/nav_entrypoint_scan/src/lib.rs`. Non-ASCII C/AL input uses canonical Python fallback, Python remains default when opt-in unset. This is a real control-flow/record-filter tokenizer in `source_discovery.trace_call_graph`, unlike the separate Global Analysis receiver-call scanner.
- Hardened and standalone candidate testing worker `Trace candidates in parallel within this shard` steps explicitly opt in to Rust; standalone cached native wheel is already built and distributed by shared bootstrap. Integration commit `92e95f8b037ff5db4f1a7a98a783148ad0bb08f7`.
- Initial focused [49812234092](https://github.com/ayabenz/nav2015-agent/actions/runs/49812234092) FAILURE: Rust regex character class unsupported, causing panic. Corrected in `3897767d1dbe45d3ff42a3eb7e41bc54f8147079`. Recovery focused run 49812511819 SUCCESS: 15 regression tests, source parity and ABBA.
- Final focused integration [49812880502](https://github.com/ayabenz/nav2015-agent/actions/runs/49812880502) **SUCCESS**: 19 focused tests for control-flow, record filters, and source_discovery; asserted both worker workflows activate the env var; full original Codeunit 80 390,766 bytes, **11,962 token outputs identical** across Python/Rust including offsets and lines; Unicode Python fallback and example control-flow/record-filter outputs PASS.
- Same-runner in-process 3x Python–Rust–Rust–Python, 6 samples/backend: Python mean **330.4636ms**, Rust mean **17.1041ms** (**19.32x tokenizer speedup**, ratio 0.0518); no startup or ZIP extraction included. Exact output digest `1cfa848ee26afac1dd50b4ecf2fec21c20c346e0601c89382c0e5c6c93c6eada`. Artifact ID **17006669048**, SHA256 `6c7621249f54545f0e350d8af067623229e13e3e720a78d4fd588a3388a31fb5`.
- Scope: isolated module plus focused regression and workflow wiring. **Full Hardened job, full candidate integration/rebuild, immutable artifact equality, global fingerprint lifecycle and production promotion not run/verified.** No production branch change; preserve authenticated staging and Stage 15 production gate. Remaining next action: perform Codeunit 80 end-to-end candidate-only testing using accepted matching immutable global artifacts, verify candidate output equivalence; if unavailable, investigate exact provenance instead of triggering unauthorized full rebuild.

## 2026-12-16 — Receiver CALL scanner Python vs standalone Rust ABBA verified (one additional module)
- **GitHub Actions [49806161962](https://github.com/ayabenz/nav2015-agent/actions/runs/49806161962) SUCCESS** on commit `7fadce7f4279489c4e27dd70ffeea99b60eb299a`, focused workflow `NAV Rust Receiver CALL Scanner ABBA` (`.github/workflows/nav-rust-receiver-abba.yml`). Existing standalone Rust source scanner `native/nav_intel_rs/src/scanner.rs` was tested, not enabled in production.
- Source: original Datascrip ZIP extracted only once before timed runs to one genuine Codeunit 80 TXT block of **390,766 bytes**. Detected **1,317 receiver CALL sites**. Strict output parity `true` for every 12 runs, output SHA-256 `d22b66e0a54eb7623e01a76dd6bba064f8f19cdd2f8c8b8d56c632d9a7621b20`.
- Same Ubuntu GitHub runner, 3x Python–Rust–Rust–Python, 6 subprocess samples per backend. Python mean wall **78.6877ms**, Rust **5.7175ms**, **13.76x faster** (Rust/Python 0.0727). Python median RSS **12,370KB** vs Rust **5,496KB**, **55.6% less**. CPU time Rust recorded 0.0ms because /usr/bin/time CPU accounting uses centiseconds for very short invocations; **do not claim zero Rust CPU** or a meaningful CPU-speedup ratio.
- Comparison includes subprocess startup, TXT read, regex CALL scanner, byte offset, and JSON write. Canonical Python reference calculates byte offsets with repeated `text[:m.start()].encode('utf-8')` (potential O(n²)); speedup not attributable solely to regex and not extrapolatable to full candidate analysis. It excludes ZIP extraction, graph, CALL effects and tracing.
- Artifact `nav-rust-receiver-abba-49806161962`, ID **17001894369**, digest `sha256:9b43388eb1af75be5034c974ea6b9638b810af761607568840735bedcb0893d5`.
- Next optional focused improvement: compare against linear-time Python byte offset mapping, separate pure scanning from process startup and I/O before deciding whether native scanner genuinely wins. No Hardened or full regression was triggered. Production remains Python.


## 2026-12-16 — R-03 native receiver CALL syntax scanner VERIFIED (R-03 overall STILL IN PROGRESS)
- `native/nav_intel_rs/src/scanner.rs`: no-PyO3 NAV object ZIP/TXT reader with fail-closed duplicate/missing object handling; `nav-intel-rs scan-object SOURCE Codeunit 80 --output JSON`; UTF-8 byte-offset receiver CALL scanner.
- Real Datascrip focused CI [49801562411](https://github.com/ayabenz/nav2015-agent/actions/runs/49801562411) SUCCESS: **1,317 receiver CALL matches exactly equal** Python reference on Codeunit 80, exact order/receiver/method/offset; 4,696 source/procedure catalog parity PASS; native SQLite Codeunit 80 depth3 479 nodes/610 CALL edges parity PASS.
- Artifact **17000422599**, outer SHA256 `3d7d2871f7ee68ed6a9cbc17435374dff3994399c806719c54e3b53bd1c47586`. Source catalog Rust 3.89s/RSS 16,968KB in this run; Python reference 3.287s (not controlled ABBA, cannot infer full-engine speedup).
- **Do not claim R-03 fully done**: formal argument parsing, typed receiver binding, ambiguity, callee propagation still missing, then R-04 through R-10 remain. Exact next action described in `RUST_MIGRATION_PLAN.md`.
- No changes to production Hardened, datascrip branch or automatic production rebuild.

## 2026-12-16 — R-02 native CALL graph traversal VERIFIED
- CI [49800903869](https://github.com/ayabenz/nav2015-agent/actions/runs/49800903869) SUCCESS: Rust unit tests, release binary, real 4,696-object Datascrip catalog parity, and immutable SQLite CALL-graph traversal against Python reference for `Codeunit 80` at depth 3 / max nodes 5000.
- Rust reached **479 graph nodes**, enumerated **610 CALL edges**, `truncated=false`; Python graph reference matched exactly. Graph loaded read-only from canonical authenticated artifact run 49434873295, with digest check; no regeneration of Global Analysis.
- Workflow output artifact ID **17001365105**, outer SHA256 `80eb80e4378d401fcc5966181dc290b54b2253c04cf6e7683db32377931ddd10`.
- Source catalog 4,696/4,696 matched, Rust wall 6.34s and RSS 17,056 KB on this runner (not A/B).
- Status: **R-01/R-02 verified primitives**, standalone Rust still not parity-complete `nav-intel`, Python/Hardened production unchanged. Next R-03 source-level binding and typed call resolution.

## 2026-12-16 — Standalone native Rust engine migration initiated (NOT FULLY COMPLETE)
- Master migration queue and acceptance criteria: `RUST_MIGRATION_PLAN.md` (R-01 through R-11, dependencies and per-stage proof).
- `native/nav_intel_rs` standalone binary, no PyO3, supports `catalog` for TXT/ZIP and `graph-call-reachability` for read-only immutable SQLite graph traversal. Python `nav-intel` and production Hardened unchanged; no auto rebuild.
- **R-01 VERIFIED**: focused CI [49800386594](https://github.com/ayabenz/nav2015-agent/actions/runs/49800386594) SUCCESS. 4,696 real Datascrip objects/procedures exact-matched Python; unit tests pass; artifact ID **17000234426**, outer digest `sha256:25af7f5ee2fab95bb9b3961c3fc652c49c3dd209c913cafa8e76e28383f58e83`; Rust source catalog 5.04s, RSS 16,264KB (not paired benchmark).
- **R-02 IN PROGRESS**: SQLite graph reader + bounded CALL BFS added; exact Python reference test using immutable real depgraph, target Codeunit 80. Pending CI on current testing branch; first R-02 compile failure E0753 crate docs fixed in `fc25044be835141f3b4d1ca30d1dc9addcfa62a6`.
- R-03–R-11 pending: source bindings, complete interprocedural CALL, filters, conditions, candidate generation, artifact provenance, A/B, full acceptance, authorized production promotion.
- Important previous pilot: Rust JSON PyO3 mapping 5.93x slower than Python due 122MB JSON; full native design avoids per-call adapter. No assertion that full native engine will be faster until measured.
- Next: verify Rust graph parity CI, fix failures, checkpoint then proceed to bounded source+graph integration. Do not claim all-Python-to-Rust completed.

## 2026-12-16 — Rust CALL effects real Codeunit 80 same-runner ABBA: VERIFIED / Rust SLOWER
- New isolated same-runner profiling workflow `nav-rust-call-effects-abba.yml` and script `scripts/workflows/profile_rust_call_effects_abba.py`. Source immutable Codeunit 80 result from run 49789048496, no full Hardened, no re-tracing. Native wheel and unified NAV runtime restored from verified caches.
- First ABBA [49794821934](https://github.com/ayabenz/nav2015-agent/actions/runs/49794821934) reached all 1,480 binding inputs and verified Rust/Python semantic parity, then failed on profiler-only JSON digest lacking `OPT_NON_STR_KEYS`; fixed in commit `63cfa11a0710ad18d1cd7c67065b685daeeda324`.
- Final ABBA workflow [49795001378](https://github.com/ayabenz/nav2015-agent/actions/runs/49795001378) successfully compared Python/Rust/Rust/Python on ONE runner for **1,480 real bindings, 6,510 call sites, 3,065 VAR effect groups, 1,176 mapped effects**. All four output digests equal `cb961e4787730ec9e7a5d706e326e35df5e68407038b9617ec2531751076f26f`.
- Per-batch wall: Python 149.231738ms, 148.342173ms; Rust 883.296971ms, 881.136797ms. Mean Python **148.7870ms**; Rust **882.2169ms**. Native backend is **5.9294x slower** than Python in this real mapping kernel. CPU mean Python **148.7032ms**, Rust **882.0773ms** (5.9318x).
- Rust stage decomposition (one full batch): Python orjson encode **79.609778ms** for **122.2256 MB** of JSON; Rust parse/compute/encode **805.343661ms**; Python output decode **1.497755ms** (output 0.4782 MB). Most overhead is serde_json traversal of entire per-binding payload, NOT proven Rust arithmetic; boundary overhead prevents gain.
- Scope: targeted direct CALL effect mapping only, NOT full interprocedural source binding/VAR summaries/multi-hop composition or end-to-end candidate timings. Because full Codeunit 80 cross-run comparison was also slower (54.82s Python vs 66.29s Rust), performance acceptance **REJECTED**. Keep Python default; Rust opt-in testing only; no production merge, promotion or automatic rebuild. Next optimization hypothesis: pass compact typed effect data (not complete binding JSON) with batch API and benchmark again before any promotion.

## 2026-12-16 — Rust CALL effects Codeunit 80: functional/semantic ACCEPTED, speed improvement NOT PROVEN
- First isolated optional Rust module `native/nav_call_effects` (PyO3, maturin) integrated into tracing; production and default Python unchanged. Focused native build/9 tests **49788540304 SUCCESS**.
- Fresh testing-only Global Analysis **49788827249 SUCCESS** produced exact fingerprint-bound artifact **16995975788**; real Rust Codeunit 80 candidate run **49789048496 SUCCESS**, targeted smoke/aggregate PASS.
- **Final explicit semantic artifact parity 49790915364 SUCCESS**: compared real Python candidate run 49785969471 against Rust 49789048496; 7/7 relevant file contents semantically equivalent after scoped normalization of runtime durations, fingerprints, immutable checkpoint identity and fingerprint-bound cache key names; all retained condition-cache and local-analysis-cache *values* compared, no semantic differences. `debug_metadata.json` excluded from semantic contract (runtime diagnostics only). Raw artifact SHA/ZIP equivalence deliberately NOT claimed.
- Performance across runners: Codeunit 80 candidate 54.82s Python vs 66.29s Rust (+20.9% slower observed); CALL effects 13.20s vs 15.90s (+20.5%); record filter 6.87s vs 7.76s, condition 13.62s vs 16.04s (runner variability). Therefore **do not promote Rust as a performance optimization**, although narrow functional+semantic pilot passes. Keep backend opt-in on testing branch only.
- Next only if pursuing Rust speed: run same-runner paired A/B profiling and quantify PyO3 JSON marshal overhead; consider a larger batch boundary instead of per-effect serialization. No production changes, merges, or automatic rebuild.

## 2026-12-16 — Rust CALL effects Codeunit 80 pilot: native functional PASS; performance NOT ACCEPTED
- Isolated PyO3 crate `native/nav_call_effects` and Python adapter implemented on testing branch. `NAV_CALL_EFFECTS_BACKEND=python` remains the default; `rust` only set on explicitly marked targeted testing commits. Production Hardened unchanged and automatic production rebuild disabled.
- Focused build/parity [49788540304](https://github.com/ayabenz/nav2015-agent/actions/runs/49788540304) SUCCESS, 9 targeted tests passed. Exact new Global Analysis [49788827249](https://github.com/ayabenz/nav2015-agent/actions/runs/49788827249) SUCCESS, fingerprint `db88a023d88667797decd611e80ea243c8c29a881d31f8e96455e16a8f889b83`, source and input checksums verified, immutable artifact ID 16995975788. Initial prepare run 49788702340 failed safely due missing fingerprint-matched Global Analysis; successful recovery required fresh producer.
- Real Codeunit 80 with Rust [49789048496](https://github.com/ayabenz/nav2015-agent/actions/runs/49789048496) SUCCESS; 1/1 generated, worker successful, aggregate targeted smoke successful. Python baseline 49785969471: CALL effects 13.20s, filters 6.87s, conditions 13.62s, total candidate 54.82s. Rust: CALL effects 15.90s, filters 7.76s, conditions 16.04s, total 66.29s. Cross-run CPU contention/noise affects all phases, so Rust speedup is NOT established; slower observed end-to-end.
- Strict candidate comparison [49789789069](https://github.com/ayabenz/nav2015-agent/actions/runs/49789789069) detected six changed JSON out of eight (2 identical), as expected when fingerprint/timing/cache identities differ. Field-level diagnosis [49790403630](https://github.com/ayabenz/nav2015-agent/actions/runs/49790403630): candidate_metadata differs only analysis/global/semantic fingerprints; candidate_progress duration and global fingerprint; process_inventory duration, global fingerprint, checkpoint identity; checkpoint and object embedded condition_cache key digests differ; debug_metadata includes timestamps and duration. Actual substantive analysis requires normalized strict check, run 49790660796 currently pending.
- Acceptance: **IN PROGRESS**, native functionality and targeted Codeunit 80 run pass, strict raw SHA equality not expected due fingerprint/time, semantic equivalence needs normalization gate, same-run A/B benchmark needed to assert any performance gain. No merge to datascrip or deployment.

## 2026-12-16 — Rust CALL effects native pilot (testing branch; IN PROGRESS)
- Scope: one isolated PyO3/maturin crate `native/nav_call_effects` for direct CALL VAR-effect mapping; Python default, native opt-in via `NAV_CALL_EFFECTS_BACKEND=rust`. Changes live only on `optimize-candidate-pipeline`; production Hardened and automatic rebuild remain unchanged.
- Focused validation [49788540304](https://github.com/ayabenz/nav2015-agent/actions/runs/49788540304) SUCCESS: compiled native wheel and 9/9 targeted parity/integration tests passed. Prior CI failures were native extension extraction into wrong directory, corrected before success.
- Candidate [49788702340](https://github.com/ayabenz/nav2015-agent/actions/runs/49788702340) FAILED in prepare because exact changed Global Analysis fingerprint artifact was absent; candidate tracing was not reached. No unverified provenance reuse attempted.
- Fresh standalone Global Analysis [49788827249](https://github.com/ayabenz/nav2015-agent/actions/runs/49788827249) launched to produce tested, fingerprint-bound Global Analysis for changed analyzer, pending verification.
- Next action: inspect Global Analysis CI and output digests; rerun targeted Codeunit 80 with `[rust-call-effects]` only if producer succeeds; compare true CPU/wall time and candidate artifact semantic/manifest equivalence against Python run 49785969471; fix any regression. Do not promote to production before exact acceptance proof.

# EXECUTION_PLAN — Unified Knowledge Retrieval & Business Process Orchestration

## 2026-12-16 — Selective changed-object simulation ACCEPTED
- Targeted testing simulation run 49690713087 SUCCESS: simulated invalidation of Page 41, Page 46, Page 50 with no actual Datascrip source mutation and SKIP_COMPLETED_CANDIDATE=true. Prepare 27s; catalog 785; consolidated cache 785 hits; manifest downloads 0; pending=3; reuse=782; Bootstrap 32s; Worker Page 41 49s, Page 46 55s, Page 50 63s; Aggregate 28s SUCCESS; 785/785 completed.
- Aggregate downloaded/verified exactly 3 new result ZIPs; published fresh aggregate snapshot artifact 16950868031. Post-Aggregate generation writer was exercised with nonzero candidates, successfully merged the 3 new manifest IDs with prior verified generation (1576 historical entries) and published consolidated-candidate-manifest-generation artifact 16950771686.
- Follow-up run 49691240633 SUCCESS: Prepare 30s; restored NEW generation artifact 16950771686; 785 consolidated hits; 0 manifest re-download; 785 reused; pending=0; restored NEW aggregate snapshot 16950868031; verified zero-work=true; Bootstrap/Worker/Aggregate skipped.
- PASS: selective planning, full registry merge, post-Aggregate generation publication, zero-work reuse of new generation, artifact fingerprint/digest verification. Does not validate automatic NAV source dependency impact classification because changes were simulated with explicit candidate invalidation. No production changes. Implementation commits c5ab8ac6346b952266f71f01458575bc0f2b7093, 2ef6c470aad511428ed71bbd78622812be1bd78d, 818f5bd6a56b2f76ba7bb6651d633a1ad87e94e4.


## 2026-12-16 — Simulated selective changes (3 NAV objects)
- Goal: exercise real nonzero selective rebuild + post-Aggregate consolidated generation publisher without modifying source Datascrip or production. Simulated changed candidates: Page 46, Page 50, Page 41; unchanged candidates should reuse verified prior generation.
- Implemented testing-only SIMULATED_CHANGED_CANDIDATE_IDS planner override with catalog selection validation; only those selected IDs force action=rebuild with reason=simulated_changed_object, while SKIP_COMPLETED_CANDIDATE remains true for all other candidates. Commits c5ab8ac6346b952266f71f01458575bc0f2b7093, 2ef6c470aad511428ed71bbd78622812be1bd78d, 818f5bd6a56b2f76ba7bb6651d633a1ad87e94e4.
- Trigger commit fcd674b4dffdb880c935caaeb5e19cd6b644047a with [all-candidates] [simulate-changed]; workflow 49690713087. Expected Prepare catalog=785, pending=3, reuse=782, followed by only changed-object workers, Aggregate, successful post-Aggregate generation publication and next-run 785/785 reuse without downloads. Current status pending CI evidence; tests are not yet accepted.
- Production rebuild disabled; real source unchanged. Simulated invalidation is not proof of dependency-impact classification for actual NAV source modifications.


## 2026-12-16 — Consolidated manifest lifecycle repair and verified reuse
- Root cause: full rebuild run 49686568745 published consolidated-candidate-manifest during Prepare (artifact 16948422310), before 785 new manifest IDs existed, and Aggregate had no later consolidated manifest publication. Subsequent run 49688331898 fetched old cache, downloaded 785 manifests, then the aggregate snapshot restorer only scanned the first 100 artifacts per run, missed >1,500 candidate artifacts and restored stale snapshot, leading to candidate digest mismatch; run was cancelled.
- Fixed snapshot lookup to query exact candidate-aggregate-snapshot by run ID and attempt across latest successful workflow runs (scripts/workflows/restore_aggregate_snapshot.py, commit c4a46ae2697d2e444b0c5fb2c50baf4a23246561).
- Added post-Aggregate verified manifest-generation builder and publication on rebuild (scripts/workflows/publish_consolidated_candidate_manifests.py, commit 9161435dfe3581480cc0c2d0deb3b8d71924013b; workflow commit ce24e4c075934b75fe6727852fb4d1017d2536bc). Prepare prefers generation from a successful run and validates per-candidate evidence. Zero-work verified run backfills this generation when missing (commit 022b747640b376c554c244329e425d3a665d7398).
- Acceptance run 49689853935 SUCCESS: Prepare 41s, restored prior consolidated artifact 16950096936, 785 consolidated hits, zero manifest downloads, 785 reusable, zero pending; restored verified aggregate snapshot 16949811603, zero-work verified=true, published validated generation artifact 16949207890; all Worker/Aggregate skipped.
- Follow-up acceptance run 49690074192 SUCCESS: Prepare 21s, restored consolidated-candidate-manifest-generation 16949207890, 785 cache hits, zero manifest downloads, 785 reused, zero pending, latest aggregate 16949811603 verified, zero-work true, Bootstrap/Worker/Aggregate skipped. No production rebuild.
- Post-Aggregate publisher is implemented but its execution with a NEW nonzero rebuild is not yet exercised by these zero-work acceptance runs; leave this specific path pending future scoped rebuild, without forcing a redundant full 785-candidate retrace.


## 2026-12-16 — Full-catalog reuse verification rerun
- Previous forced full rebuilding workflow 49686568745 finished SUCCESS; new testing rerun with `[all-candidates]` and WITHOUT `[full-rebuild]` sets `SKIP_COMPLETED_CANDIDATE=true`. Trigger commit `6e40d9c35f64be96ea2e13698d1f1b59be70a5c1`, workflow 49688331898 (queued at checkpoint).
- Acceptance: check Prepare log explicitly reports `SKIP_COMPLETED_CANDIDATE: true`, candidate catalog 785, pending/reuse reconciled, zero-work artifact receipt verification or required selective worker execution, Aggregate/Finalize and full GitHub conclusion. Do not claim 785/785 reuse unless verified. Production untouched.


## 2026-12-16 — Requested full standalone testing rebuild (forced, all catalog candidates)
- User explicitly requested a full rebuild in TESTING, not a reusable zero-work run. Standalone testing workflow push trigger implemented support for `[full-rebuild]` with `SKIP_COMPLETED_CANDIDATE=false` in planner; `[all-candidates]` selects entire catalog, rather than default Codeunit 80. Workflow change commit `a582dcefcc1852f314c07788a6a40c020c6098a4`; trigger commit `26488264b4aec4ef88694b16e5c1a63cdb7acc18`.
- Actual GitHub Actions run: 49686568745 (`optimize-candidate-pipeline`); status in progress at checkpoint. Acceptance requires Prepare matrix pending=785/reuse=0, all worker shard completion, verified aggregate, artifact fingerprints/provenance, regression diagnostics, final success. Do NOT mark completed on trigger or plan alone. Production workflow/deployment unchanged.


## 2026-12-16 — Candidate Bootstrap optimization: direct immutable indexes
- Goal: eliminate redundant ~48 MB `candidate-analysis-indexes` upload on fingerprint-exact immutable artifact reuse, retain pinned npm cache, minimize Worker transfer overhead without relaxing provenance.
- Implementation commits `9ea8de71c24ebcf27311c106ac84e9d0655571f5`, `ffa6fc40d3267c374bf8953ffdb762f5f6c0877b`. Existing upload remains fallback on missing immutable artifact with validated local index cache.
- Acceptance queue: (1) Bootstrap discovers successful Datascrip incremental run and emits direct artifact reference; (2) skip index upload while other three artifacts succeed; (3) Worker downloads and normalizes immutable artifact; (4) verify source/analyzer fingerprints, SHA-256, SQLite and schema; (5) Codeunit 80 Worker + Aggregate + finalize pass; (6) compare against runs 49681078661/49681291667, checkpoint evidence. Accepted: run 49682211143 success, Bootstrap 26s versus baseline 51s; Worker 126s, Aggregate 22s, Finalize 8s. Parsed baseline manifest artifact 16945917306 and optimized 16947367099: all semantic fields identical, differences limited to run-specific `.zip_artifact_id`, `.zip_sha256`, `.zip_size_bytes`. Full Hardened deliberately not rerun.

Date: 2026-12-10
Repository: ayabenz/nav2015-agent
Target branch: datascrip
Status: bounded RBP/MCP acceptance complete; broader Nav2015 project and coverage follow-ups remain in progress.
Scope: MCP Datascrip; artifact-first, source-verified, trace-on-demand.
Primary regression query: "jelaskan alur posting order di datascrip".
Historical initiating symptom: Claude did not consult the reconstruction and trace_process timed out. Stage 1 recorded provenance/diagnostics; current canonical retrieval and tracing acceptance are documented below.

## Current audited decision — 2026-12-12

Authoritative current audit: [RBP end-to-end audit](reports/datascrip/business_process/RBP_END_TO_END_AUDIT_20261212.md). Stages 1–9 are accepted within their documented static/CI scope; Stage 10 is accepted under the recorded client-level scope decision; 10.12 passed; Stage 11 static work is 7/7 and Stage 12 is 8/8. Stage 11.8 is deferred, not passed. Original broad production gates below are historical requirements with narrower accepted decisions explicitly recorded later.

The full Nav2015 project is still in progress. Stage13 closed the ordered canonical consolidation, section classification, four bounded family paths and controlled incremental/full equivalence gates. Broader branch/dispatch/semantic coverage and exhaustive equivalence remain outside that bounded acceptance. Independent production build/HTTP/latency evidence and NAV/SQL runtime validation remain unverified or deferred. No global completion percentage is asserted.

Ordered remediation is now 5/5 accepted: CI 49002532263 on 8549cc99645fd3463d910873621e685deec6063f passed 249 tests plus benchmark/fingerprint gates. Next broader task: inventory unresolved/dynamic coverage gaps before expanding reuse. Preserve original source/candidate fingerprints and the existing 785-candidate inventory.

## Non-negotiable invariants
- Reuse current source resolver, terminology resolver, candidate registry, graph, checkpoints, and 785-candidate inventory; no parallel tracing engine.
- Do not alter existing semantic/candidate fingerprints for retrieval-only changes. New retrieval/index fingerprint may change independently.
- Do not invalidate or rebuild candidate artifacts unless their semantic/source dependency proof actually changes.
- Fail closed on missing, stale, incompatible, ambiguous, incomplete, or tampered artifacts. Never present changelog as executable evidence.
- Source-of-truth: C/AL source and verified provenance; reconstructions are derived evidence, not runtime proof.
- No full pipeline or full suite for narrow changes; focused tests first, then relevant integration, production smoke last.
- Record real SHA, run ID, acceptance evidence, and failure diagnostics in STATE/LOG; never mark a task complete from implementation alone.

## Stage 1 — Artifact and MCP access audit
- [x] 1.1 Locate sales_order_posting_reconstruction.md in repo, artifact store, deployment, and/or generated reports; record exact path, producer, consumer, digest.
- [x] 1.2 Inventory Global Analysis, Hardened, recursive checkpoints, graph, conditions, assignments, table usage, cycle and source indexes.
- [x] 1.3 Audit current MCP tool definitions, tool descriptions, search routing, artifact packaging, permissions, stdio/HTTP parity.
- [x] 1.4 Reproduce natural-language posting query and trace_process timeout with bounded diagnostics.
- [x] 1.5 Establish baseline query-to-artifact discovery latency, tracing cost, source identity and existing fingerprint.
Evidence: reports/datascrip/business_process/UKR_STAGE1_AUDIT.md; CI 48609429702. Original production timeout not reproduced; local trace exceeds requested timeout. Production gate remains open.
Acceptance: evidence-based gap matrix; reproducible failure or explicit non-reproducible explanation; artifact provenance verified.

## Stage 2 — Unified Artifact Registry
- [x] 2.1 Define canonical artifact IDs, type, producer, version, source/semantic fingerprint, digest, coverage, generated_at and URI.
- [x] 2.2 Register existing persisted artifacts without copying or re-running tracing.
- [x] 2.3 Validate existence, digest, scope, source compatibility and access before serving.
- [x] 2.4 Expose artifact listing, bounded fetch, and structured missing/stale diagnostics.
Acceptance: deterministic registry, tamper/missing/stale tests, no candidate fingerprint change.

## Stage 3 — Business Knowledge Index
- [x] 3.1 Index reconstruction titles, headings, entities, object/procedure references and source citations.
- [x] 3.2 Integrate terminology aliases and custom names with contextual ambiguity handling.
- [x] 3.3 Link queries such as posting order, sales order posting, shipment posting to relevant artifacts and alternate paths.
- [x] 3.4 Add incremental digest-bound indexing, pagination and bounded result ranking.
- [x] 3.5 Integrate the completed RBP canonical catalog (INDEX.md, PROCESS_REGISTRY.md, canonical_evidence_manifest.json) into business-question discovery; resolve standard NAV and custom Datascrip terminology to relevant canonical reports, including ambiguous and multi-process queries. Preserve prior Stage 3 acceptance evidence; verify this new integration separately.
Acceptance: natural-language query retrieves the reconstruction if accessible, with exact artifact identity; no unrelated retracing. VERIFIED: focused CI 48529678160 against checked-in Sales Order artifact. Source pointers are indexed, but C/AL source-line verification remains a Stage 6 gate; do not imply source lines are verified.

## Stage 4 — Artifact-first Retrieval
- [x] 4.1 Implement retrieval priority: verified process reconstruction -> compatible analysis artifacts -> source -> targeted trace.
- [x] 4.2 Return evidence snippets, provenance, freshness, confidence classification (verified/inferred/unresolved), and coverage gaps.
- [x] 4.3 Detect conflicting/stale reconstructions; do not silently prefer newer timestamps over semantic proof.
- [x] 4.4 Implement graceful missing-artifact fallback with actionable diagnostics.
- [x] 4.5 Prefer provenance-validated canonical RBP evidence over generated reconstructed drafts; verify manifest identity and report digest, reject stale/tampered evidence, and use compatible analysis/source fallback without retracing.
Acceptance: warm query avoids tracing where sufficient verified evidence exists; no unsupported completeness claims. VERIFIED: focused MCP CI 48530244799 at a076800ff87c6362377c3ecb02d6dc86da33b42e. Stage 4 returns ordered fallback recommendations without executing analysis/source/tracing; automated fallback orchestration belongs to Stage 5/8.

## Stage 5 — Business Process Orchestrator
- [x] 5.1 Discover multiple entry points and distinguish direct posting, warehouse, batch, and custom variants from actual source.
- [x] 5.2 Compose existing resolver, graph, artifact retrieval, and source reader without duplicate traversal.
- [x] 5.3 Build condition-aware call paths, data mutations, transaction boundaries, side effects, and unresolved edges.
- [x] 5.4 Return structured process phases and evidence for every claimed step.
- [x] 5.5 Compose canonical RBP reports with existing source-object reader and resolver to deepen analysis on demand; return per-step object type/ID, procedure, source lines, branch conditions, transaction boundaries and conditional ledger effects; explicitly identify unresolved claims.
Acceptance: all supported posting paths identified or explicitly unresolved; no inferred path represented as verified.

## Stage 6 — Freshness, Provenance, Coverage
- [x] 6.1 Define independent source, semantic candidate, artifact, and retrieval-index identities.
- [x] 6.2 Validate canonical provenance chain and explicit source line references: 170/170 citation spans across eight canonical evidence families resolved to the SHA256-verified Datascrip ZIP, including shorthand NAV object references; Codeunit 82 COMMIT token verified at line 81 (batch 48696650288). This is source-location and operation-token proof, **not** full business-claim semantics, branch reachability, or runtime verification.
- [x] 6.3 Compute **source-static** coverage for canonical registry entry objects, reachable procedures, RUN/RUNMODAL dynamic-call sites, and missing canonical artifacts (graph batch 48695737169; 34/34 registered entry objects, 8/8 process families, 0 missing canonical artifacts; 49 expression targets unresolved). This does not prove runtime/action-trigger reachability or complete indirect dispatch classification.
- [x] 6.4 Implement selective invalidation and cold/warm equivalence tests.
Acceptance: stale artifact rejected; retrieval-only edits preserve existing candidate fingerprint and inventory.

## Stage 7 — MCP API and Tool Routing
- [x] 7.1 Audit existing tool names before introducing search_knowledge/get_business_process/get_analysis_artifact/get_analysis_coverage/analyze_business_process. Reuse existing search, canonical retrieval, artifact and analysis tools; add only missing coverage tool (MCP_API_AUDIT.md).
- [x] 7.2 Expose minimal backward-compatible APIs with bounded output, pagination, clear descriptions and schema validation. Existing paginated get_reconstruction_artifact retained; new get_analysis_coverage returns bounded source-static citation counts and rejects invalid process/limit. MCP stdio and authenticated HTTP focused tests passed 48697049252 and NAV 48697049253.
- [x] 7.3 Ensure stdio and HTTP parity and authenticated production deployment packaging.
- [x] 7.4 Make business-process discovery usable without user-provided filenames or object IDs. Exact Indonesian posting-order question resolved to canonical datascrip:bpr:sales_order with no tracing via MCP stdio and authenticated local HTTP (MCP 48697229242, NAV 48697229351). Production Claude client consumption remains separate Stage 10.5 gate.
Acceptance: tool contracts and transport parity tests; no duplicate or breaking API.

## Stage 8 — Resumable Targeted Tracing
- [x] 8.1 Profile trace_process timeout; distinguish transport timeout, graph expansion, I/O, payload and missing indexes. Real CALL lookup uses SQLite ix_e_src (EXPLAIN QUERY PLAN); depth-2 cold 53.228s, resumed 42.975s, graph expansion 53.193s/42.937s, source identity ~0.026s and response ~0.000006s; graph expansion dominates. CI graph 48708720572, NAV 48708720649, MCP 48708720646 SUCCESS.
- [x] 8.2 Reuse existing incremental traversal/checkpoint engine; add bounded response and continuation token if needed. Existing SHA-bound checkpoint reused; partial_timeout reports verified checkpoint and bounded continuation without fabricated graph edges. Focused MCP and NAV tests passed.
- [x] 8.3 Ensure global depth/node/time budgets, deterministic dedup, cycle detection and partial result provenance. Final NAV 48730878803 (41 passed, 26s parallel), graph 48730885288 (cold 4.797209s, resume 2.832724s, repeat .441561s; parity and zero work true). Timeout is cooperative for Python execution, not a hard interrupt of blocking native calls.
- [x] 8.4 Verify resume equals fresh analysis on controlled fixtures and real target where accessible. Real Codeunit 80.PostItemJnlLine CALL-connected target: 13 direct CALL edges, 46 reachable nodes, depth 1, resume_equals_cold=true, repeat_zero_work=true, graph workflow 48708272494 SUCCESS. Controlled fixture parity already covered by tests/test_recursive_dispatch.py.
Acceptance: no total evidence loss on timeout; no unnecessary candidate retracing.

## Stage 9 — Query and Regression Validation
- [x] 9.1 Test exact query "jelaskan alur posting order di datascrip" through MCP. Verified real Datascrip JSON-RPC tool-call integration, CI 48754156884 (117 passed).
- [x] 9.2 Verify reconstruction is retrieved automatically when present and compatible. Exact canonical artifact and no unnecessary tracing verified by real Datascrip MCP JSON-RPC CI 48754797891 (117 passed).
- [x] 9.3 Verify Codeunit 80/5763 and direct/warehouse posting branches against actual source evidence. Actual ZIP C/AL line assertions, CI 48760007588 SUCCESS 118 passed.
- [x] 9.4 Test ambiguous query, missing/stale reconstruction, custom object, oversized source, dynamic dispatch and partial coverage. Verified focused CI 48803748386 (123 passed), with existing dynamic/partial coverage and archive identity tests.
- [x] 9.5 Run focused suite, targeted integration, and regression checks; capture latency and cache reuse metrics. CI 48804924601: 124 passed/16.70s; cold 9.476ms, warm 0.340ms, cache hit +1.
- [x] 9.6 End-to-end MCP regression: demonstrate automatic canonical RBP selection from natural-language queries (including exact Indonesian posting-order query), standard/custom aliases, actual source reads for evidence gaps, and structured source/procedure/branch/ledger citations. Assert canonical artifact IDs and evidence consumption, not merely tool availability.
- [x] 9.7 Audit and extend the existing high-level business analysis tool (prefer analyze_business_process if registered); implement server-side evidence planning and orchestration, preserving backward compatibility and avoiding duplicate tools. Resolve canonical process identity and intent before retrieval.
- [x] 9.8 Enforce intent-specific mandatory evidence policy: business-process questions consult canonical catalog, compatible current RBP, dependency graph and relevant C/AL source; object/rule/data-flow/impact questions consult relevant graph/source and business context as applicable; source-only requests remain direct. Record attempted, retrieved, consumed, missing, stale, irrelevant and failed sources separately; never silently substitute one source for all others.
- [x] 9.9 Fuse evidence by canonical process, object/procedure and source span; deduplicate without losing provenance. Detect conflicting claims, distinguish source-backed implementation, reconstructed context, inferred edges and unresolved paths; prefer current verified source for implementation claims without claiming runtime proof.
- [x] 9.10 Implement claim-level evidence coverage evaluator for intent-relevant entrypoints, branches, validations, ledger effects, transaction boundaries and exceptions. Missing evidence must remain explicit; coverage scores are not proof of correctness.
- [x] 9.11 Gate recursive tracing on actionable evidence gaps: assert zero tracing calls when sufficient evidence exists; otherwise trace only relevant roots/procedures with bounded depth/node/time and checkpoint reuse. Merge additional evidence and report remaining gaps; do not retrace inventory.
- [x] 9.12 Return bounded structured evidence package with canonical/artifact IDs, source identities, per-claim citations, phases, rules, execution paths, ledger effects, transaction boundaries, conflicts, unresolved evidence, source-consumption status and runtime_verified=false for static analysis. Preserve pagination/continuation and existing tool contracts.
- [x] 9.13 Add MCP server instructions and high-level tool descriptions guiding Claude toward orchestration, corroboration, targeted tracing and honest citations. Server-side policy must enforce retrieval independently of client compliance.
- [x] 9.14 Optimize independent retrieval in parallel where safe, lazy relevant source reads, identity-bound evidence caching and selective invalidation. Measure cold/warm multi-source latency, per-source timings, cache reuse and response size; preserve existing tracing targets and candidate fingerprint.
- [x] 9.15 Run instrumented multi-source integration/regression tests against real Datascrip artifacts and source: assert actual catalog/RBP/graph/source reads AND consumed evidence IDs/spans; sufficient-evidence zero trace, insufficient-evidence targeted trace, conflicting/missing/stale sources, ambiguous/custom aliases, bounded partial results, cache invalidation and transport parity. No mocked-only acceptance.
Acceptance: cited, bounded, coverage-aware answer; correct fallbacks; no regression.

## Stage 10 — Original production gates (historical; scoped decision below governs current acceptance)
- [x] 10.11 Fourth Claude production retest PASS for canonical/RBP/graph/source span evidence, explicit CheckDeptMAS indexing, valid max_source_reads=8, and negative tracing policy (eligible_phase_count=0). This does not close direct authenticated smoke, organic positive tracing, or full coverage gates.
- [x] 10.12 Investigate observed graph root shift and distinguish source citation span verification from direct source reads. CI 48994027951 SUCCESS: 72 orchestrator, 94 reader, and 15 MCP stdio/HTTP tests. Two identical local calls returned the same three graph roots; report citation spans were verified while `source_reads=0`, `fallback_reads_attempted=0`, and independent direct source hash verification remained false. This proves repeatability for identical local inputs and clarifies read accounting; it does not prove root reachability or production deployment identity.
- [x] 10.10 Handle Claude-observed explicit `Codeunit 5763, `CheckDeptMAS`` report notation without inferring call edges. CI 48957047861 SUCCESS (176 tests); Railway 4af33132 SUCCESS. Exact report parsing in Claude production remains to be reverified.
- [x] 10.9 Fix second Claude production acceptance false `txt` procedure extraction and distinguish eligible procedure gaps without indexed roots; CI 48956007804 SUCCESS (176 tests), Railway 54b49330 SUCCESS. Claude re-test and organic positive tracing remain open.
- [x] 10.8 Remediate Claude final acceptance invalid_limit (max_source_reads=8) and improve explicit qualified NAV procedure reference extraction; CI 48954632660 SUCCESS (176 tests), Railway 08ddaa8e SUCCESS. Client re-test remains open; do not infer procedure gaps from narrative mentions.
- [ ] 10.1 Production MCP smoke (stdio/HTTP as deployed) with real artifact discovery and source verification.
- [x] 10.2 Verify retrieval-only fingerprint invariance and persisted 785-candidate inventory integrity. CI 48939162813 SUCCESS: Global Analysis fingerprint 83263ce40fd3751135226f76a8d75195a91ac043d6fa9380083c272b6ae61510 identical at checkpoint a6a517ed and current HEAD; inventory analysis fingerprint dac7f527 and 785/785 completed; 171 focused tests passed. Historical inventory is preserved and available as source-static evidence; do not claim current-analyzer semantic equivalence without producer identity match or reanalysis. This distinction remains enforced by existing stale/provenance gates.
- [x] 10.3 Confirm no unwanted Global Analysis/Hardened retrigger; record run IDs and measured cost. GitHub push workflow queries for commits 515361ee, d76e5546, bd11298a, 1e5a9918 returned zero runs (therefore zero observed Global Analysis/Hardened runs). Railway independently rebuilt documentation-only commits before runtime-only watchPatterns correction; deployment 50897ff3 SUCCESS. Exact billed Railway cost unavailable; do not claim zero build cost.
- [ ] 10.4 Update documentation, STATE, LOG and final verification matrix; close only after all gates pass. Evidence matrix published at reports/datascrip/business_process/STAGE10_PRODUCTION_ACCEPTANCE.md; documentation checkpoint complete, overall closure blocked by 10.1, 10.6, 10.7.7.
- [ ] 10.5 Verify deployed MCP client actually consumes canonical RBP evidence and source-backed steps in its answer; capture tool-call/response evidence and distinguish server integration from client behavior. If client access is unavailable, retain explicit blocker.
- [ ] 10.6 Verify real Claude production multi-source behavior: capture high-level tool invocation, server evidence-consumption manifest and final answer citations across relevant catalog/RBP/graph/source; demonstrate both sufficient-evidence no-trace and targeted-gap tracing cases, measure end-to-end latency separately from engine/CI. If client access is unavailable, keep gate open.
- [ ] 10.7 Production Evidence Enforcement Hardening (new workstream; do not close 10.5/10.6 on unit tests alone):
  - [x] 10.7.1 Reproduce Claude sales_order: graph retrieved_not_consumed, answer_gate.ready=false, manifest ignored; diagnose graph correlation without inventing proof.
  - [x] 10.7.2 Provide compact first-class answer contract and evidence-consumption summary in MCP orchestration response; incomplete gate explicitly marked partial, with mandatory_unmet and next_actions. Validated by 170-test MCP CI runs 48930592338 and 48931392434; deployed runtime commits 245acee and 88801f5. This proves server contract, not Claude client compliance.
  - [x] 10.7.3 Fix actionable graph correlation while retaining fail-closed source identity and conditional targeted tracing.
  - [x] 10.7.4 Focused unit/integration tests and authenticated stdio/HTTP parity; MCP Reconstruction Reader Tests run 48930261595 SUCCESS (64 orchestrator + 92 reader + 14 MCP integration = 170 passed), commit 32247d7. No candidate tracing dispatched; independent fingerprint/count verification remains 10.2.
  - [x] 10.7.5 Redeploy and verify Claude production reads manifest and honors gate; capture client tool/answer evidence. User-provided Claude sales_order output confirms catalog/RBP/graph/source consumption, 8/8 canonical graph object matches, scoped answer_gate, and no-trace when ineligible; CI 48939839635 SUCCESS (172 tests), Railway deployment 7addecbe SUCCESS. Does not prove complete process coverage or targeted positive tracing.
  - [x] 10.7.6 Distinguish reader-budget continuation from targeted tracing without breaking trace status contract. Claude production max_steps=1 confirms coverage_continuation.required=true, step_budget_reached, trace_executed=false; focused CI 48940885265 SUCCESS (174 tests), production deployment 4e7e3bc2 SUCCESS.
  - [ ] 10.7.7 Capture actual Claude production positive targeted tracing on eligible procedure_correlation_missing. Automated positive acceptance now explicitly checks eligible_phase_count>=1, exactly one bounded trace attempt, consumed call edges and limits depth=2/nodes=40/timeout=10 with actual Datascrip recursive engine; CI 48952186159 SUCCESS (175 tests). Claude production run still has eligible_phase_count=0, hence NOT APPLICABLE; do not fabricate a production-positive trace or mark this gate passed.
  - [x] 10.7.8 Diagnose one-step unrelated graph root Codeunit 100 as uncorrelated generic lookup, not Sales Order reachability; expose unrelated_indexed_roots and canonical_graph_relevant and normalize NAV identities in actual graph evidence consumption. CI 48948764913 SUCCESS (175 tests), Railway ac3b7cd SUCCESS. Source_span_missing with max_steps=1 remains an honest mandatory-evidence gap, not a tracing trigger.
Acceptance: all checks green and verified with commit SHA/workflow IDs; otherwise explicit blocker and resumable checkpoint.

## Canonical RBP integration
Completed RBP is an upstream evidence workstream, not a new tracing engine. Use reports/datascrip/business_process/INDEX.md, PROCESS_REGISTRY.md, canonical_evidence_manifest.json and FINAL_COVERAGE_AND_MCP_HANDOFF.md. Archived RBP execution records: completed/business-process-reconstruction/. Generated reconstructed reports remain supplementary. The canonical manifest was published at 1d1edefdb1dd99e446a5412525050695f3eba481; MCP consumption was subsequently verified within the scoped integration acceptance. Stage 3/4/5 acceptance and later real MCP regressions below supersede the earlier integration-pending checkpoint. Do not repeat previously verified tests except relevant regression checks.

## Execution order
Stages 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10. Parallelize independent tests only when safe. No completion percentage based on unchecked tasks.

## Historical records
Completed historical execution records: docs/archive/completed-execution-2026-12-10/. Do not treat archived checklists as active. This root plan is the active workstream.

Stage 1.2 verification: run 48612585933 success; detailed lifecycle inventory ea4a67d; search index provision verified.

Stage 1 audit closed (5/5): historical artifact provenance recovered; current canonical evidence compared; production invocation remains Stage 10 gate. Next: Stage 2 remaining registry gate.

## Active artifact policy — user decision
Use current canonical_evidence_manifest.json and PROCESS_REGISTRY.md, current source-cited evidence registers and integrated narratives as active evidence; generated reconstructions/candidates supplementary. Historical sales_order_posting_reconstruction.md excluded from active retrieval and fallback. Validate current source identity and digest; no retracing solely for registration. Implement and verify in Stage 2/3.5/4.5.

## Focused CI batch execution policy (2026-12-11)
- [x] Gate datascrip push-triggered MCP Reconstruction Reader and NAV Agent Tests on explicit `ci/test-batch.json` changes; keep manual dispatch and NAV scheduled/full and PR checks.
- [x] NAV batch scope read from `nav_scope` in batch manifest (`analysis`, `discovery`, `mcp`, `recursive`, `full`).
- [x] Validate batch execution: NAV 48686601921 SUCCESS (focused analysis, full skipped); MCP 48686601923 SUCCESS at 9377849.
- [ ] For each subsequent implementation batch, change the marker once after related code/test changes, inspect both workflow conclusions and update state/log. Never count unverified changes as completed.
- Preserve semantic candidate fingerprint and inventory; batch CI does not dispatch candidate tracing for retrieval-only edits.

## Stage 8 performance gate — user target 2026-12-11
- [x] Profile cold/resume/repeat on real Datascrip CALL-connected target, including function-level timings. Graph 48730191264.
- [x] Implement identity-bound exact-budget result cache, single checkpoint read and conditional writes; verify cache integrity, invalidation and parity. Final recursive suite 48730878803.
- [x] Optimize cold and resumed analysis without reducing evidence or budgets; real graph parity verified 48730191264.
- [x] Verify cold and resume strictly below 5 seconds and repeat strictly below 1 second on the existing real benchmark; record target, depth, nodes, timings and limitations. Do not claim universal latency for arbitrary graph sizes.

### Mandatory performance acceptance (before RBP closure)
- [x] Profile real Datascrip cold/resume/repeat and focused recursive tests by function/test (graph 48730191264, NAV 48730187767).
- [x] Cold and resume each < 5 seconds; repeat < 1 second on unchanged real-source benchmark; preserve parity, budgets and provenance (48730191264: 4.635294/2.609158/0.448857s, parity and zero work true).
- [x] Entire focused recursive suite wall-clock < 30 seconds, without removing tests or reducing coverage; independent CI shards allowed, report serial and parallel timings separately. NAV 48730655173: 1+1+39 passed, 19s parallel wall time; prior serial 46.06s. Downstream analysis skipped.
- [x] Validate cache identity/invalidation, concurrent access and no candidate retracing; record actual timings. NAV 48730878803 explicitly skipped downstream analysis; independent candidate fingerprint verification remains Stage 10.2.

## Stage 10 — Scoped MCP Integration Closure (2026-12-12)

- [x] Authenticated Claude production client exposed Nav2015 tools and executed two identical `orchestrate_business_process` calls successfully; raw HTTP auth handshake/build ID not exposed.
- [x] Deterministic graph roots and evidence response across both calls; root identity is not call-path reachability proof.
- [x] Canonical catalog, RBP, dependency graph, 36 source citation spans and `CheckDeptMAS` procedure references consumed.
- [x] No forced recursive tracing when `eligible_phase_count=0`; positive organic production trace marked NOT APPLICABLE (CI positive regression remains PASS).
- [x] Scope limits disclosed: incomplete coverage, zero semantic claims verified, no NAV runtime verification.
- [x] **Stage 10 MCP integration acceptance CLOSED (scoped).** Evidence matrix: `reports/datascrip/business_process/STAGE10_PRODUCTION_ACCEPTANCE.md`.
- Follow-on work was addressed within Stage 11's bounded static scope below: custom Page42 call path, ledger source witnesses and gap/conflict audit. Complete branch/graph coverage remains unproven; NAV runtime verification is deferred.

## Stage 11 — RBP Evidence Quality and Call-Path Verification (STATIC SCOPE COMPLETE)

Acceptance scope is **static NAV C/AL reconstruction**, not production NAV execution. Stage 10 integration remains closed. No fingerprint change or inventory retracing for report/index-only work.

- [x] 11.1 Locate and disambiguate `Sales-Post (Y/N) Ship` invoked from Page 42 (`Page42.txt:2127-2137`), resolve actual object ID using the indexed NAV symbol/object registry; record whether it is Codeunit 82 or another custom object. Never infer identity from a similar name.
- [x] 11.2 Reconstruct Page 42 → resolved codeunit → Codeunit 80 path from source call statements and indexed CALL edges. Distinguish graph root, node reachability, and source-confirmed call edge; mark missing links explicitly.
- [x] 11.3 Verify warehouse shipment Codeunit 5763 `CheckDeptMAS` call sites, its guard and period restrictions, and Codeunit 5763 → Codeunit 80 handoff; do not interpret a procedure root at depth zero as execution proof.
- [x] 11.4 Investigate missing Codeunit 12 graph correlation and Codeunit 22/12 ledger write effects using actual source excerpts and bounded graph lookups; distinguish direct `INSERT`/`MODIFY` evidence from journal posting inference.
- [x] 11.5 Audit all five incomplete report phases, 7 potential narrative conflicts and the `Codeunit80.txt:2738-2766` mixed-file observation; repair only source-backed errors and report structural headings separately from executable phases.
- [x] 11.6 Add focused regression tests for object-qualified procedure correlation, custom NAV object alias resolution, evidence grouping and ledger claim provenance; run focused tests then relevant CI batch, verify 785/785 inventory/fingerprint preserved.
- [x] 11.7 Produce an updated source-cited Sales Order posting RBP report and coverage matrix. Clearly disclose unverified semantic claims, branch reachability, and runtime behavior; no claim of complete_process_coverage without evidence.
- [~] 11.8 DEFERRED (user decision, 2026-12-12): optional external NAV non-production runtime validation; no NAV runtime test executed. Excluded from Stage 11 static-scope closure; retain `runtime_verified=false` and `complete_process_coverage=false`. Reopen only when an authorized non-production NAV environment and test fixtures are available.

**Historical pre-validation blocker:** archive/index access was required before source-backed object resolution. Subsequent evidence and successful workflows below resolved the static scope; runtime validation remains deferred.

### Stage 11 execution without Claude (2026-12-12)

- [x] Remove Claude client availability as a prerequisite for static Stage 11 source/registry/graph inspection. Use GitHub repository files, indexed artifacts, focused local/CI tests where available.
- Historical requirement, now accepted by the closure evidence below: Stage 11.1–11.7 require repository/source evidence rather than a Claude summary alone.
- [ ] Claude production corroboration: **DEFERRED — client usage limit**, optional follow-up, not PASS/FAIL and not a blocker for repository-verifiable work.
- [ ] Stage 11.8 runtime NAV: **NOT AVAILABLE until authorized nonproduction NAV environment exists**; independent of static reconstruction.
- [ ] If the required archive or index cannot be accessed via available repository tools, record the exact access blocker and continue other independently verifiable subtasks; never invent object IDs or call edges.

### Stage 11.1–11.2 verified from existing source-backed artifacts

- Existing `reports/datascrip/business_process/sales_order_stage1_evidence.md` explicitly records original-ZIP focused CI 48550665510 (34/34) and 48551144296 (35/35): `Sales-Post (Y/N) Ship` is **Codeunit 50081**, invoice wrapper is **50082**, combined/print **50084**; Codeunit 82 is a distinct standard posting/print route. Do not equate 50081 with 82.
- Source-static chain: `Page42.txt:2137` `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Ship",Rec)` → `Codeunit50081.txt:50-51` Ship=TRUE/Invoice=FALSE for Sales Order (return alternative at 56-57) → `Codeunit50081.txt:100` `SalesPost.RUN(SalesHeader)` → Codeunit 80 `Sales-Post` object. Codeunit80 persistent posted-document INSERT sites are documented in the same evidence register.
- **Evidence classification:** source callsites and object identity supported by original-ZIP CI; `graph_edge_verified` is NOT separately established for this exact chain in current graph output; `runtime_verified=false`. Root `Codeunit 82.Code` is not a substitute for the Page42→50081 edge.
- This reuses already verified artifacts; no new CI, graph regeneration, source fingerprint modification, or Claude client is required for these two static source-backed subtasks.

### Stage 11.3–11.4 existing original-source CI evidence reused

- 11.3 source-static handoff: `Codeunit7307:377-383` registered pick line, `:549-568` compound warehouse shipment key and quantity propagation; `Codeunit5763:74-79`, `:537-543`, `:677-702` shipment quantity/source lineage; `:385` conditional SalesPost call; `:857-886` tracking checks; `:1205-1209` CheckDeptMAS validation. CI 48552036476 37/37 passed. This does **not** prove the CheckDeptMAS call is reached from every Sales Order posting path, nor NAV runtime success.
- 11.4 typed static ledger lineage: Codeunit80 declares Codeunit22 `ItemJnlPostLine` (`80:2564`) and calls RunWithCheck (`80:2853/3004/3031/3046/3244`); Codeunit22 has persistent `ItemLedgEntry.INSERT` (`22:1982`) and `ValueEntry.INSERT` (`22:2608`). Codeunit80 declares Codeunit12 `GenJnlPostLine` (`80:2562`) and calls RunWithCheck (`80:4296/5977/6244/6365/7475/7529`); Codeunit12 has persistent `CustLedgEntry.INSERT` (`12:845`) and `GlobalGLEntry.INSERT` (`12:1248`). CI 48552259955 38/38 passed. Codeunit12 graph-root correlation remains absent in bounded graph, but typed source callsites establish static evidence independently; this is **not** full runtime ledger effect proof.
- Reservation creation is not unconditional: `Codeunit6502:334/341/356`, `5706:326/358`, `6500:767/823/878/927` are persistent reservation writers; `TempReservationEntry.INSERT` at `6500:436` is temporary. CI 48553930433 41/41 passed.
- Both subtasks closed for their explicitly static source-evidence objective using existing original ZIP tests, not new production runtime tests. Remaining 11.5 report-level gap/conflict audit and 11.6–11.7 regression/report integration remain open.

### Stage 11.7 narrative update scope

- Updated `reports/datascrip/business_process/reconstructed/sales_order_process_narrative.md` with source-backed object-qualified direct/WMS/ledger witness matrix and explicit bounded-reader limitations (commit 07e1d04fe3f49d65d86299b6ee8bd35b40656da8).
- This completes the **document update** objective, not the separate 11.5 seven-conflict audit or 11.6 regression tests. The reader's `complete_process_coverage=false` is unchanged; static reconstruction does not assert NAV runtime success.

### Stage 11.6 focused CI acceptance — 2026-12-12

- [x] Added `observation_provenance` (artifact/report line and source span) to each bounded potential fusion conflict; kept `confirmed_semantic_contradiction=false`. Commit 225de24c.
- [x] Extended `tests/test_business_process_orchestrator.py` to assert object/source span provenance and conservative conflict classification. Commit 9db176e7.
- [x] First CI 48968014029 FAILED: orchestrator 70/70 passed; reader 91/92 because Stage 11.7 modified the canonical narrative without updating its manifest Git blob SHA. Repaired manifest narrative blob SHA `a05c9fbdc78802f63c9f9a8882260fefc2ac3351` (commit d9a4314a); analysis fingerprint and source ZIP digest unchanged.
- [x] Rerun **48968146262 SUCCESS**: 70 orchestrator + 92 reader + 14 MCP integration = **176/176 passed**. CI marker commit 5babe2a. No candidate inventory or Global Analysis rerun; do not imply newly verified 785/785 from this focused workflow.
- Historical checkpoint superseded by Stage 11.5 acceptance below: seven exact conflict pairs required individual review; all seven were subsequently reproduced and classified.

### Stage 11.5 acceptance — 2026-12-12

- [x] Reproduced all seven original `evidence_fusion.conflicts` under exact production query/limits, workflow 48968889051 SUCCESS; classified two overlapping CU5763 COMMIT observations and five multi-object CU80/CU22/CU12 observation groupings as **same-artifact false positives**, not semantic contradictions. Audit `reports/datascrip/business_process/STAGE11_CONFLICT_AUDIT.md`.
- [x] Changed conflict detection to require distinct canonical artifact IDs, retaining source/report provenance; regression verified **0 false positives**, workflow 48969077399 SUCCESS, 177/177 focused tests.
- [x] Reproduced five phase gaps: four structural/non-executable report sections (lines 1-8, 37-47, 73-76, 77-78) and one Page42 action (50-56) with 4/4 source spans but no bounded graph match. Workflow 48969243622 SUCCESS, 177/177 tests. Do not treat a structural heading as an executable phase or a missing graph match as absence of source callsite.
- [x] Stage 11.5 static evidence-quality audit complete; `complete_process_coverage=false`, semantic/runtime unverified remain. Stage 11.8 cannot be verified without an authorized NAV non-production environment; no runtime success claim.

### Stage 11 closure decision — runtime validation deferred (2026-12-12)

- [x] User explicitly approved **deferring** optional Stage 11.8 NAV non-production runtime validation; it is **DEFERRED / NOT RUN**, not PASS, and no NAV transaction execution is claimed.
- [x] Stage 11 **STATIC_SCOPE_COMPLETE**: 11.1–11.7 source-static/MCP evidence gates accepted, most recent focused CI 48969243622 SUCCESS (177/177).
- [ ] Deferred external follow-up: when an authorized NAV 2015 non-production environment and test fixtures are available, execute shipping/invoicing/warehouse/ledger runtime scenarios and record observed transaction effects. This follow-up is not a blocker for the next static RBP/MCP workstream.
- Maintain `runtime_verified=false`, `complete_process_coverage=false`, and zero semantically verified runtime claims until independent proof. No Global Analysis, candidate tracing, or fingerprint regeneration is authorized by this scope decision.

### Stage 11 static-scope closure (2026-12-12)

- **CLOSED — STATIC EVIDENCE SCOPE ONLY**: 11.1–11.7 complete; focused workflow 48969243622 SUCCESS (177/177). User explicitly deferred optional runtime validation 11.8. Static-scope acceptance is 7/7; overall historical checklist remains 7/8 with 11.8 deferred, not passed.
- Preserve source fingerprint and canonical artifacts. No assertion of NAV runtime success, end-to-end posting correctness, semantic coverage completeness, or `complete_process_coverage=true`.
- Next work may proceed to the next approved static RBP/MCP workstream without waiting for runtime access; runtime remains an independent future validation gate.

## Stage 12 — RBP Coverage Expansion & MCP Evidence Integration (started 2026-12-12)

Scope: **static-source and MCP integration only**; optional NAV runtime tests deferred by user. Reuse canonical registry, verified reports, graph and original C/AL source. No source/candidate fingerprint changes or 785-candidate inventory rerun.

- [x] 12.1 Audit eight canonical process families and all eight manifest evidence blob SHAs, compare their source-static gaps with 527-object lexical custom inventory, and record the coverage matrix. Evidence: `reports/datascrip/business_process/STAGE12_COVERAGE_AUDIT.md`; no CI was needed for this read-only audit.
- [x] 12.2 Select Feedback Sales Delivery/Undo (CU50000/CU50002) from explicit canonical gaps; lexical priority remains triage, not execution evidence.
- [x] 12.3 Verify original ZIP callsites, guards, batch action, and conditional writes. Workflow 48990603670 SUCCESS, 10/10 source regressions; report: `reports/datascrip/business_process/feedback_sales_delivery_stage12_evidence.md`.
- [x] 12.4 Bind graph to the exact ZIP and verify object-qualified `Page 50168.UpdateTTF → Codeunit 50000` CALL plus typed write usage of Tables 37/110/111. Source and branch-boundary probe 48992410485 SUCCESS, 14/14 tests. Page130/142 direct typed calls remain source evidence; no graph CALL inferred from a type/reference edge. No COMMIT/ERROR appears in the reviewed spans; caller/runtime transaction behavior remains unknown.
- [x] 12.5 Add the Feedback extension to the existing cross-cutting canonical evidence and aliases; update the canonical manifest blob SHA. Preserve the original eight process keys; no ninth family.
- [x] 12.6 Add source, resolver, citation, and HTTP MCP regressions. Focused source probe 48992410485: 14/14; final MCP reader workflow 48993149555: Stage9.8 orchestrator regressions 71 passed, focused reader regressions 94 passed, MCP stdio/HTTP integration 15 passed. Fingerprint and persisted inventory gates passed; no full suite or candidate retrace.
- [x] 12.7 Verify representative Feedback selection/citations and explicit ambiguity when WMS is also queried through real authenticated local HTTP MCP calls in workflow 48993149555. Static evidence only; `trace_executed=false` and `runtime_verified=false`.
- [x] 12.8 Update the coverage audit, canonical registry/manifest, index, state, log, status and handoff. Preserve exact report digest consistency and record production-attestation limits and deferred runtime work separately from accepted client integration.

**Stage 12 result:** complete for bounded source-static and MCP integration scope (8/8). Feedback Sales Delivery/Undo/Cancel is an extension under the existing `cross_cutting` artifact. Graph/source identity and the batch CALL are verified; page direct calls are source-cited. Repeated shipment semantics, runtime execution, permissions, hidden dispatch, and caller transaction effects remain unverified. The eight canonical keys and candidate fingerprint remain unchanged; 785/785 inventory identity is preserved.


## Stage 13 — Ordered audit remediation (authorized 2026-12-12)

Acceptance order: each gate must pass before the next implementation batch.
- [x] 13.1 Consolidate superseded canonical assertions while retaining source witnesses and true gaps.
- [x] 13.2 Synchronize manifest, pass focused reader/citation tests then real MCP integration.
- [x] 13.3 Classify structural/history/disclaimer sections separately from executable process coverage, preserving report citations and unknowns.
- [x] 13.4 Verify bounded source/graph paths for Sales Return undo receipt, Purchase posted receipt line INSERT, P2B ledger handoff and custom WMS; publish verified paths or explicit unresolved branches and test original-source anchors.
- [x] 13.5 Prove incremental/full equivalence for controlled source changes using existing planner/tracer; keep selective reuse disabled wherever proof is insufficient.

No NAV runtime tests without a matching authorized environment. Do not rebuild the full 785-candidate inventory for these bounded changes.

## Stage 14 — Remaining autonomous static work (2026-12-13)

- [x] 14.1 Revalidate current full-source entrypoint/graph coverage; publish reproducible unresolved inventory and candidate quality review with exact identities.
- [x] 14.2 Review unresolved source patterns, resolve safe static cases or explicitly classify required data; add real-source regressions.
- [x] 14.3 Add conservative same-artifact contradiction checks with source/scope provenance; avoid claiming general semantic proof.
- [x] 14.4 Extend incremental/full differential proof and verify existing artifact reuse workflow integration; retain fail-closed boundaries.
- [x] 14.5 Run complete current test suite, fix regressions, verify final CI and source reproducibility evidence.
- [x] 14.6 Reconcile master checkpoints, record remaining external blockers and exact uncompleted work.

### Stage14 acceptance — 2026-12-13

6/6 scoped gates accepted. Full-source CI49005932443 SUCCESS (1,071 tests, zero skipped,6,931 subtests; byte-identical audit). BPR49005932445 SUCCESS (87 tests, eight processes reused). Adapter deployment ef1c7a3 verified by exact authenticated SHA and two evidence-consuming requests in49006924522 (32 tests). Sparse-suite49006795028 SUCCESS:135+41+898=1,074 passed, one opt-in ZIP test skipped there but passed in full-source CI. Exact identities/artifacts: reports/datascrip/runtime_validation/stage14/verification-receipt.json. Static scope only; runtime and general semantic/index-reuse limitations remain explicit.


## README user guide refresh — 2026-12-13

Documentation-only scope requested by user; existing workstream acceptance remains unchanged.

- [x] Explain project purpose, actual product surfaces, and latest recorded Stage14 scope.
- [x] Document setup, source layout, CLI examples, all registered MCP tools, AI/HTTP integration, evidence interpretation, cache/workflows, glossary and troubleshooting.
- [x] Validate local links, MCP catalog completeness, single-line PowerShell and CLI option examples.
- [x] Preserve runtime-deferred limitations and historical candidate identity; no analysis rebuild required.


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


## Stage 15.5 — Hardened throughput optimization and evidence gates (updated 2026-12-14)

**Scope:** Candidate inventory Hardened workflow on `datascrip`. This workstream improves throughput and observability without relaxing fingerprint, provenance, candidate completeness, artifact integrity, or publication gates. It is a sub-workstream of Stage 15.5, **not** Stage 15 acceptance or production promotion. Existing Stage 15.1–15.12 dependencies and mandatory P0 fingerprint-migration gates above remain authoritative.

### Implementation ledger (completed in source; actual Hardened acceptance pending)

- [x] Shard planner explicitly calls `balanced_candidate_groups(..., parallel_workers=24)`; retain helper's backwards-compatible default of 6. Hardened matrix permits 24 concurrent shards. Verify actual scheduling and wall-clock effect on real runs.
- [x] Artifact upload ZIP uses `compressionLevel: 0` for already compressed ZIP payloads; do not change candidate ZIP bytes or manifest semantics.
- [x] Manifest history discovery downloads newest versions first and fetches older versions only after a newer candidate manifest fails validation; preserves fallback and fail-closed validation. Discovery receipt records `download_requested_manifest_count`, `avoided_historical_download_count`, `discovery_elapsed_seconds`, and per-round `history_download_rounds`.
- [x] Aggregate current-run ZIP downloader defaults to 24 concurrent downloads, configurable through `CURRENT_RUN_DOWNLOAD_WORKERS` (1–32). Expected artifact count, downloaded size, SHA-256 and nested ZIP checks remain mandatory. Completion log records verified bytes and `elapsed_seconds`.
- [x] `scripts/workflows/compare_hardened_discovery.py` compares two instrumented receipts; reports speedup **only** when requested candidate count, selected manifest count, history limit and exact validated candidate identities match. Mismatched/missing evidence produces `elapsed_speedup: null`. The comparison explicitly never certifies end-to-end speedup or output equivalence.
- [x] Risk-based CI: reviewed Hardened optimization files run focused tests on push; unknown/high-risk changes, scheduled checks and manual acceptance require full regression. **GitHub Actions scheduled workflows only run from the repository default branch**, so the cron on `datascrip` must not be counted as an operating nightly gate until installed on default branch.
- [x] CI evidence: [#49146277705](https://github.com/ayabenz/nav2015-agent/actions/runs/49146277705) success/full skipped; [#49177662710](https://github.com/ayabenz/nav2015-agent/actions/runs/49177662710) success/full passed; [#49181259499](https://github.com/ayabenz/nav2015-agent/actions/runs/49181259499) success/full skipped; [#49182409410](https://github.com/ayabenz/nav2015-agent/actions/runs/49182409410) success/full skipped; [#49183132469](https://github.com/ayabenz/nav2015-agent/actions/runs/49183132469) success/full passed; [#49183883489](https://github.com/ayabenz/nav2015-agent/actions/runs/49183883489) success/full skipped. These are CI validations, **not** Hardened end-to-end benchmark runs.

### Remaining work — ordered execution and acceptance

1. [ ] **Focused CI for latest comparability guard.** Verify run [#49186024317](https://github.com/ayabenz/nav2015-agent/actions/runs/49186024317) and any newer commit CI; investigate and fix failures before proceeding. Capture run ID, commit SHA, result, and regression scope.
2. [ ] **Immutable benchmark inputs.** Record baseline and optimized run IDs, tested commit SHAs, source ZIP SHA-256, Global Analysis fingerprint, analyzer/semantic fingerprints, candidate selection and IDs, depth/node budgets, history limit, shard size, worker concurrency, and reuse/cache state. A baseline run with different input/selection/cache state is not a valid apples-to-apples speedup comparison.
3. [ ] **Run Hardened workflow with controlled inputs.** Use manual `workflow_dispatch` only after existing Stage 15 source/provenance and validation gates are satisfied. Do not trigger a production rebuild, change publication target, or bypass safety gates merely to obtain a benchmark. Record each job's queue time, execution time, aggregate duration, candidate counts, retries and throttling.
4. [ ] **Collect immutable evidence.** Preserve `candidate-discovery-receipt-<run_id>`, candidate lifecycle plan, verified reusable manifest index, per-candidate ZIP/manifests, consolidated registry and publication digests; compute a stable benchmark report keyed by run ID and exact inputs. If evidence is unavailable, record `not_verified` rather than filling values.
5. [ ] **Compare phase-level and end-to-end throughput.** Use `python scripts/workflows/compare_hardened_discovery.py baseline.json current.json --output comparison.json` for discovery only; compare prepare/bootstrap/workers/aggregate/finalize and overall critical-path wall time separately. Report actual ratio, worker utilization, downloaded artifact counts, API throttling, retries, and residual bottleneck. Do not extrapolate discovery speedup to full workflow.
6. [ ] **Prove output equivalence.** Check exact candidate ID set, per-candidate manifest provenance and semantic fingerprints, normalized result content/digests (allowing only explicitly documented nondeterministic metadata), consolidated registry, dependency graph and published summary. A matching candidate count or discovery receipt is insufficient. Any unexplained drift blocks acceptance.
7. [ ] **Final acceptance regression.** Run full integration regression plus Stage 15 selective/full differential and recovery gates where applicable. Confirm zero partial publication, rollback behavior, unchanged active generation until authorized promotion, and an auditable evidence receipt.
8. [ ] **Decision and documentation.** Update `EXECUTION_STATUS.md`, this execution plan and README with measured baseline/current wall time, observed speedup, test results, risks and explicit go/no-go. **10× remains an unverified target**, not a completed milestone; if below target, prioritize measured bottlenecks rather than speculative rewrites.

**Exit criteria:** A reproducible baseline/current benchmark with comparable immutable inputs, verified exact outputs, complete CI/acceptance evidence and explicit promotion decision. Until all criteria pass, status is **implemented/CI-validated in part; end-to-end benchmark and output equivalence pending**.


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

### Candidate summary aggregation optimization (2026-12-16)
- [x] Profile standalone all-candidate baseline: workflow 49629678319, 785 candidates, summary build 186.78s, aggregate job 221s, zero digest cache hits.
- [x] Implement bounded (4 threads) per-candidate ZIP checksum/trace/condition-metric processing with catalog-order deterministic reduction; implementation commit 36b2d54597cfcb61c2e199b05cb4cc608cc066e3.
- [ ] Verify full-candidate test run 49634307905 and compare output equivalence, summary duration, cache behavior and failures; fix if slower or semantically divergent.
- [ ] Revisit cache invalidation and manifest validation overhead after verified summary measurement. Do not run Hardened production.

#### Summary aggregation acceptance — verified 2026-12-16
- [x] Full 785-candidate benchmark complete: `49636407348` success; build 142s versus baseline 187s (~24% faster); four-thread-only run `49634307905` build 174s.
- [x] ZIP artifact evidence compared locally across baseline, threaded and threaded+orjson snapshots (790 entries each). `candidate_inventory_summary.json` and `.md` byte-for-byte identical; cache `metrics` and `clusters` semantically identical; 785 complete, zero remaining. Summary JSON SHA-256 `981584d0e239f35a7e1135d10403e34f15d35cbfecd70c4c0aa8de71e9ef74ff`.
- [x] Optional `orjson` archive decoding and aggregate-only runtime setup; production/Hardened untouched.
- [ ] Future independent optimization: reusable ZIP downloads (64–170s variable network) and 59.6s prepare validation; not a prerequisite for summary aggregation acceptance.


### Persistent reusable ZIP bundle — pending acceptance (2026-12-16)
- Standalone testing only: workflow commit `bbff7caa`, bundle implementation `56f1abb3`, import fix `4abdd0d5`, full-catalog seed trigger `7ecd7538`.
- Restore prior bundle into existing result cache only after exact validated index size/SHA-256 match; individual fallback retained. Build ZIP_STORED bundle only with complete local registry digest coverage.
- Next: verify seed run and bundle artifact, trigger second all-candidate run, inspect restored count and timings, compare summary hashes with baseline. No production or Hardened changes; acceptance pending.

- 2026-12-16: User requested rollback of single/sharded bundle transport to per-candidate downloads. Workflow adb76d42, downloader 7dd8b5aa (retains shared rate-limit cooldown), inventory utilities 48e36974. Existing bundles retained as historical artifacts; no production change. CI verification pending.

- 2026-12-16: Consolidated raw manifest cache in standalone testing (3019ba81, 711a6984). Seed triggered at 22762918; subsequent full reuse benchmark and lifecycle equivalence pending. Result ZIP transport remains individual. No production change.


## 2026-12-17 — Semantic condition integration checkpoint
- Verified workflow #50020369827 SUCCESS (head e12926647d8a5d7a41f3d16ef36395ce87fbc8cd): focused Rust condition/Record-filter/CALL mapper unit suite and full Rust build passed; no pinned Python 998/998 condition parity was tested.
- Subsequent source-backed assignment semantics added at a727f6e65d7f8bfb91e20a25983f081b0b68fc54, wired into condition flow 34dc422f6df54e2f3636989dec4d349693123b39, assignment Option focused assertions f3cd827664c2008b3d01056742a8b0a823f8d6bd. These POST-RUN commits have NOT been CI-verified; do not conflate with #50020369827.
- Conditionally enriched CFG now resolves Field/Option data from source-backed Table metadata; assignment events and branch context annotate target/Option semantically. Condition explanation, lookup lineage, strict Python parity and eight canonical artifact equivalence remain OPEN.
- Next exact action: focused Rust compile/unit validation of latest head including assignment semantics, then independently compare Codeunit80 checkpoint all 998 condition_cache keys/results and 3104 local_analysis_cache values. Preserve fail-closed canonical preview, do not run 785 candidate/full rebuild or enable automatic production rebuild.


## 2026-12-17 — Rust semantic explanations continuation
- Workflow #50020912666, source commit 4e6696e395214e36982e7a3fcecfa4a9091a706c: Rust focused unit/build steps SUCCESS; verify terminal workflow conclusion separately. It covers prior Field/Option and assignment semantic integration, not later commits.
- Post-run-start diagnostic-only changes: `877d862cc00ca6960ba69d9b02b7c84eebf232fb` adds recursive normalized condition/expression explanations for IF/CASE with source-backed operands; `a3ed2621b5be96f89394fe895fbc841ae4188b06` adds tests for grounded Boolean/Option explanation. Not covered by #50020912666; full semantic parity not claimed.
- Core acceptance still OPEN: 998/998 condition_cache full key+value parity, 3104/3104 combined local_analysis_cache, 27 field canonical object, eight canonical outputs; no production promotion or 785-candidate rebuild.
- Next: focused compile/tests on latest head (one CI only when needed), then strict pinned Codeunit80 Python-vs-Rust condition and artifact parity, beginning with failed/missing condition nodes and detailed per-path differences. Do not treat unit success as canonical acceptance.


## 2026-12-17 — Condition explanation focused CI and pinned comparator diagnostics
- Focused workflow [#50021435846](https://github.com/ayabenz/nav2015-agent/actions/runs/50021435846) completed SUCCESS for `d8f0ead42924ede8a3074649ff36fef14af458ae`. Cargo focused semantic tests/build and Python comparator py_compile passed. No end-to-end Codeunit80 canonical equality was evaluated by this run.
- After workflow checkout (UNVERIFIED by CI): `e632103f6387fea72dab96e9fc78e6c8d3255c07` adds qualified and implicit SourceTable option member resolution with Rust unit assertions; `1925ce8e0e38c3689cd03ccf9575eb23e7c56cee` adds native condition preview vs pinned Python checkpoint diagnostics (common/missing/extra nodes, full JSON exact counts and bounded first differing paths) to `verify_native_codeunit80_contract.py`; `3b8bbe9f14a5f3cdb6b42b6803424a66428efbcb` prevents expensive duplicate parsing of the huge canonical checkpoint.
- Full condition cache acceptance still OPEN: native analyzed preview is `native_partial`, 998/998 Python SHA256 condition keys and exact results NOT verified, 3104/3104 combined cache NOT verified, 27 object fields and eight candidate canonical files NOT verified. A script with diagnostic capabilities does not itself prove equality. No 785 candidate batch or production rebuild triggered; production auto rebuild remains OFF.
- NEXT: inspect and correct Python/Rust Field/Option differences from pinned candidate comparison; run **one** targeted Codeunit80 condition diagnostics CI with actual source+depgraph and unchanged Python canonical artifact, not a full Hardened rebuild, after verifying fixture coverage and runtime flags. Do not rerun full suite. Strict acceptance remains fail-closed.


## 2026-12-17 — isolated pinned Codeunit80 condition evidence (run #50022358764)
- Previous focused condition unit/build #50021435846 SUCCESS at d8f0ead; post-run semantic Option and comparator commits were not covered.
- Implemented standalone native `canonical-condition-only` command in `canonical_filter_workload.rs` (`462834d`) and CLI (`518011d`) by reusing the pinned graph/source/Table snapshot; it additionally resolves real procedure provenance, native var_local/direct_binding/filter_local memoization, bounded transitive CALL/filter maps, and native condition analysis. It writes `Codeunit_80.condition-diagnostics.json` marked `canonical_equivalent=false`, NOT canonical checkpoint or candidate artifact.
- Added immutable Python condition comparator `scripts/workflows/verify_rust_codeunit80_condition_only.py` (`f67905c`): enforce pinned provenance; report exact full condition values, common/missing/unexpected nodes, per-field match counts and bounded first JSON differences; fail closed on zero native results and wrong Python expected 998 entries.
- Added dedicated one-shot workflow `.github/workflows/nav-rust-codeunit80-condition-focused.yml` (`9bf04fb`), triggered by `024b475cb40c1ca6323a2c8cab9f1063aa931319`; run [#50022358764](https://github.com/ayabenz/nav2015-agent/actions/runs/50022358764) was IN_PROGRESS when checkpointing, no CI or pinned exact parity claim yet. Do not start another workflow until outcome and avoid waiting >5 minutes per session.
- Next: inspect #50022358764 compile/build/logs; repair identified defect with focused changes, compare bounded pinned condition mismatch categories; do not promote until 998/998 exact and full 3104/3104 combined cache plus 27 object fields / 8 files; automatic production rebuild remains disabled.


## 2026-12-17 — Codeunit 80 condition workflow reuse optimization
- Prior isolated native condition run #50022358764 was **cancelled** after long `Generate native standalone condition diagnostics`; compile and pinned-input validation had succeeded, but it produced no condition parity report. Do not claim condition equivalence.
- Prior filter_local run #50016031262 **SUCCESS**, artifact ID 17097704340, name `rust-codeunit80-filter-local-50016031262`, independently verified 953/953 keys and values. Existing artifact contains `codeunit80-filter-local-parity.json` and `Codeunit_80.filter-local.partial-checkpoint.json` (not the original native summary).
- Optimization changes: `634ef819` adds fail-closed loading of prior filter data and phase instrumentation; `510fda0` adds optional `--reuse-filter-dir`; `8723ae0` avoids VAR/filter re-analysis when unchanged per-node effect input maps; `b13afb0` changes focused CI to download exact prior artifact; `c2ab391` corrects loader for the actual two-file artifact; `f650e89` retains exact Table coverage flag; `3eb6cd4` adds source/total duration. No production or normal Hardened behavior changed.
- Single optimized focused CI [#50024988095](https://github.com/ayabenz/nav2015-agent/actions/runs/50024988095) triggered by commit `5b1db1c931cf52813d7f902b59b88dde7345839f`, IN PROGRESS at last checkpoint. Observe its build, pinned artifact download, strict input provenance, Rust phase durations, and comparator, then fix only evidence-backed failure class. Avoid full pipeline/repeated workflows.
- Acceptance OPEN: 998/998 condition_cache, 3104/3104 local_analysis_cache, 27 canonical object fields and eight artifact exactness all unverified. Production automatic rebuild OFF.
- Next: inspect #50024988095 and log `NAV_CONDITION_PHASE ...` timings, compare old long-run step, diagnose highest remaining phase, preserve exact filter fingerprint and provenance checks.


## 2026-12-17 — Diagnostic condition workflow timeout root cause and focused optimization
- Workflow #50024988095 completed **cancelled** at `Generate native condition using verified filter cache` (09:53:36–10:03:57 UTC, ~621 s). Its logs provide trustworthy phase timings: `source_prepare_ms=39831`, `filter_local_ms=3340` with cache_reused=true, `procedure_prepare_ms=357097`, `compose_var_ms=28540`, `compose_filter_ms=97067`, and condition analysis still running at cancellation. Source ZIP, pinned dependency graph, Python candidate download/fingerprints and release Rust build had passed; no 998/998 parity report was produced. The major proven bottleneck is 357-second procedure preparation; extending timeout is not a solution.
- Implemented condition-only `summarize_for_conditions` / `analyze_for_conditions` that bypasses expensive legacy CFG, CALL-scopes, and lineage production while keeping the ordinary Hardened `analyze` unchanged (`48ad35a`). Wired the lightweight source projection into the isolated workload and added separate `shallow_procedure_ms`, `provenance_ms`, `var_seed_ms`, `direct_bindings_ms` subphase instrumentation (`577dd02`).
- Implemented `PreparedBindingSource` to normalize and parse NAV objects, resolve Record receiver declarations and scan qualified CALLs once, reusing data for multiple CALLEE edges (`26b2bf8`); `attach_direct_bindings` now caches per-object prepared evidence (`0426e9c`), and same/cross-object comparison asserts equality with legacy output (`b93923a`). Focused CI test selection updated (`3a76c4b`).
- Triggered **one** focused compile/contract workflow #50029819063 at commit `9535aa1fde90b7b02a1005c9999bc0e0c7e71208`; its result was pending at checkpoint. Do not run another full Codeunit80 condition workflow until it passes. No automatic production rebuild, no 785 candidate rebuild.
- Acceptance remains open: independently verify subphase speedup and strict 998 condition_cache keys/values, 3104 local_analysis_cache, 27 object fields, 8 canonical artifacts. Next: inspect #50029819063 CI result/log and fix compiler/test defects if needed; only then run bounded real-source Codeunit80 profiling and compare remaining phases.


## 2026-12-17 — Shared Rust release binary cache for focused CI
- Root cause: condition/filter/graph/canonical focused workflows each ran `dtolnay/rust-toolchain`, `Swatinem/rust-cache` and Cargo test/build even for identical Rust source. Existing rust-cache only reused compilation intermediates, not a ready executable with a full test receipt.
- Added `.github/actions/nav-rust-release-cache/action.yml` and `cache.py`: exact-source `actions/cache` restore/save with binary SHA-256 and per-file source fingerprints (Cargo.toml, Rust src, native pinned data, build.rs if present), platform, recorded Rust toolchain version and focused test success. **Cache HIT** verifies receipt and installs release binary without toolchain or Cargo; **MISS** installs Rust, runs the existing focused test selectors, builds release, seals receipt and caches it. Missing/corrupted cache fails closed; no unverified fallback reuse.
- Integrated shared cache into `nav-rust-codeunit80-condition-focused.yml`, `nav-rust-codeunit80-filter-local-focused.yml`, `nav-rust-codeunit80-canonical-contract.yml`, and `nav-rust-canonical-cache-focused.yml`. Scope is only these four focused workflows; production/Hardened native test suite remains unchanged to preserve separate acceptance.
- Triggered one focused cache bootstrap validation [#50031249350](https://github.com/ayabenz/nav2015-agent/actions/runs/50031249350) from commit `863e4fe7a6770e13cb9f58b7d4617363a57e0c5c`; result PENDING at checkpoint. A cold build is required once for a changed source fingerprint. Warm cache speedup and cross-workflow cache HIT are not verified until an actual future run reports a cache hit and skipped Rust/Cargo steps.
- Next: inspect #50031249350 job logs, fix cache/bootstrap issues if any, verify exact release cache save and cold Rust tests. On a later unchanged-source focused run, verify warm cache-hit and toolchain/compile skips. Do not run multiple long workflows in this session; Codeunit80 998/998 condition parity remains OPEN and production automatic rebuild OFF.


## 2026-12-17 — Shared Rust release cache cold/warm acceptance VERIFIED
- Workflow [#50031249350](https://github.com/ayabenz/nav2015-agent/actions/runs/50031249350) attempt 1 SUCCESS, job `154229275307`: exact source cache MISS, focused selected Rust tests and release binary build passed, manifest sealed with source SHA-256 `57a4da073eb20b8bda1259d26b7721d6c32bd8545ea02960da776e308cbf22dd` and executable SHA-256 `b289642b054043c2ab44f5adc24811009ae560c2c2bec0be639d73a0df6e64da`, GitHub Actions cache key `nav2015-rust-release-Linux-X64-stable-v2-4df8a80d718616e8edbc26f8a265e800fea9cd4b51a2495f228f1243b9d3c378` saved successfully. Cold job ~108 seconds.
- Re-ran only the same successful focused job, #50031249350 **attempt 2**, job `154230761096`: SUCCESS in ~9 seconds (10:28:30–10:28:39 UTC). Log explicitly reports cache HIT, verified source fingerprint/receipt/binary SHA-256, and `Cargo and rustup skipped`. This demonstrates ~12x speedup for unchanged-source focused bootstrap/job, not Rust condition analysis itself.
- Four focused workflows reuse this same cache action; no new Rust install/test/build for unchanged fingerprint. Changes to Rust source, Cargo manifest, native pinned data, architecture invalidate key and trigger tests/build. Hardened full-suite pipeline unchanged intentionally; its separate regression acceptance has not been weakened.
- Remaining independent work: Codeunit80 998/998 exact `condition_cache`, 3104/3104 local cache, 27 canonical fields and eight artifacts. No condition end-to-end regeneration or production deployment performed in this cache-optimization stage. Production automatic rebuild remains OFF.
- Next: run exactly one optimized condition-only Codeunit80 performance/parity workflow when continuing canonical migration, reuse cached Rust binary and pinned 953/953 filter evidence, then investigate remaining `compose_filter`/condition-analysis bottleneck; keep fingerprint checks strict.


## 2026-12-17 — Reusable immutable condition generation checkpoint (focused validation)
- Prior real pinned Codeunit80 workflow #50032235162 completed SUCCESS, 998 common condition nodes and **0/998 exact full condition values** (still `native_partial`, no canonical acceptance). Measured total native workload 356333 ms; shallow procedure 711 ms, provenance 1756 ms, var seed 18758 ms, direct bindings 11272 ms, compose VAR 22140 ms, compose filter 75036 ms, condition analysis 188679 ms. Its original uploaded artifact #17103714666 contained only summary/parity, NOT raw `Codeunit_80.condition-diagnostics.json`, so old run cannot act as a complete reusable generation snapshot.
- Added `scripts/workflows/nav_rust_condition_checkpoint.py` (`52064ef`) to seal and independently verify entire generation evidence, including raw condition diagnostic, summary and partial checkpoint, exact binary SHA256, Datascrip source+original ZIP and depgraph SHA256, 953/953 verified filter artifact receipt/digest, pinned semantic fingerprint, fixed traversal policy, noncanonical status and per-output SHA256. Fail closed on any mismatch or overwrite.
- Updated `.github/workflows/nav-rust-codeunit80-condition-focused.yml` (`a319ed9`, `81f9b07`) to try exact GitHub Actions cache first; validate checkpoint on HIT and skip all native generate; on MISS run generate, seal, **save immutable cache BEFORE comparator**, upload an independent raw generation artifact (30-day retention), then compare. Downstream comparator/upload failure cannot lose a successfully saved generation. Keys include source+manifest+native data, source archives, verifier version, pinned depgraph/policy and filter artifact ID; no prefix fallback. Fresh source/inputs rebuild; production unaffected.
- Added focused synthetic recovery/tamper test (`f221d36`), wired only into quick cached Rust unit CI (`131c4dc`); single focused run [#50033811841](https://github.com/ayabenz/nav2015-agent/actions/runs/50033811841) completed SUCCESS at `4cc2cbdaff2d1a45d900f5d1faef1968d62e405d`. Tests proved seal->reuse, comparison failure independence, changed source and tampered diagnostic refusal. Rust shared binary cache HIT and compilation skipped.
- **Acceptance distinction:** checkpoint mechanism unit/test verified; complete real Codeunit80 checkpoint cache-save and subsequent HIT have NOT yet been exercised. Do not claim reuse from original #50032235162 because it did not publish raw diagnostics. Next exact action: on a subsequent SINGLE real condition-only run seed the new cache; on another same-source rerun verify `cache-hit=true`, `Generate ...` skipped, Python comparator still reruns. Do not rerun 785 candidates or full Hardened. Full 998/998 condition parity, 3104 local cache, 27 fields and eight canonical outputs remain OPEN. Automatic production rebuild OFF.


## 2026-12-17 — Rust canonical migration: first real immutable condition checkpoint seeding
- Real standalone Codeunit80 comparison run #50032235162 previously SUCCESS (native wall 356333ms) with 998/998 common procedure nodes; 0/998 full JSON exact because native preview includes intentional noncanonical-only metadata, while domain comparisons showed 866/998 `nodes`, 990/998 `assignment_flow_analysis`, 998/998 `record_filter_analysis`, and 998/998 matches for reported `semantic_resolution`, CALL/filter effect count fields. Core semantic and canonical key/value parity remain unverified: preview status not accepted.
- Modified `verify_rust_codeunit80_condition_only.py` in `9d96977` to separate diagnostic metadata differences from exact core condition domains and report independent `exact_core_analysis_nodes`; `f304c18` improves bounded logging of first structural/assignment mismatches for later targeted fixes.
- Triggered ONE real condition-only generation workflow [#50034280765](https://github.com/ayabenz/nav2015-agent/actions/runs/50034280765), request SHA `ff160490d66b34c68ce08819adc595a4c8190cbe`, to create first immutable, SHA-bound native diagnostic cache before Python comparison. At checkpoint job IN PROGRESS at native generation; binary cache and pinned source/filter/policy checks passed. Current run was triggered BEFORE `f304c18`, so detailed log enhancement does not apply to its checked-out comparator.
- The 953/953 `filter_local` parity is accepted; Codeunit80 condition remains 0/998 full value exact, 998 keys common. Next after #50034280765: check `Save completed condition generation independently of comparison outcome` and upload `rust-codeunit80-native-condition-generation-*`; compare core_exact and field differences; if new cache exists, next focused comparator run should SKIP expensive generation, but do not run multiple workflows in this session. Production rebuild OFF, no full Hardened or 785-candidate work.

## 2026-12-16 — Full-Rust migration: native Record semantics + condition AST, canonical acceptance NOT met
- User requested complete full-Rust Hardened without Python; no Python fallback is used in the experimental native-only executable. Existing canonical Hardened workflow remains unmodified and production rebuild remains disabled.
- Native typed Record/SETFILTER/SETRANGE/FIND analyzer added in `native/nav_intel_rs/src/record_semantics.rs`, wired to 785 candidate output in `native/nav_intel_rs/src/hardened.rs`. Verified [49850852452](https://github.com/ayabenz/nav2015-agent/actions/runs/49850852452) **SUCCESS**: 22 Rust tests, full 785 outputs and SHA256 verified, wall 0.76s, RSS 79,228 KB. Artifact 17023899187 digest SHA256 `73110b67fd920ee6290cecb7b04766a1c48ad0fdbfb180d995294a2908929a0c`.
- Downloaded all 785 candidate JSONs: record semantics present in **778/785**; 7 marked unavailable due to conflicting Record variable declarations scoped to different procedures; among analyzed candidates 18,823 syntactically typed receiver calls, 6,598 unresolved, 7,321 filter events and 984 lookups. These do NOT yet establish path-sensitive semantics or complete resolution. Fixed quoted C/AL field identifiers with embedded periods in `2b63db91`.
- Added `native/nav_intel_rs/src/condition_ast.rs` (original commit `02da9dbb`), a standalone Rust AST normalizer for NOT, OR/AND precedence, comparisons and opaque unsupported operands; wired per-candidate conditions in `47549e49`, added IN-list values in `bb82da1d`. Rust-only workflow [49851609378](https://github.com/ayabenz/nav2015-agent/actions/runs/49851609378) pending at checkpoint; standalone focused Rust CI [49851609482](https://github.com/ayabenz/nav2015-agent/actions/runs/49851609482) running. Earlier intermediate runs may be cancelled by workflow concurrency. Do not claim latest AST parity without verified log evidence.
- **Remaining blocking work**: procedure-scoped symbol tables (7 ambiguous candidates), typed receiver resolution through CALL graph, interprocedural VAR effects, conditional branch/path-sensitive Record filters, provenance and field lineage, complete control-flow/entrypoint trace and all canonical artifact/checkpoint schemas. Only after full cross-backend 785-candidate semantic parity can this replace Python Hardened and be benchmarked against full Python (709s). Current ~0.76s native-only speed is for incomplete work and not a fair comparison.
- **Next precise action**: inspect 49851609378 and 49851609482 logs/results; if failed fix Rust compiler or AST edge cases, focused Codeunit 80 parity vs Python normalization; then implement per-procedure scoping and VAR propagation. Keep native workflow noncanonical and production unchanged. Do not wait >5 minutes on CI in a single session as user requested.

## 2026-12-16 — Native typed Record filters integrated; acceptance still blocked on canonical semantics
- Added Rust-only `native/nav_intel_rs/src/record_semantics.rs`: syntactic typed Record-variable declaration parsing, receiver/Table ID matching, SETRANGE/SETFILTER/RESET source-order filters, and FIND/FINDFIRST/FINDLAST/FINDSET lookup snapshots. Conservative unknowns/branch ambiguity; no Python/PyO3 fallback. Wired per-candidate evidence in `native/nav_intel_rs/src/hardened.rs`, maintaining `canonical_equivalent=false` and `complete_hardened_analysis=false`.
- Test run [49850852452](https://github.com/ayabenz/nav2015-agent/actions/runs/49850852452) **SUCCESS**, 22 Rust tests PASS, 785 candidate artifact SHA256 verification PASS, Rust candidate workload 0.76s, RSS 79,228KB; artifact `nav-full-rust-native-only-49850852452`, ID `17023899187`, ZIP SHA256 `73110b67fd920ee6290cecb7b04766a1c48ad0fdbfb180d995294a2908929a0c`.
- Downloaded/parsing native result ZIP evidence: 778/785 candidates have nonempty `record_analysis`; 7 flagged ambiguous declared Record variable types without guessing. Among analyzed candidates: **18,823** receiver calls syntactically typed as a Record variable, **6,598** unresolved receiver calls in syntactic argument scan, **7,321** SETRANGE/SETFILTER/RESET source-order events and **984** lookup events. Ambiguous record scopes: `newitemchargeassgnt` (2), `salesinvheader`, `rec`, `salesinvoiceheader`, `tkpczone`, `analysisview`.
- Separate standalone Rust migration CI 49850852403 **FAILED at immutable dependency graph artifact restore** (external GitHub artifact/API issue, Rust code and Codeunit 80 condition AST step already passed). Main full-Rust native-only workflow 49850852452 passed. No production changes.
- Acceptance **NOT MET**: branch-sensitive state, per-procedure scoping, typed CALL propagation, VAR effects, canonical filters/lineage, 11 global outputs and per-candidate canonical JSON/checkpoint/parity remain. Previous Python baseline 49839514020 709s is NOT directly comparable to 0.76s native-only partial engine. Next: implement per-procedure scope, cross-procedure VAR binding and path sensitive conditions in Rust; test exact Codeunit 80 output parity against Python; only then full 785 semantic equivalence and full Hardened benchmark. Do not promote.

## 2026-12-16 — Rust-only Hardened native workload SHA256 gate CI verified
- Latest [NAV Hardened Full Rust - Native Only Testing #49847704273](https://github.com/ayabenz/nav2015-agent/actions/runs/49847704273) **SUCCESS** at native verifier commit `9880f530ec6a6bcceb86f89b440731064185df38`.
- **19/19 Rust unit tests PASS**, native-only 785 candidate workload wall **1.06s**, RSS 79,276KB, 37,515 CALL receivers, 18,367 IF conditions; `nav-intel-rs verify-native` **passed 785/785 SHA256 and object identities**. Artifact `nav-full-rust-native-only-49847704273`, ID `17023921567`, digest `sha256:5d90b5ef9dc26599d863775369db73f62ce531ccc457fd4160ef961763033338`.
- This remains intentionally **noncanonical** (`canonical_equivalent=false`, `complete_hardened_analysis=false`) due to missing full semantic CALL effects/record filters/lineage. Not comparable to full Python runtime or valid for production; existing Hardened remains unchanged.

## 2026-12-16 — Native-only Rust workflow SUCCESS, 785 outputs checksum-verified; canonical parity incomplete
- Created separate `.github/workflows/nav-hardened-full-rust.yml` with **zero Python/PyO3 calls** during candidate execution. Source is immutable Datascrip ZIP; static immutable 785 candidate ID list in `native/nav_intel_rs/data/pinned_785_candidates.txt` derived from 49834099954 canonical Global Analysis output, avoiding GitHub artifact rate limit.
- CI run [49846870639](https://github.com/ayabenz/nav2015-agent/actions/runs/49846870639) **SUCCESS** at `5c2d990a`: 19 Rust unit tests passed, 785 candidate JSON written, native workload wall **0.92s**, max RSS **79,252KB**, 37,515 receiver CALLs, 26,290 CALLs with argument lists, 18,367 scanned IF conditions. Artifact ID `17022911768` (333,846 bytes), digest `sha256:aac28534e81de6236f809f34424dffc570a0861604fe51853cd44ad747902090`.
- Independently downloaded ZIP and SHA256-verified **785/785** candidate JSON against manifest; 0 mismatches. Manifest source SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`; pinned input SHA256 `b540906f69ad2d6bbc8c1dddc37a892f0116f5fb9bf6bdb7400602c5fd8cf805`.
- **NOT EQUIVALENT:** 37,515 receiver bindings unresolved and 18,367/18,367 conditions unknown in this prototype; no canonical VAR mutation, filters, condition lineage, artifact/checkpoint schemas. Manifest correctly says `canonical_equivalent=false`, `complete_hardened_analysis=false`. **0.92s cannot be compared to 709s full Python Hardened**.
- Added native SHA256/identity verifier command `nav-intel-rs verify-native OUTPUT --expect-candidates 785` with tamper detection, and wired to workflow. Latest verification workflow [49847704273](https://github.com/ayabenz/nav2015-agent/actions/runs/49847704273) at commit `9880f530` pending at checkpoint. Do not make this experimental native engine production or auto-build default until semantics and full parity implemented.
- Next coding work: Rust typed receiver/symbol binding; VAR effects propagation, record filters/lineage, condition AST/resolution, complete entrypoint tracing, checkpoint/candidate artifact compatibility; then matching fingerprint and 785 full parity against Python. Existing Hardened unchanged.

## 2026-12-16 — Full-Rust native-only benchmark unblocked from Actions API rate limit
- Built new workflow `.github/workflows/nav-hardened-full-rust.yml` and Rust-only binary `nav-intel-rs hardened-native` (Rust source ZIP input processing, CALL argument scans, conservative condition evaluation, 785 SHA256-attested native candidate outputs; no Python/PyO3 execution). This is **NOT** canonical Hardened feature parity; manifest intentionally sets `canonical_equivalent=false`, `complete_hardened_analysis=false`.
- Initial CI 49846028209 reached native tests (18 passed) and release build, then failed **403 GitHub installation API rate limit** while downloading 785 candidate catalog artifact. This is an external GitHub rate blocker, not a Rust engine failure.
- To eliminate cross-run API dependency, committed **785 exact verified candidate identities** from immutable Global Analysis run 49834099954 into `native/nav_intel_rs/data/pinned_785_candidates.txt`, commit `101f9a4d`, preserving source catalog SHA256 `0ee1789dcd949c5f90cdce704dd8d47b3bed26e6259c146f5bebb4638ac300f1` in file provenance comment. Rust parser supports this pinned input with strict object identity/duplicate checks (`bd61ee4c`). Changed workflow to use pinned local data (`5c2d990a`).
- CI pending/current: `49846870639` is the latest full-Rust native workflow run at commit `5c2d990a5eee408dcbf01c8b06c3b48fa7306c5e`, queued behind prior in-progress native-only `49846786244` at checkpoint. Earlier run was built before local-input workflow update. Next step: inspect **49846870639**; validate native output SHA256 manifest and runtime, fix Rust parser errors if any, and only then benchmark against Python (not directly equivalent until semantic phases ported). Do not run production Hardened or enable automatic production rebuild.

## 2026-12-16 — Standalone native-only Rust Hardened workload (experimental, not canonical)
- User requested separate Hardened workflow executing **full Rust instead of Python/Rust hybrid**. Added `.github/workflows/nav-hardened-full-rust.yml`, native CLI `nav-intel-rs hardened-native SOURCE CATALOG --expect-candidates 785 --output DIR`, and `native/nav_intel_rs/src/hardened.rs`.
- Code path performs native Rust-only source ZIP read, immutable 785 input-candidate validation, receiver and argument scanning, conservative boolean condition evaluation, per-candidate JSON and SHA-256-attested manifest emission; **no Python process, pip or PyO3 in this workflow**. Uses verified *existing* canonical testing candidate catalog artifact as **read-only input**; does not independently regenerate the candidate selection.
- Production/canonical boundary: generated JSON explicitly has `canonical_equivalent=false`, `complete_hardened_analysis=false` and `rust_only_execution=true`. The Rust crate has NOT migrated typed CALL receiver binding, complete VAR effect/record filter propagation, condition lineage, checkpoint compatibility and canonical output schemas. This workflow must not replace production Hardened, and its duration is not yet directly comparable to canonical full tracing.
- Initial Rust CI compile failure private `NativeManifest` fields / missing `return` in CLI. Fixed in commits `d329559f`, `7f54583b`. New native-only CI run [49846223223](https://github.com/ayabenz/nav2015-agent/actions/runs/49846223223) started at commit `427352a0` (pending at checkpoint). Existing workflow remains unmodified. Exact next action: inspect run step and artifact, diagnose, then implement missing semantic phases in Rust before full canonical output/parity acceptance.

## 2026-12-16 — Active full parity retry, five-minute workflow wait limit
- Resume run 49844533321: NAV Rust CALL and Condition Full Candidate Artifact Parity; trigger commit `510729c6edbb96e30daedcc0e2e7f061f4ed35ad` on `optimize-candidate-pipeline`. The user explicitly requests **end the chat rather than waiting >5 minutes for a workflow**; do not claim background execution.
- Baseline producers Rust 49835554106, Python 49839514020 both completed SUCCESS with 785 candidate artifact pairs. Full parity script `scripts/workflows/verify_all_native_candidate_parity.py`, workflow `.github/workflows/nav-rust-all-candidate-parity.yml` uses 32×25 comparisons, per-artifact digest validation, final 785 gate.
- Two recovered failure classes: 401 artifact redirect in 49842278910; signed blob redirect fixed in 49843141112. Second run found differences restricted to `candidate_metadata.json`; one examined Codeunit 103 pair showed only backend-specific `execution_fingerprint` differing. Fixed with narrow exclusion in commit `d9254e62`, preserving strict analysis/semantic/global/source fingerprints. Verified sample metadata equality locally.
- **Exact next action:** check 49844533321 jobs and downloaded per-batch artifacts, validate 32/32 and 785/785 finalizer; if failed inspect detailed differences. If CI still running at the session limit, end with links and exact status. Do not switch Hardened default or production while parity unverified.

## 2026-12-16 — Full baseline Python and native 785 parity comparison
- Native 785-candidate workflow 49835554106 completed SUCCESS: 32/32 worker shards successful, 785 unique result artifacts, 785 unique manifest artifacts, no unmatched pairs, 1613/1613 valid SHA256 digests, successful aggregate/finalizer; generation artifact ID 17018951331.
- At current snapshot full-rebuild **Python reference run 49839514020** started from commit `06e85a675ee073ddc56f5b4dc666d964a1cef0b9` with `[all-candidates] [full-rebuild]`, no Rust backends; active tracing. No production changes.
- Created `scripts/workflows/verify_all_native_candidate_parity.py` and `.github/workflows/nav-rust-all-candidate-parity.yml`: 32 sharded batch comparisons of decoded substantive file content, digest-attested downloaded ZIPs, strict 785-unique finalizer, only documented runtime exclusions. Requires explicit parity request after baseline completes.
- First premature parity run 49839769677 failed expected producer status validation because Python run was still in progress; resolved trigger gating in `d50f89cf`. **Exact next action:** inspect 49839514020 final jobs, 785 results/manifest digests; then commit `.github/native-all-candidate-parity-request.txt` to trigger full comparison; diagnose any differences; only then consider Rust default in Hardened. Preserve opt-in, production disabled meanwhile.

## 2026-12-16 — Native CALL effects + condition analysis full-scale testing acceptance checkpoint
- Focused condition AST parity [49833579697](https://github.com/ayabenz/nav2015-agent/actions/runs/49833579697) **SUCCESS**: 204 Codeunit 80 expressions, zero Python/Rust AST differences, Rust unit tests 16/16 passed.
- Fresh immutable Global Analysis [49834099954](https://github.com/ayabenz/nav2015-agent/actions/runs/49834099954) **SUCCESS**: 11/11 semantic outputs match expected baseline with documented runtime-field exclusions; fingerprint `8055423aee3ea48539c3ea2639f7d35a432bb9e3eb9ce3f08f8b5f32b9379e29`.
- End-to-end Codeunit 80 [49834394793](https://github.com/ayabenz/nav2015-agent/actions/runs/49834394793) **SUCCESS**; strict substantive artifact parity [49835250443](https://github.com/ayabenz/nav2015-agent/actions/runs/49835250443) **SUCCESS** against Python run 49819018439: 7/7 substantive files equivalent, one runtime-only `debug_metadata.json` excluded, zero substantive differences. Candidate time 55.80s native vs 65.29s baseline (observational comparison).
- **785 candidate scale test [49835554106](https://github.com/ayabenz/nav2015-agent/actions/runs/49835554106) SUCCESS** at commit `74a47eb17030540581f7d93673c1e2f6acfa91bc`: 38 jobs (36 success, 2 expected skipped); all **32 worker shards** successful; 785 unique `candidate-result-*` and 785 unique `candidate-manifest-*` published, zero unmatched pairs; 32 diagnostics; 1613 artifacts, all digest-attested SHA256 and unexpired. Aggregate and finalizer both successful. Aggregate log: `[generation] Published 785 cached manifest records; current-run=785; registry=785`. Immutable consolidated manifest generation artifact ID `17018951331` digest `sha256:ce747634243c77e3203cdfd088b4895027aac6432eed72b408610974a9ea183c`; aggregate snapshot artifact ID `17017409414` digest `sha256:53ab9dceeb8da8d11b87c35c3bf5d57849d2c99d5c48e875d25b58d02f9020e4`.
- Verified worker log explicitly contains `NAV_CALL_EFFECTS_BACKEND: rust` and `NAV_CONDITION_ANALYSIS_BACKEND: rust` (shard 5), so scale test actually exercises both native backends. Some incomplete source-procedure evidence remains explicitly unresolved as in source analyzer; not evidence of an executed mutation.
- **Acceptance verdict:** Codeunit 80 output parity and full 785-native execution/manifest coverage **VERIFIED**. Strict *per-candidate* substantive parity for all 785 vs prior Python reference **NOT VERIFIED**; Rust condition *normalization* migrated, whereas semantic table/field resolution remains Python. Hardened `native_analysis_backends` stays **opt-in, default false**; no production promotion or automatic rebuild. The user must not be told full semantic migration/production acceptance is complete.
- **Next acceptance gate:** build/run fingerprint-compatible all-candidate Python reference and compare substantive output per candidate, then safely set Hardened native default on the verified testing snapshot; retain production rebuild off until deployment authentication/authorization and Stage 15 gate pass.

## 2026-12-16 — Native CALL/condition Codeunit 80 parity complete, full 785 acceptance started
- Branch optimize-candidate-pipeline; latest verification: 49833579697 (204 Rust/Python condition AST match), 49834099954 (fresh Global Analysis exact 8055423a fingerprint), 49834394793 (Codeunit 80 native candidate success), 49835250443 (Python vs Rust content equivalence success).
- Result content 7 substantive files equal; one debug metadata excluded; report artifact 17017159195. Candidate runtime 55.80s native vs 65.29s Python baseline, phase call effects 14.5 vs 15.1s, condition 13.78 vs 15.97s (not isolated causality).
- Full 785 native candidate workflow 49835554106 now running on optimize-candidate-pipeline, commit 74a47eb17030540581f7d93673c1e2f6acfa91bc; trigger [all-candidates] [rust-call-effects]. Follow prepare, bootstrap, worker shards and aggregation; verify 785 coverage, manifests and safety gates.
- Hardened workflow native_analysis_backends remains opt-in/off by default until full acceptance. Production unchanged; no deployment authorization inferred.

## 2026-12-16 — Rust migration exact continuation checkpoint
- Active branch: `optimize-candidate-pipeline`; Rust condition normalizer in `native/nav_entrypoint_scan/src/condition_normalizer.rs`, Python adapter `src/nav_ai/analysis/condition_expression.py`. CALL effects already use `native/nav_call_effects` via `src/nav_ai/analysis/rust_call_effects.py`.
- Hardened opt-in flag `native_analysis_backends` wired to wheel bootstrap and worker variables; safe Python default until candidate parity is certified.
- Verified CI: 49833579697 **SUCCESS** (204 condition ASTs equal, source/catalog/graph checks passed); fresh testing Global Analysis 49834099954 **SUCCESS** with correct fingerprint `8055423aee3ea48539c3ea2639f7d35a432bb9e3eb9ce3f08f8b5f32b9379e29` and artifact ID 17016469329.
- Current candidate CI: [49834394793](https://github.com/ayabenz/nav2015-agent/actions/runs/49834394793), prepare passed, bootstrap underway at checkpoint. Prior 49833893128 failed missing provenance; reuse-only 49834037739 intentionally rejected changed analyzer inputs.
- Exact next action: inspect run 49834394793 jobs/logs/artifacts; fix bootstrap/trace if needed; compare Python baseline Codeunit 80 artifact run 49819018439 vs new Rust candidate; do not declare integration complete until equivalence is documented. No production changes.


## 2026-12-16 — Hardened Testing bootstrap instrumentation recovery
- Failed candidate standalone run 49815815188: bootstrap `Apply tracing instrumentation once in bootstrap` failed because old 16-space BFS anchor was moved under Rust/Python backend switch to 12-space indentation. Failure also reproduced in 49817797338.
- Fixed `scripts/apply_trace_instrumentation.py` anchor and generated code indentation: commits `124a7864`, `541d4f08`.
- Targeted rerun triggered by `.github/candidate-testing-request.txt` commit `2fdd23ba`, [run 49819018439](https://github.com/ayabenz/nav2015-agent/actions/runs/49819018439). Status at checkpoint: prepare in progress, no acceptance yet. Must inspect bootstrap, worker, aggregate, artifact and parity before marking successful.
- Production auto rebuild remains disabled. No claim of full Hardened acceptance.

## 2026-12-16 — Hardened Testing Codeunit 80 rerun after Rust traversal
- Previous standalone hardened-testing run [49815815188](https://github.com/ayabenz/nav2015-agent/actions/runs/49815815188) FAILED in bootstrap instrumentation: `Instrumentation anchor mismatch (0)` after Python BFS was nested below Rust/Python backend switch.
- Fixed instrumentation anchor and nested log line indentation in commits `3647adf6`, `28743e92`, no production changes.
- New Codeunit 80-focused test run [49817797338](https://github.com/ayabenz/nav2015-agent/actions/runs/49817797338) triggered by request-file commit `0c4be1c26b028b03fbb8a4e8d75f2c7df0392053`; status PENDING because earlier branch run [49817585075](https://github.com/ayabenz/nav2015-agent/actions/runs/49817585075) was IN_PROGRESS (prepare and bootstrap success, 1 candidate tracing). Concurrency cancel-in-progress=false. No result or artifact equality claimed until jobs and manifests verified.
- Next: inspect 49817585075 completion, then 49817797338 prepare/bootstrap/worker/aggregate, errors, candidate SHA and provenance. Production automatic rebuild disabled.

## 2026-12-16 — Hardened candidate C/AL tokenizer Rust integration verified in focused CI
- New module in actual candidate tracing: `src/nav_ai/analysis/control_flow.py` now supports `NAV_CONTROL_FLOW_TOKENIZER=rust` backed by `_nav_entrypoint_scan.tokenize_cal_ascii` in `native/nav_entrypoint_scan/src/lib.rs`. Non-ASCII C/AL input uses canonical Python fallback, Python remains default when opt-in unset. This is a real control-flow/record-filter tokenizer in `source_discovery.trace_call_graph`, unlike the separate Global Analysis receiver-call scanner.
- Hardened and standalone candidate testing worker `Trace candidates in parallel within this shard` steps explicitly opt in to Rust; standalone cached native wheel is already built and distributed by shared bootstrap. Integration commit `92e95f8b037ff5db4f1a7a98a783148ad0bb08f7`.
- Initial focused [49812234092](https://github.com/ayabenz/nav2015-agent/actions/runs/49812234092) FAILURE: Rust regex character class unsupported, causing panic. Corrected in `3897767d1dbe45d3ff42a3eb7e41bc54f8147079`. Recovery focused run 49812511819 SUCCESS: 15 regression tests, source parity and ABBA.
- Final focused integration [49812880502](https://github.com/ayabenz/nav2015-agent/actions/runs/49812880502) **SUCCESS**: 19 focused tests for control-flow, record filters, and source_discovery; asserted both worker workflows activate the env var; full original Codeunit 80 390,766 bytes, **11,962 token outputs identical** across Python/Rust including offsets and lines; Unicode Python fallback and example control-flow/record-filter outputs PASS.
- Same-runner in-process 3x Python–Rust–Rust–Python, 6 samples/backend: Python mean **330.4636ms**, Rust mean **17.1041ms** (**19.32x tokenizer speedup**, ratio 0.0518); no startup or ZIP extraction included. Exact output digest `1cfa848ee26afac1dd50b4ecf2fec21c20c346e0601c89382c0e5c6c93c6eada`. Artifact ID **17006669048**, SHA256 `6c7621249f54545f0e350d8af067623229e13e3e720a78d4fd588a3388a31fb5`.
- Scope: isolated module plus focused regression and workflow wiring. **Full Hardened job, full candidate integration/rebuild, immutable artifact equality, global fingerprint lifecycle and production promotion not run/verified.** No production branch change; preserve authenticated staging and Stage 15 production gate. Remaining next action: perform Codeunit 80 end-to-end candidate-only testing using accepted matching immutable global artifacts, verify candidate output equivalence; if unavailable, investigate exact provenance instead of triggering unauthorized full rebuild.

## 2026-12-16 — Hardened Rust runtime smoke VERIFIED
- Branch `optimize-candidate-pipeline`; runtime integration commit `c500698b00773a13fc4799513bf04c841cb10ebf`; smoke workflow commit `a1807be69eaa52b7c3f109e08acd9db9894f215a`.
- [GitHub Actions 49807089309](https://github.com/ayabenz/nav2015-agent/actions/runs/49807089309) SUCCESS: `bootstrap` and `worker-restore` both PASS. Shared cached Python/native-wheel runtime packaged in bootstrap and verified in separate worker.
- Artifact ID `17004274056`, SHA256 `c5218669d135e4a90a6d067e4f28d313915ab5859df3697b6114975e9e6ec10c`.
- This validates scanner availability and parity within Hardened runtime packaging, NOT actual candidate tracing speedup or full Hardened acceptance. Rust receiver scan is consumed in Global Analysis `entrypoint_extended`; candidate-only tracing consumes immutable Global Analysis artifacts. No production promotion or full Hardened rebuild.
- Next: verify full Hardened runtime behavior only when required; benchmark relevant Global Analysis/entrypoint phase if measuring speedup. Preserve Python fallback and provenance.

## 2026-12-16 — Receiver CALL scanner Python vs standalone Rust ABBA verified (one additional module)
- **GitHub Actions [49806161962](https://github.com/ayabenz/nav2015-agent/actions/runs/49806161962) SUCCESS** on commit `7fadce7f4279489c4e27dd70ffeea99b60eb299a`, focused workflow `NAV Rust Receiver CALL Scanner ABBA` (`.github/workflows/nav-rust-receiver-abba.yml`). Existing standalone Rust source scanner `native/nav_intel_rs/src/scanner.rs` was tested, not enabled in production.
- Source: original Datascrip ZIP extracted only once before timed runs to one genuine Codeunit 80 TXT block of **390,766 bytes**. Detected **1,317 receiver CALL sites**. Strict output parity `true` for every 12 runs, output SHA-256 `d22b66e0a54eb7623e01a76dd6bba064f8f19cdd2f8c8b8d56c632d9a7621b20`.
- Same Ubuntu GitHub runner, 3x Python–Rust–Rust–Python, 6 subprocess samples per backend. Python mean wall **78.6877ms**, Rust **5.7175ms**, **13.76x faster** (Rust/Python 0.0727). Python median RSS **12,370KB** vs Rust **5,496KB**, **55.6% less**. CPU time Rust recorded 0.0ms because /usr/bin/time CPU accounting uses centiseconds for very short invocations; **do not claim zero Rust CPU** or a meaningful CPU-speedup ratio.
- Comparison includes subprocess startup, TXT read, regex CALL scanner, byte offset, and JSON write. Canonical Python reference calculates byte offsets with repeated `text[:m.start()].encode('utf-8')` (potential O(n²)); speedup not attributable solely to regex and not extrapolatable to full candidate analysis. It excludes ZIP extraction, graph, CALL effects and tracing.
- Artifact `nav-rust-receiver-abba-49806161962`, ID **17001894369**, digest `sha256:9b43388eb1af75be5034c974ea6b9638b810af761607568840735bedcb0893d5`.
- Next optional focused improvement: compare against linear-time Python byte offset mapping, separate pure scanning from process startup and I/O before deciding whether native scanner genuinely wins. No Hardened or full regression was triggered. Production remains Python.


## 2026-12-16 — Isolated Codeunit 80 Rust/Python CALL graph ABBA VERIFIED
- Focused workflow [49802895453](https://github.com/ayabenz/nav2015-agent/actions/runs/49802895453) SUCCESS, same ubuntu-24.04 runner, immutable depgraph artifact from 49434873295; no Global Analysis or Hardened rebuild.
- Strict semantic JSON parity for 479 nodes/610 CALL edges, depth 3, max 5000. All 12 Python/Rust runs identical SHA256 `31166cc15d12918d3adaead9534e67a085c93caa7b47390aecdf9d5a1d175764`.
- 3 x Python-Rust-Rust-Python, 6 invocations each (cold subprocess with SQLite open, BFS, JSON serialization and file write). Wall mean Python 68.1106ms, Rust 34.3188ms (**Rust 1.9845x faster**, Rust/Python ratio 0.5039). CPU mean Python 56.6667ms, Rust 25.0000ms; native CPU 2.27x more efficient. Median RSS Python 21,348KB vs Rust 12,662KB (~40.7% lower).
- Output artifact `nav-rust-graph-abba-49802895453`, ID **17001866824**, outer digest `sha256:d49f5608e54e7c44252687caed2e2d02b40edd1c539224b0c39e46ede05746ab`.
- Relevant code: `native/nav_intel_rs/src/graph.rs`; `scripts/workflows/profile_rust_graph_abba.py`; `.github/workflows/nav-rust-graph-abba.yml`.
- **Scope strictly limited to one module**: read-only CALL graph loader + bounded traversal. Does not establish full interprocedural, condition, candidate, or Hardened performance; user requested one script experiment. Python remains canonical production; no further Rust porting triggered by this benchmark.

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

## 2026-12-16 — Same-runner ABBA Global Analysis worker benchmark: VERIFIED
- GitHub Actions run [49719295174](https://github.com/ayabenz/nav2015-agent/actions/runs/49719295174): SUCCESS; four full fresh analyses on the same runner, sequence 6/8/8/6, all 11 canonical outputs semantically equivalent after separately verifying execution metadata and JSON formatting.
- Worker stage seconds: 6 workers 17.1,16.8 (mean 16.95); 8 workers 16.8,17.0 (mean 16.90). Inventory seconds: 6 workers 25.0,24.7 (mean 24.85); 8 workers 24.7,25.0 (mean 24.85).
- Decision: retain default six workers; eight-worker gain is negligible and no end-to-end gain observed. No production rebuild or deployment authorized. Focused testing workflow remains isolated.
- Next: continue profiling entrypoint discovery and candidate catalog only if a new performance objective warrants it; do not infer 8-worker superiority from 0.05s difference.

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

## 2026-12-16 — Latest generation selection recovery
- Run 49693215644 SUCCESS (785 reused/0 pending, zero-work fast path true, worker/bootstrap/aggregate skipped), BUT Prepare restored older generation artifact 16950771686 (1576 manifest records) rather than newly published 16950064072 (1579 records plus dependency_metadata). It downloaded 3 newer manifest artifacts; therefore the newest generation restore claim failed despite 785/785 reuse. Root cause: GitHub Actions artifact collection ordering is not chronological by artifact ID; older ID 16950771686 has created_at=01:15:48Z while newer 16950064072 has created_at=01:27:10Z.
- Recovery commits 3cfba203d67abc1593071b9ff9abdf0e07c9ffa8 and be2bd373dd1ec1b28d4566134f1f2ef89817f408 sort eligible consolidated generation artifacts by created_at (ID as tiebreaker) in Prepare and publisher. Only successful same-branch generation remains eligible. Follow-up run 49693421720 requested by commit 7497d7798609589c7a1a7734a6ef690d032fbbd6; acceptance requires restore artifact 16950064072, 785 consolidated hits, zero manifest downloads, 785 reuse, no pending; verify latest run conclusion.
- Independent artifact hash/schema/full 785 identity and snapshot digest checks for 16950064072 previously passed; 261 covered, 524 incomplete. No production changes.

## 2026-12-16 — Consolidated dependency metadata artifact verified
- Scoped workflow 49692425786 SUCCESS (commit f5077d518f264c7817da130d4aa48592c5c265e6): Prepare reuse 782/rebuild 3 (Page 41, 46, 50), three Worker jobs/Bootstrap/Aggregate/Finalize SUCCESS, summary cache 782 hits + 3 misses, 785 completed.
- Published immutable consolidated generation artifact 16950064072 SHA256 12621a052286717a104776862dedd47427c11361a3ed763a2d550124d93350d5. Independently downloaded ZIP and verified outer SHA256, parsed consolidated-candidate-manifest.json; schema_version=1, 1579 historical manifest records, dependency_metadata=785 unique candidates, 261 complete_static_graph and 524 incomplete_dependency_coverage. Independently recalculated all present dependency snapshot canonical digests and active manifest-object/source-label equality: 0 mismatches; every candidate covered. Incomplete candidates are NOT eligible for automatic changed-source selective reuse.
- Aggregate uploaded three rebuilt candidate results and three manifests, preserved old history. No production changes. Follow-up zero-work reuse trigger commit d95b4c072099766c6a0bfba44f9041a84c41012a, run 49693215644 queued/in-progress at checkpoint; acceptance of reuse still pending.
- Real NAV source dependency impact classification remains untested: simulated invalidation is explicitly scoped testing only. Do not claim complete static coverage for all candidates.

## 2026-12-16 — Consolidated candidate dependency metadata implementation (validation pending)
- Implementation commits 3c119282ee9ff58a23949fe10dd7c8b23e7a54f3, 161c4c2af08a83ca5c4d650bdf7db6a7b6bcf13d add `dependency_metadata` to the existing schema_version=1 consolidated generation (no second artifact/index). Extracts source-label-to-object mapping and coverage from each manifest's existing `dependency_snapshot`, with canonical snapshot SHA256, source/global/analysis identity, and explicit incomplete-coverage flag.
- Historical entries remain retained under `manifests`; dependency metadata chooses newest manifest artifact per candidate. Coverage is diagnostic only; validator's existing fail-closed `assess_candidate_source_impact` remains authoritative. No automatic source-impact planner or production rebuild was enabled.
- Acceptance pending: focused nonzero selective run must produce newly published consolidated generation with 785 candidate dependency metadata records; then zero-work reuse must succeed. No claim of passed CI or artifact verification yet.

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

## 2026-12-15 — Verified Stage 15 operational acceptance and conservative gate
- Latest source-to-production chain verified: Hardened 49435317106, BPR 49435921706, artifact validation 49436032837, authenticated Railway production deployment 49436433122, final acceptance 49436848264; all SUCCESS. Final receipt artifact 16832375632 sha256:f87cb038e90f0d33f0c2a17cae7fd34181b3e95671185b9e7e1dccdef8cc787e.
- Policy refreshed in f9a28abe59d9d5c99826160fffa76e13a669e94a to exact final acceptance receipt; Conservative Dispatch 49437136741 SUCCESS, log notice 'Acceptance provenance verified; automatic dispatch remains disabled'. No rebuild triggered.
- Operational validation-only accepted; strict migration gate OPEN: full-scale selective/full semantic equivalence for analyzer changes waived, live production rollback not exercised, automatic enabled-mode end-to-end not proven. Keep automatic_production_rebuild=false, migration_acceptance_receipt=null. Existing isolated differential test is not full-scale 785-candidate parity. No further production dispatch until exact semantic migration evidence and authorization; do not confuse green workflow with enabled-mode acceptance.
- Next: obtain or execute bounded representative analyzer-change parity evidence and validate the exact migration receipt; only then exercise automatic enabled-mode in a controlled environment, and never turn on production automatic rebuild from a no-op validation run.

## Stage 15 plan-driven execution checkpoint (2026-12-15)
- Followed MASTER_PLAN Stage 15 lifecycle integration, no new tests added in this batch.
- Fixed NAV workflow_dispatch immutable checkout (742d98a62671c2e2e15bda1b32b4eff87a92f556), propagation of tested SHA rather than event SHA (f5bba0dd46f986307f9790cab018fe3d7649c982), and branch extraction for downstream dispatch (dcf014f8a9cf55ef927284e756a45f8d03691153).
- Existing isolated deployment contract run 49433763732 SUCCESS; this does not prove automatic production dispatch.
- NEXT: verify actual source-triggered enabled-mode lifecycle through focused NAV -> source cache -> incremental -> extended -> global -> hardened, enforce conservative unknown-compatibility fallback and authenticated deployment gate. Policy automatic_production_rebuild=false pending acceptance. Avoid additional standalone tests and full-scale comparison.

## Stage 15 deployment contract checkpoint (2026-12-15)
- Fixed production artifact-name jq precedence and added optional source artifact digest pin: commit 9bd7ba13aed4709aa791185479b0f4b3342b8c9f.
- Added isolated deployment contract workflow that does not deploy: commit 8a10963682eb913bb2513bb7ff88ff60e4be08ce, CI run 49433763732 (in_progress at last observation). Verify conclusion and fix if needed.
- Production request-file remains the sole deployment trigger; automatic rebuild and promotion remain disabled. Still required: validated enabled-mode dispatch, full-if-unproved fallback and authenticated production promotion integration. Do not mark Stage 15 complete from contract tests alone.

## Stage 15 dispatch checkpoint — 2026-12-15
- Commit 999fde45f869465c688cbbe630f1a26573942047 connects provenance-gated source/analyzer changes to focused NAV workflow dispatch with exact snapshot dedup; Conservative Dispatch run 49433435267 succeeded in disabled/fail-closed mode.
- Commit c9a6dd252c3e9de872a56d0989cb0cc1ac9e9bfe removes unreachable recovery-chain producer lookup; Hardened still performs fingerprint-proven candidate reuse.
- Commit eb88625289103ebc6e14248abaf0a132740f552b suppresses superseded push snapshots before dispatch.
- NEXT: Validate enabled-mode dispatch with controlled non-production fixture and confirm full_if_compatibility_unproved propagation through Global->Hardened and downstream authenticated remote deploy. Do not set automatic_production_rebuild=true before verified end-to-end acceptance. No full-scale rebuild solely for equivalence comparison.

## 2026-12-15 — Conservative dispatch checkpoint

Focused trigger contract 49432488478 passed at e17106f6f684f9577d93536b734364f68e8551c5. Validation-only operational acceptance passed; active deployment registry ci/active-production-generation.json recorded in 03fa4ab2b64c41d0b7759462b460f100fcbefbc0. Pure planner dispatch/deduplication tested, but actual automatic workflow dispatch, propagation of full fallback to Hardened, authenticated production run discovery and generalized deployment remain unverified. Automatic production rebuild remains false. Next: integrate pinned workflow dispatch and propagate fallback through the chain, test without candidate rebuild, then verify acceptance. No full-scale comparison required by user.

## 2026-12-15 — User-authorized validation-only acceptance

User explicitly waived full-scale equivalence in favor of validation. Policy commit 5cd4958bd5f250a239c87ffe90d3a51f157536f9 records operational acceptance PASS (run 49427969649, artifact 16826749134). Production generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf. Full-scale equivalence waived, not passed. Unknown compatibility still requires full rebuild. Isolated rollback passed; live rollback not exercised. Automatic dispatch remains disabled pending conservative dispatch integration and verification; original migration gate not bypassed. Next: implement validation-only dispatch path that forces full fallback for unproved compatibility and test focused gate.

## 2026-12-15 — Final artifact acceptance passed

Run 49427969649, job 152145277407, commit 38bf19e982e851a11de766061b4364c5db344063, artifact 16826749134, digest sha256:0b8d1630e768c9e1ebf7492134c9417fc65f89c554a3e869d7fc0278032ca71b. Verified exact producer metadata, both immutable generations, fresh authenticated remote identity, real artifact rollback and restoration in isolated store, planner noop and blocked. Production generation 375a688411609d364fbeeaa4f271ccb88dbbb3e347bbae174449fab5f206cbcf; previous 2f76790d1d37256f0110f31d2d55b561bf7a88ce24d8d851970c426a283f5917. Validation-only operational acceptance passed. Original migration acceptance remains OPEN: lifecycle compatibility unproved, full-scale equivalence and full regression not evaluated, live rollback not exercised. Do not fabricate compatibility or enable automatic rebuild. Next action: resolve explicit acceptance policy for these remaining gates; retain verified production deployment.

## Final acceptance batch requested

Commit 38bf19e adds stage15-final-acceptance.yml, validating pinned production and previous artifacts, live remote identity, isolated rollback of real generations and planner noop/blocked decisions. No rebuild or live rollback. Await CI receipt before updating acceptance status. Original lifecycle compatibility remains unproved; do not set automatic rebuild or mark original acceptance complete based solely on this audit.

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

### Stage 15 handoff — 2026-12-14 (latest verified)
- Focused staging replay [49298899478](https://github.com/ayabenz/nav2015-agent/actions/runs/49298899478) SUCCESS, job 151685590187: 54 tests passed across native Hardened contract (1), generation/attestation (25), dynamic/schema fail-closed (23), real-source selective/full differential (5). Generation ZIP artifact 16759075056 SHA256 03da149051cd878e04f3766b0be630bd079412d523c0564ab7d8d7c735f4e903; receipt artifact 16756931808 SHA256 18ba0462b914de12e52c0a57244b175bb574cf03ebbeafdebd248baeb6a8eb75. Staging generation identity 6962abfecc7fa225d5b4270222c2bec3141634e7b6a6b1fc0fb00ef9219cc2cd. Production active pointer unchanged; local MCP receipt cannot promote.
- Previous failed run 49298565262 was pytest exit 5 (no selected tests after checkout to historical Hardened SHA), fixed in 9278008c8add9dd81b82a2b447268d31776e4129, verified by success above. Native Hardened opt-in stage job new generation artifact upload is implemented but not yet executed in that job; standalone staging replay exercises equivalent generation packaging.
- Remaining: full-scale compatible selective reuse proof and 15.5-15.8 orchestration/UKR lineage, native opt-in stage runtime, mixed-generation reader concurrency, authenticated remote deployment and rollback, 15.12 E2E/no-op/failure recovery. Do not dispatch 32-shard Hardened or full NAV tests without impact justification. Production auto rebuild disabled. Next action: inspect native stage-knowledge safe zero-work execution feasibility and complete targeted acceptance, retaining pinned provenance and historical artifacts.

### 2026-12-14 — Stage 15.5 Hardened completion and immutable staging replay handoff
- Verified NAV Tests 49278012741 and downstream Source Cache 49278687551, Incremental 49278762607, Extended 49278918571, Global 49279130547 SUCCESS. Hardened 49279255332 SUCCESS (38 jobs, 36 success, 2 intentionally skipped), published inventory commit 9a13b7b00b899f2834b4705902c05cbd6f0e2a4e.
- Exact Hardened replay inputs available: candidate-aggregate-snapshot-49279255332-1 artifact 16748639360, sha256 162e71862addd26e1a94cee2abad896e71a547aacba53bbcd0277261e0540f70; candidate-analysis-indexes-49279255332 artifact 16746838139. Global run 49279130547 artifact 16748666136, fingerprint 2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6.
- prepare log: manifest-only reuse scan 18945 listed, 2355 checked, 0 reusable, 2355 rejected; one reason: candidate source revision differs despite matching global fingerprint. Never reuse across source revisions without exact proof.
- Hardened stage-knowledge job SKIPPED because stage_knowledge_generation opt-in was not requested. Do not rerun 32 shards for staging alone. Next implement standalone **fail-closed** staging replay using authenticated run/artifact SHA, original source commit and pinned analyzer/graph identities; restore verified aggregate and index artifacts, run build_knowledge_generation.py --reconcile with local authenticated MCP receipt, upload immutable receipt and store, then compare selective/full equivalence. Existing cross-run aggregate replay workflow is not equivalent to stage-knowledge replay.
- Stage15 OPEN; no authenticated remote deployment/rollback evidence, no production promotion, automatic production rebuild disabled.

### 2026-12-14 — Stage 15.5 focused CI trigger not observed
- User requested batch execution and direct GitHub Actions run links whenever workflows are launched.
- Latest default `datascrip` head verified: `a92162a85107c91c777ff27c7634485daa0c6239`, a minimal push-path change to `.github/workflows/knowledge-lifecycle-validation.yml` intended to trigger existing focused validation; workflow declares `push` on `datascrip` and includes its own path.
- GitHub `fetch_commit_workflow_runs` returned `[]` for `a92162a` and preceding planner/test commits; no run ID or completed test result can be claimed. GitHub connector exposes workflow inspection and reruns, but no dispatch/create-run action. Workflow page: https://github.com/ayabenz/nav2015-agent/actions/workflows/knowledge-lifecycle-validation.yml
- Existing 18 planner tests cover selective rebuild, resume, malformed checkpoint, sharding, compatibility; added only focused receipt assertions in `f5bb207` and `0372741`. Existing Hardened archive already publishes candidate-lifecycle-plan receipt. No full regression or production rebuild performed.
- **Stage 15.5 remains IN PROGRESS**; next action is to establish a real focused validation run and inspect job logs/artifacts, then verify selective/reuse/resume/fallback acceptance. Do not mark accepted or proceed to production on commit-only evidence. Avoid repeating no-op trigger commits without diagnosing GitHub Actions availability.

### 2026-12-14 — Railway isolated validation safety stop; exact image source binding
- Attempted a nonproduction-only validation in otherwise empty Railway project `jubilant-miracle`, environment `2217bf4e-a784-44f7-a16f-7967f74063d2`, using `create_deployment` with explicit branch `stage15/railway-build-provenance-fix`. **Connector returned a service configured with that branch, but its first deployment metadata unexpectedly referenced default `datascrip` commit `09acc9115e69b8eb7208a92eebeb679482ca53dc`, and the service selected RAILPACK instead of DOCKERFILE.** To prevent validating/deploying the wrong build, immediately deleted temporary service `db415bf9-5e87-4544-9879-fd3440008fd0` with `staged:false`. Subsequent `describe_service` confirmed **service not found**. No production Nav2015 service changed. No Railway build-ARG claim can be made from this attempt.
- PR #54 commit `278a463f0873c180b23cae7b8aae1a5183ab1697` strengthens image receipt verification: asserts `status=passed` and exact `NAV_SOURCE_COMMIT_SHA == github.event.pull_request.head.sha || github.sha`, not merely nonempty SHA. CI pending at checkpoint.
- Verified preceding PR head `40d7b51e47247fe8280803c830a10cc0611de508`: Docker CI `49262082795` SUCCESS with 813-file independent manifest equivalence, incremental tracing `49262082643` SUCCESS, NAV tests `49262082645` SUCCESS (1256 passed, 1 skipped, 6931 subtests). PR remains draft.
- Remaining external gate: configure a deliberately isolated DOCKERFILE-based Railway service with verified branch and SHA before any build, or use another trusted remote builder with explicit commit attestation. Do not use the create-deployment connector for provenance proof without correcting branch/builder mismatch. Also require selective/full differential on real source/analyzer changes, authenticated remote MCP, and rollback E2E. Production auto rebuild disabled; Stage15 OPEN.

### 2026-12-14 — PR #54 provenance negative tests and independent generation equivalence verified
- PR branch `stage15/railway-build-provenance-fix` head `40d7b51e47247fe8280803c830a10cc0611de508`: Dockerfile commit `98413881879448bc79c90913d43a612d1435003d` fails closed on missing/malformed 40-character lowercase hex `RAILWAY_GIT_COMMIT_SHA`; workflow negative tests `5539a1a715c71fbdab2812dff59684a085fbdf28`.
- Docker CI [#49261770453](https://github.com/ayabenz/nav2015-agent/actions/runs/49261770453) **SUCCESS**: explicit source SHA Docker build, both negative tests reject bad SHA, source/analyzer fingerprint equality, and independent `--no-cache` Docker rebuild yield identical generation manifest with **813 checksummed files**.
- Optimized follow-up workflow commit `40d7b51e47247fe8280803c830a10cc0611de508` removes mandatory second full Docker build: independently stages into a fresh `/tmp` generation store inside the built image and compares manifests. Docker CI [#49262082795](https://github.com/ayabenz/nav2015-agent/actions/runs/49262082795) **SUCCESS**; independent restage yielded identical **813-file** manifest. Incremental tracing [#49262082643](https://github.com/ayabenz/nav2015-agent/actions/runs/49262082643) **SUCCESS**. NAV Agent Tests [#49262082645](https://github.com/ayabenz/nav2015-agent/actions/runs/49262082645) **SUCCESS**, job #151558487513: **1256 passed, 1 skipped, 6931 subtests passed in 289.63s** (actual job log).
- This proves same-input deterministic generation for the Docker CI checkout and tested image; **not** automatic Railway build-arg propagation, authenticated remote deployment, production rollback, or selective/full equivalence on real source/analyzer mutations. Stage15 remains OPEN, PR draft, production auto rebuild disabled.
- NEXT: inspect #49262082645; obtain Railway nonproduction build-time source SHA evidence without touching production; complete source/analyzer change differential and authenticated remote rollback gates. Do not rerun full pytest per commit.

### 2026-12-14 — Read-only Railway production configuration audit
- Railway project `captivating-reflection` (`aef54bff-13b8-4e79-a3f2-71d13557010c`), production service `nav2015-agent` (`63f5fbb7-b0e0-4398-9e09-a98854a8ed21`), source `ayabenz/nav2015-agent` branch `datascrip`; builder DOCKERFILE, buildEnvironment V3. Service configuration shows no staged changes.
- Production watch patterns: `src/**`, `data/**`, `Dockerfile`, `pyproject.toml`, `requirements*.txt`, `uv.lock`, `.dockerignore`, `railway.json`, `railway.toml`. Recent docs commits, including `dd2ba665ccecc2ce45c8f4ed2957d244df1044cb`, were correctly SKIPPED.
- Railway deployment metadata includes commit hashes, but the configuration API does **not** prove automatic Docker ARG injection. Isolated GitHub CI passes `RAILWAY_GIT_COMMIT_SHA` explicitly, so its success is not proof of Railway behavior. A verified build-time source identity from a nonproduction Railway build is required before merging draft PR #54 or deploying.
- No Railway configuration, variables, deployment, or production data modified in this audit. Stage15 remains OPEN; production auto rebuild disabled. NEXT: validate build ARG propagation in nonproduction and compare exact same-input generation manifests; then authenticated remote MCP and rollback E2E.

### 2026-12-14 — PR #54 full pytest terminal verification and Railway ARG boundary
- GitHub Actions NAV Agent Tests [#49260237412](https://github.com/ayabenz/nav2015-agent/actions/runs/49260237412), job #151552098352 **COMPLETED SUCCESS** on PR head `bb0d0ecc1d0974a4b7dd2dbd2d47bd949dcfae2b`. Actual job log: **1256 passed, 1 skipped, 6931 subtests passed in 245.77s**. Do not rerun this same full suite merely to close the prior pending checkpoint.
- Docker generation [#49260237367](https://github.com/ayabenz/nav2015-agent/actions/runs/49260237367) and focused tracing [#49260237318](https://github.com/ayabenz/nav2015-agent/actions/runs/49260237318) also SUCCESS. Docker CI explicitly supplies `--build-arg RAILWAY_GIT_COMMIT_SHA` from GitHub head SHA; Dockerfile declares that ARG and exports `NAV_SOURCE_COMMIT_SHA`. This verifies **explicit GitHub CI injection only**, NOT automatic Railway build ARG injection or trusted deployed commit identity.
- Docker workflow compares source and analyzer fingerprints between checkout and image; it does not compare full generation payload/manifest across identical independent builds. Do not claim cross-build equivalence or Railway readiness from this bounded test.
- Stage15 **OPEN**. PR #54 remains draft; production auto rebuild disabled. NEXT: obtain actual Railway build-time SHA injection evidence in a nonproduction environment, prove same-commit full generation equivalence, then authenticated exact-generation remote attestation and recovery acceptance. No production deployment or promotion authorized.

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

## 2026-12-12 — End-to-end RBP audit checkpoint

- Branch: datascrip. Audit report: [RBP_END_TO_END_AUDIT_20261212.md](reports/datascrip/business_process/RBP_END_TO_END_AUDIT_20261212.md); initial audited HEAD eadbc0f0d181087247e461e0ce0c642044ffd0c3.
- All 12 RBP/MCP stage records audited. Stage 10 is accepted under recorded client-level scope, not independently build-attested. Stage 11 static 7/7 and Stage 12 8/8 are accepted. NAV runtime remains deferred/not run. Broader project is IN PROGRESS.
- Latest tested implementation f53d5fcbd8eb470e9bd4d61c168bd736db6ed2d8, CI 48994027951: 181 tests passed (72/94/15). Feedback probe 48992410485: 14 passed. Pre-audit diff from tested snapshot has tracking/docs only.
- Current manifest matches all 8 report blobs and 1 narrative. Inventory count is 785/785; historical/current analyzer equivalence and complete semantics are not established.
- Next bounded task A02: consolidate superseded historical assertions in canonical reports/narrative; synchronize manifest and validate focused reader/citation/MCP behavior. Then address phase classification and remaining family paths. Static work is not blocked by optional production corroboration or NAV runtime access.
- Do not rerun completed stages, whole candidate inventory or Global Analysis for these report/retrieval changes. Keep runtime_verified=false and complete_process_coverage=false.
- Earlier handoff sections below are historical snapshots, including superseded open/closed status wording. Current decisions are in the audit and EXECUTION_STATUS.md.

---

## 2026-12-12 — RBP Stage 12 complete; project handoff

- Repository: `ayabenz/nav2015-agent`, branch `datascrip`. Latest Stage 12 tested source/MCP commit: `9e635b52a34626482b08800ef0fcdcbb93aafb22`; Stage 10.12 regression commit: `edba6e515774fe8b2757be9ba9f9bb2048c75df4`; validation trigger commit: `f53d5fcbd8eb470e9bd4d61c168bd736db6ed2d8`.
- Stage 12 static-source/MCP scope is complete (8/8). Source/graph probe **48992410485 SUCCESS, 14/14**; MCP reader workflow **48993149555 SUCCESS** with 71 orchestrator, 94 reader, and 15 MCP stdio/HTTP tests.
- Canonical Feedback Sales Delivery/Undo/Cancel evidence is integrated under the existing `cross_cutting` key. Graph/source identity, batch CALL edge and typed writes are verified. Eight canonical keys and 785/785 persisted candidate inventory are preserved; no candidate retrace or full suite ran.
- Keep `runtime_verified=false`. Page130/142 dispatch is source evidence; graph does not prove those CALL edges. Repeated shipment effects, permissions, trigger firing and caller transaction behavior remain unresolved.
- Stage 10.12 is verified by CI [48994027951](https://github.com/ayabenz/nav2015-agent/actions/runs/48994027951): 72 orchestrator, 94 reader, 15 MCP tests. Identical local calls returned stable roots; citation span verification does not increment direct source-reader counts. Root identity does not prove reachability.
- Overall project remains in progress under Stage 10. Remaining authenticated production MCP/client closure gates are tracked in `STAGE10_PRODUCTION_ACCEPTANCE.md`; local MCP CI does not substitute for production-client evidence. Keep `runtime_verified=false`.

---

## 2026-12-08 — Latest pipeline verification and next engineering priority

- Current source pipeline is healthy on source SHA `87521441b867f7748d1f43a23b23cadf0b75d222`: NAV Agent Tests 473 passed / 1 skipped; Source Object Cache, Incremental Source Analysis, Extended Entry-point Validation, Global Business Process Analysis, and Candidate Inventory all succeeded.
- Candidate Inventory run [47982402505](https://github.com/ayabenz/nav2015-agent/actions/runs/47982402505) completed prepare, bootstrap, 32/32 worker shards, aggregate, and finalization. Durable summary is 785/785 generated, 0 remaining.
- Coverage labels are not a completeness guarantee: 579 call-graph, 181 object-structure, 25 UI-navigation; 43 metadata-only. Quality gaps: 332 candidates with zero indexed procedures, 206 with zero reachable procedures, and 272 unresolved CALL targets. Conditional logic remains unevaluated static evidence.
- Two old runs [47900308904](https://github.com/ayabenz/nav2015-agent/actions/runs/47900308904) and [47899889933](https://github.com/ayabenz/nav2015-agent/actions/runs/47899889933) remain queued on obsolete commit `bf26895`, with no jobs. Cancel manually if still queued; the available connected GitHub actions did not expose cancellation.
- Actions artifacts total_count was 20,694 at inspection. Do not bulk-delete; current and historical candidate artifacts support reuse and diagnostics. Use dry-run selective cleanup and retention.
- Refreshed [EXECUTION_STATUS.md](./EXECUTION_STATUS.md) and [ROADMAP_TRACKER.md](./ROADMAP_TRACKER.md) with the run evidence, branch correction, quality gaps, and next priorities. See [Pipeline Operations](./docs/PIPELINE_OPERATIONS.md) for operational procedures.
- Next engineering work: diagnose and reduce unresolved CALL targets and no-reachable-procedure candidates; classify metadata-only candidates; then implement candidate-specific dependency fingerprints and full-vs-incremental equivalence tests. NAV runtime validation remains blocked pending a matching isolated NAV 2015 environment.

---

## Documentation update — 2026-12-08

- Added [Pipeline Operations and Artifact Lifecycle](./docs/PIPELINE_OPERATIONS.md) as the operator guide for the current `datascrip` GitHub Actions architecture.
- Documented the manual confirmation gate and responsibilities of NAV Autonomous Project Runner; NAV Tests attestation and source-object cache producer/consumer separation; cache fingerprint and verification contract; hardened candidate prepare/bootstrap/worker/aggregate/finalize flow; manifest/digest-backed reuse; artifact cleanup scopes; and queued-run recovery rules.
- Added README navigation to the new guide. This is a documentation update based on the current workflow/action definitions; it does not claim a new workflow run or runtime validation.

---

## Candidate aggregation recovery verified — 2026-12-05

- Aggregator now supports mixed reusable ZIP artifacts and durable-registry-backed candidate results.
- Regression suite [47493433823](https://github.com/ayabenz/nav2015-agent/actions/runs/47493433823): **309 passed, 1 skipped**.
- Hardened run [47493625221](https://github.com/ayabenz/nav2015-agent/actions/runs/47493625221): success. 648 reusable ZIPs validated/downloaded (147,850,476 bytes); 137 candidates were verified through the durable registry and their report files; 0 candidates required new tracing.
- Consolidated summary and registry commit succeeded. Final coverage is 785/785 complete, 0 remaining, 785 summary rows, and zero trace/manifest status mismatches.
- Incremental Source Analysis [47493551209](https://github.com/ayabenz/nav2015-agent/actions/runs/47493551209): success; 4,696/4,696 source objects reused, zero reparsed, zero source delta.
- Final autonomous runner [47493918550](https://github.com/ayabenz/nav2015-agent/actions/runs/47493918550): success; confirmed 785/785 candidate manifest with matching Global Analysis fingerprint and skipped duplicate inventory dispatch.
- The mixed ZIP/registry aggregate failure is closed. Remaining milestones are candidate-specific incremental reuse integration and full-vs-incremental equivalence testing.

## Candidate artifact recovery — 2026-12-05 14:15 +0700

- Old stale candidate run [47492057564](https://github.com/ayabenz/nav2015-agent/actions/runs/47492057564) is cancelled.
- Replacement [47492686957](https://github.com/ayabenz/nav2015-agent/actions/runs/47492686957) selected Global Analysis fingerprint `421507523a...`, validated 648 reusable artifacts, and scheduled zero new candidates.
- The committed registry says 785/785 complete; 137 candidates have durable registry/report records but no reusable per-candidate ZIP in the validation index.
- The zero-work aggregate is still downloading 648 reusable ZIPs. Verify merge, consolidated 785-candidate summary, and registry commit before closing recovery.
- Next after aggregate: integrate candidate impact mapping into per-candidate reuse and introduce candidate-specific dependency fingerprints. Keep selective execution disabled until full-vs-incremental equivalence passes.

## 2026-12-05 — Incremental Analysis Engine checkpoint

- Current branch HEAD at checkpoint: `a0b630ab9225a9bc7fd386c5148f44d8e5a4dd6a`.
- Regression suite: [47492417965](https://github.com/ayabenz/nav2015-agent/actions/runs/47492417965), **307 passed, 1 skipped**.
- Planner-enabled Incremental Source Analysis: [47491040492](https://github.com/ayabenz/nav2015-agent/actions/runs/47491040492), success. Full graph: 4,696 objects / 20,293 procedures / 77,482 edges. Warm run reused 4,696 objects, reparsed zero, and produced a zero-impact no-change plan.
- The evidence artifact includes `reports/datascrip/INCREMENTAL_IMPACT_PLAN.json`; the index artifact manifest and both SQLite SHA-256 values passed validation. Fingerprint of that run: `db19dd5e3f3ebe9010cee974a81b37ea1e50c3f882a38712b448bcf1c8b5a942`.
- Candidate-aware mapper `map_affected_candidates` is implemented and tested. It uses current and previous candidate catalogs, reachable procedures, table IDs, unresolved call targets, and a conservative truncated-catalog fallback. It is not yet connected to Hardened's reuse gate.
- Candidate diagnostic counts from the current catalog: Codeunit 80 → 25/785; Codeunit 50082 → 1/785; Table 18 → 179/785. Generic all-edge closure is too broad (763/785 for Codeunit 80) and must not be used to select reruns.
- Fingerprint scope now excludes `src/nav_ai/incremental.py` from Global Analysis, Extended Validation and candidate analyzer identities. The published global fingerprint is preserved at `421507523ab52f5f505cfcc5108c89b544f29b5f2b8de96d9562342e7004d255`; candidate analysis fingerprint returns to `182f72dcdcb6ac1d72bb4cf5153a5a0cd27689636595751142c7dae7d90af775`.
- Candidate workflow now selects only an exact fingerprint-matched Global Analysis artifact. The runner also detects stale active candidate runs and dispatches a replacement; candidate workflow concurrency cancels the stale run.
- Immediate verification required: old candidate run [47492057564](https://github.com/ayabenz/nav2015-agent/actions/runs/47492057564) incorrectly selected stale fingerprint `db19dd5e...`, rejected 785 manifests and started 32 shards. Confirm a replacement run uses `421507523a...`, reuses existing candidate results, and cancels the stale run.
- Next engineering milestone after stale-run recovery: wire candidate impact mapping into artifact validation and the candidate matrix, then prove per-candidate incremental output equivalent to full analysis for controlled source changes. Do not enable selective reuse until this proof passes.

## 2026-12-05 — Incremental Analysis Engine checkpoint

- Current branch HEAD at checkpoint: `5239cc64c3473682a4fc5d5c421f342c98a63649` (checkpoint-only commit after implementation/test commit `03256869`).
- Implemented object-level impact planning in `src/nav_ai/incremental.py`. The planner unions reverse dependency closures from the previous and current dependency DBs, reports old-only/deleted dependents, and safely requests full invalidation when prior state or compatible schemas are unavailable.
- The incremental workflow preserves the previous manifest and graph before rebuild, runs the planner after rebuilding the current graph, and uploads `reports/datascrip/INCREMENTAL_IMPACT_PLAN.json`.
- NAV Agent Tests [47490824207](https://github.com/ayabenz/nav2015-agent/actions/runs/47490824207): **299 passed, 1 skipped**.
- Planner-enabled Incremental Source Analysis [47490774329](https://github.com/ayabenz/nav2015-agent/actions/runs/47490774329) is pending behind old run [47490511520](https://github.com/ayabenz/nav2015-agent/actions/runs/47490511520). The older run is pinned to `7710ae87` and is not evidence for the planner. Verify the planner-enabled run and its uploaded JSON before proceeding.
- The current planner is an invalidation report only. Symbol index, semantic diff, audit, dependency graph, and candidate traces still rebuild using existing full-analysis behavior.
- Exact next action: inspect run `47490511520` until it terminates; then inspect run `47490774329` jobs/logs/artifacts, validate the JSON and compare its counts with the current source delta and graph. If it fails, fix the root cause and rerun only after correction.
- After validation, implement candidate-root mapping and candidate-specific dependency fingerprints. Keep the current global fingerprint gate until equivalence tests demonstrate safe selective reuse.

# Handoff — NAV 2015 Datascrip Code Intelligence

Last updated: 2026-12-04

## Repository and execution rules

- Repository: `ayabenz/nav2015-agent`
- Working branch: `datascrip`
- Default branch: `main`
- Control-plane workflow files are synchronized and identical on both branches. Application source, analysis reports and project checkpoints remain on `datascrip`.
- Read `AGENTS.md`, `docs/CHATGPT_AUTONOMOUS_EXECUTION.md`, `MASTER_PLAN.md`, and this file before continuing.
- Preserve verified artifacts and fingerprints. Do not repeat expensive work when a matching artifact already exists.
- ChatGPT executes during an active turn; GitHub Actions run independently and provide scheduled recovery. Do not claim ChatGPT continues in the background after the conversation ends.
- Never claim NAV runtime behavior without a matching NAV 2015 server/client and non-production database evidence.

## Current verified state

### Regression tests
- NAV Agent Tests run [47295388270](https://github.com/ayabenz/nav2015-agent/actions/runs/47295388270): **290 passed, 1 skipped**. Coverage includes 130 CASE arms, 130 OR operands, 130 Record.Field references and 130 ELSE IF branches.
- Incremental Source Analysis run [47293595949](https://github.com/ayabenz/nav2015-agent/actions/runs/47293595949) also passed its embedded regression suite.

### Incremental source analysis and dependency graph
- Latest successful run: [47293595949](https://github.com/ayabenz/nav2015-agent/actions/runs/47293595949).
- Canonical source fingerprint: `4cd4bdb8c57ee11f842e21f5dc888a7c050f3ebaac47e36d6c3f96020a51fb80`.
- Immutable index artifact: `nav-datascrip-analysis-indexes-4cd4bdb8c57ee11f842e21f5dc888a7c050f3ebaac47e36d6c3f96020a51fb80`.
- The artifact manifest is valid JSON and its SHA-256 checks pass.
- Dependency graph: **4,696 objects, 20,293 procedures**.
- Codeunit 9180: **54/54 procedures indexed**.
- Graph database SHA-256: `61178edfe030524cc86dc11596bb44b6a3bc4d5d614b759fb589959e6fa983a3`.

- Graph totals: **77,482 edges**, **49,546 table-usage rows**, and **5,031 custom-to-standard references**. The 37,150 CALL edges have graph destinations: 36,520 procedure targets and 630 object-level targets. This does not mean all typed/dynamic/event dispatch calls are resolved; those are reviewed separately in Global Analysis invocation evidence.
- Static table usage spans **1,011 distinct tables** and **13,082 source nodes**. Highest reference counts include Item (3,662), Sales Line (2,746), Reservation Entry (2,386), Item Ledger Entry (2,076), Purchase Line (1,959), Customer (1,807), Cust. Ledger Entry (1,657), Value Entry (1,531), Sales Header (1,424) and Location (1,349). These are source-reference counts, not runtime activity.
- The previous 20,292-procedure graph was missing Report 50190 procedure `@5`; the parser now accepts @-prefixed procedure identifiers.

### Full-source procedure parity
- Extended Validation now runs `scripts/validate_procedure_index.py` across every object in the Datascrip archive, comparing source declarations against the graph.
- The first parity attempt [47293002614](https://github.com/ayabenz/nav2015-agent/actions/runs/47293002614) found object-type casing differences (XMLport/Xmlport and MenuSuite/Menusuite) and the missing @5 procedure.
- The validator now normalizes object-node casing, and the graph parser indexes @-prefixed names.
- Full-source procedure parity **passed** in Extended Validation run [47295311785](https://github.com/ayabenz/nav2015-agent/actions/runs/47295311785): 4,696/4,696 objects and 20,293/20,293 procedures match, with zero missing or extra objects/procedures. The full Datascrip archive validator is now running in that same workflow.

### Global Analysis and candidate inventory
- Global Analysis must restore the exact index artifact matching the canonical fingerprint above. It must not use an old checked-in dependency graph or stale symbol index.
- IF/CASE and Table-field condition parsing has no fixed 20/128 branch cap: tests pass for 130 CASE arms, 130 OR operands, 130 Record.Field comparisons and 130 nested ELSE IF branches. The 500-node trace limit is a separate interprocedural trace bound.
- Candidate trace limit is now **500 nodes**, consistent across Global Analysis, workers and reuse fingerprints.
- Candidate workers: **6 concurrent workers × 25 candidates per batch**.
- Candidate analysis fingerprints include worker code, instrumentation, planner and candidate workflow code. The trace overlay is pinned to the same immutable commit as the candidate run.
- Summary-only code is excluded from the trace fingerprint so cluster presentation changes do not force expensive re-tracing.
- Default connected-component grouping threshold: **0.50**; catalog similarity floor remains **0.25**. Summary schema is version 2 and retains the sensitivity table.
- The previous **785/785** inventory used the old 150-node limit and is historical. The current 500-node configuration requires a fresh full 785-candidate inventory.

## Next execution sequence

1. Complete the full Datascrip archive validator and persist its evidence ZIP from run 47295311785.
2. Run Global Analysis using the same canonical fingerprint and exact symbol/dependency databases.
3. Run the Hardened Candidate Inventory for all 785 candidates with the 500-node limit; validate reusable artifacts against both global and candidate analysis fingerprints.
4. Review the new summary: truncation, unresolved objects/calls, zero-procedure traces, cluster sizes and the 0.50 threshold sensitivity.
5. Review unresolved dependency/call edges and continue source-only process documentation and ownership/entry-point reconciliation. Keep already verified stocktake and caller evidence; regenerate only what the current fingerprint invalidates.
6. Keep runtime-only tasks blocked until a safe matching NAV 2015 environment is available.

## Selective regeneration checkpoint

- State file: `reports/datascrip/selective_regeneration_state.json`.
- Plan file: `reports/datascrip/selective_regeneration_plan.json` (schema 2).
- Last processed source-changing commit: `5b2ca17fef10cc1d4071f678198b37dc3953f4bb`.
- Base source-changing commit: `b22dfef6e2918604e28b247e31c99faaf7ff5723`.
- Plan contains base/head commit provenance and source/dependency-graph fingerprints.
- The high changed-object count reflects the user's intentionally incomplete NAV update; do not reinterpret it as an extractor defect.

## Workflow inventory and cleanup

Thirteen workflows remain, identical on main and datascrip:
- Autonomous Project Runner.
- NAV Agent Tests.
- NAV Incremental Source Analysis.
- NAV Extended Entry-point Runtime Validation.
- NAV Datascrip Global Analysis.
- NAV Datascrip Candidate-Level Business Process Inventory - Hardened.
- NAV Datascrip Debug Single Candidate Tracing.
- NAV Datascrip Global Analysis Parallel Benchmark (manual, isolated experiment).
- NAV Selective Report Regeneration.
- NAV object extraction (manual utility).
- Two artifact cleanup workflows.
- Persist Extended Validation Artifact.

Removed from both branches:
- One-time inventory archive workflow (the historical ZIP is already stored in the repository).
- Duplicate transfer-caller workflow (selective regeneration already owns those outputs).
- Legacy OpenCode/NVIDIA auto-repair workflow (the project uses the ChatGPT Autonomous Runner approach).

## Runtime blockers and preserved decisions

Runtime validation still requires a matching NAV 2015 server/client and non-production database. The following are not runtime-verified:
- Typed Codeunit Variable execution.
- Dynamic RUN targets.
- Event Subscriber dispatch.
- Job Queue execution.
- Individual Table Field Trigger firing.
- Actual posting, transaction and database effects.

Preserve these known decisions:
- Codeunits 50081/50082 calling Codeunit 80 is accepted only because the stocktake check occurs before posting; this remains a source-level conclusion until runtime evidence exists.
- Preserve the approved Codeunit 50082 invoice-only exception.
- Unknown/unresolved source values remain UNKNOWN, not FALSE.

Useful evidence and plans:
- `reports/datascrip/stocktake/STOCKTAKE_RUNTIME_TEST_PLAN.md`
- `reports/datascrip/NAV_Dependency_Report.xlsx`
- `reports/datascrip/selective_regeneration_plan.json`
- `WORKFLOW_FAILURES.md`
- `MASTER_PLAN.md`

Do not mark the project complete until all source-only acceptance criteria, full inventory reconciliation and current-HEAD validation pass. Runtime acceptance remains an external gate.

<!-- AUTO-EXECUTION-SNAPSHOT:START -->
## Automated execution snapshot

- Snapshot branch: datascrip.
- Current source HEAD: 7447d12e07ad ([commit](https://github.com/ayabenz/nav2015-agent/commit/7447d12e07ad51f9d0ebeb937a5df985973e91e6)).
- Runner execution ID: 47526522492.
- Legacy sequential batch checkpoint: SUPERSEDED by Hardened Inventory run #47139467286; 785 candidates; next offset 0; batch size 10; source 479e97137e2f.
- The table reports the latest GitHub Actions run for each workflow; a successful run is not proof of NAV runtime execution.

| Workflow | Latest status | Run | Tested commit |
|---|---|---|---|
| Python tests | completed / success | [#1248](https://github.com/ayabenz/nav2015-agent/actions/runs/47526417016) | 80c4d5c0c505 |
| Extended entry-point validation | completed / success | [#137](https://github.com/ayabenz/nav2015-agent/actions/runs/47520616219) | 73541bc9194e |
| Global Business Process Analysis | completed / success | [#24](https://github.com/ayabenz/nav2015-agent/actions/runs/47491638448) | 479e97137e2f |
| Hardened Candidate-Level Business Process Inventory | completed / success | [#51](https://github.com/ayabenz/nav2015-agent/actions/runs/47519055025) | 811aae592643 |
| Autonomous runner | completed / success | [#1121](https://github.com/ayabenz/nav2015-agent/actions/runs/47520995719) | 5f264a24fd45 |
| OpenCode auto-repair | completed / cancelled | [#93](https://github.com/ayabenz/nav2015-agent/actions/runs/46688894170) | bf41cb4dbe0d |

- Runtime boundary: real NAV Server/SQL/database-dependent validation remains BLOCKED until the matching isolated NAV 2015 environment and test data are available.
- Branch policy: project work remains on datascrip; do not merge to main until source-only completion criteria and inventory reconciliation are satisfied.
<!-- AUTO-EXECUTION-SNAPSHOT:END -->

## Latest handoff update — 2026-12-04 15:30 WIB

- Latest workflow repair commit: `f23618c906cd37f6e423a63c77f4a303f93d963d` (Global Analysis now validates cache contents after either exact or restore-key cache restoration).
- Global Analysis run 47297521804 failed due to the cache-hit condition bug; see WORKFLOW_FAILURES.md. This failure is superseded only after a successful run on the repaired workflow.
- Incremental index artifact for fingerprint `4cd4bdb8c57ee11f842e21f5dc888a7c050f3ebaac47e36d6c3f96020a51fb80` is available and unexpired from run 47293595949.
- Full-source Extended Validation run 47295311785 succeeded, including archive validation and procedure parity. Evidence artifact `nav-extended-entrypoint-runtime-validation` is available (14,563,417 bytes; SHA-256 `3e37b057cb2b3136fbc11a5ce8389bb0945bf1306b82a056e070a7f4600f245f`).
- Immediate next operation: verify Autonomous Runner detects the repaired workflow and dispatches Global Analysis. Do not rerun Incremental Analysis unless fingerprint validation fails.
- After Global Analysis success, run Hardened Inventory for all 785 candidates at max_nodes=500, then inspect truncation/unresolved/zero-procedure metrics and update the manifest.
- Do not mark inventory complete based on the historical 150-node 785/785 checkpoint. Runtime-only NAV tests remain externally blocked.

## Cache guard follow-up — 2026-12-04

- The cache restore condition was hardened again in commit `a2ccc35497d362536e7b616a7cf398e6a21dbe21`: manifest validation is unconditional after cache restore and checks manifest presence before reading it. It no longer interprets `cache-hit=false` as a definite cache miss.
- Incremental run 47298094362 is on the previous commit `f23618c`; it is not authoritative for current HEAD after the follow-up workflow change.
- Autonomous Runner run 47298448864 is queued on the current HEAD. Inspect its jobs, then verify the matching new Incremental artifact, Global Analysis and 500-node candidate inventory.

## Runner reconciliation update — 2026-12-04 15:34 WIB

- Autonomous Runner run 47298448864 completed successfully on `a2ccc354`; the run detected that Incremental Analysis 47298094362 was already active and did not start a duplicate.
- That active Incremental run is building dependency graph on its prior checked-out commit `f23618c`. Its output must be treated as intermediate because the follow-up cache-guard workflow commit `a2ccc354` changed the canonical fingerprint.
- After the active run terminates, verify that Runner schedules an Incremental Analysis artifact for the current fingerprint before Extended Validation or Global Analysis.

## Incremental Analysis verification and deterministic handoff — 2026-12-04

- Incremental Analysis run 47298094362 succeeded: 4,696 objects, 20,293 procedures, 77,482 edges, 49,546 table-usage rows, 5,031 custom-to-standard references; 290 passed, 1 skipped.
- Its fingerprint `952e66d6...` is intermediate and must not be reused on current HEAD.
- Commit `6cd3f04` adds an explicit post-success dispatch to Autonomous Runner and the required Actions write permission.
- Current final-fingerprint Incremental Analysis run 47298744049 and runner run 47298744085 are queued on `6cd3f04`. Verify the matching artifact, then Extended Validation → Global Analysis → Hardened Inventory.

## Current final-fingerprint pipeline — 2026-12-04 15:38 WIB

- Final workflow commit: `6cd3f04c036fa95964293534464f6b80ebf603a5`.
- Incremental Source Analysis run [47298744049](https://github.com/ayabenz/nav2015-agent/actions/runs/47298744049) is active on the final workflow commit. Regression tests, ingestion and symbol index rebuild have passed; semantic diff has passed; source change audit is running.
- Its next stages are dependency graph rebuild, manifest/checksum validation, artifact upload and explicit Autonomous Runner handoff.
- Do not use the intermediate fingerprint artifact from run 47298094362 (`952e66d6...`) or the old candidate inventory fingerprint (`32262408...`) for current HEAD.
- After run 47298744049 succeeds, inspect the runner dispatch and verify the new exact-fingerprint artifact. Then complete Extended Validation, Global Analysis, and the 500-node Hardened Inventory in order.


## 2026-12-04 — Parallel benchmark live logging

- Added structured, UTC-timestamped progress events to `scripts/benchmark_global_analysis_parallel.py`: benchmark/phase start, per-stage start, 30-second heartbeat, stage completion/failure, serial completion, parallel completion and output-equivalence validation.
- Every stage event includes the process ID; completion/failure events include elapsed seconds. Worker processes emit their own events so the parallel phase identifies which scan each worker is processing.
- The benchmark workflow now invokes Python with `-u` on both `datascrip` and `main`, ensuring unbuffered output is sent to GitHub Actions logs. The workflow still checks out the latest `datascrip` branch and remains manual/standalone.
- Commits on `datascrip`: `7c612dc9` (logging), `25f18a90` (unbuffered workflow output), `f886918b` (syntax correction in equivalence mismatch handling).
- Commit on `main`: `d890a446` (unbuffered workflow output).
- Repository file and log-marker checks passed. The manual benchmark has not yet been dispatched; end-to-end log streaming and benchmark runtime remain unverified until a GitHub Actions run is executed.


## 2026-12-04 — Standalone Global Analysis benchmark redesigned for six-way sharding

- Replaced the serial-reference/parallel-comparison experiment with a single-pass source ingestion followed by exactly six process workers. There is no serial analysis pass and no configurable worker count.
- The benchmark reads/decompresses each NAV TXT member from the source archive once, stores the in-memory source items, builds the company-wide Table/Query metadata catalog, then distributes disjoint source files to six workers. Shards are balanced by UTF-8 source payload size rather than file count.
- Each worker runs the source-entrypoint, trigger/action-body, and extended-entrypoint analyzers only against its assigned shard. Company-wide Table/Query metadata is shared so cross-table field references remain resolvable. Subscriber-to-publisher links are reconciled after shard aggregation to preserve cross-shard matches.
- Workflow preflight now checks the ZIP central directory only; it no longer runs `python -m zipfile -t`, which decompressed the entire archive before the benchmark and caused an extra full scan. Fingerprint calculation remains a separate provenance/hash operation required for matching Incremental Analysis indexes.
- Live logs identify archive-read completion, metadata-catalog completion, shard sizes/bytes, each worker's start/heartbeat/completion/failure, and total timing. The report records file count, source bytes, shard distribution, and total elapsed time.
- Production Global Analysis and inventory workflows were not modified. No production artifacts/checkpoints are written by the benchmark.
- Commits on `datascrip`: `a1cb2033`, `8e443b40`, `3962a761`, `4dc6b73f`, `8052f1ae`, `39085b31`, `d42fb61c`, `b5ec379d`.
- Regression verification: NAV Agent Tests run [47308418606](https://github.com/ayabenz/nav2015-agent/actions/runs/47308418606) passed **290 tests, 1 skipped** on commit `39085b31`. Follow-up test run [47308592815](https://github.com/ayabenz/nav2015-agent/actions/runs/47308592815) is running for the final size-balanced shard change.
- The standalone benchmark itself has **not** been dispatched after this redesign; actual six-worker runtime and benchmark artifact remain unverified. Next action: verify run `47308592815`, then manually run the standalone workflow and inspect its live logs/report. Do not infer speedup before that run completes.


### Follow-up verification — 2026-12-04
- Final size-balanced six-worker code passed NAV Agent Tests run [47308592815](https://github.com/ayabenz/nav2015-agent/actions/runs/47308592815): **290 passed, 1 skipped**.
- The standalone benchmark has not been manually dispatched, so its actual six-worker processing time and uploaded report are still pending.
- The matching workflow definition was synchronized to `main` in commit `e88988bac8780b44dcd9beec44e44dd0295a55eb`; it checks out the latest `datascrip` branch before executing.
- Changing the shared analyzer interfaces and benchmark workflow changes the canonical analysis fingerprint. Incremental Source Analysis run [47308282944](https://github.com/ayabenz/nav2015-agent/actions/runs/47308282944) is pending on the intermediate analyzer commit `3962a761`; it must not be treated as evidence for current HEAD until a matching current-fingerprint artifact is produced.


## 2026-12-04 — Production Global Analysis now uses six workers

- Branch: datascrip; latest implementation commit: 9ec1a8b7.
- Production workflow .github/workflows/datascrip-global-analysis.yml passes --parallel-global-analysis to nav-intel inventory --global-analysis-only.
- The source scan reads archive TXT members once, splits NAV OBJECT blocks, creates one shared Table/Query catalog, and runs exactly six size-balanced process workers. Worker outputs are merged before the unchanged CALL mapping, invocation graph, coverage, trace, catalog, summary, manifest, checkpoint and artifact stages.
- Live logs include archive member read completion, object split progress, main heartbeat, worker-stage progress/heartbeats, and merge completion.
- Focused integration fixture exercises six real processes; NAV Agent Tests [47323284336](https://github.com/ayabenz/nav2015-agent/actions/runs/47323284336) passed 291 passed, 1 skipped.
- Incremental Source Analysis [47322940634](https://github.com/ayabenz/nav2015-agent/actions/runs/47322940634) is already in progress for the new analyzer fingerprint. It has completed ingestion and symbol indexing and is rebuilding semantic diff. This run was auto-triggered by the existing fingerprint contract; do not start another.
- Autonomous Runner [47323284337](https://github.com/ayabenz/nav2015-agent/actions/runs/47323284337) is queued. Continue by inspecting that existing run and the Incremental Analysis handoff; verify whether it dispatches production Global Analysis. Do not manually dispatch a duplicate.
- Full production Global Analysis and its artifact are still unverified. Do not mark this integration end-to-end VERIFIED until the production run completes and its manifest/artifact validates.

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

## Stage 15 full-regression handoff — 2026-12-14

- Focused Knowledge Lifecycle Validation #49213966472 **SUCCESS**, all lifecycle/audit/planner/graph steps passed; historical baseline and current Hardened candidate catalog verified independently with exact drift (379 report hashes, 785 source hashes, 785 analysis fingerprints). Production planner intentionally returns `blocked` / `migration_acceptance_incomplete`.
- Full regression #49214300183 **FAILED**: 1197 passed, 1 failed, 1 skipped, 6931 subtests passed. Only failing test `test_stage9_source_identity_and_freshness` incorrectly pinned historical Stage 9 fingerprints against newer Hardened manifest. Commit `81d6482` now checks historical reconstruction_state and current candidate_manifest separately, retaining immutable values.
- Explicit full regression request `.github/stage15-full-regression-request.json` added; CI trigger wiring commit `e41f82b`, rerun request `0ee0307`. **Currently running:** Knowledge Lifecycle #49214916880; Datascrip Business Process Reconstruction #49214897820. Inspect actual results/logs and fix failures; no pass is presumed.
- Full Stage 15 acceptance, Hardened 10x E2E, selective/full equivalence, and authenticated remote production deployment evidence remain pending. Automatic production rebuild and promotion disabled. Next action: inspect #49214916880 and #49214897820, then continue Stage 15 acceptance gates.

## Stage 15 full regression closure and next gates — 2026-12-14

- Knowledge Lifecycle Validation [#49214916880](https://github.com/ayabenz/nav2015-agent/actions/runs/49214916880) **SUCCESS** at `0ee0307700496f6bfe906ef1c2a818c9b0b2fc36`: 237 focused tests passed; actual full pytest 1198 passed, 1 skipped, 6931 subtests passed in 118.00 seconds; full-regression receipt produced. Current and pinned historical candidate catalogs audited independently, with 379 report digest, 785 source SHA and 785 analysis fingerprint differences explicitly recorded (not equivalent).
- Datascrip Business Process Reconstruction [#49214897820](https://github.com/ayabenz/nav2015-agent/actions/runs/49214897820) **SUCCESS** at `81d6482eed4e987ae68d8ddacc0f7d82c0edc6b9`; Stage 9 historical reconstruction and current Hardened candidate fingerprints remain distinct.
- Stage 15 **OPEN**. Remaining mandatory acceptance: representative real-source selective/full output equivalence, complete Hardened 10x E2E timing and digest/provenance parity, remote authenticated MCP deployment evidence, promotion/rollback and recovery. CI full regression is not evidence for these missing gates. Automatic production rebuild/promotion remains disabled (`ci/knowledge-lifecycle-policy.json`).
- Next executable work: inspect selective/full equivalence workflows and immutable artifacts; establish exact compatible baseline/current run pairs and real-source perturbation tests; verify Hardened full pipeline timings and output digests. Authenticated remote deployment requires credentials/authorization and must not be simulated.

## Stage 15 lifecycle regression verification — 2026-12-14

- Knowledge Lifecycle Validation [#49217148281](https://github.com/ayabenz/nav2015-agent/actions/runs/49217148281) **SUCCESS**, branch `datascrip`, head `7b31831d9f8666853a185170d430f9a2430bacae`; job `validate` completed successfully. Artifact `knowledge-lifecycle-validation-49217148281` ID `16718319871`, GitHub-reported digest `sha256:6b4a8dc21e4f7452551e98fa7060b209b65ec387093e313b4664818b9526697b` (archive bytes not independently rehashed).
- Verified job steps: isolated real-source selective/full differential, lifecycle contracts, full integration regression, current/historical candidate integrity, orchestration decision, graph bundle restoration, active generation planner contract all succeeded. `Full integration regression` executed rather than being skipped.
- Skipped conditional steps: prior snapshot receipt discovery, real-source staged generation build/consume, observed active generation identity verification, and checkpoint recovery against staged receipts. A green run does **not** satisfy those missing end-to-end gates.
- `EXECUTION_STATE.json` still tracks the separate 12-stage unified retrieval workstream, not Stage 15; do not mistake its completed entries for Stage 15 acceptance. `MASTER_PLAN.md` retains unchecked Stage 15 acceptance tasks.
- **Next actions:** exercise conditional staged generation and checkpoint recovery with verified input snapshot; verify artifact bytes/lineage and Hardened end-to-end selective/full output/timing parity; run authenticated remote MCP verification and rollback/recovery acceptance; reconcile Stage 15 authoritative status and handoff only after evidence. Automatic production rebuild/promotion remains disabled.

## Stage 15 explicit acceptance run — 2026-12-14

- [Knowledge Lifecycle Validation #49218008952](https://github.com/ayabenz/nav2015-agent/actions/runs/49218008952) **SUCCESS**, exact HEAD `3dac1917ffde4f8f2ef945458359d3e23497014f`. Explicit request exercised full integration regression, historical validation discovery, real-source staged generation build/consume, unproved active generation rejection, and checkpoint recovery: all steps passed. Prior workflow-only change run #49217998257 also SUCCESS.
- Artifact ID `16719619689` (`knowledge-lifecycle-validation-49218008952`), GitHub-reported digest `sha256:4807f3fc6c910c769f038e7ab9760e523ea8d6934452b664e5e9b9330efa7702`; archive bytes not independently rehashed.
- This validates **isolated** staged generation and recovery, not authenticated remote MCP deployment, production promotion/rollback, or complete Hardened 10x E2E performance and provenance equivalence. Stage 15 remains OPEN; automatic production rebuild remains disabled.
- Next: inspect acceptance receipts and complete Hardened E2E timing/digest parity, authenticated remote deployment and rollback/recovery proof; reconcile Stage 15 checklist only when supported by evidence.

## Stage 15 isolated atomic rollback contract — 2026-12-14

- [Knowledge Lifecycle Validation #49219135078](https://github.com/ayabenz/nav2015-agent/actions/runs/49219135078) **SUCCESS** at `9daff584ed0b92725a3312634dad0616e6fbcb9e`. New `Exercise atomic promotion rollback and stale-state rejection in isolated store` step **SUCCESS**. Tests two sequential generation promotions, stale promotion rejection, rollback to the exact previous generation bytes and stale rollback rejection.
- This run was focused: full integration regression, real-source staged generation and checkpoint recovery were intentionally skipped. The prior explicit full acceptance [#49218008952](https://github.com/ayabenz/nav2015-agent/actions/runs/49218008952) passed those separate gates at `3dac1917ffde4f8f2ef945458359d3e23497014f`.
- Isolated rollback contract uses synthetic verification evidence; it **does not** prove authenticated remote MCP deployment or production rollback. Hardened complete E2E timing/output equivalence and authenticated remote acceptance remain outstanding. Automatic production rebuild disabled; Stage 15 OPEN.

## Stage 15 Hardened E2E timing baseline and acceptance gap — 2026-12-14

- Inspected successful Hardened [#49209121907](https://github.com/ayabenz/nav2015-agent/actions/runs/49209121907): prepare 03:59:44–04:00:59 UTC, bootstrap 04:01:02–04:02:21, workers from 04:02:23 until last shard 04:14:59, aggregate 04:15:02–04:20:15, finalizer 04:20:18–04:20:25. Approximate wall-clock from first job start to finalizer completion **20m41s**, not 10x proof. All 38 jobs reported, stage-knowledge was skipped (opt-in). Do not equate this with a warm-cache comparison or production acceptance.
- Hardened workflow's `stage-knowledge` is explicitly opt-in (`workflow_dispatch` input `stage_knowledge_generation`) and conditioned on full-candidate scope, prepare success and aggregate/zero-work success; benchmark push alone does not request staging. Production policy remains `automatic_production_rebuild: false` and `migration_acceptance_receipt: null`.
- Follow-up: collect comparable cold/warm Hardened runs on identical immutable input fingerprints with aggregate digest/provenance parity; verify actual stage-knowledge output and authenticated remote deployment before promotion. Do not claim 10x from isolated 19.4x parser benchmark.

## Stage 15 Hardened benchmark failure diagnosis — 2026-12-14

- Warm-cache benchmark [#49219426952](https://github.com/ayabenz/nav2015-agent/actions/runs/49219426952) at `471324827012e122869253f93497f035fae40a43` **FAILED** in `prepare` after 44 seconds; no workers or aggregate executed, therefore no E2E timing/digest parity can be claimed.
- Root cause from job `151417382770`: `Verify all changes since Extended Validation using local Git history` refused six changes after pinned Extended Validation SHA `600cee91b66b46d4cc44b71ee15e1d37c7d4a945`: `.github/workflows/datascrip-business-process-reconstruction.yml`, `.github/workflows/knowledge-lifecycle-validation.yml`, `tests/test_bpr_reconstruction_workflow.py`, `tests/test_incremental_full_equivalence.py`, `tests/test_knowledge_lifecycle.py`, `tests/test_knowledge_snapshot.py`.
- This is a correct fail-closed provenance gate; do **not** whitelist changes or rerun identical benchmark. Required recovery: obtain new exact-commit NAV Agent Tests and Incremental Analysis evidence, run Extended Entry-point Validation against their pinned source commit, regenerate Global Analysis with its verified lineage, then rerun Hardened and compare receipts. Existing `nav-extended-entrypoint-validation.yml` requires successful Incremental Analysis run ID and pinned SHA and cannot be replaced by the passing Knowledge Lifecycle Validation alone. Production rebuild disabled, Stage 15 OPEN.

## Stage 15 verified revalidation chain and candidate reuse blocker — 2026-12-14

- Full NAV Tests #49220199568 SUCCESS (`bf38379e611fffa96046783ed944beb0a7b60917`) after sparse checkout baseline fix `b59accbe75c44bbabf04c9cb6fb161028044d3da`.
- Explicit continuation #49220962620 SUCCESS; Source Object Cache #49220988186 SUCCESS (artifact ID 16721071962, GitHub digest sha256:040af154bdc2297829a08a8ab9e0abc02877d0810ce91c65b939e63e8dcab101); Incremental Analysis #49221042018 SUCCESS; Extended Entry-point Validation #49221173942 SUCCESS; Global Analysis #49221316253 SUCCESS.
- Hardened #49221422279 FAILED in `prepare` job `151423708870`, `Validate Global Analysis and build pending candidate matrix`: `ValueError: Reusable artifact source revision mismatch without cross-revision proof`. Reusable manifest discovery incorrectly accepted matching Global Analysis fingerprint with differing `source_commit_sha`; planner correctly rejected it. Fix commit `05f7d8265f66e99c593ba6a17357aec934c88ef8` enforces exact source commit at discovery for matching fingerprint, failing closed to rebuild rather than unsafe reuse. Fix not yet CI-validated. Next: focused validator regression test, NAV Tests for fix commit, then revalidate and rerun Hardened against compatible provenance; measure actual E2E timing/digest parity. No remote MCP deployment attestation; Stage15 OPEN; production rebuild disabled.

## Stage 15 Hardened aggregate recovered — 2026-12-14

- NAV Agent Tests #49225101512 SUCCESS at `3ca2ade89f2c3592c358b2bee61fffa6cd46a9f9`; Knowledge Lifecycle Validation #49225092378 SUCCESS.
- Explicit continuation #49225718058, Source Object Cache #49225744949, Incremental #49225797187, Extended #49225916228, Global #49226045729 all SUCCESS.
- Hardened #49226170845 SUCCESS: 32/32 worker shards, prepare/bootstrap/aggregate SUCCESS, no failed jobs; `stage-knowledge` SKIPPED. Published candidate registry/report commit `0259e53cb65a` (verify full SHA before referencing as immutable input). Candidate aggregate snapshot artifact ID `16724197475` (name `candidate-aggregate-snapshot-49226170845-1`); per-candidate result and manifest artifacts also exist.
- Prior Hardened #49222851037 completed all workers but aggregate publication failed due to overly broad source-input drift check: only `.github/stage15-validation-request.json` and generated `reports/datascrip/business_process/batch_state.json` differed. Fix `4ba912950cf9ce0b299c8193f2461acc2e226708` excludes only those two orchestration/checkpoint paths; core inputs remain compared. Revalidation above proves aggregate publication succeeds.
- **Stage 15 OPEN**: successful full Hardened rerun is not artifact recovery/no-recompute proof. Pending: resume successful worker artifacts after aggregate-only failure with exact checksum/provenance, real-source selective/full equivalence and 10x E2E performance evidence, atomic promotion/rollback/recovery and authenticated remote MCP deployment attestation. Automatic production rebuild/promotion must remain disabled.
- **Next action:** implement and test aggregate-only retry from immutable per-shard artifacts (without re-running 785 candidates), with checksum/manifest compatibility gates and fallback; then CI and differential acceptance. Do not treat successful worker or aggregate run as Stage 15 completion.


### 2026-12-14 — Stage 15 aggregate recovery provenance checkpoint
- Recovery downloader guard commits: 9db131b, 5909b34, be688d2, 88e0180. Source run selection is fail-closed, validates completed dispatch, pinned source SHA, successful prepare/bootstrap, and contiguous successful worker shards; per-artifact size and GitHub SHA-256 are validated during download. Tests: 290907e, 8de3925, 0ab3ee2, bafce0e.
- NAV Agent Tests #49230921238 SUCCESS; Knowledge Lifecycle Validation #49230910760 SUCCESS. Latest NAV Agent Tests #49231814639 was in progress at checkpoint; do not mark accepted before completion.
- Stage 9 regression test correction b4e71b9 preserves historical reconstruction identity while allowing later immutable Hardened generations; NAV Tests #49230126896 SUCCESS.
- IMPORTANT: Cross-run recovery is NOT wired into the Hardened aggregate workflow. The GitHub metadata verifier is currently called only if CANDIDATE_ARTIFACT_RUN_ID is set; no trusted workflow input supplies it. The verifier must additionally establish the exact expected candidate artifact set and fingerprint provenance, rather than rely on self-asserted environment values. Do not activate production rebuild.
- Next actions: implement a dedicated aggregate-only workflow dispatch using immutable pinned source, authenticated run metadata and exact candidate inventory, download original candidate/global/reuse artifacts, run existing merge and summary, compare output digests with full-run baseline, test fail-closed cases and publish only under existing concurrency-safe guard. Verify zero worker jobs in recovery run; checkpoint CI and artifacts. Stage 15 remains OPEN.


### 2026-12-14 — Aggregate-only retry workflow implementation
- Added .github/workflows/nav-hardened-aggregate-only-retry.yml (commit 5beb9a2). Explicit workflow_dispatch source_run_id only. Uses GitHub REST reRunWorkflowFailedJobs on the SAME failed Hardened run after validating workflow identity, repository, branch, completed failure, successful prepare/bootstrap, contiguous successful worker shards, exactly one failed job (aggregate), and retry budget. Does not create worker jobs or enable automatic production rebuild.
- Added static workflow regression contract test 0e9ddd1 and triggered NAV Tests via e19f79b. At checkpoint NAV Tests #49233255431 queued, Knowledge Lifecycle Validation #49233243915 in progress. Prior NAV Tests #49232603934 and lifecycle #49232595553 SUCCESS.
- Historical failed Hardened #49222851037 has 32 successful worker jobs and only aggregate failed, but its original aggregate implementation predates the publication guard fix. Do NOT retry blindly: a failed-jobs rerun executes the same original workflow revision and may repeat deterministic failure. The new retry path is intended for transient aggregate failures on compatible revisions.
- Still OPEN: demonstrate end-to-end retry on an eligible failure with exact artifact preservation; test retry API permissions, no worker recomputation, output digest equivalence; implement cross-run recovery when aggregate code must change, immutable generation staging/rollback, and authenticated remote production acceptance. Stage 15 not accepted; automatic production rebuild remains disabled.


### 2026-12-14 — Aggregate retry artifact retention gate
- NAV Agent Tests #49233255431 SUCCESS; Knowledge Lifecycle Validation #49233243915 SUCCESS (aggregate-only retry contract).
- Commit 7b459e7 adds GitHub API pagination over source-run artifacts and requires complete nonempty unexpired one-to-one candidate-result/candidate-manifest pairs plus source-run Global Analysis artifact before invoking reRunWorkflowFailedJobs. Test f509fcc; NAV Tests triggered by 1479daf, pending verification.
- This retry path handles transient aggregate-only failure within the same immutable source run. It cannot apply code fixes to the original workflow revision. Cross-run reconstruction with new aggregator code remains a separate open acceptance item.
- No eligible transient failure has yet been replayed and verified; no claim of worker-free end-to-end recovery or Stage 15 completion. Production rebuild remains disabled.


### 2026-12-14 — Batched testing policy and authenticated recovery candidate count
- Commit bd7c16a removes push trigger from NAV Agent Tests python-tests.yml; NAV full suite is now weekly or explicitly manually dispatched, while PR change-based tests remain. Do not change ci/nav-test-batch.json per small commit or trigger full suite until a meaningful acceptance batch. User explicitly required this efficiency correction.
- Recovery verifier now requires EXPECTED_PENDING_COUNT equal to sum of authenticated successful source worker shard candidate counts (3fad762, corrected regex fd55653); test a6bccb7 covers partial recovery refusal and exact match. Prevents silent partial cross-run downloads. Existing same-run path unchanged.
- Knowledge Lifecycle Validation #49236130329 pending after changes; do not assert new gate passed until complete. NAV Agent Tests #49235567745 SUCCESS was for prior revision.
- Still OPEN: wire complete cross-run aggregate-only reconstruction (pinned code, source-run Global Analysis and reusable index, authenticated exact fingerprint/provenance, summary and publication guard), verify E2E digest equivalence and no worker recomputation; finish Stage 15 selective/full and remote deployment acceptance. Automatic production rebuild remains disabled.


### 2026-12-14 — Latest-attempt recovery provenance, batched CI
- Knowledge Lifecycle Validation #49236130329 SUCCESS for prior recovery-count batch. No NAV full-suite dispatch for this batch.
- Commits a6e3715/e38341a: recovery metadata verifier requests GitHub jobs with filter=latest, requires uniquely successful prepare/bootstrap and rejects duplicate jobs across attempts. Added focused regression tests; not yet independently executed. No NAV full suite requested.
- Next acceptance work: cross-run aggregate-only rebuild on new code using source-run artifacts with authenticated fingerprints, immutable staging and digest equivalence; retain production rebuild disabled until Stage 15 accepted.


### 2026-12-14 — GitHub dispatch-input omission recovery fix (batched)
- GitHub run #49222851037 REST metadata exposed immutable head_sha but did not expose inputs. Previous pinned-input-only recovery guards could reject every such run. Python recovery verifier now permits exact GitHub-authenticated run.head_sha == expected SOURCE_SHA only when dispatch pinned input is absent (bf32955); mismatching explicit pinned input always rejects. Same-run retry workflow uses authenticated head_sha as missing-input fallback (057798b). Regression tests 4d25d3c added.
- Recovery verifier previously strengthened to request filter=latest jobs and reject duplicate prepare/bootstrap; aggregate retry rejects malformed worker names and duplicate job identities.
- No NAV Agent Tests full suite dispatched. Focused Knowledge Lifecycle Validation #49237094353 in progress, #49237240069 pending at checkpoint; do not claim these passed. Production rebuild remains disabled.
- Remaining critical Stage 15 work: authenticated cross-run aggregate reconstruction using current code, complete candidate/global/reuse artifacts, immutable staging and rollback, selective/full equivalence, remote deployment evidence. Stage 15 OPEN.


### 2026-12-14 — Real failed-run eligibility audit, recovery dispatch SHA attestation
- Verified via GitHub latest jobs API: Hardened #49222851037 has 32 successful worker shards totaling 785 candidates, successful prepare/bootstrap, failed aggregate, skipped stage-knowledge. This is a candidate for cross-run recovery with new aggregate code, NOT for blindly rerunning old deterministic aggregate revision.
- Focused Knowledge Lifecycle Validation #49237094353 and #49237271755 SUCCESS. No NAV Agent Tests full suite triggered.
- Commit bb08078 requires authenticated dispatch head SHA even when pinned expected_commit_sha is separately supplied in aggregate-only retry workflow. Previous recovery SHA fallback tests commit 4d25d3c.
- Next: build actual cross-run aggregate-only execution path (do not rerun workers), validate complete 785 result+manifest pairs and Global Analysis digest/provenance, reconstruct aggregate using current code in isolated staging, compare full-run digest and validate rollback; only then consider promotion. Stage 15 OPEN and automatic production rebuild disabled.


### 2026-12-14 — Cross-run artifact inventory completeness gate
- Commit 3002113 extends authenticated cross-run verifier: paginates original run artifacts; requires exact result/manifest candidate ID sets, unique nonexpired nonempty artifacts, result count equal to authenticated worker matrix, and original Global Analysis artifact. The downloader already checks outer artifact SHA-256; this new preflight prevents partial manifests before download.
- Commit 8034c5b updates verifier fixtures to model artifact API pagination and adds missing-manifest rejection test. Knowledge Lifecycle Validation #49237626216 in progress at checkpoint; not yet verified. No NAV full suite dispatched.
- Critical pending: actual cross-run aggregate workflow with pinned new aggregator revision, Global Analysis fingerprint attestation from source artifact, immutable generation staging, digest equivalence and rollback. Do not claim full E2E recovery or Stage 15 acceptance. Production rebuild remains disabled.


### 2026-12-14 — Recovery digest metadata acceptance
- Knowledge Lifecycle Validation #49237626216 FAILED (2 stale mock artifact fixtures); corrected fixture batch #49237657420 SUCCESS at commit 8034c5b. This is verified focused validation, not full Stage 15 acceptance.
- Commit cee7743 requires valid sha256:64hex digest metadata on every recovered candidate result, candidate manifest, and Global Analysis artifact. Commit 182a0fc updates test fixtures and adds digest-contract assertion. New focused validation #49238150554 in progress and #49238165623 pending at checkpoint.
- Remaining P0: dedicated new-code cross-run aggregate execution, source Global Analysis contents/fingerprint proof, generation staging, equivalence and rollback E2E. Automatic production rebuild stays disabled. NAV full suite not triggered.


### 2026-12-14 — Digest fixture CI failure diagnosed
- Focused CI #49238150554 and #49238165623 FAILED: four tests in test_download_current_run_candidate_zips.py because mock candidate-manifest and Global Analysis artifacts omitted digest metadata. Root cause confirmed in job #151478330685 logs; implementation gate correctly rejected missing digests.
- Commit d23190c adds sha256 digest to all fixture artifact types. Focused CI #49238608669 queued at checkpoint; no acceptance claim pending result. NAV full suite not dispatched.
- P0 remains actual cross-run aggregation with current code and verified source artifacts. No automatic production rebuild.


### 2026-12-14 — Dedicated read-only cross-run preflight
- Focused Knowledge Lifecycle Validation #49238608669 SUCCESS after digest fixture repair.
- Authenticated GitHub API source #49222851037 reports 1610 artifacts; first page includes candidate result/manifest pairs with nonexpired SHA-256 metadata. Full pagination verification not yet executed against live source.
- Commit 1804f88 adds manually dispatched .github/workflows/nav-hardened-cross-run-recovery-preflight.yml: verifies authenticated source SHA, successful worker matrix, expected candidate count, complete result/manifest artifact inventory and Global Analysis presence. It is intentionally read-only: no ZIP downloads, aggregation, publication or deployment. Commit bf4f941 adds static safety contract test.
- This preflight has NOT been dispatched; no proof of its live completion yet. The actual current-code cross-run aggregate, fingerprint attestation, equivalence, immutable staging and rollback remain OPEN. Automatic production rebuild disabled.


### 2026-12-14 — Full source artifact metadata inventory verified
- GitHub authenticated artifacts API fully paginated source Hardened run #49222851037: 1610 artifacts, 785 candidate-result, 785 candidate-manifest, exactly matching suffix sets, 1 candidate-global-analysis artifact, zero missing/expired/empty/missing-digest artifacts. Source run GitHub head_sha daab33fe6be2a81feab1e390c9039b71bed5d6b2. This verifies outer metadata only, not ZIP content or fingerprint equivalence.
- Knowledge Lifecycle Validation #49239012883 SUCCESS. Commit 4e6f892 adds an immutable JSON preflight receipt upload with explicit aggregate_executed=false and production_promoted=false. Commit a867537 adds static test.
- Preflight workflow has not been dispatched; no current-code aggregate recovery performed. Next: execute preflight with source run 49222851037, source SHA daab33fe6be2a81feab1e390c9039b71bed5d6b2, expected pending count 785; then implement current-code isolated aggregate replay with authenticated fingerprint source, equivalence and rollback. Production rebuild disabled.


### 2026-12-14 — Preflight attestation scope corrected
- Focused Knowledge Lifecycle Validation #49239352966 SUCCESS.
- Read-only preflight receipt previously described metadata as verified but did not explicitly distinguish unverified fingerprint and ZIP content. Commit f844c4f adds fingerprints_verified=false and zip_content_verified=false, and names placeholder fingerprint values as unattested; commit 540340a adds contract test.
- Cross-run source #49222851037 complete artifact metadata inventory (785 result + 785 manifests) verified through authenticated paginated API. This does NOT prove content/fingerprint equivalence or production acceptance.
- Still blocked on actual isolated aggregate recovery replay, fingerprint anchoring, rollback, and E2E acceptance. Workflow dispatch action is not available through current GitHub connector; preflight not launched. Automatic production rebuild disabled.


### 2026-12-14 — Isolated cross-run aggregate replay implementation
- Knowledge Lifecycle Validation #49240002462 SUCCESS (preceding code). Source run #49222851037 authenticated latest job inventory: 32 successful workers totaling 785 candidates; prepare/bootstrap success, aggregate failure. 785 complete artifact pairs.
- Commit c96458c introduces manual .github/workflows/nav-hardened-cross-run-aggregate-replay.yml, read-only GitHub permissions and isolated runner. Downloads all source candidate ZIPs with existing GitHub SHA-256 checks, downloads source Global Analysis, runs current-code merge and consolidated summary, uploads nonpublishing receipt with manifest digest and explicit equivalence_verified=false. No worker rebuild, registry push, production promotion or deployment. Commit ecd2b9b adds static boundary test.
- NOT YET EXECUTED: replay inputs require source run ID/SHA, 785 pending count, authoritative total candidate count and exact global/analyzer fingerprints. Caller-provided fingerprints must still be anchored to authenticated source evidence before any acceptance; current replay checks ZIP content consistency but does not independently prove source fingerprint inputs. No dispatch tool available. No equivalence or rollback acceptance.
- Production automatic rebuild remains disabled. Next: verify focused CI, retrieve source authoritative fingerprint receipts, dispatch replay, inspect actual receipt and compare outputs to full reference before any promotion.


### 2026-12-14 — Replay provenance hardening
- Knowledge Lifecycle Validation #49240772890 SUCCESS for prior replay implementation.
- Commit 0278f09 adds explicit source Global Analysis catalog uniqueness/expected-count check, downloaded ZIP count check, and resulting registry manifest source SHA/global fingerprint/analysis fingerprint validation before nonpublishing replay receipt. Commit 411aa37 adds focused static contract test.
- Remaining: source fingerprint values are caller inputs and not yet independently authenticated from source Global Analysis/worker manifest; must anchor before acceptance. No actual replay dispatched (connector cannot dispatch workflows). Production automatic rebuild disabled.


### 2026-12-14 — Recovered ZIP provenance validation
- Knowledge Lifecycle Validation #49240772890 SUCCESS; #49241187130 IN_PROGRESS at inspection.
- Source run #49222851037 candidate result artifacts show expires_at in 2027-01-13, not expired.
- Commit d8d483f adds mandatory pre-merge inspection of EVERY recovered candidate ZIP: one candidate_metadata.json, candidate identity belongs to authenticated source catalog, no duplicate identity, embedded source_commit_sha equals authenticated run SHA, global/analysis fingerprints match requested values, fingerprint contract v3. Commit 7130034 adds static test.
- This anchors supplied fingerprints to digest-verified ZIP content from authenticated source run, but cross-run replay has NOT been dispatched, and selective/full equivalence, rollback, remote deployment and production acceptance remain OPEN. Automatic production rebuild disabled.


### 2026-12-14 — Urgent Global Analysis retention blocker
- Verified Knowledge Lifecycle Validation #49241345685 SUCCESS (prior code).
- Authenticated GitHub API: source Hardened run #49222851037 authoritative candidate-global-analysis-49222851037 artifact is currently unexpired, size 12,326,347 bytes, expires_at **2026-12-15T05:55:16Z** (12:55:16 WIB). Candidate result/manifest artifacts expire in January 2027. The Global Analysis retention window is the immediate recovery blocker.
- Commit 3f7f594 adds fail-fast API check requiring exactly one nonexpired, nonempty, SHA-256-digested authoritative Global Analysis before downloading 785 ZIPs. Commit 5d564ef adds regression contract test.
- URGENT NEXT ACTION: dispatch isolated cross-run aggregate replay while source Global Analysis still exists; preserve source Global Analysis in immutable, digest-verified long-retention storage or regenerate only with proven equivalence. No workflow dispatch capability in current connector, so NOT executed here. Stage 15 OPEN; automatic production rebuild disabled.


### 2026-12-14 — Source Global Analysis rescued and retention fixed
- Commit b48cf5a changes candidate-global-analysis upload retention from 1 to 30 days for future Hardened runs; commit 1578ae8 adds regression guard.
- Downloaded authoritative artifact #16722200673 from failed Hardened run #49222851037 into current conversation attachment candidate-global-analysis-49222851037.zip (12,326,347 bytes); independently computed SHA-256 789aaafcfc36a476e6fad917813f20056eb239d897755e60341ee98a3155fbb7, EXACT match to GitHub authenticated artifact digest. ZIP contains candidate_catalog.json, global_analysis_summary.json, etc.; catalog has 785 candidates. Source original artifact expiry 2026-12-15T05:55:16Z.
- IMPORTANT: Conversation attachment is NOT durable GitHub production artifact storage. User may download the saved ZIP. Restore into immutable durable store with recorded checksum before accepting Stage 15 recovery.
- Replay has NOT executed. Next: verify CI for retention change; source fingerprint discovery and authenticated 785 result ZIP recovery, replay/equivalence, rollback, remote deployment evidence. Production automatic rebuild disabled.


### 2026-12-14 — Recovery replay SHA identity correction
- Inspected locally preserved and GitHub-SHA256-verified artifact candidate-global-analysis-49222851037.zip. Its manifest.json schema_version=3, complete=true, source_commit_sha=f565289c909261ae48bf228cb8eb781d135b1f46, global_analysis_fingerprint=2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6. Catalog contains 785 candidates. Authenticated GitHub Hardened run head_sha=daab33fe6be2a81feab1e390c9039b71bed5d6b2. These are DISTINCT SHA identities.
- Commit 3268874 fixes isolated replay to authenticate run head using source_sha while using source_commit_sha for per-ZIP provenance and merge. Validates source Global Analysis manifest complete/schema, source commit and global fingerprint. Commit bdcc708 adds static test.
- Focused Knowledge Lifecycle Validation #49242138006 SUCCESS; #49242806432 IN_PROGRESS at inspection. No actual replay executed; equivalence, rollback, remote deployment evidence still OPEN. Production automatic rebuild disabled.


### 2026-12-14 — Authenticated recovery lifecycle plan rescued
- Verified Knowledge Lifecycle Validation #49242806432 SUCCESS.
- Downloaded source candidate-lifecycle-plan-49222851037 artifact #16721184021, SHA-256 0716757b564c52eb8ff813c8ea8cb016fc515787ebc376485c59fa7e76f76594 exactly matches authenticated GitHub digest.
- Source lifecycle plan: rebuild=785, reuse=0, retire=0; source_commit_sha=f565289c909261ae48bf228cb8eb781d135b1f46, global_analysis_fingerprint=2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6, legacy_analysis_fingerprint=f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06.
- Commit ddc08f6 now downloads original immutable source lifecycle plan and requires its source/global/legacy-analysis fingerprints match replay inputs. Commit 63279b8 adds focused regression guard. This closes caller-only fingerprint self-assertion but not execution acceptance.
- Replay dispatch inputs now grounded: source_run_id=49222851037, source_sha=daab33fe6be2a81feab1e390c9039b71bed5d6b2, source_commit_sha=f565289c909261ae48bf228cb8eb781d135b1f46, expected_pending_count=785, expected_candidate_count=785, global_fingerprint=2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6, analysis_fingerprint=f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06.
- NEXT: dispatch nav-hardened-cross-run-aggregate-replay.yml against datascrip while Global Analysis retained; inspect real result. Replay, equivalence, rollback, authenticated production deployment OPEN; production automatic rebuild disabled.


### 2026-12-14 — Commit-triggered isolated recovery replay RUNNING
- Commit fae8213 adds strictly path-gated push trigger on datascrip for .github/recovery-triggers/replay-49222851037.txt; manual workflow_dispatch remains available. All push replay parameters pinned to authenticated source lifecycle plan. Commit 5cad578 creates trigger marker; no production publishing or automatic rebuild.
- VERIFIED GitHub Actions run #49244246587, event=push, head_sha=5cad578aae7212c6ea4e2c4dbfc9af48188a00ad, status IN_PROGRESS. Checkout/setup Python SUCCESS, Global Analysis early availability check SUCCESS, downloading authenticated candidate ZIPs in progress; no failures at last inspection.
- NEXT: inspect run #49244246587 through completion, diagnose failures, inspect receipt artifact and equivalence evidence; keep Stage 15 OPEN until acceptance, no production promotion.


### 2026-12-14 — Cross-run replay SUCCESS; remaining Stage 15 acceptance
- Run #49244246587 SUCCESS, job #151498053316. 785/785 candidate ZIPs merged, inventory summary completed (87 heuristic clusters; largest 127). Receipt artifact #16731546848 SHA-256 5d79f68cfff47dbe636abcfa76bbac4af749f949850fd26a9e54de2c82a12fa2. See EXECUTION_STATUS.md.
- Replay is isolated, NONPUBLISHING. It does not prove selective/full equivalence or immutable staging/rollback, and provides no authenticated remote deployment evidence. Keep automatic production rebuild disabled.
- NEXT: verify receipt contents and compare against accepted aggregate snapshot where fingerprint/provenance compatible; exercise selective/full equivalence and rollback acceptance. No need to rerun 785 workers for the now-verified aggregate recovery.


### 2026-12-14 — CI regression recovered; temporary replay push trigger retired
- Knowledge Lifecycle Validation run #49247862404 COMPLETED SUCCESS, job #151510229146, focused tests **267 passed, 1 deselected** in 14.77s; fixes three obsolete literal workflow input assertions (c7c7310). Prior failed runs #49245905244 and #49246090170 root-caused and recorded in WORKFLOW_FAILURES.md.
- Cross-run replay #49245937234 SUCCESS; 785 candidate Markdown report hashes identical to reference #49226170845. Authenticated source commit diff f565289...3ca2ade shows exactly four orchestration/metadata files; no source NAV/parser/analyzer changes in this bounded comparison.
- After actual recovery evidence and CI validation, commit 780e0b24c3266297958876c34d639b3c620843ec **removed temporary push trigger and hardcoded replay inputs**, restored workflow_dispatch-only nonpublishing replay. Prevents future accidental replay of expiring artifacts. Full evidence artifact retention 30 days remains.
- Stage 15 acceptance remains OPEN: representative selective/full source/analyzer-change equivalence, immutable generation staging, rollback, authenticated remote deployment and final automatic trigger acceptance not demonstrated. Keep automatic production rebuild disabled.


### 2026-12-14 — Immutable generation failure-path acceptance extension
- Added two explicit negative lifecycle tests in tests/test_knowledge_generation.py, commit 82405d2de7b68be52e3a0945b1a1c130792a0e4c: rollback refuses tampered previous-generation report without active pointer mutation; staging refuses source file checksum drift without active pointer mutation.
- GitHub Actions Knowledge Lifecycle Validation #49248661040 triggered automatically by test path and IN_PROGRESS at inspection, job #151512889481. No acceptance credit until CI result checked.
- Prior real-source selective/full #49247862404 SUCCESS: 1 isolated real-source parity passed, 267 focused passed. Stage15 still OPEN; no automatic production rebuild or production promotion authorized. NEXT: inspect #49248661040, fix any failures; expand analyzer-change equivalence and remote authenticated deployment evidence.


### 2026-12-14 — Analyzer-change fallback and catalog/corruption assertions
- Knowledge Lifecycle Validation #49249062545 SUCCESS, job #151514228523: isolated real-source differential **1 passed in 0.66s**, focused suite **270 passed, 1 deselected in 18.19s**. Analyzer fingerprint trigger gate regression verified.
- Reviewed existing `tests/test_knowledge_lifecycle.py::test_real_source_selective_plan_equals_fresh_full` parameterization: real Datascrip objects 8613 and 9654; source/analyzer/corrupt/addition/deletion cases; existing selective-vs-fresh-full comparison. Commit ba1fb7872c2ea4d690ebef7af4978555bc876303 strengthens acceptance assertions: analyzer change must rebuild both candidates with `unproved_analyzer_compatibility` and no provenance reuse; corruption explicitly yields `corrupt_payload`; addition rebuilds new object; deletion retires removed object.
- Knowledge Lifecycle Validation #49249464045 QUEUED at last inspection; verify result before acceptance credit. These bounded real-source cases do NOT establish a full 785-candidate analyzer-changed rebuild or authenticated remote promotion. Stage15 OPEN; production rebuild disabled.


### 2026-12-14 — Explicit full regression milestone launched
- Knowledge Lifecycle Validation #49249878151 SUCCESS, job #151516958863: isolated real-source selective/full **1 passed in 0.67s**, lifecycle/differential **277 passed, 1 deselected in 22.03s**. Includes six negative promotion-receipt checks and pinned-reader rollback/re-promotion test.
- Explicit Stage 15 full regression request `.github/stage15-full-regression-request.json` advanced to request_id `stage15-full-regression-2026-12-14-05` in commit c8aecb094f7a43805737825e2ee5fd44fcb30ae2. GitHub Actions Knowledge Lifecycle Validation #49250271228 QUEUED at inspection. Workflow's full-regression step must be checked for executed-vs-exact-fingerprint-reused status; do not infer full suite execution from overall success.
- Production remains blocked by migration acceptance; no authenticated remote promotion was performed. Next inspect run #49250271228 jobs/step logs and full regression receipt; resolve failures before acceptance credit.


### 2026-12-14 — Full suite milestone verified
- CI #49250271228 SUCCESS, job #151518287962: 1239 passed, 1 skipped, 6931 subtests passed in 124.01s. Cache miss `full-regression-v1-5b29f8c52745e8f103cea850037ffb49065a83d5bfe651d958c96cc8092b0818`; full pytest actually ran; receipt recorded and cache saved. Focused 277 passed and isolated real-source 1 passed.
- Stage15 OPEN: bounded differential and generation fail-closed tests pass, but full 785-candidate analyzer-change parity, authenticated remote MCP deployment and full automatic trigger/recovery acceptance remain unproved. Do not enable automatic production rebuild. NEXT: implement or obtain authenticated remote deployment verifier and run exact-generation staged verification before any promotion; complete full-scale acceptance with artifact fingerprints and lineage.


### 2026-12-14 — Remote exact-generation verifier implemented (CI pending)
- New `scripts/workflows/verify_remote_generation.py` commit 8541788b20c4570071e335ce4125a9315ed543bf: read-only HTTPS bearer remote MCP health attestation matching immutable staged generation and snapshot, followed by authenticated JSON-RPC initialize. Emits `authenticated_remote_deployment` receipt only on successful matching responses; does not deploy or promote.
- New negative/positive tests `tests/test_verify_remote_generation.py` commit 50533385730d0814cce3c3d137f3d45488538a46; wired to focused lifecycle workflow in d69dcebc1916bed65ff3b7397d60f1a75fe81967.
- Knowledge Lifecycle Validation #49251720329 IN_PROGRESS, job #151523191422 at last inspection. Do not claim verifier tests pass until logs confirm. The test opener is mocked; it is NOT actual remote deployment evidence.
- NEXT: inspect CI #49251720329, fix any failures. Then perform authenticated remote MCP generation verification against an actually deployed generation with credentials/endpoint and exact staged manifest; do not promote based solely on mock tests. Stage15 OPEN, automatic production rebuild disabled.


### 2026-12-14 — JSON-RPC correlation guard syntax repaired, CI pending
- Prior #49252136248 SUCCESS 286 focused passed. New response-ID guard 45f8ae6 introduced literal escaped newline syntax error; #49252687151 and #49252701930 failed at test collection. Corrected in cbf8817c390e5deac29bb6bed85e22edc0d74a2a, tracked in WORKFLOW_FAILURES.md.
- Latest CI #49253139158 job #151527992016 IN_PROGRESS at inspection; check focused suite and audit. Exact response-ID negative cases added in 19c698a2a7f8c8a8b84804daca6dc562b76c9776. No live remote attestation yet.
- NEXT: finish CI, then continue 15.5-15.12 integration and actual remote deployment verification. Production auto rebuild disabled; Stage15 OPEN.


### 2026-12-14 — Stage15 generation artifact handoff wired
- Latest remote verifier focused CI #49253582041 job #151529502320 SUCCESS: 288 passed, 1 deselected; real-source selective/full 1 passed.
- `knowledge-lifecycle-validation.yml` commit cc29638a79b304612861f60e65e04f79f6c8ddab exports immutable generation directories as `stage15-generation-store-<run_id>` artifact only after successful full/explicit validation. No deployment or promotion.
- `stage15-remote-generation-attestation.yml` commit b9310aa9b83ab201a4de29110986c05235cb2f53 restores downloaded `<generation>/generation.json` under `generation-layout/datascrip/generations/<generation>/`, then invokes authenticated read-only remote verifier. Requires matching actually deployed generation and GitHub secret; no automatic production rebuild.
- CI #49254208415 IN_PROGRESS at inspection for lifecycle workflow change. Remote attestation workflow not executed; artifact-producing full validation has not yet been rerun with export logic. Stage15 OPEN. NEXT: verify CI, run explicit full validation if warranted to produce artifact, inspect artifact structure, then authenticate against actual deployed exact generation; continue remaining 15.5–15.12 acceptance gates.


### 2026-12-14 — Railway production build blocker discovered; gated repair PR
- Railway project captivating-reflection, service nav2015-agent: most recent successful production deployment 7c00ba9f-6a0a-4a21-96aa-b2a163b8cd1d (2026-12-12, commit 9dbc6559eb87715a226607a05adf8e1658aa4e18). Later deployment 46e3b210-f000-4a4e-9490-1f84a0ebffbb FAILED in BUILD_IMAGE at commit f6347715b28dd416f5be234ce95ec61745e9d7ac. Railway build log root cause: FileNotFoundError 'git' during `python scripts/workflows/build_knowledge_generation.py`; Dockerfile does not include .github/workflows inputs either. Railway watch patterns exclude docs/workflows; recent deployment events SKIPPED.
- Opened **draft PR #54** `stage15/railway-build-provenance-fix` with explicit validated build commit SHA, Docker copy of workflow fingerprint inputs, and negative tests. **Do not merge/deploy until Railway build ARG availability and container build are verified**. No production changes made.
- Full CI #49254684470 SUCCESS; staged artifact 16735877154, 813 files integrity verified. No authenticated exact-generation remote verification; Stage15 OPEN, automatic production rebuild disabled.
- NEXT: verify Railway build-time RAILWAY_GIT_COMMIT_SHA propagation, run isolated Docker build + tests for PR #54, fix remaining missing build inputs, then gated production authorization and remote attestation. Continue 15.5-15.12 E2E.


### 2026-12-14 — PR #54 verification extension
- Draft PR #54 CI checks SUCCESS: incremental focused #49256635495 job #151539860167, 65 passed; NAV Agent Tests #49256635505 job #151539860373, 1256 passed / 1 skipped / 6931 subtests passed. This is Python regression evidence only, NOT a Docker build.
- PR branch commit 3facff234d61e4c7fcbeff7929dbd43734678443 adds `.github/workflows/stage15-docker-generation-build.yml` to build the production Dockerfile with explicit `RAILWAY_GIT_COMMIT_SHA` and check image receipt. No Docker job/check had appeared by last inspection; verify triggering and actual image result before merge. PR remains draft.
- WORKFLOW_FAILURES.md commit ce046492c994fd0aabaf28bde5f1d5687a22e61e records Railway failure and test evidence. NEXT: run/inspect isolated Docker build, resolve failures and prove Railway build arg, then review promotion gate. Stage15 OPEN, production auto rebuild disabled.


### 2026-12-14 — Docker build repair iteration
- PR #54 isolated Docker workflow #49257662471 job #151543324551 FAILED at `stage_repository` with `ValueError: mixed reconstruction lineage`. Prior `git` error resolved, depgraph provenance passed. Root cause Docker staging omitted `--reconcile`, unlike accepted lifecycle CI.
- PR branch fix commit `34f2f34d8bda9b0d44abcdc34635197836434fa0` adds `--reconcile`. New Docker workflow #49258216911 job #151545228735 IN_PROGRESS at checkpoint; focused #49258217002 IN_PROGRESS; pytest #49258216925 QUEUED.
- NEXT: inspect actual Docker result and image receipt; diagnose/retry failures, verify Railway build argument availability, preserve draft PR and no production promotion. Stage15 OPEN.


### 2026-12-14 — Exact Docker source/analyzer fingerprint parity verified
- PR #54 branch `bb0d0ecc1d0974a4b7dd2dbd2d47bd949dcfae2b`: Docker workflow #49260237367 job #151552097652 **SUCCESS**. Production Dockerfile built staged generation `0f8c2aff25374903328285dae15d89eb04468d1330e1e806f5b7ea7e3d231cd3`; checkout-vs-image `source` and `analyzer` fingerprint diff commands exited 0, receipt check passed. Focused #49260237318 SUCCESS; full pytest #49260237412 IN_PROGRESS at last inspection.
- Proven: exact source/analyzer fingerprint equality for tested PR checkout and image, not entire immutable generation equivalence across different commits or trusted Railway source SHA. Railway build arg injection, remote authenticated MCP, deployment/rollback, selective/full equivalence and Stage15 acceptance remain open. Production rebuild disabled and PR draft.
- NEXT: inspect full pytest final; validate Railway `RAILWAY_GIT_COMMIT_SHA` build ARG availability without promoting; compare image vs lifecycle generation only on exact same source commit and inputs; verify remaining stage criteria. Do not claim full acceptance.


### 2026-12-15 — Staging exact generation recovered from Railway build evidence
- Railway staging deployment `8e48bbba-2aaf-44bf-8fe9-f431cf6735c3` build log reports local receipt `status=passed`, exact immutable generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b`, receipt path `/app/generation-receipt.json`. Runtime and same-image redeploy `03375c19-7153-4840-8395-a6727c628de1` both SUCCESS, staging service online 1/1. Source commit `d5873b43044ee544d5fb33cb2819e542aef5c8ae`.
- Existing `stage15-remote-generation-attestation.yml` requires a matching immutable generation-store artifact, authenticated HTTPS MCP endpoint and bearer token; do not substitute an artifact from a different generation. Staging URL `https://nav2015-agent-staging.up.railway.app/`; Railway variables include `NAV_MCP_BEARER_TOKEN` but value is redacted. No remote authenticated tool call/receipt has been observed for this exact staging generation. Do not claim this passes remote attestation.
- NEXT: obtain a matching generation-store artifact with verified manifest/snapshot for the exact staging generation and execute existing authenticated remote verifier (token through secret only). Then exercise genuine cross-generation rollback/recovery with compatible immutable historical generation and verified provenance, not same-image redeploy. Review strict gate and enabled dispatch E2E. Preserve user waiver of full-scale semantic rebuild, do not enable production auto rebuild or promote without acceptance.


### 2026-12-15 — Remote attestation staging endpoint request fix
- Commit `42c2ad6e213c5743e24582f24759dfa396d9bc55` updates `.github/workflows/stage15-remote-generation-attestation.yml` to take `mcp_url` from the pinned push request (or manual dispatch), restrict it to exact Railway staging/production HTTPS URLs, and pass that resolved URL to the verifier. Previously a push request silently defaulted to production, which could not safely attest a staging generation.
- No workflow was dispatched by this workflow-file-only commit; CI verification of this specific change is PENDING. Do not create an attestation request until an immutable GitHub Actions generation-store artifact matching deployed staging generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b` has been independently verified, and the GitHub Actions secret `NAV_MCP_BEARER_TOKEN` is confirmed configured. Existing generation-store artifact `16735877154` is NOT a match. Do not use production endpoint to attest staging.
- Strict Stage15 acceptance remains OPEN (enabled dispatch E2E and cross-generation live rollback unverified). User waived expensive full-scale semantic rebuild; no Hardened/full rebuild or production promotion was triggered.


### 2026-12-15 — Cross-generation live rollback acceptance continuation
- Authenticated staging MCP rollback triplet already passed: before run 49451736764, old-image rollback run 49451848167, restored run 49451966543. All reported identical generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b`, so this was runtime rollback only, not cross-generation rollback. Evidence in EXECUTION_STATUS.md and commit `0ef451729239007261243d54298d2949ed2a5d76`.
- Addressed runtime generation receipt trust gap: `src/nav_ai/knowledge_snapshot.py` now requires `integrity is True` and exact local authenticated HTTP verification scope in addition to passed status/authentication, commit `799c551335cf1c544e241cb0730b20ca1dff6c5e`. This changes a retrieval implementation input legitimately, yielding a distinct generation when rebuilt; original generation preserved in existing Railway images.
- Triggered Railway staging deployment `c352700c-ab4d-4e48-96f0-74b6e2247f27` at commit `799c551335cf1c544e241cb0730b20ca1dff6c5e`; was BUILDING at checkpoint. Railway also automatically initiated duplicate build `dcc76b1f-c40a-435a-bbfe-743db1aa46f8` for same SHA. Do not trigger another build.
- NEXT: await build/deploy SUCCESS, verify authenticated MCP via existing `.github/workflows/stage15-staging-mcp-probe.yml` with pinned request file, compare generation to old `de27...`. If different, redeploy verified old staging image `deda18e7-4814-43b4-9385-ea828bedc43a` or `7c54872a-427c-4330-a753-159e41f4d422` as appropriate (old image source commit `31b395a`), run rollback probe and verify old generation, then restore new deployment and run final authenticated probe. Keep production untouched and automatic production rebuild OFF. Preserve all three probe receipts and verify distinct generation identities. No Hardened/full-scale regression.


### 2026-12-15 — Verified cross-generation live rollback COMPLETE (staging)
- Replaces prior BUILDING checkpoint: newer deployment `c352700c-ab4d-4e48-96f0-74b6e2247f27` authenticated generation `383f95c0a428c9693a5e31bef9a93117565fea09570b9125bd66e2ff8588993a` run `49452670058` SUCCESS; old-generation rollback `358105d3-3c53-4eef-a5ef-22e9797b814f` generation `de27c1c4345893e28ca565fd2dcba058c9d435c432b13622149568901230353b` run `49452821620` SUCCESS; newer-generation recovery `40f75ce3-c8f5-4a32-8cbd-90e18c0eb772` run `49452941456` SUCCESS. All three issued immutable GitHub artifacts; exact IDs/digests in EXECUTION_STATUS.md. Staging online 1/1, production unchanged.
- NEXT ACTION: independently consolidate immutable attestation artifact contents and source provenance in strict acceptance readiness, account for full-scale semantic equivalence user waiver explicitly, and preserve fail-closed production auto rebuild until accepted. Do not rerun staging rollback or hardened/full suite unnecessarily. Stage15 strict acceptance remains OPEN.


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


### Latest handoff: Codeunit 80 condition/CALL optimizations verified (2026-12-16)
- Branch `optimize-candidate-pipeline`. Latest testing trigger `39e8ae5e99347b59f66f0c669ba8fe1e8291453c` and run `49626545094` succeeded end to end. Baseline `49624054574`; measured CALL phase 16.6→13.8s, condition phase 16.84→15.66s, trace command 65.0→62.6s (single-run comparisons).
- Implemented per-object condition caches and per-worker interprocedural source/callsite indexes; no change to output analysis contract or deterministic ordering. Key commits `548e224e`, `ceb75587`, `7bce2f1a`, `1f1d31da`, `8bab6b86`, `eb5d0172`.
- Downloaded baseline/optimized manifest and result ZIPs, compared 3,104 memoized cache key/value pairs and large uncompressed JSON outside cache. Normalized semantically relevant output matches exactly; run-specific timing, metadata, cache serialization order and raw ZIP ID/SHA differ as expected. All required jobs, Codeunit 80 trace and aggregate completed. Do not claim raw ZIP byte equality.
- Next actionable task: keep verified optimization on testing branch; only evaluate additional measured bottlenecks if requested or demanded by stage plan. Do not rerun full Hardened solely to benchmark this scoped change. Stage/production acceptance remains separate and requires authorization/evidence.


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

### 2026-12-16 — In-progress summary aggregation optimization
- Branch `optimize-candidate-pipeline`, code commit `36b2d54597cfcb61c2e199b05cb4cc608cc066e3`, trigger `50e943595879ede7fc3a50ff58b569e07c28053b`.
- Compare workflow `49634307905` with baseline `49629678319` (summary 186.78s, aggregate 221s, 785 candidates). Check ordered summary, trace/condition counts, digests and candidate coverage; diagnose regressions before acceptance. Preserve production rebuild disabled.

### 2026-12-16 — Summary aggregation verified checkpoint
- Branch `optimize-candidate-pipeline`; latest changes: `36b2d54597cfcb61c2e199b05cb4cc608cc066e3` four-thread ordered aggregation, `e922689643df23bfa1c60f940a80c41c863f4c25` optional native decoder, `43ca73cd692802429c0b6fbfbd07438b2b0a5cbe` aggregate-only orjson installation.
- Workflow runs baseline `49629678319` (187s), threads `49634307905` (174s), threads+orjson `49636407348` (142s), all success. Artifact IDs baseline `16924670241`, threads `16925755081`, native `16923629872`. 790 entries in each; summary JSON and MD identical, cache metrics/clusters identical, 785/785 coverage; SHA-256 JSON `981584d0e239f35a7e1135d10403e34f15d35cbfecd70c4c0aa8de71e9ef74ff`.
- Next bottleneck outside summary computation: 64–170s reusable candidate ZIP download and prepare ~100s. Do not claim production publication.


### Persistent reusable ZIP bundle — pending acceptance (2026-12-16)
- Standalone testing only: workflow commit `bbff7caa`, bundle implementation `56f1abb3`, import fix `4abdd0d5`, full-catalog seed trigger `7ecd7538`.
- Restore prior bundle into existing result cache only after exact validated index size/SHA-256 match; individual fallback retained. Build ZIP_STORED bundle only with complete local registry digest coverage.
- Next: verify seed run and bundle artifact, trigger second all-candidate run, inspect restored count and timings, compare summary hashes with baseline. No production or Hardened changes; acceptance pending.

- Bundle seed run 49638649925: prepare verified 785 reusable, workers skipped, aggregate still running with user-reported 403; logs unavailable (404). Recovery commits cece760c and 0787d8de preserve partial digest-verified bundle on failure and bound download step to 12 minutes. Retry triggered; root cause and acceptance remain unverified.

- 2026-12-16: User requested rollback of single/sharded bundle transport to per-candidate downloads. Workflow adb76d42, downloader 7dd8b5aa (retains shared rate-limit cooldown), inventory utilities 48e36974. Existing bundles retained as historical artifacts; no production change. CI verification pending.

- 2026-12-16: Consolidated raw manifest cache in standalone testing (3019ba81, 711a6984). Seed triggered at 22762918; subsequent full reuse benchmark and lifecycle equivalence pending. Result ZIP transport remains individual. No production change.

- 2026-12-16: Standalone Global Analysis Rust/Python hybrid experiment: optional PyO3 Rust typed receiver scanner (`native/nav_entrypoint_scan`), Python fallback, native parity test and workflow build; implementation 73ea100, workflow trigger 311fb200. Previous Python baseline 38.6s (run 49711460539); recent rollback run 49713122330 took 50.1s, 11/11 semantic equivalence. Native run not yet verified; do not promote to Hardened/production until native build, focused tests, 11/11 canonical semantics, and reproducible performance pass. Next: inspect workflow for commit 311fb200, fix failures, compare per-stage timing and native artifact outputs, then determine whether Rust scanner warrants retention.

- 2026-12-16: Verified standalone Rust hybrid single-job run 49714779612 SUCCESS: 26 focused tests passed, Global Analysis 25.6s, six workers 13.9s, canonical semantic equivalence 11/11 (excluding four runtime-duration fields), peak RSS 608844 kB. Compared with earlier best Python run 49711460539 (38.6s, 22.4s): 33.7% / 37.9% faster respectively. Runner variability not yet isolated; repeat same-revision benchmark before treating speedup as stable. Hardened/production unchanged. Workflow optimization commit e67b4c2, command fix dd3dc2d, trigger e65bb2a.

- 2026-12-16: Hardened standalone testing failure recovery VERIFIED (run 49759632483, SUCCESS). Earlier run 49759266441 bootstrap failed because scripts/workflows/apply_candidate_testing_optimizations.py still patched legacy `import json` after canonical business_inventory.py migrated to orjson; previous checkpoint-specific guard did not match instrumented source. Fixed detection using canonical `import orjson` plus `_json_dumps` marker (commit 2da46196; trigger b280419c). Actual prepare, bootstrap, Codeunit 80 worker, aggregate, finalization all SUCCESS. Aggregate explicitly verified 1 targeted candidate and did NOT publish full inventory; 785-candidate acceptance remains unverified. Artifacts: targeted-smoke-evidence 16979129292, candidate-result-Codeunit_80 16981205737, candidate-manifest-Codeunit_80 16980836006, consolidated-candidate-manifest 16979979979. Production Hardened unchanged. Next: evaluate full-candidate scope separately and compare candidate semantic evidence before promoting optimization.

- 2026-12-16 Candidate tracing optimization experiment (Codeunit 80 ONLY): baseline run 49759632483 SUCCESS, condition=14.25s, CALL-effects=12.40s, candidate=53.21s. Test patch 0b9a0aef reused immutable table ID metadata per condition and filtered verbose per-edge/per-VAR logs, run 49761075504 SUCCESS, condition=18.04s, CALL-effects=14.60s, candidate=68.71s. Follow-up patch 4bcc027b cached parsed global Record variable declarations per object, run 49761985076 SUCCESS, condition=20.56s, CALL-effects=18.60s, candidate=83.98s. Both aggregate targeted smoke checks passed; 128 objects, 998 procedures, 1628 edges unchanged. Artifact byte-level comparison baseline versus follow-up: identical candidate_metadata.json, objects/Codeunit_80.md, process_inventory.md and every top-level object JSON field except traversal_checkpoint.local_analysis_cache; condition_cache (361389741 bytes) identical; 3104 cached local-analysis values have identical sorted (length, CRC32) multiset, but cache keys/order differ; process_inventory/candidate_progress differ only in duration. Raw candidate ZIP hashes are NOT identical. Performance IMPROVEMENT NOT VERIFIED; runs were progressively slower across all phases (including unmodified source catalog), potentially runner variance, not proof of causal regression or speedup. Changes remain TESTING-ONLY, not approved for production Hardened. Need controlled same-revision repeat or CPU profiling before asserting gain; no full 785-candidate acceptance. Trigger commits 8b918bdc and 3d7a13cd. Next: investigate CPU-level hot functions in condition and CALL effects using focused Codeunit 80 workload, then retain only proven improvements and verify artifact semantic fidelity.

- 2026-12-16 FINAL CHECKPOINT — Codeunit 80 condition/CALL optimization benchmark: additional targeted smoke runs 49763545392 (single-threaded CALL + condition) and 49764304685 (one CALL thread, two condition threads) both SUCCESS end-to-end; measured CALL 14.40s / 16.60s, condition 19.44s / 20.15s, candidate 71.57s / 80.74s respectively, versus baseline 49759632483 12.40s / 14.25s / 53.21s. All four experiment runs passed worker/aggregate but NONE demonstrated absolute wall-clock improvement. Semantic verification: identical published metadata and Markdown; objects/Codeunit_80.json top-level fields CRC-identical except traversal_checkpoint.local_analysis_cache, where 3104 values have identical sorted (size, CRC32) multiset; checkpoint condition_cache bit-identical (361389741 bytes); cache key/order and timing differ. No speed claim or promotion permitted. Safely REVERTED both experimental patch scripts to exact previously verified git blobs in commits 95ff992e and efe7262e (SHA equality independently verified against successful baseline commit b280419c). Global Analysis/production Hardened untouched. Remaining acceptance: measurable optimized condition/CALL performance on controlled comparable runners, full semantic provenance where needed; focused CPU-function profiling required, avoid blind increase in threads or repeated unchanged workflow trials. This experiment is CLOSED as no-gain with baseline restored, NOT completed speed optimization.

- 2026-12-16: VERIFIED thread-aware CPU per-function profiling for Codeunit 80 candidate tracing. Opt-in [cpu-profile] invocation, Yappi 1.7.3 installed only in profiling worker; code files scripts/workflows/profile_nav_intel.py, scripts/run_candidate_inventory_shard.py, candidate standalone testing workflow. First run 49765928948 failed because profiler absent from worker sparse checkout and worker launcher selected system Python; fixed in ad384fa and 3f36062. Final run 49766349667 SUCCESS, all prepare/bootstrap/worker/aggregate/finalization; output artifact candidate-worker-diagnostics-49766349667-shard-0 ID 16983177925 contains _profiles/Codeunit_80.json (1111 functions, 17 threads, profile completed=true, CPU clock). Hotspots: copy.deepcopy 21,207,709 calls, self CPU 43.292s, inclusive 88.269s; copy._deepcopy_dict 1,206,406 calls self 10.849s; source_discovery._json_cache_safe.native 15,164,003 calls self 9.427s and 32.036s cumulative; recursive generator 14,514,702 calls self 10.506s; semantic_conditions.parse_record_variables 5523 calls self 7.306s; record_filters.scan_statement 827550 calls self 4.685s. Inclusive: source_discovery.memoize_local 5154 calls 56.785s; record_filters.analyze_record_filter_paths 2053 calls 55.308s; source_discovery.analyze_condition_task 998 calls 51.968s; trace_interprocedural.analyze_trace_call_edges 50.505s. Profiling inflates duration and covers multiple threads; do not use profiled wall time 252.4s as performance regression vs ordinary baseline 53.21s. Targeted smoke aggregate verified; production Hardened unchanged. Next controlled experiments should reduce deep-copy on immutable cached snapshots, avoid repeated recursive checkpoint _json_cache_safe over same immutable container, and reuse per-object Record-variable parse while preserving complete semantic evidence; compare a no-profiler Codeunit 80 baseline and full artifact semantics. No speedup accepted yet.

- 2026-12-16 CPU hotspot optimization checkpoint (Codeunit 80 testing only): baseline run 49759632483 SUCCESS: candidate=53.21s; CALL=12.40s; record filters=7.45s; conditions=14.25s; checkpoint validation=1.74s. Yappi profile run 49766349667 identified 21.2M deepcopy calls and recursive checkpoint validator. Tried identity-safe recursive JSON-cache memoization 25557b2 (run 49768382028 SUCCESS, candidate=66.55s, checkpoint=5.97s; rejected). Tried immutable branch detail sharing, per-statement token/argument operation caching, and native orjson clones (run 49770794601 SUCCESS, candidate=83.04s; rejected native copy strategy). Stable token-cache+branch-detail experiment runs 49771997608 and 49772867242 SUCCESS: record-filter=6.80/6.82s, candidates=55.45/55.90s. Subsequent CALL/filter native clone extension run 49773777133 SUCCESS but candidate=65.85s; reverted. Final isolated testing-only module patch (commit 59a82b3517; trigger 7fe07a3720) run 49774519649 SUCCESS: prepare/bootstrap/worker/aggregate/finalization; record filters=6.39s (14.2% faster than baseline), CALL=13.7s, conditions=14.58s, candidate=55.64s (4.6% slower than baseline). Verified exactly 128 objects, 998 procedures, 1628 edges; checkpoint JSON semantic equality including 3104 local caches and 998 condition caches; candidate_metadata.json, Codeunit_80.md, process_inventory.md byte-identical; candidate_progress.json and process_inventory.json equal except duration. Candidate object JSON raw ZIP digest differs; full object semantic equality not independently established. Full-stage acceleration NOT accepted: net candidate wall-clock is slower despite focused record-filter improvement. Branch optimize-candidate-pipeline contains only testing-only record-filter branch-detail identity short circuit and per-statement operation cache after rejected cache/orjson clones were reverted; production Hardened unchanged. Next: controlled same-run CPU-profile comparison of isolated record-filter scanner, optimize condition/CALL CPU hot routines only after proving whole-candidate improvement and validating full artifact semantics. No full 785-candidate acceptance.

- 2026-12-16 — Candidate CPU optimization continuation (testing only): after Yappi CPU profile of Codeunit 80, repeated experiments showed native orjson cloning in CALL/record-filter snapshots did NOT improve full candidate time (run 49773777133 SUCCESS; 65.85s), so native clone changes were REVERTED (commit 59a82b3517). A stable source-invariant statement operation cache plus immutable branch filter-detail sharing and identity short-circuit was verified in run 49774519649 SUCCESS: filter phase 6.39s vs baseline 7.45s, candidate 55.64s vs 53.21s. Added immutable global Record declaration parse cache in condition analysis (commit 568adf7c, trigger c6518928). Run 49775557753 prepare/bootstrap/Codeunit80 worker SUCCESS, aggregate targeted evidence artifact 16987282473 produced; measured condition analysis 13.24s vs baseline 14.25s (-7.1%), record filter phase 6.67s vs 7.45s (-10.5%), CALL effects 13.1s vs 12.4s (+0.7s), full candidate 54.06s vs 53.21s (+0.85s / +1.6%). Source catalog 128 objects; 998 procedures; 1628 CALL edges unchanged, truncated=True. Downloaded candidate-result-Codeunit_80 artifact 16988071668; independently confirmed checkpoint JSON semantic equality (including 3104 local_analysis_cache entries and 998 condition_cache entries), identical candidate_metadata.json, objects/Codeunit_80.md, process_inventory.md byte checksums, candidate_progress.json/process_inventory.json equal except duration. objects/Codeunit_80.json raw CRC differs; top-level full semantic equivalence of that 1.15GB JSON not independently demonstrated; no claim of full byte equivalence. Changes remain TESTING-only on optimize-candidate-pipeline; production Hardened and automatic rebuild unchanged. No overall candidate runtime speedup accepted. Next for meaningful full optimization: targeted CPU breakdown of CALL effects/deepcopy, controlled same-run comparisons (rather than variable GitHub runners), and full object artifact semantic check before any production promotion; do not initiate full 785-candidate regression for this focused benchmark.

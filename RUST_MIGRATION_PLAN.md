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

## 2026-12-16 — 785-per-candidate parity follow-up
- Rust full 49835554106 SUCCESS; Python full 49839514020 SUCCESS. Both 785 candidate artifact sets, successful aggregation and digest-attested result publication.
- Full parity 49842278910 failed artifact authentication (401 on GitHub signed redirect). Following run 49843141112 fetched files successfully and identified metadata difference `execution_fingerprint` with substantive files matching in inspected batch reports. Codeunit 103 artifacts: Rust 17018121301 and Python 17020036439, identical metadata after removing only backend execution identity; all semantic fingerprints and source policy retained.
- Narrow validator change `d9254e620868a383d0ad65fcebea05027f1315bf`; full 32-batch parity re-run [49844533321](https://github.com/ayabenz/nav2015-agent/actions/runs/49844533321) triggered `510729c6`. Result pending; do not promote native Hardened to default until strict per-candidate parity and finalizer pass.

## 2026-12-16 — Native CALL effects + condition analysis full-scale testing acceptance checkpoint
- Focused condition AST parity [49833579697](https://github.com/ayabenz/nav2015-agent/actions/runs/49833579697) **SUCCESS**: 204 Codeunit 80 expressions, zero Python/Rust AST differences, Rust unit tests 16/16 passed.
- Fresh immutable Global Analysis [49834099954](https://github.com/ayabenz/nav2015-agent/actions/runs/49834099954) **SUCCESS**: 11/11 semantic outputs match expected baseline with documented runtime-field exclusions; fingerprint `8055423aee3ea48539c3ea2639f7d35a432bb9e3eb9ce3f08f8b5f32b9379e29`.
- End-to-end Codeunit 80 [49834394793](https://github.com/ayabenz/nav2015-agent/actions/runs/49834394793) **SUCCESS**; strict substantive artifact parity [49835250443](https://github.com/ayabenz/nav2015-agent/actions/runs/49835250443) **SUCCESS** against Python run 49819018439: 7/7 substantive files equivalent, one runtime-only `debug_metadata.json` excluded, zero substantive differences. Candidate time 55.80s native vs 65.29s baseline (observational comparison).
- **785 candidate scale test [49835554106](https://github.com/ayabenz/nav2015-agent/actions/runs/49835554106) SUCCESS** at commit `74a47eb17030540581f7d93673c1e2f6acfa91bc`: 38 jobs (36 success, 2 expected skipped); all **32 worker shards** successful; 785 unique `candidate-result-*` and 785 unique `candidate-manifest-*` published, zero unmatched pairs; 32 diagnostics; 1613 artifacts, all digest-attested SHA256 and unexpired. Aggregate and finalizer both successful. Aggregate log: `[generation] Published 785 cached manifest records; current-run=785; registry=785`. Immutable consolidated manifest generation artifact ID `17018951331` digest `sha256:ce747634243c77e3203cdfd088b4895027aac6432eed72b408610974a9ea183c`; aggregate snapshot artifact ID `17017409414` digest `sha256:53ab9dceeb8da8d11b87c35c3bf5d57849d2c99d5c48e875d25b58d02f9020e4`.
- Verified worker log explicitly contains `NAV_CALL_EFFECTS_BACKEND: rust` and `NAV_CONDITION_ANALYSIS_BACKEND: rust` (shard 5), so scale test actually exercises both native backends. Some incomplete source-procedure evidence remains explicitly unresolved as in source analyzer; not evidence of an executed mutation.
- **Acceptance verdict:** Codeunit 80 output parity and full 785-native execution/manifest coverage **VERIFIED**. Strict *per-candidate* substantive parity for all 785 vs prior Python reference **NOT VERIFIED**; Rust condition *normalization* migrated, whereas semantic table/field resolution remains Python. Hardened `native_analysis_backends` stays **opt-in, default false**; no production promotion or automatic rebuild. The user must not be told full semantic migration/production acceptance is complete.
- **Next acceptance gate:** build/run fingerprint-compatible all-candidate Python reference and compare substantive output per candidate, then safely set Hardened native default on the verified testing snapshot; retain production rebuild off until deployment authentication/authorization and Stage 15 gate pass.

## 2026-12-16 — Codeunit 80 native CALL+condition end-to-end parity accepted; full scale running
- Fresh Global Analysis 49834099954 SUCCESS, full 11-file semantic comparison, fingerprint `8055423aee3ea48539c3ea2639f7d35a432bb9e3eb9ce3f08f8b5f32b9379e29`.
- Codeunit 80 candidate run 49834394793 **SUCCESS** for prepare, bootstrap, worker, aggregate, finalizer, native CALL effects + Rust condition AST. Result artifact 17016912580, manifest artifact 17016704871.
- Exact content comparison against Python baseline 49819018439 via workflow 49835250443 **SUCCESS**: 8 files on each side, 7 semantically identical, 1 debug runtime diagnostic excluded, **zero substantive differences**, `content_equivalent=true`, report artifact 17017159195.
- Runtime from candidate worker logs: 65.29s Python baseline vs 55.80s Rust opted-in; CALL effects phase 15.1 vs 14.5s; condition analysis 15.97 vs 13.78s. Observational, not isolated Rust acceleration proof.
- Triggered full 785-candidate native pipeline on testing branch, workflow 49835554106 (`[all-candidates] [rust-call-effects]`). Acceptance pending complete worker/aggregate/provenance validation. Hardened production default stays Python; native opt-in implemented.

## 2026-12-16 — Hardened Rust CALL effects / condition integration (acceptance pending)
- New PyO3 native condition AST engine: `native/nav_entrypoint_scan/src/condition_normalizer.rs`, registered by `native/nav_entrypoint_scan/src/lib.rs`; `src/nav_ai/analysis/condition_expression.py` supports `NAV_CONDITION_ANALYSIS_BACKEND=rust` with Unicode fallback.
- Strict source-based parity workflow `49833579697` **SUCCESS**, 204 Codeunit 80 conditions evaluated, **0 AST mismatches**; 16 standalone Rust unit tests passed; source catalog 4696, CALL scan 1317/882, graph 479. Artifact `nav-rust-migration-source-catalog-49833579697`, ID `17016886592`.
- Hardened workflow `.github/workflows/datascrip-candidate-inventory-hardened.yml` now offers opt-in `native_analysis_backends`: wheel compiled in bootstrap and copied to workers, `NAV_CALL_EFFECTS_BACKEND=rust`, `NAV_CONDITION_ANALYSIS_BACKEND=rust`. Off by default pending candidate artifact acceptance (commit `95f1c6ad`). Testing workflow likewise activates both for the existing `[rust-call-effects]` focused run (commit `fd5fc6ff`).
- Focused candidate run `49833893128` **FAILED in prepare**, before bootstrap/tracing, because matching Global Analysis testing artifact did not exist for fingerprint `8055423aee3ea48539c3ea2639f7d35a432bb9e3eb9ce3f08f8b5f32b9379e29`.
- Reuse-only recovery `49834037739` **FAILED CLOSED**, because multiple semantic inputs differ, not just the historical tracer; do not weaken this gate. Triggered full standalone Global Analysis `49834099954` on branch `optimize-candidate-pipeline`, in progress at checkpoint.
- **Pending**: fresh Global Analysis exact fingerprint/provenance; rerun focused Codeunit 80 candidate with Rust backends; compare all content-bearing candidate artifact files (Python/Rust); assess performance and complete semantic condition-resolution migration; then extended/full-stage acceptance. No production promotion.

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


## 2026-12-16 — Isolated Codeunit 80 Rust/Python CALL graph ABBA VERIFIED
- Focused workflow [49802895453](https://github.com/ayabenz/nav2015-agent/actions/runs/49802895453) SUCCESS, same ubuntu-24.04 runner, immutable depgraph artifact from 49434873295; no Global Analysis or Hardened rebuild.
- Strict semantic JSON parity for 479 nodes/610 CALL edges, depth 3, max 5000. All 12 Python/Rust runs identical SHA256 `31166cc15d12918d3adaead9534e67a085c93caa7b47390aecdf9d5a1d175764`.
- 3 x Python-Rust-Rust-Python, 6 invocations each (cold subprocess with SQLite open, BFS, JSON serialization and file write). Wall mean Python 68.1106ms, Rust 34.3188ms (**Rust 1.9845x faster**, Rust/Python ratio 0.5039). CPU mean Python 56.6667ms, Rust 25.0000ms; native CPU 2.27x more efficient. Median RSS Python 21,348KB vs Rust 12,662KB (~40.7% lower).
- Output artifact `nav-rust-graph-abba-49802895453`, ID **17001866824**, outer digest `sha256:d49f5608e54e7c44252687caed2e2d02b40edd1c539224b0c39e46ede05746ab`.
- Relevant code: `native/nav_intel_rs/src/graph.rs`; `scripts/workflows/profile_rust_graph_abba.py`; `.github/workflows/nav-rust-graph-abba.yml`.
- **Scope strictly limited to one module**: read-only CALL graph loader + bounded traversal. Does not establish full interprocedural, condition, candidate, or Hardened performance; user requested one script experiment. Python remains canonical production; no further Rust porting triggered by this benchmark.

# NAV2015 Full Native Rust Engine Migration

Updated 2026-12-16. Testing branch: `optimize-candidate-pipeline`. This is a staged replacement of the **analysis computation engine**, not an instruction to remove useful Python-based orchestration, AI/ML integrations, or compatibility tools from the repository before their consumers have Rust equivalents.

## Invariants
- Keep accepted production `datascrip` artifacts and Hardened unchanged; automatic production rebuild stays disabled until Stage 15 acceptance and explicitly authorized production promotion.
- No Python–Rust per-binding JSON adapter in the target runtime. Standalone `nav-intel-rs` will own typed in-process representations, graph traversal, analysis, and output serialization.
- Existing NAV 2015 TXT object source semantics, bounded tracing, ambiguity/unknown handling and deterministic output order must be preserved.
- Source fingerprints, exact provenance, manifests, immutable generations, selective rebuild rules and candidate evidence must be respected; never silently rewrite historical artifacts or turn an unverified mismatch into a pass.
- Every migrated step requires tests against real Datascrip inputs, same-runner A/B CPU/wall/RSS, artifact/evidence equality and fail-closed behavior before default switch.
- Target testing should reuse immutable source/index artifacts and cached Rust binaries; no full Hardened or 785-candidate rebuild just to prove a small parser change.

## Migration queue (do not confuse commit with acceptance)

| ID | Scope | Depends | Gate | Current status |
|---|---|---|---|---|
| R-01 | Standalone native CLI and ZIP/TXT source + procedure catalog | none | 4,696 Datascrip object/procedure exact parity, Rust focused tests, artifact evidence | **VERIFIED** CI 49800386594 |
| R-02 | Native SQLite graph ingestion and bounded CALL traversal | R-01 | read-only, exact Codeunit 80 graph traversal output parity, focused CI | **VERIFIED** CI 49800903869 |
| R-03 | Port NAV source symbol resolution, object dependency index and caller/callee bindings | R-02 | real call edge and ambiguity parity | **IN PROGRESS** (receiver syntax scanner verified; binding resolution outstanding) |
| R-04 | Port VAR mutation propagation and complete interprocedural CALL effects in native engine | R-03 | multihop/cycle parity, Codeunit 80 full evidence equality | PENDING |
| R-05 | Port record filters, value resolution, lookup lineage | R-03 | scoped reference parity | PENDING |
| R-06 | Port condition expression/control-flow/assignment effects | R-04,R-05 | exact reachable branch/evidence parity | PENDING |
| R-07 | Port entrypoint analysis, process mapping and inventory composition | R-03,R-06 | representative E2E candidates and output schema | PENDING |
| R-08 | Port immutable candidate output and checkpoint, manifests, reproducible JSON/writer | R-07 | artifact digests/semantic equality + provenance gates | PENDING |
| R-09 | Integrate Rust CLI into isolated candidate-testing workflow with shared runtime cache | R-08 | same-runner A/B, no forced full rebuild, all required functional tests | PENDING |
| R-10 | Comprehensive 785-candidate acceptance on testing; security/compatibility/recovery | R-09 | full-source E2E, rollback, exact source/analysis fingerprints and artifact validation | PENDING |
| R-11 | Production promotion under separate approval and authenticated remote deployment evidence | R-10 | approval + deployment attestation; no auto rebuild before Stage 15 acceptance | BLOCKED/PENDING |

## Evidence and latest observations
- Initial single Rust CALL effect PyO3/JSON adapter was semantically valid but **5.93x slower** on same-runner Codeunit 80 direct mapping (GitHub Actions 49795001378), dominated by serializing 122 MB of JSON. Do not reuse its JSON adapter in the target native runtime.
- R-01 standalone Rust `native/nav_intel_rs`, `nav-intel-rs catalog SOURCE --output JSON`, catalog input from actual Datascrip archive. CI 49800386594 SUCCESS: 4,696/4,696 objects, zero mismatches against Python source and procedure regex, unit tests PASS; artifact 17000234426 (outer SHA256 `25af7f5ee2fab95bb9b3961c3fc652c49c3dd209c913cafa8e76e28383f58e83`). Rust wall 5.04s/RSS 16,264KB on that runner; no controlled Python A/B claim.
- R-02 `graph-call-reachability` VERIFIED in CI 49800903869, immutable SQLite input from producer 49434873295: Codeunit 80 depth 3, **479 nodes / 610 CALL edges**, no truncation; exact Python parity; artifact 17001365105, SHA256 `80eb80e4378d401fcc5966181dc290b54b2253c04cf6e7683db32377931ddd10`.
- R-03 receiver scanner primitive implemented in `scanner.rs` and `scan-object` CLI; real Codeunit 80 **1,317 receiver calls matched** the Python regex exactly, with stable UTF-8 byte offsets. CI 49801562411 SUCCESS, artifact 17000422599 / digest `3d7d2871f7ee68ed6a9cbc17435374dff3994399c806719c54e3b53bd1c47586`. This is only syntax-level scanning, **not** typed binding resolution or complete interprocedural CALL effects.
- R-01 recovery: new crate initially failed due no Cargo.lock and test workflow `--locked`; changed initial build to resolve dependency lock. Python reference runner had no pandas because importing semantic_diff; removed that import. Reference regex escaped incorrectly once; fixed. R-02 first graph code compilation failed due crate doc comment ordering, corrected.
- Exact next action: finish R-03 formal-parameter parsing, typed receiver and actual-argument binding resolution against real Codeunit 80, using immutable graph and source catalog. Then R-04 VAR mutation propagation. Keep production unchanged.

## Usage (testing)
```bash
cargo test --manifest-path native/nav_intel_rs/Cargo.toml
cargo build --release --manifest-path native/nav_intel_rs/Cargo.toml
native/nav_intel_rs/target/release/nav-intel-rs catalog data/input/datascrip/datascrip.zip --output rust-engine-artifacts/source_catalog.json
native/nav_intel_rs/target/release/nav-intel-rs graph-call-reachability data/depgraph/datascrip/depgraph.db "Codeunit 80" --max-depth 3 --max-nodes 5000 rust-engine-artifacts/codeunit80_call_graph.json
native/nav_intel_rs/target/release/nav-intel-rs scan-object data/input/datascrip/datascrip.zip Codeunit 80 --output rust-engine-artifacts/codeunit80_receiver_calls.json
```

## Work intentionally not yet migrated
Python `nav-intel` still owns source resolution, condition/control-flow, candidate generation, report schemas, checkpoints, and Python/GitHub Actions orchestrator. **Do not label overall Rust migration complete** until R-10 passes. The current CLI supports source catalog, bounded graph reachability, and source-level receiver CALL syntax scanning only; full typed CALL binding and the rest of NAV analysis are NOT migrated.

## 2026-12-16 — Expanded scope: eliminate Python from Hardened Testing
User requested migration of every Python script executed by `.github/workflows/datascrip-candidate-inventory-testing.yml`, not only analysis hot paths. This supersedes the narrower engine-only target **for testing**; production remains unchanged.

Acceptance inventory (must audit transitive Python invocations from composite actions and scripts, not only `python` strings in YAML):
1. Prepare: artifact discovery, consolidated manifests, fingerprint/provenance verification, scheduling and reuse matrix.
2. Bootstrap: source-object archive/index validation, runtime cache, artifact packaging and uploader contracts.
3. Worker: source resolution, symbol/receiver binding, graph traversal, interprocedural VAR/CALL effects, record filters, conditions, candidate inventory, checkpoint/recovery and deterministic report generation.
4. Aggregate: artifact downloads, candidate registry, digest-bound summary cache, smoke/full inventory validation, immutable generation publication and rollback.
5. Finalize/failure reporting: deterministic status, error evidence and lifecycle records.

Migration gate for each phase: Rust CLI with typed internal data; focused tests using immutable real Datascrip input; strict semantic and artifact parity with Python; wall/CPU/RSS benchmark; provenance and failure-mode tests; integrate into testing workflow only after verification. No per-binding 122MB JSON adapter. Python fallback only while a phase is explicitly pending; no silent success or claim of all-Rust completion. Retain existing GitHub Actions/Node artifact transport where GitHub APIs require it. Avoid full rebuild until phase-level gates pass. Preserve all accepted candidate artifacts and keep automatic production rebuild disabled.

**Current acceptance: NOT COMPLETE.** Rust source catalog, graph traversal and scanner primitives exist, but Python still implements most lifecycle and analysis phases. Next implementation: R-03 typed receiver and actual-argument resolution, followed by R-04 effects, R-05/R-06 conditions, R-07/R-08 candidate generation, then workflow orchestration/aggregate conversion and full 785-candidate E2E acceptance.

## 2026-12-16 — R-03 first implementation checkpoint
- Added `native/nav_intel_rs/src/bindings.rs`: native C/AL procedure formal signature extraction, grouped parameters, VAR markers, typed parameter names, malformed-input rejection and focused unit tests. Exposed from crate `lib.rs`.
- Commits `40e5ea87b546925dca35654c4507c6ab9aeaf6f9`, `5fa9243fb68db445be323f13432f695fc1c57ddb`, `55abb4f1430cdea78905fc619606f9ba7bfed269` on testing branch.
- **Unverified:** no CI run triggered for final commit; no cargo test evidence, actual-argument/receiver binding or E2E artifact parity. Do not treat R-03 as complete.
- Next: run focused Rust cargo tests on a GitHub runner; fix failures; implement actual argument extraction and symbol table binding; compare real Codeunit 80 output against canonical Python; then proceed to R-04.

## 2026-12-16 — Native R-03/R-04/R-06 primitive implementation (CI pending)
- Fixed malformed quoted identifier escaping in `bindings.rs`, commit `6945c98d5d4bf43f4b4489c006ae6a665de469c7`.
- Added `call_effects.rs`: nested actual argument splitting, typed formal/actual matching with unresolved states, monotone VAR propagation across CALL cycles; exposed in `lib.rs`, commit `756a291aa80eb1b75a598b4150381fe5cc6109d7`.
- Added `conditions.rs`: conservative three-valued boolean/comparison primitives, unknown remains unknown; exposed in `lib.rs`, commit `d2e4729c7b0b20b3a3e34c6b2aea96fefad4a966`.
- GitHub Actions native migration workflow latest run `49821438072` IN PROGRESS when checked; earlier runs `49820842032` and `49820809491` FAILED on pre-fix commits; `49820800997` SUCCESS before parser was exposed. No claim of passing latest Cargo tests or E2E parity.
- **Not integrated** into candidate tracing: these are native primitives only, not complete receiver/symbol resolution, CALL effect parity or condition analysis. Do not switch default or mark stage complete.
- Exact next action: inspect run `49821438072` job logs; fix compile/test errors; add real Codeunit 80 binding/effect/condition parity and Rust CLI integration; rerun focused CI; then update testing workflow only after parity.

## 2026-12-16 — Verified focused native CI and R-04 safety gate
- `NAV Standalone Rust Engine Migration Validation` run [49821438072](https://github.com/ayabenz/nav2015-agent/actions/runs/49821438072) **SUCCESS**, commit `d2e4729c7b0b20b3a3e34c6b2aea96fefad4a966`, job `source-catalog-parity` SUCCESS. Includes cargo tests/build and existing catalog, scanner, graph parity checks, **not** full native effects/condition parity.
- Added `validated_var_edges` fail-closed VAR propagation gate, commit `dc449b29144fa8d96463be57762d80520aa3c826`: requires known matching actual variable type; rejects unresolved or expression actuals; added focused tests. This commit's CI result not yet verified.
- Still pending: native receiver symbol table resolution, actual argument extraction from real CALL sites, effects/condition equivalence, candidate pipeline integration, and 785-candidate acceptance. No production changes.
- Next: inspect new CI run for `dc449b29`, implement real source binding integration, compare Codeunit 80 evidence, then wire into testing only after parity.

## 2026-12-16 — R-03 real source CALL-site extraction checkpoint
- Implemented `native/nav_intel_rs/src/call_sites.rs`: receiver/method/actual argument extraction with byte offsets, nested parentheses, escaped C/AL strings and comment skipping, fail-closed malformed argument handling; unit tests. Commits `ed157f4432b29f32f3e0caebc566fa67643e8f98`, `db014547349dff3679fa61752f2b5d240bc4b166`.
- Added CLI `nav-intel-rs scan-call-arguments SOURCE Codeunit 80 --output OUT`, commit `44f355a1af1434f16f8a520dfb8c849c27143743`.
- Extended `.github/workflows/nav-rust-engine-migration.yml` with real Datascrip Codeunit 80 argument-extraction smoke and JSON evidence, commit `313a55c1ba68e240e8555e80e2285923f178b3cb`.
- Latest relevant GitHub run `49828995221` QUEUED when checked. **No new success or parity claim**. Prior run `49821950279` SUCCESS covers previous primitives only.
- Next: inspect `49828995221` Cargo and Codeunit 80 extraction logs, fix failures, compare typed binding/effect/condition outputs to Python, then integrate only after parity. Candidate Hardened testing and production remain unchanged.

## 2026-12-16 — CALL argument scanner consistency gate
- Verified workflow `49828995221` SUCCESS: 16 Rust unit tests passed; Datascrip catalog 4696 objects; receiver scanner 1317 sites; argument extractor 882 sites; graph reachability 479 nodes. These are smoke/parity checks for existing components, not full CALL effect or condition parity.
- Added focused CI consistency check comparing `(receiver, method, byte_offset)` for each native argument site against native receiver scanner, writing `call_argument_scanner_comparison.json` and failing on discrepancies. Commit `10f996b6ea2bd6bc72e4c540a954bba825307f2e`. New run not yet observed.
- Inspected actual Python backends: `src/nav_ai/analysis/rust_call_effects.py` uses `_nav_call_effects.map_call_effects` via JSON; `condition_expression.py` constructs boolean expression trees; `branch_effects.py` classifies branch effects. Standalone Rust primitives do **not** yet replace these. Retain Python backend until strict output parity.
- Next: inspect consistency CI result; resolve any scanner mismatch, implement native condition tree and effect schema equivalence, then focused Codeunit 80 candidate tracing parity. Production unchanged.

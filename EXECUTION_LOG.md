## 2026-12-17 — verified exact VAR unresolved split, Full Rust CI green
- [Full Rust #49932327615](https://github.com/ayabenz/nav2015-agent/actions/runs/49932327615) **SUCCESS**: 59 Rust unit tests, 785 native candidate outputs digest-matched, 8.56s native workload, 109,656 KB RSS, canonical_equivalent=false. 1,744 typed CALL sites: 1,248 bindings verified, 496 unresolved. Exact categories: **235 nav_builtin_runtime_method_unverified; 9 target_procedure_missing; 1 argument_count_mismatch; 18 var_actual_expression; 111 var_actual_type_mismatch; 122 var_actual_type_unknown**. The 251 previously undifferentiated VAR failures are now fully split (18+111+122). No false binding promotion; total 496 unchanged.
- Implementation `3a9fffccf90e3e9d96ab49ecf63eaef51991a860` and tests `e652e48c7e8dc96ea39d306e6e02e3fbabb5f883`. Earlier focused Rust migration [#49931821399](https://github.com/ayabenz/nav2015-agent/actions/runs/49931821399) SUCCESS.
- Next mandatory execution: audit 122 unknown caller symbols (implicit Rec/xRec, WITH aliases, missing globals/parameter declarations), 111 genuine type mismatches (do not coerce), 18 invalid VAR actual expressions, and 9 genuinely missing signatures. Runtime builtin 235 require NAV2015 version-verified contracts before marking resolved. Then implement cycle-safe graph-wide cross-object transitive VAR, branch-sensitive CFG, canonical Hardened artifact/provenance/checkpoints, and strict Rust/Python Codeunit 80/full-785 equivalence. Stage acceptance remains OPEN. Keep native single-job workflow, `canonical_equivalent=false`, `complete_hardened_analysis=false`, and production auto-rebuild disabled.

## 2026-12-17 — verified builtin classification, typed VAR root-cause refinement
- [Full Rust #49931821454](https://github.com/ayabenz/nav2015-agent/actions/runs/49931821454) SUCCESS, 58 Rust tests, 785 native SHA256 verified candidate outputs, 10.63s native runtime, 109,592 KB peak RSS, `canonical_equivalent=false`. Focused [#49931821399](https://github.com/ayabenz/nav2015-agent/actions/runs/49931821399) SUCCESS. Of 1,744 typed CALLs: 1,248 verified, 496 unresolved: **235 NAV runtime builtin method contracts unverified**, **9 missing declared target procedures**, **251 VAR type unknown/mismatch**, **1 argument count mismatch**. No invented builtin signature or effect.
- Commits `3a9fffccf90e3e9d96ab49ecf63eaef51991a860` and `e652e48c7e8dc96ea39d306e6e02e3fbabb5f883` distinguish explicit `var_actual_type_unknown`, `var_actual_type_mismatch`, and `var_actual_expression` before propagation, preserving original exact type evidence and rejecting invalid VAR actuals. Added focused positive mismatch/unknown tests. [Full Rust #49932327615](https://github.com/ayabenz/nav2015-agent/actions/runs/49932327615) pending at last inspection; inspect category distribution and digest verification before claiming success.
- Remaining mandatory work: resolve only provable VAR bindings from exact source declarations, version-verified NAV builtin signatures, graph-wide cycle-safe inter-object propagation, path-sensitive CFG, canonical artifact/provenance/checkpoint contract, strict Python–Rust Codeunit 80 and full-785 parity. Full stage acceptance BLOCKED. Keep single-job native-only testing, `canonical_equivalent=false`, and production auto-rebuild disabled. Exact next action: inspect #49932327615, prioritize unknown-type declarations and verified builtins; avoid guessed signatures.

## 2026-12-17 — verified exact missing procedure names; NAV builtins classified
- [Full Rust #49931484307](https://github.com/ayabenz/nav2015-agent/actions/runs/49931484307) SUCCESS, 58 tests, 785 digest-verified candidate results, 8.72s engine, 109,408 KB RSS. 1,248 verified, 496 unresolved (244 missing target procedures, 251 type unresolved, 1 arity). Top missing target procedures are **NAV built-in runtime methods**, e.g. `codeunit 7301.RUN` (13), `query 50031.SETFILTER` (12), `codeunit 7306.RUN` (8), `codeunit 80.RUN` (7), `page 124.SETTABLEVIEW` (7), `query 410.SETFILTER` (6), `report 5753.SETTABLEVIEW` (6), `report 5753.USEREQUESTPAGE` (6). These are NOT missing user-defined C/AL procedure declarations; a signature cannot be invented.
- Commit `404ccb328ae2885c676353e9d49358d93e0ac878` classifies known NAV object runtime builtins as `nav_builtin_runtime_method_unverified`, while keeping the CALL unresolved and original reason. Only explicit builtins per target object kind are eligible; no runtime parameter contract or VAR mutation claim is fabricated. Focused [49931821399](https://github.com/ayabenz/nav2015-agent/actions/runs/49931821399) and Full Rust [49931821454](https://github.com/ayabenz/nav2015-agent/actions/runs/49931821454) in progress at last inspection.
- Next: verify runtime-builtin vs genuinely missing procedure histogram; add explicit NAV runtime signatures only where authoritative version-specific contracts and argument arity/VAR behavior can be verified, otherwise remain unresolved. Review remaining 251 type mismatches by target/actual/formal and exact caller declaration evidence. Full cross-object transitive effects, CFG, canonical artifact equivalence and Python parity still open. Single-job native testing and disabled production rebuild preserved.

## 2026-12-17 — signature evidence and binding performance validated
- [Full Rust #49931214733](https://github.com/ayabenz/nav2015-agent/actions/runs/49931214733) native 58 tests, 785 SHA256-verified candidates, 8.20s native engine (down from 11.94s after per-procedure type cache), peak RSS 109,520 KB. Counts unchanged: 1,248 verified, 496 unresolved, 78 direct may-effects, 35 intraobject transitive may-effects. **All 244 target signature errors are missing procedures (zero ambiguous)**; 251 VAR type unresolved and 1 arity mismatch. This is a concrete evidence-based distinction, not a reason to invent signatures. [Focused #49931214821](https://github.com/ayabenz/nav2015-agent/actions/runs/49931214821) was in progress at last inspection.
- Commits `5642854ef204c827f3df70e2d741c990ccb02bba`, `0abc033bf378d4b5acebabf292b0ccec5ca96e2b`, `91446ad243afdd06c99438ef8f50cd527145afda`: per-event missing target procedure identity and count, aggregated and independently checked in SHA-verified manifest, top 20 missing target methods printed by CI. Full Rust [49931484307](https://github.com/ayabenz/nav2015-agent/actions/runs/49931484307) pending at checkpoint. Use actual target/method histogram to separate C/AL builtin dispatch from missing source signatures and implement only verified matches.
- Remaining 496 unresolved are NOT solved. Full cross-object graph/CFG/canonical contract/Rust–Python parity remain open. Preserve single-job Full Rust native structure, false canonical flags, and disabled production auto-rebuild.

## 2026-12-17 — verified scalar VAR recovery and signature split
- [Full Rust #49930993733](https://github.com/ayabenz/nav2015-agent/actions/runs/49930993733) SUCCESS: **58 Rust unit tests**, 785 candidate SHA256 matches, 11.94s native engine, 109,264 KB peak RSS, canonical_equivalent=false. After explicit caller scalar/formal types: 1,248 verified bindings, 496 unresolved (244 target_procedure_missing_or_ambiguous, 251 var_type_unresolved_or_mismatch, 1 argument_count_mismatch). Improvement from prior 586 unresolved: 90 recovered, from original 1,268: 772 recovered (60.9%). Direct may effects 78; target-local transitive may effects 35.
- Parsing caller signatures and declarations once per CALL added overhead. Commit `6d019d5605023503cc9f7cc33ce9b9fc4ba9f524` caches caller symbol type maps by procedure within each candidate and splits target_procedure_missing (0 signatures) from target_procedure_ambiguous (>1). Focused [49931214821](https://github.com/ayabenz/nav2015-agent/actions/runs/49931214821) and Full Rust [49931214733](https://github.com/ayabenz/nav2015-agent/actions/runs/49931214733) queued at checkpoint. Inspect both; verify expected 1,248 bindings and 496 unresolved, new signature split and performance.
- Next fix: inspect specific missing procedure names and target object types from SHA-verified native candidate evidence. Distinguish NAV built-in object methods and omitted trigger entrypoints from actual procedure declarations; never invent a procedure signature or treat unverified VAR as pure. Remaining: multi-object transitive graph, full CFG, canonical artifacts/fingerprints, Rust–Python strict parity; stage acceptance OPEN. Single-job native workflow and production auto-rebuild disabled.

## 2026-12-17 — target recovery verified, scalar VAR binding in CI
- [Full Rust #49930358317](https://github.com/ayabenz/nav2015-agent/actions/runs/49930358317) SUCCESS: 56 tests, 785 SHA256 verified native artifacts, 8.14s native wall, 109,584 KB peak RSS, canonical_equivalent=false. From prior 1,268 unresolved to **586 unresolved**, i.e. **682 newly verified** (+143.3% verified bindings from 476 to 1,158). The 928 target_missing category fell to 0; remaining **244 target_procedure_missing_or_ambiguous, 341 var_type_unresolved_or_mismatch, 1 argument_count_mismatch**. Increased 144->244 signature and 196->341 type counts reflect newly accessible targets, not regressions in previous resolution. Direct may-effects 12->76; target-local transitive may-effects 8->33. Engine time +2.31s and RSS +27,104 KB, justified by larger pinned target universe but still requires profiling.
- Implemented explicit caller local/formal type resolution for scalar Integer/BigInteger/Decimal/Boolean/Date/Time/DateTime/Text[n]/Code[n] and numbered Record/Codeunit/Page/Report in `cross_object_effects.rs`, commits `9e067662289fbcde1a767ca0d2549a057f2918bd`, `1778022283b9bff177edbea0300d2c2d8fc0dc2b`. The original Record-only caller type map caused valid non-Record VAR actuals to fail binding. Types remain exact-match, unknowns unresolved. `hardened.rs` caller source wiring commit `ca47fe505a31f64acc6e801fdf43331ab4aee25b`. Scalar positive/negative binding regression tests commit `e1f2be669c5fefadb4152d52d69aa43eb741c802`.
- Latest Full Rust [49930993733](https://github.com/ayabenz/nav2015-agent/actions/runs/49930993733) pending at checkpoint. Next verify test result, SHA256, histogram and new binding count; investigate 244 procedure cases by explicit target signature audit and 1 argument mismatch. No invented signature, no inferred type match.
- Multi-object transitive graph, full CFG, canonical Hardened provenance/checkpoint contracts and exact Rust–Python artifact equivalence remain NOT IMPLEMENTED/NOT ACCEPTED. Keep single-job Full Rust structure until tracing acceptance, no production promotion or automatic rebuild.

## 2026-12-17 — unresolved typed CALL root-cause verified; missing target recovery in CI
- [Full Rust #49929995796](https://github.com/ayabenz/nav2015-agent/actions/runs/49929995796) emitted exact SHA-verified histogram across 785 candidates: **928 target_missing, 144 target_procedure_missing_or_ambiguous, 196 var_type_unresolved_or_mismatch = 1,268 unresolved typed CALLs**. Rust unit tests 56/56 PASS, native 5.83s, 785 artifact digests match. Other error classes 0 in this snapshot. This is the baseline for measuring recovery, not a declaration of completion.
- Root cause for 928: `hardened.rs` loaded source object bodies only for the 785 candidate catalog, but typed CALL targets may exist elsewhere in the same pinned Datascrip ZIP. Commit `d7db8d38793001808f3e246567f56678b7fdaf32` adds conservative second pinned-source pass for explicitly referenced numeric Codeunit/Page/Report/XMLport/Query targets beyond candidate catalog; `6c12437d4a3b623337a107c100de06f049626c24` fixes regex escapes. Missing objects stay unresolved. No additional candidate outputs are generated; workload remains exactly 785.
- New focused [49930358045](https://github.com/ayabenz/nav2015-agent/actions/runs/49930358045) and Full Rust [49930358317](https://github.com/ayabenz/nav2015-agent/actions/runs/49930358317) pending at latest inspection. Verify build, exact histogram reduction, time/memory, 785 candidate digests and target source provenance. If source scan overhead is unacceptable, replace with one-pass targeted source index.
- Remaining: resolve 144 target signature issues only where real procedure evidence exists; 196 VAR type failures by inspecting type/scope evidence without guessing; finite cycle-safe multi-object transitive propagation, CFG branch joins, canonical Hardened contracts and strict Python–Rust semantic parity. Stage acceptance BLOCKED. Do not set `canonical_equivalent` true or enable production rebuild.

## 2026-12-17 — Stage continuation: 1,268 unresolved typed CALL root-cause classification (in progress)
- Baseline verified Full Rust [49928989580](https://github.com/ayabenz/nav2015-agent/actions/runs/49928989580): 56 Rust tests, 785 native SHA256-verified candidates, 5.88s native runtime; 1,744 typed cross-object calls, 476 verified bindings, 1,268 unresolved, 12 direct and 8 target-local transitive may-effect calls. Focused Rust validation [49928989655](https://github.com/ayabenz/nav2015-agent/actions/runs/49928989655) SUCCESS.
- Implemented `CrossObjectVarEffect.unresolved_category` and per-candidate `CrossObjectEffectsEvidence.unresolved_by_category` in commit `498e3f4733f23d238e4eb0d0762dd7d65168d440`; distinguish target_missing, target_procedure_missing_or_ambiguous, argument_count_mismatch, caller_scope_missing, var_actual_expression, var_type_unresolved_or_mismatch, target_analysis_or_binding_error. Preserve exact original reason, never invent a successful binding.
- Aggregate exact per-category counts and independently recompute during SHA-verified native manifest verification in `fc933ac20b79821fe7900aa9d5dbe88b19b01608`; print category histogram from Full Rust single-job workflow in `61b424cc383fce5267ee7faf7fc64cc51bd65c9b`. Validation [49929979877](https://github.com/ayabenz/nav2015-agent/actions/runs/49929979877) in progress at last check; latest Full Rust [49929995796](https://github.com/ayabenz/nav2015-agent/actions/runs/49929995796) pending/without jobs at last check. **Do not claim category distribution or regression success until workflow log is inspected.**
- Exact next action: inspect Full Rust histogram; fix the dominant verified failure class, then implement finite cycle-safe multi-object VAR propagation using only verified typed bindings. Add CFG path-join fixtures and canonical fingerprint/provenance contracts; run Codeunit 80 canonical Python–Rust artifact comparison then all 785. Acceptance remains BLOCKED; `canonical_equivalent=false`, `complete_hardened_analysis=false`, production rebuild disabled, single-job native Full Rust preserved.

## 2026-12-17 — verified Rust target-local VAR tracing acceptance checkpoint
- [Full Rust #49928989580](https://github.com/ayabenz/nav2015-agent/actions/runs/49928989580) SUCCESS: 56 Rust unit tests passed, 785 native candidate/checkpoint SHA256 verified, native executable 5.88 seconds, peak RSS 82,624 KB, canonical_equivalent=false; no semantic/Record evidence unavailable.
- Classified 1,744 typed NAV cross-object receiver CALL sites (0 typed target evidence unavailable). Among those, 476 parameter bindings verified, 12 directly observed may-effect CALLs, 8 target-local transitive may-effect CALLs (counts may overlap), 1,268 cross-object CALLs still unresolved; separately 15,826 receiver CALLs remain without verified Record table binding. These statistics describe *conservative static evidence*, NOT full canonical tracing or execution probabilities.
- Fixed prior compiler errors (E0308 tuple arity, E0425 missing verifier count) in commits `3f4c33cf557848df436297abdec92be15cf33a24` and `dc84b8eed0f5194054faff930a48a0b25b6c39aa`; confirmation from successful #49928989580.
- Focused migration [#49928989655](https://github.com/ayabenz/nav2015-agent/actions/runs/49928989655) in progress during last inspection (real Datascrip ZIP catalog parity step); do not claim it passed until conclusion verified.
- Remaining highest priority: categorize 1,268 unresolved typed calls by missing target object vs signature vs VAR type vs dynamic binding; resolve verified classes without guessing. Next propagate VAR effects across multiple Codeunits with finite cycle-safe graph proof. Complete branch-aware CFG & filter/field condition lineage, canonical Hardened artifact/checkpoint contracts, source/global/analyzer fingerprints, and strict Codeunit 80 then full 785 Rust/Python output parity. Keep FULL RUST **single-job** until tracing acceptance; keep auto production rebuild disabled and canonical acceptance flags FALSE.

## 2026-12-17 — Rust target-local transitive VAR propagation and CI retry
- [49928446115](https://github.com/ayabenz/nav2015-agent/actions/runs/49928446115) SUCCESS with shared target-effect cache: 55 Rust tests passed, 785 native artifacts SHA256 verified, 5.42s native executable, 82,132 KB RSS, 1,744 typed object CALL sites, zero unavailable typed target/semantic/Record evidence. Earlier direct-effect result [49928150167](https://github.com/ayabenz/nav2015-agent/actions/runs/49928150167) took 7.42s; caching saves ~2s in native workload only. [49928446076](https://github.com/ayabenz/nav2015-agent/actions/runs/49928446076) focused Rust migration SUCCESS.
- Commits `16e57e78f624154671e87d86ae6d314621382062` and `7fd4ace57341bd09539d5917935a4814ac64e8d4`: reuse existing `semantic_lineage::propagate_mutations` for target-local procedure VAR effects, distinguish `intraobject_transitive_may_mutate_var` vs direct effects vs unresolved and add hash-verified aggregate counts. Added focused target-local transit test. The target procedure source must match pinned candidate source; cross-object further transitive chains still NOT established.
- [49928838679](https://github.com/ayabenz/nav2015-agent/actions/runs/49928838679) focused Rust CI FAILED at compile: E0308 four counters vs three tuple values and E0425 missing verifier transitive counter. Fixed by commits `3f4c33cf557848df436297abdec92be15cf33a24` and `dc84b8eed0f5194054faff930a48a0b25b6c39aa` (generator/verifier declarations and tuple arity).
- Fresh CI [49928989580](https://github.com/ayabenz/nav2015-agent/actions/runs/49928989580) Full Rust and [49928989655](https://github.com/ayabenz/nav2015-agent/actions/runs/49928989655) focused parity in progress at latest inspection. Workflow remains single-job. Commit `97366a3e11c0b0676482900c3bdfeecb7e01b6bf` prints direct, target-local transit and unresolved VAR counts separately.
- Acceptance remains OPEN: complete transitive cross-object graph, full path-sensitive CFG, unresolved receiver classification (15,826), canonical Hardened artifacts + immutable checkpoints/fingerprint/provenance, and Python–Rust parity Codeunit 80/full 785. Keep `canonical_equivalent=false` and production auto-rebuild disabled.

## 2026-12-17 — Rust cross-object direct VAR tracing: verified and performance recovery
- [49928150167](https://github.com/ayabenz/nav2015-agent/actions/runs/49928150167) Full Rust native-only SUCCESS: 54 Rust unit tests, 785 candidate artifacts/checkpoints SHA256 valid, no semantic/Record unavailable, 15,826 unresolved Record receiver calls, native workload 7.42s at 81,416 KB RSS. Time increased from 4.21s after new direct cross-object target signature/effect analysis; never compare this incomplete native-only benchmark as canonical Python equivalence.
- [49928037039](https://github.com/ayabenz/nav2015-agent/actions/runs/49928037039) failed Rust E0425 because cross-object VAR audit counters were omitted in verifier and duplicated in generator; corrected via `066cfd60e5b6e720e939538ef5c6a9804fa5250f`, verified by Full Rust run 49928150167. [49928149981](https://github.com/ayabenz/nav2015-agent/actions/runs/49928149981) focused validation was in progress at latest inspection.
- To remove repeated parsing of the same target Codeunit/Page/etc for each candidate caller, added `TargetEffectsCache` memoized per immutable object-type/object-id in `cross_object_effects.rs` commit `58768d9976dd843629883036a317f21941318de2`; wired one cache through all 785 candidates in `hardened.rs` commit `335ed0a4458737ff4c80b16778b30086cbd74448`; added focused cache equality regression test. New [49928446076](https://github.com/ayabenz/nav2015-agent/actions/runs/49928446076) focused Rust validation in progress, [49928446115](https://github.com/ayabenz/nav2015-agent/actions/runs/49928446115) Full Rust queued at last check. Verify same outputs/counters, report actual native timing and diagnostics.
- Still acceptance OPEN: transitive VAR/CALL and filter lineage across objects, branch-aware CFG/CASE/ELSE/loops, unresolved receiver class audit, canonical fingerprints, reports/checkpoint/ZIP schemas, and full strict Python–Rust semantic parity. All experimental flags remain false. Workflow stays single-job until tracing acceptance; no production promotion.

## 2026-12-17 — cross-object VAR direct effects experimental implementation
- Verified [49927227684](https://github.com/ayabenz/nav2015-agent/actions/runs/49927227684) Full Rust native-only SUCCESS: 50 Rust tests, 785 candidate+checkpoint digests, 4.21s engine-only. No semantic/Record unavailable and no SEMANTIC_PARTIAL reported. [49927227698](https://github.com/ayabenz/nav2015-agent/actions/runs/49927227698) focused migration SUCCESS.
- Implemented `native/nav_intel_rs/src/cross_object.rs` and target evidence output: Codeunit/Page/Report/XMLport/Query receiver bound by explicit numeric declaration, procedure-local/global shadowing preserved. [49927655296](https://github.com/ayabenz/nav2015-agent/actions/runs/49927655296) focused migration SUCCESS. Full Rust [49927655154](https://github.com/ayabenz/nav2015-agent/actions/runs/49927655154) remained pending without a job at last inspection.
- Added `native/nav_intel_rs/src/cross_object_effects.rs` in commit `c6dd82acb45bdc42a86f68fb9b4395420fe8fc1e`: target procedure signature matching against pinned candidate source, parameter type-compatible VAR bindings, direct Record mutation `direct_may_mutate_var` evidence, absent target and transitive effects unresolved. Registered crate `bc18604f32f1ed63ae2abed23c38bc53c4bb43b9`, added per-candidate JSON and digest-verified manifest counts `e5fc276243299538a635567e5763ba6a84d99fb7`.
- Focused CI [49928037039](https://github.com/ayabenz/nav2015-agent/actions/runs/49928037039) FAILED compilation E0425: cross-object effect counters initialized twice in generator and not in verifier; fixed in `066cfd60e5b6e720e939538ef5c6a9804fa5250f`. Fresh focused [49928149981](https://github.com/ayabenz/nav2015-agent/actions/runs/49928149981) in progress and Full Rust [49928150167](https://github.com/ayabenz/nav2015-agent/actions/runs/49928150167) queued at latest check. Verify focused tests and full 785 integrity/CPU. This implementation is **direct may-effect only**, not transitive cross-object VAR propagation or verified runtime effects.
- Remaining tracing/parity blockers: distinguish 15,826 unresolved receiver classifications; transitive VAR/filters across object CALL; exact path-sensitive CFG; canonical Hardened artifacts, fingerprint/provenance/checkpoint compatibility; Codeunit 80 + all 785 Python–Rust semantic parity. Single-job native Full Rust structure preserved; do not enable production auto-rebuild or set canonical equivalence true.

## 2026-12-17 — Full Rust tracing: procedure-body recovery verified and typed target resolution
- [49927227698](https://github.com/ayabenz/nav2015-agent/actions/runs/49927227698) focused Rust migration SUCCESS; [49927227684](https://github.com/ayabenz/nav2015-agent/actions/runs/49927227684) full 785 native-only SUCCESS. Exact run verified 50 Rust unit tests, native executable 4.21s, 785 candidate/checkpoint SHA256 valid; semantic unavailable 0, Record unavailable 0, and **NO SEMANTIC_PARTIAL lines** (previous 16 Report parser failures eliminated by proven BEGIN/CASE/REPEAT...END; procedure-body bounds and prefix salvage). Unresolved Record receivers still 15,826; `canonical_equivalent=false`.
- New `native/nav_intel_rs/src/cross_object.rs` in commit `825fb94967913e9db9af0dd2223a9eebe46fd8f6`: explicit numeric type resolution for Codeunit, Page, Report, XMLport and Query receivers with global vs procedure-local shadowing, source offset and argument evidence; two focused tests. No inferred runtime dispatch. Registered in crate (commit `58d2b2a64ddd6f4f1cf26a2c3a80db2ff2a92b33`), integrated native candidate JSON and digest-verified aggregate typed CALL coverage in `98337b2c93926ff1904ab0538addfd7348e38b29`. Single-job workflow prints typed target coverage via `6a26f57e6be0c9a91991d02cf1b10cb3f7130b1e`.
- [49927655296](https://github.com/ayabenz/nav2015-agent/actions/runs/49927655296) focused migration in progress at latest inspection (Rust focused tests PASS); [49927655154](https://github.com/ayabenz/nav2015-agent/actions/runs/49927655154) full native queued (no jobs yet). Check these results and the latest run caused by workflow-only commit before treating typed evidence as verified.
- **Not yet canonical:** typed target resolution alone is NOT VAR effect propagation across object boundaries. Remaining unqualified expression-context calls, target procedure signatures, path-sensitive CALL filter/condition propagation across objects, full CFG, fingerprint/provenance-canonical artifact output, and exact Python–Rust semantic equivalence all remain OPEN. Do not change single-job structure or enable production rebuild.

## 2026-12-17 — candidate tracing continuation: procedure-body boundary and real Rust coverage
- Verified [49861723380](https://github.com/ayabenz/nav2015-agent/actions/runs/49861723380) SUCCESS: 45 Rust unit tests, 785 native candidate artifacts SHA256 verified, 4.09s engine-only, semantic evidence unavailable 0, Record evidence unavailable 0, unresolved receiver CALLs 15,826; **16 Report candidates still had partial bare scan due to unterminated C/AL literal within overly broad procedure slices**. These were not silently marked complete; `SEMANTIC_PARTIAL` receipts remain.
- Commit `6c290818a38ddbacc370f6de9b56785819f1e9a5`: safely recover well-parsed bare Record mutation prefix before the exact lexer error offset; preserve `bare_scan_errors` and suffix-incomplete evidence; added regression test. Rust native run [49926996497](https://github.com/ayabenz/nav2015-agent/actions/runs/49926996497) SUCCESS; focused run [49926996954](https://github.com/ayabenz/nav2015-agent/actions/runs/49926996954) SUCCESS.
- Commits `3ff624c675c06bd87529b88c0086b8964b912556`, `531e97608f1f2c48a90e52bc03f64429d0374555`, `d0d5d2bea39a41328c2eca515fe1b4fa0946a659`, `3b7206b49cf86937aba908422ec311bbffcbdcfd`: native `procedure_body.rs` balances BEGIN/CASE/REPEAT, nested END/UNTIL, string escaping, comments and detects first complete procedure body; CALL recovery and bare Record lineage now stop at proven body boundary to exclude subsequent Report/XMLport metadata. When no proven boundary exists scanner retains conservative partial receipt. Added nested-block and malformed-suffix tests.
- New focused CI [49927227698](https://github.com/ayabenz/nav2015-agent/actions/runs/49927227698) in progress; Full Rust single-job [49927227684](https://github.com/ayabenz/nav2015-agent/actions/runs/49927227684) queued at latest inspection. Verify latest run for any Rust compile/test failures and actual 16-partial reduction. Do not claim complete tracing without all evidence.
- Still OPEN: full NAV C/AL CFG (IF/CASE/ELSE/loops path joins); typed cross-object VAR CALL effects and 15,826 unresolved receiver classifications; canonical Hardened artifact/checkpoint/fingerprint/provenance schemas and Python–Rust semantic parity. Keep native `canonical_equivalent=false`, `complete_hardened_analysis=false`, single-job workflow architecture, and production rebuild disabled.

## 2026-12-17 — Native Rust scoped Record recovery and semantic gap diagnosis
- [Full Rust #49860019481](https://github.com/ayabenz/nav2015-agent/actions/runs/49860019481) SUCCESS: 39 Rust tests, 785 candidate JSON/checkpoint digests verified, 3.36s native tracing executable (not canonical), 23 semantic-evidence missing, 7 Record-evidence missing, 15,826 unresolved receiver CALLs. No Python runtime; `canonical_equivalent=false`.
- Implemented `native/nav_intel_rs/src/scoped_record_analysis.rs` commit `edc3165cfe239cce7c052593b83e0a9683546224` with per-procedure Record symbols and filter state, no cross-procedure variable type collision, conservative branch ambiguity, and two focused unit tests; integrated in hardened native commit `3cfd4e5c501d59201b4573d13da9f084cedc13c7`. Added per-candidate semantic and Record error maps, verified exactly from SHA-verified outputs in commit `1821a0a58683b89bda8d2b51cd00d17997bea7c8`. Workflow displays gap reasons in summary via `c41fda4c3e8c71a6ff7955cc6c12231c5d9df57d`.
- [Full Rust #49860634716](https://github.com/ayabenz/nav2015-agent/actions/runs/49860634716) SUCCESS: 41 Rust tests, 785 native candidates, native workload 3.65s; **Record evidence missing fell 7 -> 0**. Semantic evidence missing remains 23, receiver unresolved 15,826. Canonical parity remains false.
- Formal-parameter symbols with NAV `@numeric-ID` suffix normalized for VAR binding in commit `9055b19e1fc0aa4793b23e23acffaa32ed6071b3`; focused CI verification for this newer commit pending. Single-job workflow remains unchanged structurally.
- Commit `e37c5929f30dad7765dfddaf479aedf4cf298509` prints `SEMANTIC_GAP candidate=... cause=...` on stdout to diagnose 23 real parser errors rather than guessing; inspect resulting workflow log and fix exact classes. Record analysis now procedure-scoped; legacy flat analyzer remains only as tested library utility.
- Remaining acceptance: identify and eliminate 23 semantic-evidence failures with real source-compatible parsing; then tackle unqualified expression-context CALLs, cross-object receiver/VAR resolution and 15,826 receiver gaps, complete branch/CASE/ELSE/loop CFG, exact canonical artifact/checkpoint format plus fingerprint/provenance and Python–Rust semantic parity on Codeunit 80/full 785. Native output cannot be promoted; do not change workflow layout or enable production auto rebuild.

## 2026-12-17 — Continue Full Rust candidate tracing (single-job; canonical OPEN)
- Verified prior native Full Rust [49859642098](https://github.com/ayabenz/nav2015-agent/actions/runs/49859642098) SUCCESS: 39 Rust unit tests, 785 native candidate JSON results, complete SHA-256 verification, 3.34s native tracing executable, 79,644 KB peak RSS; still `canonical_equivalent=false`. Prior focused run [49856619426](https://github.com/ayabenz/nav2015-agent/actions/runs/49856619426) FAILED Rust E0382 moved `scoped_receiver_analysis` at aggregate unresolved tally. Resolved in commit `f2be4072629eb5892f187d407deddc2c5360e8cf` by using `scoped_unresolved` captured before move. Follow-up [49859642206](https://github.com/ayabenz/nav2015-agent/actions/runs/49859642206) started; pending confirmation.
- Commit `bed414d98d795dac5117dfdfbc2f7031273b179e` masks C/AL double-quoted identifiers to avoid treating quoted field names as bare `MODIFY;` or `DELETE;` mutations; unit regression included. Full Rust [49859767721](https://github.com/ayabenz/nav2015-agent/actions/runs/49859767721) SUCCESS. Focused [49859767950](https://github.com/ayabenz/nav2015-agent/actions/runs/49859767950) still in progress at last check.
- Commit `15cd30283d1f410e88f4c8d8e992aea5b9bf011f` adds manifest-wide `semantic_evidence_unavailable_candidates` and `record_evidence_unavailable_candidates`, verifies their totals and unresolved receiver counts against each SHA256-protected candidate, and checks scoped CALL evidence consistency. New Full Rust run [49859907582](https://github.com/ayabenz/nav2015-agent/actions/runs/49859907582) and focused run [49859907785](https://github.com/ayabenz/nav2015-agent/actions/runs/49859907785) in progress at last check.
- Commit `2f136bbf36904fc79165fb9e8631578f83d18ee0` retains the **single-job workflow architecture** and prints unresolved tracing coverage, semantic/record evidence gaps, and canonical parity flag to Actions job summary; [49860019481](https://github.com/ayabenz/nav2015-agent/actions/runs/49860019481) queued at last check.
- Acceptance OPEN: cross-object VAR call resolution, exact branch-sensitive CFG and field/condition lineage, canonical fingerprints/checkpoints/ZIP artifacts and strict Python-versus-Rust semantic parity are not verified. Keep output flags false; never promote these as canonical or enable production auto-rebuild. Continue with newest CI log/artifact and analyze actual missing coverage counts; fix root causes with focused tests before complete 785 acceptance. Do not change structure until tracing acceptance.

## 2026-12-17 — Rust branch/VAR lineage CI checkpoint and multiline fail-closed fix
- Focused Rust migration validation [49853993827](https://github.com/ayabenz/nav2015-agent/actions/runs/49853993827) SUCCESS at commit `03a0285e6298d0427849f8d23c6f5abfd2677f86`; Full Rust native-only [49853993728](https://github.com/ayabenz/nav2015-agent/actions/runs/49853993728) SUCCESS at same commit. These validate native unit/build/785 outputs/checksums and focused Codeunit 80 parity only; NOT full Hardened semantic parity.
- Follow-up commit `97a4d829e31d5d9335bea0e5f9fd86423020dcd5` makes filter lineage fail closed after multiline IF/CASE/ELSE/REPEAT/WHILE/FOR without a verified CFG: no invented definite filters. Adds multiline branch test. Fresh Full Rust native CI run 49854250895 and focused migration run 49854251592 in progress at checkpoint; results pending.
- Canonical parity remains OPEN. Existing native manifest flags remain `canonical_equivalent=false`, `complete_hardened_analysis=false`. Unqualified/cross-object VAR call resolution, complete CFG/branch merge, canonical artifact and checkpoint writer with pinned fingerprint/provenance, and full 785 semantic equivalence are still REQUIRED. Production unchanged and rebuild disabled.

## 2026-12-17 — Full Rust semantic implementation checkpoint (canonical OPEN)
- Implemented new Rust module `native/nav_intel_rs/src/semantic_lineage.rs`: procedure-aware typed evidence, conservative same-object SELF/THIS VAR binding, cycle-safe propagation through existing `call_effects::propagate_mutations`, static Record field/input and condition AST lineage, and filter snapshots separating definite from possible filters at lookup. Commits: 7a50db842bb85fb8d2d6a1f32983103873d5c995 (module), 25743656542608570168712864d285afc24de423 (export), 6358ed8d475f220c270b5facddd3d575e1b0d9da (native candidate JSON integration), 03a0285e6298d0427849f8d23c6f5abfd2677f86 (filter snapshots).
- Previous Rust procedure-scope implementation remains in `procedure_scopes.rs`; module unit tests for conditional effects and VAR bindings were added. Latest focused workflow `49853993827` and Full Rust native workflow `49853993728` triggered at commit 03a0285e; jobs still in progress at inspection; focused Rust unit-test step PASS, full 785 output/evidence verification pending. Earlier migration run `49853751085` and full native run `49853750795` also in progress when inspected. No canonical parity claimed.
- **Critical limitations:** CALL graph resolution covers explicitly qualified SELF/THIS same-object calls only; unqualified procedures, cross-object receiver dispatch, global/implicit symbols and aliases remain unresolved. Branch condition scope only attributes same-line IF; nested IF/CASE/ELSE and loops not a complete CFG, snapshots are conservative. Canonical artifact set requires `process_inventory.json`, `candidate_progress.json`, `candidate_metadata.json` contract v3, Markdown object reports and optional structured sidecars with exact source/global/analysis fingerprint and digest equivalence; not emitted by this native engine. Full 785 Python–Rust semantic parity unverified.
- Preserve experimental flags `canonical_equivalent=false` and `complete_hardened_analysis=false`; do not promote native artifacts, enable automatic production rebuild, or report incomplete native timings as fair full Hardened speed. Next tasks: finish unqualified and cross-object resolution, implement conservative CFG/VAR path-merging, generate exact canonical candidate/checkpoints with independent provenance, run focused Codeunit 80 parity and complete 785 acceptance. Stop CI monitoring under user's 5-minute wait cap if not complete; continue from recorded exact run IDs.

## 2026-12-16 — Procedure-scoped receiver binding implementation (CI pending)
- Rust-only migration branch `optimize-candidate-pipeline`; added `native/nav_intel_rs/src/procedure_scopes.rs` (commit 2f146d37), exported resolver in `lib.rs` (892eec52), and emitted `scoped_receiver_analysis` in all native candidate JSON through `hardened.rs` (a386573b).
- Models procedure-local Record declarations before BEGIN and binds source CALL offsets to procedure scopes. A name reused with different Record table IDs in separate procedures is no longer inherently ambiguous in the new scoped evidence. Same-scope conflicts fail closed; unresolved global, implicit Rec/xRec, WITH, cross-object aliases remain unknown. Added three focused Rust unit tests; **not yet verified in CI**.
- The previous flat `record_analysis` remains present for compatibility and can still report unavailable for cross-procedure duplicate names. New scoped evidence is separate and conservative, not yet wired into path-sensitive lookup or VAR effects. Full-native manifest stays `canonical_equivalent=false`, `complete_hardened_analysis=false`; production untouched, automatic rebuild disabled.
- **Next action:** inspect pushed workflow triggered by commit a386573b and fix compiler/unit failures. Then merge procedure-scope typing into filter analysis, implement formal VAR parameter parsing and typed caller-to-callee propagation with cycle-safe fixed point, add CFG branch-sensitive filter/condition lineage, emit exact canonical candidate/checkpoint schemas and verify all 785 outputs by digest+semantic parity against Python. Do not claim speed parity until identical work. No CI run ID visible at this checkpoint.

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

# EXECUTION_LOG — Unified Knowledge Retrieval & Business Process Orchestration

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


## 2026-12-10 — Workstream initialization
- User-reported symptom: Claude answered Datascrip sales-order posting without consulting sales_order_posting_reconstruction.md; trace_process timed out; only partial Codeunit 80 source was read.
- Previous review established that recursive tracing, source resolver and candidate inventory are already tracked in the datascrip execution records; these are to be reused, not rebuilt.
- Direct GitHub fetch of sales_order_posting_reconstruction.md at repository root returned 404. This does not prove the artifact is absent elsewhere; location, production packaging and access remain unverified.
- New scoped plan/state/log created to avoid overwriting historical execution tracking.
- Implementation: NOT STARTED. Tests: NOT RUN. Workflow run ID: none. Baseline fingerprint: historical, not reverified in this workstream.
- Next checkpoint: Stage 1.1 — locate artifact, producer and consumer, then reproduce retrieval and timeout.
- Progress: 0/10 stages verified (0%).

## Logging contract
For each change append: timestamp, stage/subtask, source baseline SHA, modified paths, commit SHA, focused test command/results, integration run IDs/conclusions, fingerprint impact, cache reuse, failure/root cause/fix, next checkpoint. Never label tests passed without observed results.

## 2026-12-10 — Root tracking reconciliation
- Archived exact previous root PLAN/STATE/LOG to docs/archive/completed-execution-2026-12-10/; verified content equivalence before replacement.
- Root files now track only the active Unified Knowledge Retrieval workstream. Prior execution history remains read-only in archive.

## 2026-12-10 — Actual BPR artifact inspection (not canonical MCP artifact)
- Downloaded workflow 48492310054 artifact 16375447132 and inspected reconstructed/sales_order.md (1,466,660 bytes) and reconstruction_state.json.
- Source commit 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d; source ZIP SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86.
- Actual Sales Order report: 6/6 candidates, 679 source nodes, 666 visited procedures, 6116 edges, 5673 source lines checked, 0 pending; status partial_source_traced (not runtime verified).
- Found 98 unresolved None receiver effects in OnRun bounded-local-call report section despite 12 apparently bounded-static-graph coverage entries. This is a material answer-grounding gap.
- Started BPR v27 remediation: unresolved receiver must mark entrypoint incomplete, preserve gap count and omit None ledger claims. Workflow validation pending at time of audit.
- This artifact is NOT verified as sales_order_posting_reconstruction.md nor proven accessible to MCP. Stage 1.1 canonical artifact location remains pending.

## 2026-12-10 — Live MCP contract audit on datascrip
- Inspected src/nav_ai/mcp_server.py, agent_contract.py, agent_tools.py on datascrip branch.
- MCP exposes discover_business_process, analyze_business_process, trace_process, search_object_source, and candidate tools, but no canonical process reconstruction artifact retrieval tool in the inspected contract.
- Tested likely repository paths sales_order_posting_reconstruction.md, docs/sales_order_posting_reconstruction.md, and reports/datascrip/business_process/sales_order_posting_reconstruction.md: all 404 on datascrip. This does NOT prove absence elsewhere (CI artifacts/deployment).
- Verified reconstructed/sales_order.md exists in successful BPR GitHub Actions artifact; artifact availability to running MCP is not established.
- Next: add artifact registry/reader with verified provenance and explicit missing/stale responses, then expose artifact-first MCP tool and test with actual deployment paths.

## 2026-12-10 — Artifact-first MCP reader implementation
- Created src/nav_ai/process_reconstruction_reader.py with allowlisted process names, state+report checksum verification, exact expected path, bounded content, source/fingerprint provenance, static-only evidence and explicit missing/invalid statuses.
- Registered MCP tool get_business_process_reconstruction in src/nav_ai/mcp_server.py; intended as first call for posting-order questions, not a runtime claim.
- Added tests/test_process_reconstruction_reader.py for valid, missing, tampered, path-swap, unknown process and truncated content cases.
- Commits a240589, f7753c1, ac22fa6, dce96a0. No candidate fingerprint edits.
- VALIDATION PENDING: no GitHub Actions run triggered by these commits; do not claim success. Deployment has not yet been proven to contain BPR artifacts; reader fails closed if missing.

## 2026-12-10 — Focused CI and real published artifact integration
- Added .github/workflows/mcp-reconstruction-reader-tests.yml, focused pytest reader regressions and source-level MCP registration check; no candidate retracing.
- Initial focused run 48494836439 SUCCESS.
- Fixed producer-relative output path resolution for standalone artifact mounts, regression run 48494925988 SUCCESS.
- Confirmed published files exist in datascrip: reports/datascrip/business_process/reconstruction_state.json and reconstructed/sales_order.md.
- Added real repository artifact integration test; run 48495018465 SUCCESS; NAV Agent Tests 48495018330 SUCCESS at 032379753dc512df0874bb048b9419fa5a7b8c92.
- Still pending: actual MCP deployment rollout, tool discovery in Claude, canonical sales_order_posting_reconstruction.md location, and live query behavior.

## 2026-12-10 — Railway deployment verification
- Identified Railway project captivating-reflection (aef54bff-13b8-4e79-a3f2-71d13557010c), service nav2015-agent (63f5fbb7-b0e0-4398-9e09-a98854a8ed21), production environment de699456-3058-43af-a356-def7c48477ef.
- Production config uses ayabenz/nav2015-agent branch datascrip, Dockerfile builder; Dockerfile copies reports/ into /app/reports and starts authenticated Streamable HTTP MCP.
- Railway deployment 87275cb0-5a50-4ac0-bceb-dce4e882df43 SUCCESS at commit c4a46a65c7386128b220bd17be82bd2748d844d7. Logs show MCP startup and POST / 200 responses.
- No authenticated tools/list or tools/call inspection yet; HTTP 200 alone does not verify reader invocation or Claude artifact-first behavior. Do not mark end-to-end acceptance complete.

## 2026-12-10 — Actual MCP stdio protocol integration
- Updated tests/test_mcp_server.py to assert tools/list includes get_business_process_reconstruction and tools/call returns checksum-verified published sales_order report, static-only classification, bounded content, and explicit missing-artifact diagnostics.
- Focused CI workflow installs MCP dependencies and runs both artifact-reader and real MCP stdio protocol integration tests. Commit ef6c2654abde57660310b8b2529b7f40a8d2986a, workflow 48511156853 SUCCESS.
- No candidate tracing fingerprint changes. This is stdio verification, NOT authenticated Railway HTTP or Claude behavior verification.

## 2026-12-10 — Authenticated HTTP MCP protocol integration
- Added test_http_artifact_first_sales_order_tools_list_and_call to tests/test_mcp_http.py. Uses actual create_http_app with configured bearer token, JSON-RPC initialize, tools/list, tools/call for committed Sales Order artifact, checksum, static-only and truncation assertions.
- Focused workflow runs reader tests plus actual stdio and authenticated local HTTP MCP protocol tests; run 48511521516 SUCCESS at 7ecd0b94b768d7500d8e185ce20b53843c9dfc48.
- CI verifies application behavior, not a network call to Railway production. Production authenticated tool invocation and Claude natural-language behavior remain open.

## 2026-12-10 — Deterministic BPR artifact registry
- Created src/nav_ai/reconstruction_registry.py; canonical datascrip:bpr:<process> IDs, sorted inventory, digest/source provenance, per-item missing/tampered diagnostics, bounded offset pagination and digest recheck.
- Exposed MCP list_reconstruction_artifacts and get_reconstruction_artifact; updated exact stdio tool contract and added tests/test_reconstruction_registry.py.
- Focused run 48511976814 SUCCESS at commit 6ec4e461d8d0912205a2195a9e7d5ae8f5c7cfc1; NAV Agent Tests run 48511976991 still active at checkpoint.
- Registry producer/version/generated_at and semantic source freshness checks remain to be completed; no candidate fingerprint edits.

## 2026-12-10 — Provenance hardening
- Reader now requires schema_version=1, 40-char source SHA, 64-char source ZIP SHA256, analysis and per-process fingerprints; missing or incompatible identities fail closed.
- Registry exposes producer, schema version, process fingerprint, generated_at=null and freshness=source_identity_recorded_not_live_verified. No fabricated timestamp or source freshness assertion.
- Added regression tests for missing source identity, unsupported schema and explicit provenance.
- Commit 883823082f9b0c39cca00419b04136ab9730b9e4; focused MCP reader run 48513145012 SUCCESS and NAV Agent Tests 48513145016 SUCCESS.
- Remaining: verify compatibility with active deployed source, live authenticated Railway tools/call, and Claude artifact-first behavior; no candidate fingerprint changes.

## 2026-12-10 — Business knowledge query routing
- Added src/nav_ai/reconstruction_search.py and MCP search_business_knowledge(query, results_dir, limit). Conservative Indonesian/English aliases route posting-order to sales_order and WMS/gudang to warehouse, with explicit ambiguity and missing-artifact status; no retracing.
- Updated get_datascrip_context guidance to read verified reconstructions first and trace only unresolved gaps. Added focused routing tests and stdio tool discovery expectation.
- Focused MCP workflow 48514516396 SUCCESS at f07a0caaa3c2532b9f589bafc73de72b03dc38c2. NAV Agent Tests 48514516194 active at checkpoint.
- Remaining: section-aware digest-bound retrieval, richer aliases, live source freshness, authenticated production Railway invocation, Claude query smoke.

## 2026-12-10 — Section-aware retrieval and regression repair
- Diagnosed NAV Agent Tests 48514516194 FAILURE: test_stage6_context_readiness_uses_actual_source_index asserted guidance still contained discover_business_process. Restored fallback guidance; no test suppression.
- Implemented search_reconstruction_sections: verified artifact SHA256, heading-anchored excerpts with line numbers and bounded max_chars/limit; exposed as MCP tool. Normalized Sales-Post alias to match punctuation-stripped queries.
- Focused MCP run 48516154704 SUCCESS and NAV Agent Tests 48516154764 SUCCESS at commit 729049626be41f382323eaeaee14f0818a57b13f.
- Pending: incremental index, richer source reference search, live source freshness, production authenticated tool invocation and Claude behavior.

## 2026-12-10 — Digest-bound incremental heading index
- Added reconstruction_index.py with bounded (8-artifact) in-memory cache keyed by resolved results path and artifact ID, invalidated by SHA256 change; source digest revalidated before indexing.
- Refactored section search to reuse cached heading sections, report cache_hit, and retain bounded excerpts/line evidence.
- Added cache-hit and digest-change invalidation regression. MCP Reconstruction Reader Tests 48517466407 SUCCESS at b389e859f4dce2d2dc12c5af38591c25916278a6. NAV Agent Tests 48517466462 still running at checkpoint.
- No candidate fingerprint changes, no retracing, no persistent index artifact.

## 2026-12-10 — CI full-suite trigger optimization
- Modified .github/workflows/python-tests.yml push/PR path filters to exclude reconstruction reader/registry/search/index, Datascrip context and dedicated tests; these are covered by MCP Reconstruction Reader Tests workflow.
- Select test scope now ignores retrieval-only changes when combined with other components; existing mcp_server.py remains in NAV focused MCP scope. Full suite remains available for scheduled/manual full_suite and critical unclassified changes.
- Commit a845941a93daff20ee6ed2c6044f976f776717e4; NAV Agent Tests run 48518680888 validated workflow configuration SUCCESS, full test suite SKIPPED and downstream analysis dispatch SKIPPED.
- No analysis fingerprint or candidate tracing changes.

## 2026-12-10 — NAV object references indexed
- Extracted explicit Codeunit/Page/Table/Report/XMLport/Query numeric object references from checksum-verified report sections and returned them in search_reconstruction_sections results.
- First focused run 48520003782 FAILED because the regex was double-escaped; corrected the raw regex without suppressing tests.
- Focused run 48520151734 SUCCESS at commit 409d4be32a4416ac7049fc0ea79bc2b14882dea4; no NAV Agent full suite triggered by retrieval-only changes.
- Remaining: procedure/source-line citation indexing, ambiguity handling, live production MCP and Claude end-to-end verification.

## 2026-12-10 — Procedure reference indexing
- Added explicit PROCEDURE Name() reference extraction in digest-bound reconstruction index and exact object/procedure mention boosts in ranked section search.
- Focused run 48521720720 FAILED on over-escaped procedure regex; fixed at 6228e262156eddbe2e87233325d421c796fad445.
- Focused MCP Reconstruction Reader Tests 48521875574 SUCCESS. No NAV full suite or candidate retrace.
- Remaining Stage 3: source citation extraction, contextual ambiguity handling and complete acceptance verification; then Stage 4.

## 2026-12-10 — Match-centered report citations and posting path disambiguation
- Section search returns match-centered bounded excerpts and exact report excerpt_line_start/end; citation_type explicitly disclaims source C/AL line provenance.
- Business search returns related_paths for sales_order+warehouse while preserving ambiguous=true and existing caller contract. Fixed wildcard alias regexes for purchase-to-bill and cross-cutting.
- Focused MCP Reconstruction Reader Tests 48528757675 SUCCESS at e88446e283f2f83b3738c9d9461a8071876848f0. No NAV full suite or candidate retrace.
- Real C/AL source citation parsing and live source compatibility remain unverified; Stage 3 not closed.

## 2026-12-10 — Real report source pointer provenance
- Inspected sales_order.md: Source object and Candidate pointers are declared, while trace excerpts explicitly say 'not yet source-line verified'.
- Added source_object_paths/candidate_paths extraction and source_line_verified=false in section search; pointers are not claimed as C/AL line citations.
- Focused run 48529125642 FAILED due over-escaped path regex; corrected regex in bd4fd6b4e6ffae34ae71cf912dd40ecbac788bb0; run 48529300328 SUCCESS.
- Stage 3 real-artifact end-to-end and live source compatibility remain to be verified; no candidate fingerprint changes.

## 2026-12-10 — Stage 3 retrieval acceptance verified; Stage 4 active
- Added checked-in real Sales Order artifact integration test: exact Indonesian query resolves datascrip:bpr:sales_order; registry checksum and indexed Codeunit 80 evidence verified, source_line_verified=false.
- Focused MCP Reconstruction Reader Tests 48529678160 SUCCESS at 8ff5adfac711eb0231fbdc76f18de516b768523b.
- Stage 3 marked completed 4/4 (retrieval acceptance); Stage 4 artifact-first retrieval activated. C/AL source-line proof remains Stage 6, authenticated Railway and Claude verification remain open.
- No NAV full suite or candidate retrace triggered by this change.

## 2026-12-10 — Stage 4 artifact-first retrieval acceptance
- Implemented src/nav_ai/reconstruction_retrieval.py with verified report priority, digest-bound excerpt retrieval, source/ZIP/analysis identity compatibility, conservative evidence class and explicit unresolved coverage.
- Fail closed on unavailable, tampered, stale, or incompatible provenance; never silently merge conflicting Sales Order and WMS artifacts.
- Ordered fallback priority is returned but NOT executed automatically: compatible analysis -> source inspection -> bounded targeted trace; composition is Stage 5/8.
- Focused MCP CI 48530083147 SUCCESS, final regression CI 48530244799 SUCCESS at a076800ff87c6362377c3ecb02d6dc86da33b42e; tests include real artifact and conflict simulation.
- Stage 4 marked 4/4, Stage 5 active; overall verified stages 2/10 (20%). Production Claude and direct C/AL source-line validation remain open.
- No candidate fingerprint or retracing changes.

## 2026-12-11 — Canonical RBP integration scope
- Added gates 3.5, 4.5, 5.5, 9.6 and 10.5 in plan a57d4f4. Prior verified subtasks retained; Stage 3/4 reopened only for new gates. Canonical manifest 1d1edef is not yet consumed by MCP. Candidate fingerprint reconciled with live manifest and reconstruction state; no retracing or source changes. Next: 3.5/4.5 then Stage 5. Production client behavior remains unverified.

## Stage 1 audit checkpoint — 2026-12-11
- Eight canonical report blob identities matched manifest; original filename absent from complete Git tree. Dockerfiles package reports/data/src. Railway production deployment 06335154-ebc9-401a-8070-7fe0c5baf3cc startup successful; authenticated remote call not verified.
- Candidate manifest 785/785; artifact listing for run 48280016765 empty. No retracing.
- CI 48609160711 at 23594e6: 12 tests passed; actual Indonesian query via local authenticated HTTP 16.445 ms cold, 8.764 ms warm, 1622 bytes. Object trace rejected root budget in 40.533 ms, not timeout.
- Follow-up 53a2efc run 48609429702 pending: procedure-specific bounded trace. NAV workflow also triggered; inspect dispatch before claiming no downstream work. Original Claude timeout not reproduced.

- Stage 1 follow-up run 48609429702: 12 passed; cold/warm retrieval 18.338/10.241 ms; procedure trace 19.149/7.578 s with 10s requested timeout; procedure details missing search.db. Audit matrix committed 0632905. Stage 1 verified 3/5, overall 14/47. Remaining original artifact provenance and detailed index inventory.

- Verification run 48612585933, job 149388660459, commit fcd9222: success, 12 passed; 4696 objects indexed, zero skipped; procedure answered 60.99ms with source evidence; recursive cold/warm 18.94/7.29s. Stage 1.2 verified; original artifact provenance remains open. No production invocation or retracing.

## Historical artifact provenance closure
Historical file reports/datascrip/business_process/sales_order_posting_reconstruction.md added by cea1229b77c9033f4465a33bfa987859c64513ce, blob 970478efa938433b4c909eac45cb7104d9379072. Historical source 2290720a82bf99915239b507d9b221941d4e7673 and analysis fingerprint f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea differ from current. Current evidence blob 243ddac588b44640e95528840a000c0f7c67b1b2 and narrative blob 3d1590c44b7a70e28bce1f46974787b5cd35e1e5 expand typed writes, WMS, custom wrappers 50081/50082/50084, transaction boundaries. Historical Page46/47 details, exact old metrics and custom delivery fields not proven equivalent; do not silently merge stale evidence. Current artifact 16433109504, run 48606100047, unexpired, digest sha256:9327ba40a497a64f5cf0755d9f4837dd8fc2baa53f08536021a4daf6be6f7f0f (API metadata, not downloaded). Current MCP consumer uses generated report, canonical integration pending. Stage 1 audit 5/5 closed; production gate remains open. No retracing.

## Active artifact policy — user decision
Use current canonical_evidence_manifest.json and PROCESS_REGISTRY.md, current source-cited evidence registers and integrated narratives as active evidence; generated reconstructions/candidates supplementary. Historical sales_order_posting_reconstruction.md excluded from active retrieval and fallback. Validate current source identity and digest; no retracing solely for registration. Implement and verify in Stage 2/3.5/4.5.

## 2026-12-11 — Stage 2 canonical registry checkpoint
- 635cb3e registry integration; 901b3e3 regression fixture; runs 48614196351 and 48615730018 failed 3/41 due to blob framing, routing and hardcoded index path.
- 6186f25, 6b387cc, 7b828fc fixed defects; run 48616440264 passed 41/41 in 1.74s.
- 622dc6e validates actual repository source ZIP; run 48617091918 passed 41/41 in 2.59s. Remaining: cache archive digest, canonical-only MCP direct reader, integrated narrative and catalog. No retracing requested. Production invocation remains unverified.

## 2026-12-11 — Canonical retrieval verification checkpoint
- 821c462 run 48628596086 SUCCESS: archive cache invalidation, canonical direct MCP reader and integrated narrative registration/index tests present.
- 7dd39a1 / 8ee06c4 runs 48629198924 / 48629222601 SUCCESS: canonical registry aliases and real evidence regression.
- d82c4c4 / e85d861 runs 48629421015 / 48629537152 SUCCESS: reject section digest mismatch, no automatic trace.
- Stage 2 registry listing and bounded fetch verified; Stage 3.5 remaining catalog entry-point and multi-process acceptance; Stage 4.5 remaining canonical retrieval regression and fallback compatibility. No production verification. No candidate retrace requested.

## 2026-12-11 — Canonical registry and retrieval gates closed
- Stage 2 canonical registry, source archive digest cache, and integrated narrative verified: focused run 48628596086 SUCCESS at 821c462.
- Stage 3.5 canonical PROCESS_REGISTRY alias discovery verified: runs 48629198924 and 48629222601 SUCCESS at 7dd39a1 and 8ee06c4.
- Stage 4.5 digest-consistent artifact-first retrieval and fail-closed mismatch regression verified: runs 48629421015 and 48629537152 SUCCESS at d82c4c4 and e85d861.
- Stages 2/3/4 closed; Stage 5 active. No source or candidate fingerprint modifications; no candidate retrace. Production Claude behavior still unverified.

## 2026-12-11 — Stage 5 canonical-first orchestrator verified
- Added src/nav_ai/business_process_orchestrator.py and read-only MCP orchestrate_business_process; existing retrieve_business_evidence remains available. Bounded static phase summaries, artifact/report provenance, explicit unverified source pointers, condition/mutation/COMMIT/ledger mentions and unresolved reachability/runtime claims.
- Optional inspect_source composes existing discover_business_process, analyze_business_process (max_depth 2, max_nodes 40) and get_object_source (max_chars 4000, max 5 reads); no new tracing engine. Source report export line numbers deliberately not treated as object-relative source reader offsets.
- Fixed MCP stdio tool-list contract after run 48630033454 failed (45 passed, 1 failed); corrected in 99973d7. Added focused orchestrator CI coverage and fair allocation for ambiguous Sales Order/WMS.
- MCP focused 48630430051 SUCCESS; graph composition 48630595602 SUCCESS; final MCP 48630802177 SUCCESS and NAV Agent Tests 48630801888 SUCCESS at 8bda432.
- Stage 5 completed as bounded static orchestration. Original C/AL source-line verification, typed ledger write proof, runtime execution and authenticated Claude production consumption NOT claimed; these remain Stage 6/9/10. Candidate fingerprint untouched; no retracing.

## 2026-12-11 — Stage 6 provenance and source citation work in progress
- Implemented independent retrieval-index digest from canonical artifact digest and section metadata at 1c11962; candidate semantic/source fingerprints remain untouched. Added focused tests at 6960f75 and CI path filters at 27bab99; run 48659499166 was in progress when last checked.
- Added bounded original ZIP member and cited line-span existence checks at 270b799, with regression tests at 4377d34. This verifies only existence of line spans, NOT the semantic content of C/AL statements or execution of ledger writes.
- Stage 6 remains active pending focused CI and stronger per-claim source proof. No candidate retracing or full suite requested.

## 2026-12-11 — Stage 6 focused CI failure and correction
- Runs 48659603711 and 48659603696 FAILED: source citation test reported zero matches; 55/56 focused and 4/5 NAV changed tests passed. Root cause: doubled escapes in _SOURCE_CITATION raw regex, not a source archive or fingerprint change.
- Corrected regex at 3f0f3ea; fail-closed no-source-citations diagnostic at 0412bb1; regression at 2f7db03. Focused CI on latest commit pending. Stage 6 acceptance remains open until verified.

## 2026-12-11 — Stage 6 coverage and selective invalidation implementation
- Fixed source citation verification to inspect the entire checksum-validated canonical report instead of the registry's default 24k-character preview (338f877).
- Added evidence_coverage with explicit report-observed object/procedure/path/dynamic mentions; unknown graph reachability and coverage ratio remain null rather than fabricated (e4268ab, 6b6b510).
- Added tests for conservative coverage and full-report citations (8ed2d7), plus cold/warm index equivalence, unrelated retrieval-file stability and tamper invalidation (042dc0b). CI for final commit pending. Stage 6.2 semantic claim validation, 6.3 real graph reachability and 6.4 selective invalidation gates remain open until validated.

## 2026-12-11 — Stage 6.2 source excerpt proof strengthening
- Commit f860baf adds re-verification of source ZIP digest immediately before source citation inspection, actual bounded C/AL line excerpts and operation token observations; explicitly does not claim semantic or runtime proof.
- Tests added 7d61865 and corrected through 4ba027f for excerpt bounds and archive changed after provenance validation.
- Stage 6.2 still open pending focused CI and per-claim interpretation; 6.3 actual graph reachability remains open. No candidate fingerprint changes or retracing.

## 2026-12-11 — Stage 6.2 source excerpt correction
- Fixed source excerpt joining to actual newline and operation-token matching to single-backslash regex word boundaries (c83e1bd).
- Added grounded regression on real canonical citation inspection and explicit unverified runtime semantics (dd311c5).
- Focused CI for latest commit pending; Stage 6.2 and 6.3 remain open, candidate fingerprint unchanged.

## 2026-12-11 — Stage 6.2 bounded claim-to-source operation evidence
- Added verify_source_claim with explicit source citation matching and fail-closed uncited/invalid operation claims (d3ae656); source operation presence is not proof of table receiver, reachable path or NAV runtime.
- Added focused regression tests and bounded citation cap handling (f93233d, 1d92624). Pending CI verification, Stage 6.2/6.3 remain open. No tracing or candidate fingerprint changes.

## 2026-12-11 — Stage 6.2 exact line proof and 6.3 missing-artifact inventory
- Changed static operation claim verification to use only requested cited subspan, avoiding false positives from adjacent lines (237accc); added regression (7708e9c).
- Added missing canonical artifact inventory/count from verified reconstruction registry, keeping reachable procedure and dynamic-call graph metrics unknown (94f424c, 27666c1).
- Focused CI pending. Stage 6.2 and 6.3 not marked complete; no candidate fingerprint change or retracing.

- CI NAV 48680832470 failed 1/15 focused tests: exact subspan INSERT regex used doubled raw-string word-boundary escapes; fixed at d7ab4c7. MCP 48680832461 also checked separately. Reverification pending; no acceptance checklist marked prematurely.

- MCP 48680916541 failed 1/66 because subspan joined with literal backslash-n, so regex matched adjacent line; corrected to real newline at 6b368fa. Recheck focused CI pending.

## 2026-12-11 — Stage 6.2 focused CI failure triage
- 6b368fa MCP run 48681033110 FAILED: source-subspan regression fixture encoded literal \\n, not real newline. Fixed fixture at 44a9cd5; focused MCP rerun pending.
- NAV run 48681033129 FAILED in pre-existing `tests/test_bpr_reconstruction_workflow.py::RealDatascripStageZeroTests::test_purchase_to_pay_stage2_regression_evidence_consistency`: expects legacy root plan checklist syntax `- [x] ~~2.1 `, while active root plan is Unified Knowledge Retrieval stages. This is independent of source claim matching. Do not alter candidate fingerprint or legacy business evidence to satisfy obsolete formatting.
- Stage 6.2 and 6.3 remain open; only claim exact-line regression is in scope for immediate rerun.

## 2026-12-11 — Stage 6.3 dependency graph coverage implementation
- Exact-line citation fixture corrected at 44a9cd5; MCP 48681987473 and NAV 48681987413 SUCCESS.
- Added bounded read-only CALL graph reachability from existing depgraph SQLite snapshot (579b463), with cycle-safe traversal, missing seed rejection and explicit graph_source_verified=false; tests with synthetic graph (6724651).
- Stage 6.3 not complete: snapshot-to-canonical-source identity and dynamic call coverage remain unverified. Focused CI for 6724651 pending; candidate fingerprint untouched.

## 2026-12-11 — Stage 6.3 graph-to-source digest binding
- Added optional source_zip_sha256 + graph_manifest_path to read-only CALL graph coverage (a3a85a8). Both graph SHA256 and source ZIP digest must match explicit manifest before graph_source_verified=true; absent manifest retains unbound status.
- Added regression for matched identity, mismatched source, changed SQLite, missing identity argument (edffd45). Focused CI pending. This is snapshot identity evidence, not NAV runtime execution proof.
- Remaining: verify real Datascrip graph snapshot producer/manifest, unresolved dynamic-call coverage, typed per-claim table receiver. No candidate fingerprint change or retracing.

## 2026-12-11 — Stage 6.3 depgraph manifest producer
- Added optional `--source-zip` producer manifest with SHA256 of finished SQLite graph and explicitly provided ZIP (`a5a43f9`), fixed manifest newline (`55c1d9e`), and producer-to-reader roundtrip/tamper test (`c9a3957`).
- Added guard to require the specified source ZIP is the sole company input (no extra TXT/ZIP) before emitting a source-bound manifest (`0beca16`); avoid falsely binding arbitrary ZIPs.
- Stage 6.3 still open: actual Datascrip graph must be produced and bound; dynamic-call unresolved count still unknown. CI pending; no candidate retrace or fingerprint changes.

## 2026-12-11 — Stage 6.3 live source archive revalidation
- Reader previously trusted manifest source digest without checking actual source ZIP at read time; added required `source_zip_path` and SHA256 comparison against manifest and expected digest (822089b). Graph source proof fails closed if ZIP changes or path omitted.
- Added source-mutation regression and updated graph manifest roundtrip tests (7f6cc96). Dynamic calls explicitly remain `None` with `not_measured_by_depgraph`; do not fabricate a count. Focused CI pending; no candidate retrace or fingerprint changes.

- Producer now validates actual ZIP format before writing manifest (a465101), with non-ZIP regression (607157f). Focused CI for final commit pending.

## 2026-12-11 — Stage 6 coverage and citation correctness
- Fixed graph CALL traversal duplicate frontier and cycles so a complete traversal at max_nodes does not falsely report partial; added explicit observed graph entry-point ratio and unresolved graph target count (2df0b55, 81fc4f5). Unresolved graph target count is NOT unresolved dynamic-call count.
- Source citation verification now rejects non-UTF-8 canonical reports and reports `partial` if citation checks truncated (945cd50, bd6a39b). Focused CI pending.
- Production Datascrip graph generation and dynamic-call classification still outstanding; no candidate fingerprint or tracing changes.

## 2026-12-11 — Explicit batch CI gates
- MCP reader push trigger narrowed to `ci/test-batch.json` (4be57dc); manual workflow_dispatch retained.
- NAV Agent push trigger on datascrip narrowed to `ci/test-batch.json` and reads `nav_scope` (analysis/discovery/mcp/recursive/full) from marker (8d28e79). Scheduled full regression, manual dispatch and pull_request retained.
- First Stage 6 batch marker created at e19a615 with nav_scope=analysis; MCP reader suite runs in same batch. Tests must be checked before acceptance. No candidate retracing or fingerprint changes.

- Initial NAV workflow edit 8d28e79 produced invalid YAML (unindented Python heredoc); fixed in feda7c3 and added ci directory to sparse checkout in f20bbbb to prevent unintended full-suite fallback. Re-triggered explicit batch at 9377849: NAV 48686601921, MCP 48686601923. Pending final result.

## 2026-12-11 — Stage 6 C/AL source-claim lexical proof batch
- Added `_cal_executable_code` to mask C/AL comments and quoted literals before accepting an operation token (955df4b, a056891, 650762e); avoids treating a commented INSERT or a quoted error message as executable operation evidence. Added focused regressions (a6798b3).
- Batch marker 5f26605 requests NAV focused analysis and MCP reader suite. CI result pending. Typed record receiver, target table and runtime semantics remain unverified.

- Batch 5f26605: NAV 48687180282 SUCCESS; MCP 48687180332 FAILED (2 regressions: incorrectly escaped regex word boundaries and fixture newline literals). Fixed source 488eec and fixture 153274b; rerun batch e34b7d9 pending. Stage 6.2 not yet accepted.

## 2026-12-11 — Stage 6.2 typed C/AL Record receiver batch
- Added conservative `inspect_cal_record_operation` helper: identifies explicit `Record <numeric table ID>` declarations for a unique executable receiver call; returns unresolved for undeclared, ambiguous or multiple calls. Static-only evidence: table_write_verified and runtime_verified remain false. Commits 6ebd3a1, ee4274f, 56c5e56.
- First batch 9356e68: MCP 48687907568 FAILED (fixtures accidentally contained literal backslash-n, so declarations were not on separate lines); NAV run 48687907811. Fixed fixture 08f54e8.
- Retry batch 00719b8: MCP 48688061242 SUCCESS and NAV 48688061296 SUCCESS. Production source-backed receiver proof and actual Datascrip depgraph remain Stage 6.2/6.3 open. Candidate fingerprint unaffected.

## 2026-12-11 — Canonical cited Record receiver proof
- Added `verify_cited_record_receiver`: requires successful digest-bound canonical citation operation verification, reads exact ZIP member, confirms receiver.operation on the cited line span and a unique Record numeric table ID declaration from the same source object. Explicitly reports table_write_verified=false, reachable_path_verified=false, runtime_verified=false (49a5cc0).
- Added regressions for uncited claims, receiver mismatch and conflicting declarations (4e4fda8).
- Focused batch 6a6c2c6: NAV 48690343527 SUCCESS, MCP 48690343563 SUCCESS. This is static source evidence, not end-to-end business-flow or runtime proof; Stage 6.2 remains open pending broader provenance acceptance.

## 2026-12-11 — Stage 6 dynamic calls and graph identity memory batch
- Added bounded static `classify_cal_dynamic_calls` for C/AL CODEUNIT/PAGE/REPORT/XMLPORT RUN and RUNMODAL; masks comments/literals, separates literal numeric targets from unresolved expression targets, returns unknown unresolved total on truncation. This is syntax-level inventory, not full dynamic-call coverage (d0576f1, 5368f11, 54d21be).
- Added synthetic tests for numeric/expression calls, false positives and truncation (8a7db68).
- Replaced whole-file read hashing for ZIP and graph manifest verification/production with chunked SHA256 (c6b733e, 4f5c682).
- Batch 7377965: NAV 48694628839 SUCCESS; MCP 48694628797 SUCCESS. Actual Datascrip graph production and source-wide dynamic-call census still pending; Stage 6.3 remains unchecked. Candidate fingerprint unchanged.

## 2026-12-11 — Stage 6.3 real Datascrip graph verified
- Initial real graph build workflow 48694905240 SUCCESS at 9f5245b: generated SHA256 source-bound SQLite graph (4,696 objects; 20,293 procedures; 77,482 edges). Source ZIP SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86 matched canonical evidence manifest. Dynamic syntax census: 4,696 TXT members, 75 RUN/RUNMODAL sites, 26 numeric targets, 49 unresolved expressions, no truncation.
- Added strict canonical source digest preflight 3937f97, canonical PROCESS_REGISTRY.md entry object coverage fee3f2e, digest-verified previous graph reuse 0649d70 and 5067ea0; second graph workflow 48695497362 SUCCESS (graph_reused=true), NAV 48695497419 and MCP 48695497353 SUCCESS. 34/34 registered entry objects found in graph across eight families. P2B graph seeds show only 2 reachable nodes, not proof of business-flow coverage.
- Added canonical evidence artifact existence and explicit static caveats b7966e5. Final graph batch 48695737169 SUCCESS, NAV 48695737211 SUCCESS, MCP 48695737303 SUCCESS at 4259967. Final artifact: canonical_source_identity_verified=true, graph_source_verified=true, graph_reused=true, registered_entry_point_missing=0, canonical_artifact_coverage_complete=true, missing_canonical_artifacts=[]; 8 families. Artifact ID 16479270501.
- Marked 6.3 source-static coverage complete (94aad18). This does not establish runtime/action-trigger reachability, full indirect dispatch, or P2B branch semantics. Stage 6.2 per-claim provenance remains open; no candidate retracing or fingerprint edits.

## 2026-12-11 — Stage 6.2 source citation audit and Stage 6 closure
- Added source citation audit script 9c4cac9 and batch step 4a69301. First graph run 48696094887 FAILED by design: seven canonical evidence reports use shorthand citations (e.g. Page50:26, Codeunit415:224) rather than full source paths; only sales_order 81 full-path citations passed. NAV 48696094596 and MCP 48696095780 SUCCESS.
- Added explicit shorthand citation normalization to canonical source ZIP member paths (27ad596) and regression (9f9fe1d); 1000-citation bound, gap reporting rather than silently claiming completeness (4305074). Graph 48696407532 SUCCESS: all 170 citation spans in 8 families resolved; sales_order Codeunit82.txt:81 COMMIT token confirmed. MCP 48696407787 FAILED because no-citations monkeypatch only disabled full-path regex; fixed test 1b204d4 to disable both parsers. NAV 48696407433 SUCCESS.
- Final batch 6bb03fc: graph 48696650288 SUCCESS, MCP 48696650919 SUCCESS, NAV 48696650220 SUCCESS. Artifact 16479871350. Marked 6.2 source-location provenance complete, Stage 6 now 4/4. Static source citation presence is not verification of business claim semantics, trigger reachability, or runtime posting. Candidate fingerprint and tracing remain untouched.
- Stage 7 activated; next audit existing MCP APIs before modifying routes.

## 2026-12-11 — Stage 7.1/7.2 MCP API routing
- Audited existing tool contract in MCP_API_AUDIT.md (cc42e8f): canonical-first search_business_knowledge, retrieve_business_evidence, orchestrate_business_process, paginated get_reconstruction_artifact, existing analyze_business_process; no duplicate aliases introduced.
- Added read-only get_analysis_coverage with bounded source citation counts, invalid-process/limit rejection and explicit source-static/runtime caveats (53b4135). Added stdio discovery/schema tests (059215b) and authenticated local HTTP parity tests (c28f9df).
- Batch 53cd9b0: MCP 48697049252 SUCCESS, NAV 48697049253 SUCCESS; graph workflow 48697049186 SUCCESS with graph_validation=false (no expensive graph rebuild). Stage 7.1 and 7.2 complete; production deployment and natural-language discovery remain open.

## 2026-12-11 — Stage 7.4 exact Indonesian natural-language MCP discovery
- Added exact question `jelaskan alur posting order di datascrip` to MCP stdio (1546164) and authenticated local HTTP (36ee2c9) tool-call regressions; no filename or object ID required. Both assert canonical datascrip:bpr:sales_order and trace_required=false.
- Focused batch 980ee13: MCP 48697229242 SUCCESS, NAV 48697229351 SUCCESS, graph workflow 48697229206 SUCCESS with graph_validation=false. Stage 7.4 verified. Stage 7.3 production packaging/authenticated deployment and Stage 10.5 actual Claude client remain open.

## 2026-12-11 — Railway production deployment inspection (Stage 7.3 pending)
- Railway project captivating-reflection, production service nav2015-agent sources ayabenz/nav2015-agent branch datascrip. Dockerfile copies source, data and reports and builds missing symbol search index. Railway production config uses uvicorn nav_ai.mcp_http:create_http_app with NAV_MCP_BEARER_TOKEN configured (variable name observed, value not accessed).
- Deployment 59796ed2-d7f8-4a0e-ab71-6509c5958a66 SUCCESS at commit e6ad614; startup logs confirm StreamableHTTP session manager, Uvicorn ready and POST / HTTP 200 requests. These logs do NOT establish authenticated tools/list/tool-call responses or current latest MCP code deployment. Local authenticated HTTP and stdio parity tests passed separately.
- Railway auto-deploys individual datascrip commits even though GitHub focused test CI is batch-gated; production build/deploy batching is not yet configured. Do not change production deployment policy without evaluating consequences.
- Stage 7.3 remains open pending authenticated production tool-call verification and deployed commit alignment; Stage 10.5 actual Claude client behavior also remains unverified.

## 2026-12-11 — Stage 8 timeout recovery implementation, validation pending
- Existing mcp_recursive.py already enforced POSIX signal or Python-thread tracing timeouts, used recursive_dispatch atomic SHA-verified checkpoints, and bounded response size. A timeout raised TimeoutError to the MCP tool caller without exposing an existing saved checkpoint.
- Implemented partial_timeout response on deadline with verified prior checkpoint counts and a bounded continuation descriptor, or explicit checkpoint_available=false when no checkpoint exists (f678a52). No graph edge is fabricated. Tests for both cases added (49f2e3f).
- Focused batch 66185e1: MCP Reconstruction Reader 48698204864 SUCCESS; graph validation 48698204937 SUCCESS (graph_validation=false); NAV recursive focused workflow 48698204833 still in_progress at checkpoint. No fingerprint or candidate tracing changes.
- Remaining: NAV recursive run completion, resume-vs-fresh fixture parity, real target profile, and production authenticated transport verification.

## 2026-12-11 — Stage 8 real graph traversal parity hardening
- Batch b4df3fe: NAV 48707065753, MCP 48707065721 and graph 48707065728 SUCCESS. Actual Codeunit 80.AdjustFinalInvWith100PctPrepmt produced 1 visited node and zero CALL edges; resumed 1.73s vs cold 13.59s. This proves checkpoint reuse but not nontrivial graph traversal.
- Strengthened real graph smoke to select a procedure with CALL edges and assert visited_count>1 and depth>=1 (269a496). First batch 172d4a0 graph 48707747292 FAILED on a script SyntaxError (literal backslash-n inserted in assertion); NAV and MCP otherwise passed. Fixed script syntax e103594.
- Focused rerun 6afcfc0: MCP 48707955131 SUCCESS; graph 48707954976 and NAV 48707955133 still in_progress at this checkpoint. Do not mark nontrivial parity complete until graph artifact verified. Candidate fingerprint and source ZIP unchanged.

## 2026-12-11 — Stage 8.4 nontrivial real Datascrip graph parity verified
- Graph batch 48708272494 SUCCESS: selected actual CALL-connected Codeunit 80.PostItemJnlLine (13 direct CALL edges), visited 46 nodes, depth 1, resumed traversal identical to cold, repeated checkpoint zero-work. Timing initial depth1 9.59s, resume depth2 29.89s, cold depth2 37.14s, repeat 3.57s. Graph source remains SHA-bound and runtime_verified=false. MCP batch 48708272499 SUCCESS; NAV 48708272477 in progress at last inspection.
- Corrected two smoke-script escaped newline syntax errors that caused graph runs 48707747292 and 48707954976 to fail; no source/fingerprint changes. Stage 8.2 and 8.4 marked complete; 8.1/8.3 remain open.

## 2026-12-11 — Stage 8.1 graph-index profiling validation pending
- Added read-only SQLite PRAGMA index_list(edges) and EXPLAIN QUERY PLAN for indexed CALL src lookup to real Datascrip trace smoke (bb0390b). Fails closed if planner does not use index. New focused batch bf030b7: graph 48708720572 and NAV 48708720649 in progress; MCP 48708720646 SUCCESS at last inspection. Stage 8.1 remains open pending graph plan artifact and full timing profile; 8.3 remains open pending explicit cycle/budget/partial provenance assertions.

## 2026-12-11 — Stage 8.1 graph profiling verified
- Inspected completed graph job 149726357543 from run 48708720572: SQLite `EXPLAIN QUERY PLAN` reports `SEARCH edges USING INDEX ix_e_src (src=?)`; edge indexes ix_e_do, ix_e_so, ix_e_dst, ix_e_src present.
- Actual Datascrip `Codeunit 80.PostItemJnlLine`: 13 direct CALL edges, 46 visited nodes; resume_equals_cold=true, repeat_zero_work=true. Cold depth2 53.228173s (graph expansion 53.192652s); resumed depth2 42.974534s (graph expansion 42.937311s); source/graph identity ~0.026s and source preview/response ~6 microseconds. Dominant cost is graph expansion, not SQLite unindexed src lookup or response serialization. Transport timeout not separately proven in production.
- Graph 48708720572 SUCCESS, NAV 48708720649 SUCCESS, MCP 48708720646 SUCCESS. Artifact 16484383456, head bf030b786b552ca7535cb0f0471d30f47b97a6a2. Stage 8.1 marked complete; 8.3 cycle/budget/partial provenance focused regression pending. No source/candidate fingerprint change or candidate retrace.

## 2026-12-11 — Stage 8 performance follow-up
- Identified repeated whole-export scans in source_audit._resolve_cached on every new object. Graph log shows first neighbor expansion ~9s and cold pre-interprocedural phase ~46.6s.
- Added revision-stamped header index, retaining all matching export locations, original full-member digest and ambiguity checks (cb096ad). Added multi-object ZIP/cache reuse/ambiguity regression (fe15d25). Batch 24d28f2: graph 48710032248, NAV 48710032264, MCP 48710032213 pending. No measured speedup claimed yet.
- Source audit is included in recursive checkpoint engine digest, so old recursive checkpoint identity may change. Candidate fingerprint preservation must be verified independently; no candidate retrace requested.

## 2026-12-11 — Granular CI test selection
- NAV batch selector supports nav_scopes, legacy nav_scope, deduplication, explicit skip/full, strict validation. Commits 44ee13d, 2724c29, df54603. Initial batch 5816ec8 superseded by cddd7df to disable unrelated MCP reader tests (5eeac23) and graph validation. Previous NAV run 48710032264 succeeded. New batch validation pending; PR/manual scope selection unchanged. No analysis engine edits.

## 2026-12-11 — PR/manual CI scope optimization
- Previous batch 48710575323: 14 passed in 0.08s, cached environment, recursive/full skipped, downstream analysis skipped. Reader 48710575376 and graph 48710575491 heavy steps skipped.
- Added changed-file dependency union (53db4cd), PR diff and manual opt-in analysis (9914587), manual scope CLI (b5b0c62), regression tests (6318588). Selector-only batch 5837db1 pending. Unknown executable changes remain full fallback. Actual PR/manual event not yet exercised.

## 2026-12-11 — Stage 8.3 global traversal budgets
- Fixed root and smaller resume budget overflow, deterministic neighbor dedup and partial provenance (536be30, 349906d, c625565). Added regression 40dcd77. Batch 6cd4dc4 runs 48711183201, 48711183319, 48711183204 pending. Independent candidate fingerprint verification deferred to final RBP acceptance per user; engine checkpoint identity may change. Time/cycle validation outstanding.

## 2026-12-11 — Isolated CI triggers
- Separate NAV, graph and MCP reader manifests and workflow paths. NAV-only commit 3057839 triggered only 48711434880; graph-only 5d266fd triggered only 48711440378; reader-only 56ded8a triggered only 48711445155 (success, tests disabled). Previous NAV 48711183201 cancelled; graph 48711183204 succeeded. New NAV/graph results pending. Legacy shared manifest retained for history; use dedicated manifests going forward.

- Stage 8.3 isolated graph 48711440378 passed parity; NAV 48711434880 failed 2/70 (old root guard and repeated Codeunit 90 frontier). Removed guard and preserved frontier order; same exhausted node budget remains truncated. Fix commits edebb6c/bbb7ccc; recursive-only retry 148c158 pending.

- Global MCP deadline now covers preview and serialization; propagate TimeoutError before OSError and reject oversized timeout checkpoints (39f82c2, ec50952). Regression 4e9f6ae pending; wait for NAV 48711922014 to avoid concurrency cancellation. Thread-native blocking calls and timeout recovery remain limitations.

- NAV 48711922014 passed 35 tests in 118.87s; no downstream analysis. Added cycle/duplicate regression a649a0a; final NAV 8f48a50 and graph b98c5c9 (reuse 48711440378) pending: [{"id":48712257983,"name":"NAV Agent Tests","status":"in_progress"},{"id":48712270001,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]

- Performance acceptance added (333b15b): each trace <3s, focused suite <30s. Prior final NAV 48712257983 and graph 48712270001 succeeded. Exact-budget result cache and single checkpoint read/conditional write f515587; pytest durations c98b37d. Pending runs [{"id":48712959377,"name":"NAV Agent Tests","status":"in_progress"},{"id":48712968216,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]. Cold/resume optimization and cache regression tests remain.

- Performance runs 48712959377/48712968216 passed; cold 15.03223s, resume 7.161578s, repeat 0.352765s, 37 tests 137.33s. CU80 72.41s and CU90 61.69s dominate. Targeted catalog header index b890db5, OnRun memo bfeee47, header fast path 4ac38b3/a69e376. Pending [{"id":48717732060,"name":"NAV Agent Tests","status":"in_progress"},{"id":48717738068,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]. Broad source/analysis/recursive batch is not focused-only acceptance.

- Iteration 32 passed 67 tests/125.46s and graph parity; cold 13.400947, resume 8.893604, repeat 0.464427. Added separate cProfile pass 057c3ea; test immutable input symlinks f41f908, same assertions and isolated writable checkpoints. Pending [{"id":48718115003,"name":"Datascrip Graph Validation Batch","status":"in_progress"},{"id":48718149501,"name":"NAV Agent Tests","status":"queued"}].

- User revised mandatory performance acceptance: cold <5s, resume <5s, repeat <1s, focused recursive suite <30s; unchanged coverage and parity requirements.

- Profile 48718115003 success: cold 11.361098s, resume 7.594263s, repeat .419842s; focused 48718149501 37 passed/100.19s. Profile cumulative deepcopy 8.082s, json.dump 7.801s, header index 6.105s, CALL analysis 13.857s (overlapping). Bulk JSON eb102e3 and bulk header a6d3ecf pending [{"id":48718463559,"name":"NAV Agent Tests","status":"in_progress"},{"id":48718468818,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]. Header bulk read increases per-member memory; verify whitespace/encoding parity. Remaining deepcopy/interprocedural optimization.

- Iteration 34 passed 43 tests/70.12s and graph parity; cold 9.551552s resume 6.450218s repeat .43325s. Header profile 1.811s vs 6.105s. Iteration 35: no-VAR fast path e867b4e, copy-on-write binding 49ed27d, parsed filter objects 75bd4cc, persisted cache copy reduction e094826. Pending [{"id":48718838400,"name":"NAV Agent Tests","status":"in_progress"},{"id":48718844870,"name":"Datascrip Graph Validation Batch","status":"queued"}]. Verify malformed body behavior and alias isolation; broad batch not focused acceptance.

- Iteration 35 passed 61 tests/68.11s and graph parity; cold 5.926077s resume 3.735961s repeat .365548s. Iteration 36 parsed VAR source reuse 6c277ad/6cc6adc, read-only direct binding cache 07b870c. Pending [{"id":48721280603,"name":"NAV Agent Tests","status":"in_progress"},{"id":48721285765,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]. Shared binding snapshot requires alias-isolation regression; focused-only acceptance pending.

- Iteration 36 passed 37 focused tests/66.38s and graph parity; cold 6.659731s resume 4.243379s repeat .423924s. Iteration 37 shallow container forks for assignment flow 145f7ba and record filters 42ed1c4. Pending [{"id":48721625059,"name":"NAV Agent Tests","status":"in_progress"},{"id":48721630727,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]. Nested facts assumed immutable during traversal; dedicated isolation regression still required.

- Iteration 37 passed 61 tests/42.71s and graph parity; cold 5.712970s resume 3.541287s repeat .399921s. Iteration 38 interval sweep and bounded pure predicate cache 3f9991c, trace-local statement token cache 598b471. Pending [{"id":48721914465,"name":"NAV Agent Tests","status":"in_progress"},{"id":48721919837,"name":"Datascrip Graph Validation Batch","status":"in_progress"}]. Dedicated isolation regression remains outstanding.

- Iteration 38: 61 passed/44.17s, graph parity; cold 4.621207s resume 2.738302s repeat .345679s. All three trace thresholds met. Iteration 39 masked-source cache 1a50667, JSON-native eligibility 3df940a, regression tests 6ea0819. Pending []. Focused timing and alias isolation remain outstanding.

- Iteration 39: 39 focused tests passed/39.07s, graph parity; cold 5.100166s resume 3.010039s repeat .417412s. Cold threshold regressed. Iteration 40 invariant assignment parsing 988318d, field resolution cache 3e67728, branch isolation test a90ef91. Pending {"commits":["a7278490dd932781364cbd5d5d7b4734e5b0a249","e8db9ef0ea9dc56916dd25af13210ade27c16cbf"],"runs":[]}. Remaining cache alias and exact-result regression.

- Iteration 40: 40 focused tests passed/50.28s, branch isolation passed, graph parity; cold 3.983149s resume 2.397135s repeat .366527s. Iteration 41 effect map reuse and published binding isolation 80f569b, native ASCII detection 795ac69, shared parsed cache deb7875. Pending {"commits":["8a21871072cdddb595dd02cfd76bcc96f5b28df2","9740df72dcdbf29be82fbc45c894082f3babca3c"],"runs":[]}. Exact-result and alias regression outstanding.

- Iteration 41: 40 focused tests passed/49.54s; cold 3.614174s resume 2.246487s repeat .406621s. Iteration 42 exact JSON roundtrip guard and single serialization a972b57, cache corruption/isolation regression d5bad75, source descriptor serialization reuse 9021c9d. Pending {"commits":["a4e8515e310a1d3f98eea169e93b0fe5e58f7bbc","c76b8782e3fd3acb9fa761090536dbfc9a605445"],"runs":[]}. Source descriptor immutability assumption and internal binding alias regression remain to verify.

- Iteration 42: NAV 48729672994 41 passed/34.93s, exact cache parity/isolation/corruption passed; graph 48729679098 parity and zero work true; cold 4.2548s resume 2.372152s repeat .405676s. Iteration 43 incremental hashing of cached UTF-8 source descriptors b727986; pending ["8c667b52bebac80984b49f88573b3ed4ae7c75d1","e14f8b567bedfefa1d8c2c4a0a93d61f5384209c"]. Source descriptor immutability remains to verify.

- Iteration 43: NAV 48730187767 41 passed/46.06s; graph 48730191264 cold 4.635294 resume 2.609158 repeat .448857, parity true. Iteration 44 CI-only parallel shards 2de6255, plan reconciled 6e165bb; manifest 83c3385b2131525f1b6cc7f13a96d887e24679d9. Parallel wall time is not serial engine improvement. No dependency changes. Pending coverage and timing verification.

- Iteration 44: NAV 48730655173 success, 1+1+39 passed, 19s parallel wall-clock vs 46.06s serial; downstream analysis explicitly skipped. All measured targets met. Plan 4d8cb18. Removed mutable descriptor identity assumption by restoring content-based memo key e13baf8; final revalidation pending ["1d5b6763c398dd454298433a68c018674d6d2167","4c3417671f338f3d77a42931957c8ab73d8bec81"].

- 2026-12-11: User approved adding mandatory multi-source orchestration. Root plan 96adcdbe adds Stage 9.7–9.15 and 10.6: server-side evidence policy, actual source consumption, fusion/conflicts, coverage evaluator, targeted tracing, structured package, Claude instructions, latency/cache optimization, real integration and production client verification. No implementation or tests claimed. Existing Stage 8 checkpoint retained; no candidate fingerprint verification until final acceptance.

- Stage 8 closed: final safe-cache NAV 48730878803 success (41 passed, 26s parallel), graph 48730885288 success (4.797209/2.832724/.441561s, parity and zero work). Downstream skipped. Cooperative timeout limitation retained; independent fingerprint verification deferred to 10.2. Stage 9 active.

- Stage 9 batch 1: reuse orchestrate_business_process (not graph-only analyze_business_process); default source/graph inspection, exact cited span verification and evidence consumption manifest e663b30; MCP descriptions 991914d; regression 055ddcc; reader batch 66f2f47c498d30d10b0db3b431fe651499883afc. Explicit report-only opt-out preserved. Actual graph consumption, bounded package, conflict/gap policy and targeted tracing pending. No acceptance checked yet.

- Stage 9 default multi-source batch 48732372300: 84 passed, 1 failed stdio trace at 1000-char response budget. Suspected optional profiling/provenance overflow; c10e539 fixes progressive omission while retaining checkpoint summary. Revalidation pending ["1e329cd6a1d040624470b93900fb7e004165cb09","c570e11767a972034d7dc51de60768e7f5d46510"]. Existing default-source implementation found in branch and retained; graph consumption and gap tracing remain open.

- Stage 9 regression repair verified: MCP 48732780044 85 passed 2.90s; NAV 48732788249 41 passed 27s parallel, downstream skipped. Found contract envelope bug: graph processes nested under result, transport success is not evidence consumption. af47234 correlates indexed nodes to report phases; be1b021 adds positive/negative tests. Batch 8ea6ff89 pending. Object-level correlation is not procedure-level proof or complete claim coverage; real graph integration remains mandatory.

- Graph correlation batch 48733250087 verified: 87 passed in 3.15s. f2d385a adds per-phase source span counts, procedure-name correlations and explicit gaps, without asserting semantic or runtime proof. 441e066 adds report-only coverage regression; batch 1b33c29 pending. Procedure-name match is not yet source-span-to-procedure proof; canonical root fallback and actual data_dir identity alignment remain open.

- Phase coverage 48733658095: 88 passed 2.60s. Refactored indexed graph traversal (65c71e6), added fallback from verified canonical object pointers (fa12e0f), excludes seeded-only graph results; max 3 roots, depth 2, 40 nodes per root. Batch b7503a97a0a651b0f1a70cf007e95ee2c8f2ef7b pending. Object roots are not proven entrypoints; procedure-root and real graph validation pending.

- Fallback batch 48733916994: 87 passed, 1 failed because missing-graph test used actual graph and fallback consumed evidence. 9f4f949 isolates data_dir and adds explicit SQLite CALL fixture; rerun 30721d2b6d21c56608a00198e30011f99036954c pending. Source identity alignment remains open; fixture uses canonical repository source with temporary graph intentionally.

- Fallback fixture revalidation 48734540441: 89 passed 3.62s. Added exact object/procedure index lookup and procedure-first fallback (08e28f7, e881091, 01a9851); batch 35da83655001d700cf30a51b8a6053e908555c68 pending. Section co-occurrence is not proof of procedure ownership of cited span or actual entrypoint; identity alignment pending.

- Procedure roots 48734797839: 90 passed 4.07s. ad1e3ae binds citation verification to selected data_dir; 47c630c rejects cross-company canonical fusion; bc6e1aa tests mismatch and company isolation. Batch 3d16ff07bf07e86343a79025a5882be34f48f68a pending. Graph build provenance still unverified; missing archive remains explicitly unresolved, not stale. No semantic candidate fingerprint change intended.

- Procedure root batch 48734797839: 90 passed 4.07s. Source citation verification now uses requested data_dir archive, rejects mismatched archive digest and cross-company canonical mixing (91afef1, ec4a2a0, e06e5c3). Batch 41c960575880588f66b2d7c345d06ba937a05016 pending. Graph build provenance still not bound to archive digest; missing archive permits report-only evidence but no verified spans. No candidate fingerprint changes intended.

- Source identity batch 48734993058: 93 passed, 1 failed duplicate fixture directory creation (concurrent existing copy setup). Removed duplicate setup bc8ff7f. Graph provenance f93f367 verifies manifest source and graph digest; unbound graph hints do not satisfy multi_source_complete, stale/invalid correlations excluded. 4ea9be9 tests unbound/verified/stale. Combined batch b24aa1196e66cca7665574261e21f0226ff7201f pending. Actual tracked graph lacks manifest; cannot assert source-bound identity without trusted build provenance.

- Combined source/graph provenance 48735231944: 94 passed 4.95s. 53a932e wires explicit source ZIP to actual incremental graph rebuild and carries manifest in cache/artifact; d8a4751 carries manifest through global cache restore. Old graph remains unbound; workflow changes not yet validated on real rebuild. No retroactive manifest created.

- Claim-level initial coverage 1c8fa16 and regression 1e56851: classify observations by branch, validation, exception, transaction, mutation and ledger; token correlation is not semantic proof. multi_source_present distinct from multi_source_complete (conservatively false). Batch 525049bf4e31337945c1fe3ea91b2725fa03ecdd pending. Actual graph rebuild/cache validation still outstanding; no forced rebuild.

- Claim coverage 48736585453: 95 passed 8.21s. 2a78b88 preserves exact source citation coordinates, excludes truncated excerpts and masks comments/strings within excerpts; fe918da checks span linkage. Batch bb939cc481580f036a816f14e9f2d7d468f34ac2 pending. Existing verifier only proves tokens or conservative receiver declaration, not execution semantics; excerpt may start inside a comment, so lexical context is not guaranteed. Trusted graph build validation remains open.

- Claim span run 48736856731: 96 passed 7.96s. a027172 adds conditional single procedure trace (depth2 nodes40 timeout10 max_chars4000) gated by verified graph identity, cited object, explicit indexed procedure and correlation gap; b8a40e7 tests no trace for report-only/unbound graph. Batch 538d1b3949fe99d96669f06ed9c1d0329e84ce07 pending. Positive execution and actual returned evidence consumption not yet validated; trace_executed currently uses transport success and needs stricter payload validation. No candidate retracing intended.

- Conditional guardrails 48737070546: 98 passed 11.01s. a338222 validates target and visited budget, rejects timeout payload and attaches bounded trace edges to phase. 4adec09 mocked positive fixture conditional on existing procedure gap; must strengthen to deterministic non-vacuous positive test. Batch 583e1e8be3a0f9ff1b4aa74fc03e8cf869c20977 pending. Actual trace edge schema and source/graph build integration remain open.

- Trace consumption 48737310181: 99 passed 12.32s. 070a602 removes conditional assertion; bf2c35b filters root-connected edges using actual src/dst/src_depth/dst_depth schema; 6e3b06a tests disconnected rejection. Batch 842b43314eca729406239b03e91501702f356c39 pending. Fixture still mocks recursive tool; depth labels not independently validated as shortest path. Actual graph build and semantic verification remain open.

- Connected trace batch 48737596990 failed (98 passed, 1 failed, 10.61s): mandatory positive assertion exposed absent procedure gap. 6307079 explicitly introduces Post reference into copied canonical CU80 section fixture; 01e9115 independently bounds reachable depths via BFS. Retry 722fcac21198ef814e1f73c509e0e7e834ac085a pending. No production report changed; real engine positive path still pending.

- Corrected fixture/BFS run 48738169505: 99 passed 12.65s. 94ce606 adds real Datascrip CU80 CALL-connected procedure test with isolated temporary checkpoints, existing ZIP/graph and production orchestration budget (depth2/nodes40/10s/4000 chars). Batch 4161ddf3610e6a19dd07517fdd6fef198076269c pending. Direct real engine test is not yet end-to-end orchestrator or graph provenance proof.

- Real engine budget run 48742070074 succeeded. 960d19d extends fixture to invoke actual recursive tool via orchestration, reusing isolated checkpoint and injecting deterministic retrieval gap; actual indexed procedure resolution retained. Batch c7fd10e3b7c02e6d71e353d5381779d6ea953a52 pending. Graph manifest generated for test snapshot is not proof of production build provenance; retrieval gap simulated.

- Real orchestration 48742252233: 100 passed 14.27s. 7deef59 adds digest gate for newly generated graph before publishing fingerprinted indexes; existing reuse path unchanged. Actual build and deployment persistence not verified. Global workflow guessed path nav-global-analysis.yml returned 404; locate actual path before further edits. No forced rebuild requested.

- Located .github/workflows/datascrip-global-analysis.yml. e1d7631 validates restored graph manifest if present, explicitly permits legacy unbound cache. Dockerfile copies repository data/ and rebuilds only symbol index; cache restore alone cannot supply production graph manifest. Actual publication/restore tests and verified artifact persistence remain pending. No retroactive provenance generated.

- Graph validation batch 30cef0b: source-bound real Datascrip graph + canonical source citation checks, reuse existing verified artifact 48730191264, trace_validation disabled. CI run not yet observed; result pending. Publication/restore workflow inline gates not yet directly tested; Docker artifact persistence still open.

- Graph run 48743806339 still in_progress at last poll. c86220d adds source/graph manifest tamper and missing/nonzip regression tests; 3fa4816 wires them into focused MCP reader workflow; df86572 dispatches reader batch. Neither test result is confirmed yet. Production Docker artifact delivery unresolved.

- 48743806339 graph batch succeeded, SHA256-verified source-bound graph reused, canonical registry coverage complete (not runtime). 48744014726 MCP Reader 102 passed 15.03s incl manifest tamper tests. a63eb49 adds Docker build-time manifest mismatch rejection and explicit legacy unbound diagnostic; Docker build not yet executed, artifact not persisted to repository automatically. Publication/restore inline gates still require dedicated validation.

- Stage9 restore gate: 3c9e8ff rejects cached graph without valid source-bound manifest in incremental workflow (rebuild downstream indexes only); 34a3c1a adds five subprocess tests executing actual inline gate (valid, missing manifest, changed source, graph hash, schema); 5f72053 includes tests in reader CI; c67eeff dispatches. Result pending. No candidate fingerprint/retracing changes intended.

- Restore gate real-inline tests passed in reader run 48746051269 (107 passed/18.14s). 1001b3e adds publication gate inline execution tests (valid, modified source, mismatched graph digest), 5346812 triggers focused batch; result pending. Docker verified artifact promotion still unresolved.

- Publication/restore gate focused CI run 48746228949 SUCCESS (110 passed in 18.12s). Railway production service nav2015-agent identified in project captivating-reflection: GitHub branch datascrip, Dockerfile builder, no mounted volumes; production cannot consume GitHub Actions graph artifact without an explicit promotion mechanism. No Railway settings or deployment manually changed. Repository data/depgraph/datascrip/depgraph_manifest.json absent from git tree; existing tracked graph cannot be retroactively attested. Next implement explicit verified artifact delivery, then deploy and test.

- Docker guard focused regressions added 13fbfb7 (matching source/graph, source tamper, graph tamper, legacy unbound), wired e504ffc, dispatched 700ed82. Result pending. Railway service config verified read-only; production verified graph promotion still missing.

- Docker guard run 48746691749 SUCCESS (114 passed/17.02s). b2f318b adds manual-only verified graph promotion workflow: verifies successful source graph batch run, current canonical ZIP digest, artifact graph SHA and SQLite integrity, size limit; commits exact verified DB+manifest for Docker on datascrip. 604e4d1 adds workflow contract test; 1456992 dispatches reader batch. Promotion not dispatched and production not verified; git tree graph still legacy until promotion.

- Promotion contract CI 48750975999 failed solely on literal escaped newline assertion (114 passed, 1 failed); corrected test in 542a1f8, triggered rerun batch 2e8b26f. Await retry; actual graph promotion and Railway deploy remain unverified.

- Promotion contract rerun 48751197883 SUCCESS 115 passed/11.67s. Batch-triggered verified graph promotion implemented 49fbf80/47c9edd, contract updated 99c5838, dispatched f13d1cd using successful graph validation run 48743806339; promotion run 48751570669 in progress. Deployment unverified.

- Graph promotion run 48751685879 SUCCESS, promoted commit d07ad20dddd58360fe709b566a6cf0eb8b7de2a3; Git tree contains graph manifest source ZIP sha256 d448bdc... and graph sha256 ec213357... . Railway deployment 196f4e8e-d004-4898-9371-665922272fad SUCCESS on exact commit d07ad20; build logs show 'Docker graph provenance: verified' and symbol index rebuilt. Production container verified at Docker build level; authenticated MCP tool-call consumption not yet verified.

- Railway production deploy 196f4e8e-d004-4898-9371-665922272fad SUCCESS on graph promotion commit d07ad20; build log confirms Docker graph provenance verified. Added opt-in authenticated runtime graph attestation in MCP HTTP 91d143f, tamper/auth regression 0f29071, dispatched focused CI 1a88a2e (run 48752221209 queued). Runtime health and actual MCP tool-call consumption remain unverified.

- Runtime attestation CI 48752221209 failed during collection: test_graph_promotion_contract.py line 17 contained literal escaped newline in runner checkout. Branch currently has corrected Python line split; rerun dispatched via 82ca8f7, run 48752605031 in progress. Production graph build remains verified, live MCP consumption pending.

- Runtime attestation focused CI 48752605031 SUCCESS 115 passed in 19.14s; Railway production deployment f1002e55-730a-4aee-b979-0fab623a39e8 SUCCESS at b37788e. Verified source-bound graph in Docker, authenticated opt-in runtime attestation covered by tests. Production MCP tool-call consumption remains unverified; do not mark acceptance complete.

- Audit revealed prior focused CI 48752605031 (115 passed) omitted newly added runtime graph attestation test. Added explicit pytest node to focused workflow 0d3cd27, dispatched batch 75310c3, run 48753451612 in progress. Prior success not accepted as attestation test proof.

- Explicit runtime attestation test included in focused CI 48753451612 SUCCESS 116 passed/13.10s. Added actual JSON-RPC MCP integration test against committed real Datascrip source, canonical RBP and promoted graph (8f9b00a), added CI node (c61fd1e), dispatched batch b034c20, run 48753736689 in progress. This tests deployed-equivalent repo data, not production bearer-authenticated network call.

- Real Datascrip source+graph MCP JSON-RPC integration run 48753736689 SUCCESS 117 passed/18.21s. Strengthened same test to exact Stage9 Indonesian query 'jelaskan alur posting order di datascrip' (b4a58c2); focused CI run 48754156884 in progress. Production remote MCP consumption remains unverified.

- Exact Stage 9.1 Indonesian posting-order query through real Datascrip MCP JSON-RPC passed in run 48754156884 (117 passed/21.07s). Checked 9.1 in root plan commit 20937d3, state 36/57 (63%). Production network bearer-authenticated consumption not yet demonstrated.

- Strengthened real Datascrip MCP JSON-RPC acceptance: exact sales_order canonical artifact IDs, RBP section IDs and trace_executed=false (821a27f). Focused CI run 48754797891 in progress. No fingerprint-sensitive code changed.

- Stage 9.2 canonical automatic RBP retrieval and zero unnecessary tracing verified CI 48754797891 SUCCESS 117 passed/21.36s; plan marked checked f4fdf9c, state 37/57. Stage 9.3 added direct/warehouse posting branch narrative regression against real registered source-cited artifact (63bdaf5), focused run 48759240182 in progress.

- Stage 9.3 narrative direct/warehouse posting branch test CI 48759240182 SUCCESS 117 passed/17.66s. Added actual Datascrip ZIP C/AL source line-level assertions for Codeunits 50082, 50081, 5763, 7307, 80 (6bc5b23), registered focused test (d8eaae8), run 48759658806 pending; do not mark Stage9.3 until line evidence verified.

- Stage 9.3 real C/AL source-line test CI 48759658806 FAILED (1 failed, 117 passed): CU7307 line 550 contains Qty. Picked (Base) assignment rather than WhseShptLine.GET. Corrected GET citation to line 549 in a83ed77; focused retry 48760007588 in progress. Do not claim Stage9.3 verified yet.

- Stage9.3 actual Datascrip ZIP C/AL source line verification CI 48760007588 SUCCESS 118 passed/16.98s; marked plan 9.3 checked commit 30076ec; progress 38/57. Stage9.4 real HTTP MCP ambiguous warehouse query bounded steps/reads and zero trace test commit 6e33805, run 48760596332 in progress.

- Stage9.4 real MCP ambiguous warehouse query CI 48760596332 SUCCESS 119 passed/17.51s. Added real HTTP unknown process fail-closed regression with zero tracing (43e6449), CI 48760869922 in progress; remaining Stage9.4 scenarios pending.

- Stage9.4 unknown process fail-closed real MCP CI 48760869922 SUCCESS 120 passed/14.63s. Added real canonical custom NAV alias and 1000-character paginated large-artifact regression commit 39290ce, focused run 48761906941 pending. Dynamic dispatch and partial-coverage checks still required.

- Stage9.4 real canonical alias and pagination CI 48761906941 SUCCESS 121 passed/14.62s. Added real Datascrip partial claim semantics / dynamic dispatch not runtime proof test commit 5cc650f; focused CI 48762368699 pending. Stage9.4 not yet closed.

- Stage9.4 real partial claim semantic proof CI 48762368699 SUCCESS 122 passed/23.95s. Added explicit real Datascrip stale source archive and missing canonical report fail-closed tests commit 8820297, focused CI 48803748386 pending. No full suite or fingerprint-affecting changes.

- Stage9.4 focused CI 48803748386 SUCCESS 123 passed/15.32s. Marked Stage9.4 checked in root plan (d25adc6); overall 39/57. Stage9.5 now active for focused regression, latency and cache reuse measurements.

- Stage9.5 cold/warm canonical archive cache reuse timing test added commit 1549a13; focused CI 48804104238 pending. Requires measured output before 9.5 acceptance; no full suite.

- Stage9.5 focused suite CI 48804104238 SUCCESS 124 passed/24.14s. Corrected CI pytest capture to tee-sys (79115c1) so cold/warm latency and cache hit measurements are visible; follow-up CI 48804557244 pending. Stage9.5-9.15 not yet complete.

- Stage9.5 CI 48804557244 123 passed/1 failed MCP stdio fileno under pytest tee-sys; measured cold 10.749ms warm 0.606ms, cache hit +1. Changed focused CI to pytest -s commit 8043307; retry 48804924601 pending. No full suite, fingerprint unchanged.

- Stage9.5 CLOSED: focused CI 48804924601 124 passed/16.70s; real cold 9.476ms warm 0.340ms cache hit +1, 27.9x single-run ratio. Root plan marked checked commit da03b13. Stage9.6 active.

- Stage9.6 real MCP HTTP end-to-end Indonesian natural-language canonical selection and structured report/source/graph citations test added commit 8699401; focused CI 48806567081 pending. Stage9.5 previously closed 40/57.

- Stage9.6 HTTP MCP canonical multi-source citation regression workflow 48806567081: focused-reader-tests completed SUCCESS (all job steps green). Test asserts exact Indonesian query, canonical artifact ID, RBP report spans, source citations, verified graph provenance, bounded reads/steps, static-only classification; branch/ledger claim-specific citation and standard/custom alias through MCP still require explicit Stage9.6 acceptance. No full suite or candidate retrace initiated by this checkpoint.

- Stage9.6 CI job log inspected: run 48806567081 focused-reader-tests SUCCESS, **125 passed in 16.86s**. This confirms natural-language MCP canonical/RBP/graph/source citations and bounded static evidence. Stage9.6 remains unchecked pending branch/ledger claim-specific citations and alias MCP call coverage. Stage9.7–9.15 are not accepted: current orchestrator has evidence-consumption fields and conditional tracing, but lacks verified complete intent-specific policy, claim semantic coverage, and measured multi-source acceptance. No workflow dispatch capability available from the connected GitHub tool surface; do not mark unexecuted tests passed.

- Stage 9.6: Added real MCP JSON-RPC alias-consumption test for Gen. Journal Line/general_journal, Purch.-Post/purchase_order and owner transfer/p2b (`e740f1fabfa73e6ccbcd14708734f59cd37699d2`). Registered focused CI node (`8a0f55e4bcab2676db79f6c864582dfff28a44ef`), triggered reader batch marker (`397d1dde0f7a97fcc2d3519c793bac8dc011813a`). Initial commit-associated push-run lookup returned no runs; test acceptance PENDING CI. No candidate/tracing code or fingerprint inputs changed.

- Stage 9.6 alias MCP CI run 48807999213 SUCCESS (commit 397d1dde0f7a97fcc2d3519c793bac8dc011813a). Stage 9.8/9.10 incremental implementation: added per-source attempted/retrieved/consumed/missing/stale/failed/irrelevant manifest and per-kind token-versus-semantic claim coverage (`88900e9a03bfad916d42839c8f5240f838188d60`); regression tests (`8b1f677fca52f393d90a107e86954be692472634`); triggered focused batch (`080657ac530221e2d606c8794293eaaa40065309`). New batch run not yet visible at checkpoint; acceptance pending. Remaining 9.6 branch/ledger citation and 9.7–9.15 requirements remain open.

- Stage 9 evidence lifecycle and per-kind claim coverage focused CI **48808299696 SUCCESS**, including regression tests. Stage 9.6 alias CI **48807999213 SUCCESS**. Verified via workflow job conclusions. Acceptance for complete 9.8/9.10 and 9.6 branch/ledger proof remains open. State checkpoint updated in df0d5bd6ee12355bd0bce66177c4c999f1ddc734.

- Stage 9.6/9.12 claim citation register added (`248fb8d3757fd0f5199acd27e15d16e4194377ce`): deduplicated bounded per-kind source path/line spans linked to canonical artifact and report section, explicit excerpt_token_only/semantic_verified=false/runtime_verified=false. Focused regression added (`db93bf05017b89300057cdc8c5abb8f01b7c239d`); CI batch marker `9ca1e1ade69cb0f590897c7b9f3bc19bd0294ba5`. Pending CI verification; does not assert runtime or semantic proof.

- Stage 9.9 source-span evidence fusion implemented (`d51071ff2d5372f3c433ec37cd270b4e013afae8`): bounded deduplication by claim kind/path/span, provenance preserved, different observations flagged for semantic review (not asserted contradictions), unresolved tokenless claims retained. Regression added (`fb4a9e3f22da9705f9d425037a7a737095ad060a`), focused CI marker (`df6195d52d7764350b64a58f07a3d7938292a9fe`). Stage 9.6 claim-citation run 48808733081 still in_progress at checkpoint; no acceptance claimed until completed.

- Stage 9.6 claim-citation CI 48808733081 SUCCESS. Stage 9.9 evidence-fusion CI 48808860216 FAILURE: 28 failed/102 passed; root cause RuntimeError dictionary changed size during iteration when appending *_truncated fields to evidence_fusion. Fixed by iterating fixed category tuple (`0c384f1d928e4cd4a0807f23255f65711a8008b3`); retry batch marker (`86b5547476d0824017562083d998b68be8d542b8`). Retry result pending. No acceptance until green.

- Stage 9.13 MCP orchestrator tool description strengthened (`a582a2bafa42c698a14027b156c3297936bba873`): explicit canonical-first retrieval, source lifecycle, claim citations, evidence fusion, fail-closed semantic/runtime claims, and gap-only recursive tracing. Pending focused CI and live client acceptance. Retry workflow 48809169409 was in progress at last check.

- Stage 9.13 MCP guidance CI 48809408377 SUCCESS. Stage 9.11 targeted tracing audit policy added (`94a82f67a56edad09bf244c26471d484b3e2d2cb`): explicit eligibility, attempt counts and 1 target/2 depth/40 nodes/10s limits, no change to tracing invocation; regression tests (`91eb80031aa0184f573dccc1e840355acafe4631`); focused CI marker (`84070c7916efc8496bb4c680b1edacada560bad7`). Pending workflow verification.

- Stage 9.12 bounded response index added (`0d2617501314cfe7533c623c03577a15fee9ad9c`) with artifact IDs, evidence counts, partial indicator and follow-up hint; focused regression (`45fff3d4a6a4699dc3773caeb78afd25154591cc`); batch marker (`b0d6d9c0c4ed52cdc75451ca68f050124a422f0e`). Stage 9.11 focused CI 48809622900 still in progress at check; new batch pending. This is not cursor-based pagination; Stage 9.12 remains open.

- Stage 9.12 response index CI 48809751976 SUCCESS. Stage 9.8 source evidence lifecycle fixed (`dd1da88018d00f4f762ab3f3683aa96584028a34`): tool/verification errors classified as failed separately from missing and stale; regression (`64d41fc29925fc8ae2c3ea01dc55a41a58406773`), focused batch (`41edf2bc8f9edd7b93d0ef1e1dc7f232f31c1ab9`). Awaiting CI; Stage 9.8 still requires intent-specific policy acceptance.

- Stage 9.8 evidence lifecycle CI 48810100469 SUCCESS. Added explicit intent-specific evidence requirement manifest (`7c52b8d4e68c88ccaec098510e4a58af4297f37b`, regex correction `f38377e7b61201e6ca4c31bab3724f9336059560`), real Datascrip regression (`aee2fe7c35d400d8dfbc526c52dd5cdc8831ef97`), batch marker (`b5c7941eb1a2e0a2b3b765470715f8996be4b686`). Manifest declares obligations only; does not yet enforce intent-specific retrieval, and production client acceptance remains open.

- Stage 9.8 mandatory evidence assessment added (`9f32cdd204450917106824bacf7dbe86e6ee5785`): per-intent consumed/stale/failed/missing/retrieved-not-consumed/not-attempted/irrelevant classifications, explicit unmet obligations and conservative mandatory_satisfied flag; regression (`3c3db9124d45833b1859497a1b2882568dbb5911`), batch (`fd0499e11e60a4dcb9f38729ae62ed0c3001a987`). Does not enforce source-only routing or automatically retrieve unmet sources; Stage 9.8 acceptance remains open. Previous intent policy CI 48810284073 still in progress at check.

- Stage 9.8 intent policy CI 48810284073 SUCCESS; mandatory evidence assessment CI 48810437439 SUCCESS. Added source-specific recovery actions for unmet mandatory sources (`986ea204db3dc12ea4e8d5ff245e320e7e07061c`), regression (`87cfa0affeadafc6de3aceba3b1847b2c1f816ff`), batch marker (`6e971c0a48d481821444e6e4aed3f1ef1ca55d0c`). Actions are response recommendations, not automated retries; Stage 9.8 remains open pending actual routing enforcement.

- Stage 9.8 source-only intent routing implemented (`73669f78bb20bad6bcb5730e823de61a3a8092c8`): classify before tool calls, skip irrelevant graph analyzer and graph fallback for source-only questions, retain canonical retrieval for backward compatibility. Regression (`764a8e0a25ac941b71d0670852a8f3bcd8c890c1`), focused batch (`afeb52558b8a6e7e4b643fee8b92412f051eeabb`). Recovery-action workflow 48810741651 still in progress at check. Stage 9.8 remains open pending full routing, production transport and CI verification.

- Stage 9.8 recovery action CI 48810741651 SUCCESS. Explicit source-only recursive tracing gate (`3ecddc4ef903f5e0f54685834393a5d865f590d6`) and real Datascrip test assertion (`85d474616cc52acc31fe629329352675af574d74`), focused batch (`9e8469fd6b05670975cb42aa08a9ba48600be3e8`). Source-only routing workflow 48810932516 in progress at check. No candidate fingerprint changes or forced retracing.

- Stage 9.8 explicit source-only no-trace CI 48811131288 SUCCESS. Implemented direct source reader for explicit NAV object queries, respecting max_source_reads and bypassing graph/recursive trace (`08ebbe7d84c813337352751e960ab1a2bf6904a9`, regex/dedup correction `789b18d6851ec33fd6e767cf3bd11bbc9e984f91`). Added real Datascrip direct source and zero-budget tests (`7bac835e461a25aca81472b2e7cca7a85ba2bc36`), focused batch (`a2d8579781a27b4581d0f1803f772f30adb74117`). Reader output explicitly not independently source-span verified; await CI.

- CI 48837097979 SUCCESS for direct source-only object read. Fixed false-positive source retrieval for failed direct reader (`89f117d8a5627c4543617e5e35c78ee4b4f9f561`), added failure-semantics regression (`9917246627569f0bfd3f5b062aae1ac008a3282d`), triggered focused batch (`3c0c975a2c12e06cef08422747295464d4ec196c`). Stage 9.8 remains open until latest CI passes and mandatory evidence enforcement fully verified.

- Stage 9.8 source-only tool pruning (`63e59844d7bdef9167808de8b46da812aaa984db`): bypass discover_business_process as well as analyze_business_process/recursive trace for source-only queries; direct get_object_source remains bounded. Regression (`105991a5754e097773a08fbb6d0900bc1618ca18`), focused batch (`a5d897ac3cf3f64aaba88b9f943e9962502bcd95`). Previous response semantics CI 48838465145 pending at last check. Stage 9.8 still open.

- CI 48838465145 and 48838614831 FAILED: focused suite 142 passed, 1 failed, source-only successful reader incorrectly classified `missing` instead of `retrieved_not_consumed`. Root cause: missing check precedes retrieved-not-consumed in mandatory assessment. Fixed precedence (`0071efb66fec1a23edc5e5a136cf59edc28e662a`); focused rerun marker (`c8e583d3f710665fb223c28dc47ad7f5aae84878`). Await rerun before claiming success.

- CI 48841631130 SUCCESS: fixed source evidence assessment precedence. Introduced explicit `evidence_completeness` (`complete`/`partial`/`unresolved`) independent of transport `status`, preventing consumers from treating a partial successful retrieval as mandatory evidence complete (`e0bcbb22f1b2b571e2ec66bf1acefcdb9634c3ae`). Added tests (`5371fc976032147f4d74e2bb898090898ad718c6`), focused CI batch (`a780993a73fad60110bc041ab94ebb7aa7758002`); pending verification. Stage 9.8 remains open.

- CI optimization: changed `.github/workflows/mcp-reconstruction-reader-tests.yml` (`83504af61ddf4a9907d3da6693ec6b303cc67d70`) to run focused reader regressions first, then MCP transport/real Datascrip integration sequentially in the same checkout/install environment, fail-fast on focused failure. One batch marker `e8b6d2ad8b681ca84c5511f32a2f8ba6a226712c` triggers both. No fingerprint-affecting source or tracing changes. Further changes in Stage 9.8 should accumulate into one batch before CI rather than per-step workflow dispatch.

- CI 48842010798 SUCCESS for evidence_completeness contract. Sequential focused/integration workflow 48842377134 pending. Added per-mandatory-source retrieval_summary (`b84d14addd1931a06e023d90e0c364ecb0679ebc`), invariant test (`c873bcb0d11f5a813a9d8337e233596bec3373b9`), single sequential CI trigger (`c4cde50a5165f4d3acd811a41cc3a83e58a6fb45`). No candidate fingerprint changes.

- Sequential focused+integration CI 48842583295 SUCCESS for retrieval_summary. Hardened direct reader to require successful envelope with nonempty source payload (`40d7b3083350c642dee607beeb13eff49e39eb19`), added empty-envelope regression (`87fbd25b124fede5a2f264ddeb21c97424905d98`), triggered sequential batch (`2b000dc29af08a494ab216970d4b84372e590c31`). Await CI. No fingerprint changes.

- Sequential CI 48843258415 SUCCESS (source payload validation). Extended intent routing so bare canonical object identities such as `Codeunit 80` use bounded direct source retrieval and skip graph/discovery/recursive tracing (`4829c299c72a7fe1e9b58578a4db9b1fc952e44e`). Added regression (`856408ef3e9935cbad8e96c7e9864ba4e538fda6`) and single sequential batch (`82a0f95027d90141fdc944180f83208394c9f23c`). Await CI; no fingerprint changes.

- Sequential CI 48843573023 SUCCESS for bare NAV object intent routing. Corrected source evidence state so retrieved-but-unconsumed evidence is not also marked missing (`a0381de0ae7ffea5209e79474379e7925378000c`), added regression (`5c6b5bd2209d41bf2a217e902af275a9d7286ab8`), queued focused+integration sequential batch (`1b1e63d010109eba505b3006858414fa2fe29112`). Stage 9.8 remains open; no fingerprint changes.

- Sequential CI 48843943263 SUCCESS for source status consistency. Added direct source-only consumption conditional on NAV reader envelope, source hash, file, absolute citation span, matching target, and static runtime marker (`b830789fb485b37f1dc7f05998ae1906b84302d8`); regression (`a5e3f286de7ee63dc85a7d108bca01cfc23ae80a`); CI batch 68 (`041032f9238f46ccdf010cdd035aaae70ec661a6`) pending. Static provenance validation does not establish runtime execution or cryptographic recomputation of source content. No fingerprint changes.

- Sequential CI 48844243749 SUCCESS for direct source provenance consumption. Added explicit line-by-line validation that bounded source excerpts match claimed absolute citation span (`50f099c0b2d8f2c8a7492f0b53695b39f1af218d`), regression for mismatched numbered lines (`daafe3962253df62985035b8096a8bbb14ed9d94`), and sequential batch 69 (`6b1696ae1c5918dfb019bfc259f116497776d8b7`). Await CI. No source fingerprint changes.

- Sequential CI 48844886668 SUCCESS for absolute source citation line verification. Source reader `source_audit.py` hashes raw source bytes during scan; orchestrator currently validates returned reader metadata but does not independently recompute the digest. Added explicit `direct_source_provenance` with `reader_attested`, `independent_hash_verified=false`, and `runtime_verified=false` (`09a99cedc4e8e7dcd9d20eefdb62a19fa3cba9bb`), regression (`eaddeea917b554f2ccc6a53b6e0b85a2611563bd`), batch 70 (`8484fd6913e70921f0ddd2e605d28cd9bcf5c621`). Await CI; no fingerprint changes.

- Sequential CI 48845235109 SUCCESS for reader-attested source provenance contract. Added explicit NAV object-to-source-file identity check (`2790d304f0a0ed2a6d3b788186a310dcb2ce64dd`, corrected path escaping in `e0b95d5596caa4f520562dec9c7fe81c95b979a1`), regression for cross-object citation (`1a5c97fb06b43ddfb64741293a6fe058514a729c`), sequential batch 71 (`f7b528f792ef332c32251ab800c0a67055330630`) pending. No fingerprint changes.

- Sequential CI 48845646370 SUCCESS for source citation object identity. Added failure classification for malformed provenance from attested `get_object_source` reader, while retaining `retrieved_not_consumed` for legacy reader envelopes (`dad1f5e53b9214cc63feb9d000a0c24b469872cc`), regression (`c9e1c566d6ae54fd17709e299bed9785fdfe70ea`), sequential batch 72 (`6e02e00b5a376dfa18caf5b8abfc4523a878c961`). CI pending; no fingerprint changes.

- Sequential CI 48846067635 SUCCESS for invalid attested source provenance handling. Added fail-closed `answer_ready` and `answer_gate` separate from transport `status` (`8dc885cf0db13d87ad5b9a126ea8aa70d28f2df9`), tests for unverified and attested source-only reader (`6866e3398b660c4928c8be48b9fcb8ec4c419ef8`), sequential CI batch 73 (`cd48e0485a5f630c5801146b387c2d76549f57ff`). Await CI. No source fingerprint changes.

- Sequential CI 48846435495 SUCCESS for fail-closed mandatory answer gate. Consolidated all Stage 9.8 orchestrator tests into a dedicated first gate in `.github/workflows/mcp-reconstruction-reader-tests.yml`, followed by remaining reader regression and MCP transport/Datascrip integration in same job/checkout (`26413e198c5e657f4a9784f3f8833161aefaa463`). Triggered batch 74 (`45bad0330d1854041b1a914c383248672a52a8e9`). Stage 9.8 acceptance not yet complete; future code edits should be batched before CI dispatch. No fingerprint changes.

- Consolidated Stage 9.8 CI 48846975024 SUCCESS: orchestrator regressions, remaining reader regressions, and MCP transport/Datascrip integration all passed in one job. Hardened empty-success `get_object_source` envelopes to fail evidence verification (`7fa43a27f27085c25a987d17b31faf595853ef57`), regression (`c2bcc67705c668cff67fe1e5d767bfc040eef1a1`). New regression is not yet CI-verified; defer workflow dispatch until meaningful batch is accumulated. Fingerprint unchanged.

- Stage 9.8 batched validation: empty attested source fails closed (`7fa43a2`, `c2bcc67`); source evidence consumption now distinguishes `span_verified`, `reader_attested`, `failed`, and `retrieved_not_consumed` (`34790c4`, `08ee414`). Sequential CI batch 75 triggered (`2c0ad5f`), awaiting result. No candidate/source fingerprint changes.

- Stage 9.8 consolidated CI 48847685300 SUCCESS. Added canonical ambiguity fail-closed answer gate (`f33e582`) and regression (`3bfadb9`), batch 76 (`159de05`) pending. Source fingerprint unchanged.

- Stage 9.8 acceptance audit: prior consolidated CI 48848951883 SUCCESS. Added explicit MCP complete-answer gate guidance (`4a90ed4`), rule/data-flow intent policy (`fd9ca36`), regression (`11e5873`). Triggered consolidated validation batch 77 (`97acf4c`); result pending. Stage 9.8 not closed until validated. Fingerprint unchanged.

- Stage 9.8 CLOSED after consolidated CI 48850202702 SUCCESS (policy, source statuses, answer gate and MCP transport). Checklist `29ac6c5`, state `c9e8222`. Stage 9.9 started: evidence fusion keyed by canonical process plus claim kind/source span; retains object and procedure provenance (`2625e96`). New fusion change awaits focused validation. No source/candidate fingerprint change.

- Stage 9.6 ACCEPTED from consolidated CI 48850202702: actual MCP HTTP JSON-RPC tests cover canonical posting order, real graph/source, direct vs warehouse branch evidence, aliases and bounded source reads. Stage 9.7 ACCEPTED from server-side orchestrator registration and backward-compatible discover/analyze tools, covered by same CI. Checklists `05b6bb3`, `bbd37a2`; state `2d2860e`. Stage 9 now 8/15. Stage 9.9 fusion change still requires CI. No fingerprint changes.

- Stage 9.9 ACCEPTED: CI 48851935705 SUCCESS, canonical-scoped fusion and conflict classification. Checklist `813126e`, state `e2c6832`. Stage 9.10 started: explicit entrypoint/branch/validation/ledger/transaction/exception claim coverage gaps (`77906f3`), regression (`753a657`), batch 80 (`6003871`) awaiting validation. Candidate fingerprint unchanged.

- Stage 9.10 CI 48853517273 FAILED: 56 passed, 1 failed; legacy exact claim_coverage key assertion omitted new entrypoint category. Updated regression contract (`b7b365e`), triggered batch 81 (`640a2c3`) pending verification. No production failure or source fingerprint change.

- Stage 9.10 ACCEPTED: consolidated CI 48853820750 SUCCESS; checklist `99385a1`, state `20584f0`. Stage 9.11 trace gating audit: existing policy requires source inspection, unambiguous canonical process, verified graph, actionable procedure gap, bounded single root/depth2/nodes40/10s. Added no-trace source-only/report-only regression `b88e9d2`; batch 82 `545f390` pending. Checkpoint reuse/merge not yet accepted.

- Stage 9.11 ACCEPTED: consolidated CI 48858277726 SUCCESS (previous graph reuse CI 48857666786 SUCCESS). Fingerprint-scoped process-local trace checkpoint cache 0b77a8e; regression 73cd351; evidence remains static, no runtime proof. Checklist f94bd54, state 4600655. Stage 9.12 active. No candidate fingerprint changes.

- Stage 9.12 ACCEPTED: consolidated CI 48860083519 SUCCESS after fixing source lifecycle flags KeyError (failed CI 48859756613). Checklist fdf8886, state 93bad4a. Stage 9.13 started: MCP orchestration description updated fb331c2, requires regression and server-side policy audit.

- Stage 9.13 ACCEPTED: consolidated CI 48861095178 SUCCESS, server-side answer gate e5fd47f and regression 50a64ae; checklist a826f20, state 9b4da3c. Stage 9.14 active: audit existing trace checkpoint scope and retrieval timing before performance modifications; no new candidate tracing.

- Stage 9.14 benchmark CI 48862856330 SUCCESS. Real Datascrip cold 1697.807ms/64266 bytes; warm 1594.076ms/64265 bytes. Canonical retrieval 20.313/3.693ms; graph analysis 17.707/17.078ms; checkpoint hits 0/0. Stage 9.14 remains open: safe parallelism, identity-bound cache reuse and selective invalidation not yet demonstrated. State 1cc1fdd; no candidate fingerprint changes.

- Stage 9.14 cache regression CI 48863509095 SUCCESS: source/graph digest-scoped trace cache, defensive copies, capacity eviction verified. Remaining: safe parallel retrieval and end-to-end cache-hit benchmarks. Stage remains open; candidate fingerprint unaffected.

- Stage 9.14 ACCEPTED, CI 48906991815 SUCCESS. Independent read-only discovery and graph retrieval concurrent; measured cold 1533.552ms, warm 1411.891ms, response 64266/64265 bytes. Compared with CI 48862856330 cold 1697.807ms, warm 1594.076ms. Cache reuse, fingerprint invalidation, defensive copy and eviction tested CI 48863509095; zero trace hits expected for sufficient evidence. Stage 9.15 active.

- Stage 9.15 ACCEPTED, CI 48917278453 SUCCESS: 63 orchestrator + 92 reader + 14 MCP HTTP/STDIO integration tests. Real Datascrip canonical/RBP spans/graph/source evidence consumption, fail-closed stale/missing/unknown, ambiguity and bounded results; targeted trace/cache/conflict unit regressions. Prior CI 48917016425 failed MCP SDK property spelling, corrected in 8eec472. Stage 9 complete (15/15). Global progress reconciled to 8/10 stages, 50/57 subtasks; Stage 7 and Stage 10 remain.

- Stage 10 deployment-trigger audit (2026-12-12): Railway production service nav2015-agent, deployment 50897ff3-09d9-460c-baf6-24fe6f4221a5 SUCCESS from documentation-only commit d76e554. Confirmed documentation/state pushes had triggered unnecessary Docker builds. Updated Railway production build.watchPatterns to src/**, data/**, Dockerfile, pyproject.toml, requirements*.txt, uv.lock, .dockerignore, railway.json, railway.toml; read-back confirmed. This limits future auto-deploy triggers to runtime inputs and excludes EXECUTION_*. Independent fingerprint, workflow-trigger audit and authenticated production MCP smoke remain open; no source archive edits or candidate retracing performed.

- Stage 10 production inspection (2026-12-12): Railway deployment 50897ff3 SUCCESS; runtime startup log confirms Uvicorn bound to port 8080. Railway 24h HTTP aggregate 40 2xx, 4 5xx out of 44. Historical Railway proxy HTTP logs show Claude-User POST / 200 requests and two 502 connection-refused responses at 2026-12-10T09:27Z; these do NOT prove canonical RBP tool-call payload, answer citations or current deployment's authenticated smoke. Direct HTTP request from execution container failed DNS resolution, so 10.1 remains OPEN. No independent fingerprint computation yet, so 10.2 remains OPEN. Claude client answer/tool-call capture unavailable, so 10.5/10.6 remain OPEN. Graph manifest source_zip_sha256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86; baseline candidate fingerprint dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f (785), NOT independently reverified in this step.

- Stage 10.3 ACCEPTED (2026-12-12): GitHub fetch_commit_workflow_runs(event=push) for 515361ee, d76e5546, bd11298a, 1e5a9918 returned zero workflow runs: zero observed Global Analysis/Hardened retriggers in inspected commit set. GitHub compare e106b28..datascrip: 8 commits; only EXECUTION_PLAN.md, EXECUTION_STATE.json, EXECUTION_LOG.md changed. Railway docs-only deployment 50897ff3 SUCCESS was unnecessary rebuild before runtime-only watchPatterns was applied; exact billed cost not available. This is a bounded event/commit audit, not a global proof for all historical runs. Remaining Stage 10: 10.1, 10.2, 10.4, 10.5, 10.6.

- Stage 10.7 started (2026-12-12): User-provided real Claude tool-call metadata confirms orchestrate_business_process and get_business_process_reconstruction invoked; canonical sales_order and datascrip:bpr:sales_order retrieved, but answer_gate.ready=false, dependency_graph=retrieved_not_consumed, evidence_consumption not read by client; trace_executed not inspected. Plan commit 6398b61 adds 10.7.1-10.7.5. MCP server commit c3e5de3 adds compact answer_contract (ready/presentation/mandatory_unmet/next_actions/evidence_consumption statuses/trace_executed). UNTESTED and not deployed/verified; graph correlation root cause remains open. No source archive or candidate inventory changed. Do not close 10.5/10.6/10.7 until focused CI and real Claude production validation.

- Stage 10.7 follow-up (2026-12-12): Reviewed actual graph consumption in business_process_orchestrator.py: a graph is consumed only if an indexed process node object matches a canonical step source_pointer/object_reference; source-bound graph manifest must match archive and graph hashes. Claude's retrieved_not_consumed is therefore a correlation gap, not evidence of missing retrieval or automatically a stale graph. Commit 96fde38 changes next_actions for retrieved_not_consumed dependency_graph to correlate_indexed_graph_roots_with_canonical_step_objects, retaining stale/failed provenance actions and fail-closed gate. Local isolated Python compile and branch checks for new expression passed (retrieved_not_consumed -> correlate, stale -> refresh, missing -> resolve). Full module/integration CI NOT YET RUN; no production verification, no fingerprint computation. Next: focused regression tests and actual graph root/object evidence inspection, then CI batch.

- Stage 10.7 graph diagnostic instrumentation (2026-12-12): commit 684fa5d adds graph_correlation_diagnostics to orchestration output: bounded canonical objects, indexed roots/node objects, source-bound provenance status, exact-casefold correlation method and hint_only flag. This makes the actual mismatch inspectable without treating object-name similarity as graph proof. No focused tests/CI or production Claude rerun completed in this step; do not mark 10.7 gates accepted. Source fingerprint inputs unchanged by intended scope; independent fingerprint remains unverified.

- Stage 10.7 continuation (2026-12-12): commits 5b352d8 and 3dd7de9 extend graph_correlation_diagnostics with matching_object_count and casefold-consistent unmatched_canonical_objects, bounded to 30 displayed objects. No actual Datascrip graph invocation or focused CI has been run in this session; this is instrumentation, not a verified graph-correlation fix. Pending 10.7.1 real artifact mismatch, 10.7.3 corrective implementation, 10.7.4 CI and 10.7.5 Claude production verification. No candidate retrace dispatched.

- Stage 10.7 single focused CI batch requested 2026-12-12: MCP stdio contract regression test commit 5748b6d; graph diagnostic fail-closed regression test c46bec9; ci/test-batch.json commit ae73236 (nav_scopes=[mcp], mcp_reader_validation=true, candidate_retrace=false, graph_validation=false, trace_validation=false). GitHub push-run lookup for ae73236 returned ZERO runs twice at inspection; no workflow ID or test outcome can be claimed. Need verify push-trigger configuration/CI availability and actual run, then inspect failure and fix before marking acceptance. Production Claude and real graph evidence remain unverified. No candidate retrace requested.

- Stage 10.7 CI correction (2026-12-12): Found batch manifest used nav_scopes although root execution plan specifies nav_scope. Commit 1fffb39 corrects to nav_scope=mcp and rotates batch_id. GitHub push workflow query for correction commit returned zero runs at inspection. This does not establish CI execution or success; investigate workflow triggers/branch protection or use authorized workflow dispatch. No graph production verification, no fingerprint verification, no Claude gate acceptance yet.

- Stage 10.7 single-workflow execution 2026-12-12: Root cause of missing CI run was incorrect trigger path: MCP workflow watches ci/mcp-reader-test-batch.json (not ci/test-batch.json); NAV workflow watches ci/nav-test-batch.json. Correct MCP marker commit 32247d7 triggered MCP Reconstruction Reader Tests run 48930261595, job 150490519573, SUCCESS: 64 orchestrator/provenance tests in 26.85s; 92 reader tests in 2.10s; 14 MCP transport/real Datascrip integration tests in 13.37s. No failed tests; 10.7.4 focused CI gate checked. This validates deployed-like local stdio/HTTP integration, NOT actual Claude client consumption, real graph mismatch resolution, independent fingerprint or 785 inventory count. Stage 10.7.1/10.7.3/10.7.5 and Stage 10.1/10.2/10.5/10.6 remain open.

- Stage 10.7 server contract-first hardening (2026-12-12): commit 245acee returns answer_contract as first MCP orchestration key, preserving all existing fields; test commit e94e770 asserts first-key behavior through real Datascrip stdio integration. MCP workflow marker d511632 triggered run 48930592338, job 150491633533, SUCCESS: 64 orchestrator tests, 92 reader tests, 14 MCP integration tests (170 passed). Actual Claude client consumption and independent source fingerprint remain unverified. No candidate retracing requested.

- Stage 10.7 Railway production verification (2026-12-12): Railway deployment 8c14dcc5-3ddd-46c3-bd64-c88dfffe7891 SUCCESS, branch datascrip, runtime commit 245aceef9d84d8d9a34ab185e4fa0f4b2e4c17a0 (answer_contract-first change). Deploy logs show application startup complete, Uvicorn listening 0.0.0.0:8080. Subsequent tests/CI/docs commits SKIPPED under runtime-only watchPatterns as intended. Focused CI 48930592338 SUCCESS 170 tests. HTTP logs queried since 04:25Z returned no requests; therefore no verified production Claude tool payload/answer compliance. Keep 10.7.5 open until real client evidence. Fingerprint/inventory independent verification pending.

- Stage 10.7 graph diagnostics exposed in first-class MCP answer contract: runtime commit 88801f55c2553b292f9b105c7fd62b643ebe3ebd; test 09af2c87; CI marker 72d49b1. Focused MCP Reconstruction Reader Tests run 48931392434, job 150494262260 SUCCESS (64 orchestrator, 92 reader, 14 MCP integration = 170 passed). Railway deployment 16c11992-92e2-422e-a854-8d33a0b47289 SUCCESS for runtime commit 88801f5; subsequent test/CI commits SKIPPED. Actual Claude production tool response, graph mismatch resolution, independent candidate fingerprint remain unverified. Do not close 10.7.5 or 10.7.3.

- Stage 10.7 graph diagnostics full-set fix (2026-12-12): runtime commit 1e6d927 compares complete canonical and indexed graph identity sets before 30-item display truncation, exposes total counts; test commit 3e956da. MCP batch commit 388f8a2 triggered run 48931739524, job 150495409680, SUCCESS: 64+92+14=170 passed. Railway deployment d1317e65-821d-4a38-9cdb-7e1cb8cf4864 SUCCESS for 1e6d927. Does not establish actual production graph match or Claude answer-gate compliance; 10.7.3/10.7.5 remain open. No candidate retracing requested.

- Stage 10 acceptance reconciliation 2026-12-12: 10.7.2 marked complete in root plan at ecca417 (first-class partial_evidence_only contract, mandatory_unmet/next_actions, leading contract, graph diagnostics; CI 48930592338 and 48931392434 each 170 passed). EXECUTION_STATE.json updated at bd79fbc with latest CI 48931739524 SUCCESS 170 passed and Railway deployment d1317e65 SUCCESS. Railway fork_list returned no sandbox forks; current tools expose GitHub and Railway but no connected Claude production MCP invocation or authenticated remote request capability. Thus 10.7.3 actual graph correlation, 10.7.5 Claude client evidence, 10.1 authenticated smoke, 10.2 independent fingerprint and inventory count remain open. No retracing initiated.

- 2026-12-12 Stage 10.7 Claude production evidence received from user: Claude invoked orchestrate_business_process query 'posting order alur posting order', consumed canonical datascrip:bpr:sales_order, obeyed answer_gate.ready=false and partial_evidence_only, did not run tracing. Graph retrieved_not_consumed with three unrelated Codeunit 100 roots (CheckGLAcc, CheckPostingGroups, DeleteGLNo), zero matching canonical objects. Fix 0e25fb5 re-seeds bounded indexed lookup from source-verified canonical pointers when generic graph roots have no canonical node correlation; no recursive tracing or fingerprint changes. Added regression 513c669; initial CI run 48933087366 FAILED 1/65 due to regex in new test, fixed 36435ac; retry CI run 48933187875 SUCCESS 65 orchestrator + 92 reader + 14 MCP = 171 passed. Railway deployment 83cfab45-8a00-4191-9be3-6ed2d6b625b6 SUCCESS at runtime commit 0e25fb5. Claude retest needed to establish actual graph correlation; one user-provided Claude case proves gate compliance only for that case.

- 2026-12-12 Stage 10.7 Claude retest: user reports fresh orchestrate_business_process production response, fallback found roots Page 42/Codeunit 80/Codeunit 82, 6/18 canonical objects correlated to graph nodes, graph provenance verified, 30 graph correlations consumed, gate ready=true, trace_executed=false and runtime_verified=false. Diagnosed misleading unmatched roots: indexed graph step nodes exclude root identity; introduced separate root-object diagnostics at 20812d0 without counting roots as reachability proof. Clarified answer_contract readiness_scope, complete_process_coverage=false, claims_semantically_verified=0, evidence_completeness at a6a517e. Regression commits 4165203 and c39cff8. First CI 48935864395 failed from test indentation; fixed 40dd4e4, retry run 48935986219 SUCCESS 65+92+14=171 passed. Railway runtime deployment cf80dde4-290a-416e-b3b8-89db6a4c163b SUCCESS. Production Claude retest of new contract fields pending; fingerprint and independent candidate count remain unverified.

## 2026-12-12 — Stage 10.7.3 graph provenance consumption guard
- Fixed orchestrator dependency_graph consumed assessment to require graph_source_verified, and marked correlated-but-unverified graph as unverified_correlation (commit 1d02d907ff20ff9c630bbba0b6c06654031a6c81).
- Updated focused regression expectations for unbound graphs and verified manifest (commit 0621dc1335d868e73b238749484dddb9e678fd04).
- Updated ci/test-batch.json to request focused MCP regression (commit 1493ab62eb4abb61f8020d4c3d384b0dacad8816). Initial GitHub push run lookup returned no runs. Tests NOT YET VERIFIED; Stage 10.7.3 remains open.
- Next: observe CI or manually dispatch focused tests, repair any failures, then verify production graph correlation and Claude answer evidence. Candidate fingerprint independently pending Stage 10.2.

## 2026-12-12 — Stage 10.7.3 CI trigger correction
- Diagnosed absent workflow runs: .github/workflows/mcp-reconstruction-reader-tests.yml watches ci/mcp-reader-test-batch.json, not ci/test-batch.json. Previous marker could not trigger this workflow.
- Isolated unverified graph test using tmp_path in commit effe8309390c4031897da00fe7c23f2d5a43242f.
- Changed correct CI marker in commit 84896e982fe485e495cfc12e4756ce25224555e9. GitHub commit workflow-run query returned zero runs at inspection time. No test success claim; acceptance pending.
- Next: retrieve push run for 84896e9, inspect focused failures, fix and rerun. If Actions does not dispatch, investigate branch/event configuration or use authorized dispatch path. Stage 10.2 fingerprint verification and production Claude client remain open.

## 2026-12-12 — Stage 10.7.3 focused CI dispatched
- Corrected marker commit 84896e982fe485e495cfc12e4756ce25224555e9 triggered MCP Reconstruction Reader Tests run 48936989531, job 150512583957.
- Verified checkout, scope selection, Python setup and dependency install completed successfully; Stage 9.8 orchestrator regressions in progress at last observation. Remaining focused reader and MCP transport steps pending; no success claim yet.
- Next: inspect completed run, repair failing assertions if any, then verify independent candidate fingerprint and production Claude evidence behavior.

## 2026-12-12 — Stage 10.7.3 focused CI verified
- MCP Reconstruction Reader Tests run 48936989531, job 150512583957, SUCCESS. Logs: 65 orchestrator passed in 26.61s; 92 reader passed in 2.42s; 14 MCP integration passed in 13.23s (171 tests total).
- Cold/warm benchmark and registration verification steps also succeeded; benchmark artifact 16601186154 uploaded. Expected missing-target error appears in integration logs but suite passed.
- Verified graph provenance consumption guard in focused CI. Stage 10.7.3 production correlation/Claude confirmation remains pending, as do Stage 10.2 independent fingerprint and 10.5/10.6/10.7.5 production gates. No candidate retracing was requested by this batch.

## 2026-12-12 — Stage 10.7.3 production deployment verification
- Railway project captivating-reflection, production service nav2015-agent, latest successful deployment 69073c8a-9fa5-474c-a4c7-5759c914ba3a at code commit 1d02d907ff20ff9c630bbba0b6c06654031a6c81 (graph provenance guard). Subsequent CI/docs commits SKIPPED; no redundant deployment needed.
- Service configured from ayabenz/nav2015-agent branch datascrip with uvicorn HTTP MCP; live domain nav2015-agent-production.up.railway.app.
- Focused CI run 48936989531 SUCCESS (171 passed). Production authenticated tools/call, Claude final answer and independent fingerprint/785 inventory still unverified. Do not close 10.5, 10.6, 10.7.5 or Stage 10.

## 2026-12-12 — Stage 10 production runtime startup evidence
- Railway deploy logs for deployment 69073c8a-9fa5-474c-a4c7-5759c914ba3a show Uvicorn started, StreamableHTTP session manager started, application startup complete, listening on port 8080.
- Verified scope: deployment commit and runtime startup only. No authenticated production MCP tools/call or Claude client evidence was obtained. Stage 10.1, 10.5, 10.6, 10.7.5 remain open.
- Stage 10.2 remains open: baseline fingerprint dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f and 785 candidates are recorded but not independently reverified in this continuation. Do not trigger hardened tracing for retrieval-only changes.

## 2026-12-12 — Stage 10.2 independent fingerprint gate initiated
- Added focused MCP CI step `python scripts/verify_inventory_fingerprint.py --expected dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f` in commit d739d909bd088b05cc5022dec9f9c916fcd45354. This uses tracked Git tree identities and does not retrace candidates.
- Triggered via ci/mcp-reader-test-batch.json commit 9cde68dce80b2abce80f88517980c738ef345160. GitHub run not yet visible at last check. Baseline fingerprint and 785 candidate count not yet independently verified; stage 10.2 remains open.

## 2026-12-12 — Stage 10.2 independent fingerprint gate FAILED (investigation)
- Focused CI run 48938603203 failed at `Verify unchanged Global Analysis fingerprint (no retracing)`; expected dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f, computed 83263ce40fd3751135226f76a8d75195a91ac043d6fa9380083c272b6ae61510.
- Comparison of last recorded verified checkpoint a6a517ed8fb2b117e1b272426b5b9136a85da1d3 against fingerprint CI trigger 9cde68dce80b2abce80f88517980c738ef345160: 23 commits, no changed files under src/nav_ai/analysis/, pyproject.toml or either source ZIP in the compare result. This narrows cause to earlier baseline drift or fingerprint contract/history, not these 23 retrieval-only commits; not sufficient to prove original 785-candidate identity.
- Do not overwrite expected baseline, invalidate candidate inventory, or dispatch tracing without resolving historical fingerprint provenance. Stage 10.2 remains blocked; reader tests were skipped by fail-fast fingerprint gate.

## 2026-12-12 — Fingerprint mismatch root-cause narrowing
- Compared historical compatibility-pin commit d22d0b97cf642a6a6344001c3c44aecb57a6a882 with current fingerprint CI commit 9cde68dce80b2abce80f88517980c738ef345160. Nine `src/nav_ai/analysis/` files changed, including fingerprint-relevant assignment_flow.py, interprocedural.py, record_filters.py, source_discovery.py, trace_filters.py, trace_interprocedural.py and var_mutation.py. search.py and depgraph.py also changed but are excluded/pinned in the current global fingerprint contract.
- Therefore prior 23-commit no-diff observation is only local; historical analyzer-semantic changes can explain global fingerprint drift. The exact historical boundary and impact on 785 candidates are not yet proven. Do not normalize baseline to 83263ce... or silently reuse old candidate artifacts as if current analyzer-equivalent.
- Next: identify provenance of published baseline versus analyzer changes, decide whether compatibility/reuse is justified by tests or if a targeted candidate rebuild is genuinely required. Avoid expensive tracing until that decision is evidenced.

## 2026-12-12 — Historical fingerprint diagnostic CI dispatched
- Earlier broad compare from d22d0b97 to current spans 1809 commits and GitHub compare returns only first 300 changed files; therefore the earlier seven-module historical attribution was incomplete and cannot prove the first divergence. Corrected diagnostic method.
- CI commit 4067689c1cedd6c97fad5883a62f513b78f502c0 adds independent historical worktree calculation at d22d0b97cf642a6a6344001c3c44aecb57a6a882, current calculation and exact git diff of fingerprint input paths before fail-closed expected-value check.
- Trigger marker commit d72d2d232ac3c15b2f1656a8562c57d842cba93a; run not yet visible at last check. No baseline adjustment, no tracing. Next inspect diagnostic log and isolate exact semantic input change.

## 2026-12-12 — Stage 10.2 historical fingerprint comparison verified
- Workflow run 48938863075, job 150518696361, diagnostic logs show current Global Analysis fingerprint 83263ce40fd3751135226f76a8d75195a91ac043d6fa9380083c272b6ae61510; historical commit d22d0b97cf642a6a6344001c3c44aecb57a6a882 computed 10e91c6cd762950f4e380674e637dd0629ff8e833efc1a2dde2224111f0b24f0. Both differ from published inventory baseline dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f.
- Historical-to-current Git diff of candidate fingerprint input paths lists assignment_flow.py, depgraph.py, interprocedural.py, record_filters.py, search.py, source_discovery.py, trace_filters.py, trace_interprocedural.py, var_mutation.py. search.py and depgraph.py use compatibility pins and are excluded from analyzer semantics; other changed files remain relevant.
- This proves drift predates recent MCP changes, but does not locate the commit that produced dac7f527 or prove 785 candidates still reusable. Stage 10.2 fail-closed. Next: retrieve inventory producer manifest/artifact provenance and compare its exact contract with current verifier.

## 2026-12-12 — Correct Stage 10.2 fingerprint identity comparison
- Found tracked reports/datascrip/business_process/candidate_inventory_summary.json (schema 2). It explicitly distinguishes global_analysis_fingerprint=9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607 from analysis_fingerprint=dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f. total=785, completed=785, remaining=0, candidates array length=785.
- Earlier CI comparison of `verify_inventory_fingerprint.py` default global output to inventory analysis fingerprint was a category error. Historical global comparison cannot establish candidate fingerprint drift; withdraw that interpretation. Historical analyzer source changes still need separate compatibility review.
- Commit 9701fb240dcc954453d11c8ada959fa1d925cfd9 replaces incorrect fail gate with inventory identity/completeness assertions and prints current analyzer/global fingerprints for diagnosis. Trigger commit 3fb0c687d38e081fe5c3b77a92d46fe6c9fd6bbe. Await CI result; source artifact identity verified by direct repository read, CI execution pending.

## 2026-12-12 — Stage 10.2 inventory integrity verified by CI
- Workflow 48938974959 job 150519070638 SUCCESS: candidate inventory analysis fingerprint dac7f527... matches published baseline; total=785, completed=785, remaining=0, candidates length=785. Focused suites 65+92+14=171 passed.
- Inventory persisted global fingerprint 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607; current global 83263ce40fd3751135226f76a8d75195a91ac043d6fa9380083c272b6ae61510; current analyzer d1b527e3f68bd9c313e0ef2066a9900bf9bc11175b13afd9dbfbc0550430e309.
- Inventory integrity gate passed; historical candidate compatibility with current analyzer remains unverified, so Stage 10.2 checklist stays open. No retrace dispatched.

## 2026-12-12 — Stage 10.2 retrieval-only fingerprint invariance gate
- Added CI gate comparing current Global Analysis fingerprint with historical retrieval checkpoint a6a517ed8fb2b117e1b272426b5b9136a85da1d3 by running the same verifier in two separate Git worktrees. This is distinct from persisted candidate `analysis_fingerprint` and avoids incorrect cross-kind comparisons.
- Gate code commit 7ff17df14b3dc64b8616f79b00945287ae2fa414, trigger commit 4bc91385a4dd67af406787fd00ef193499f368b7. Workflow run not yet visible at last check. Candidate inventory 785/785 remains independently verified by previous CI 48938974959.
- The current analyzer differs from the historical inventory producer; source-backed historical artifacts must continue to be treated according to provenance and stale checks. No candidate retracing dispatched.

## 2026-12-12 — Stage 10.2 closed (scoped acceptance)
- CI run 48939162813 job 150519686390 SUCCESS. Independent Git worktree Global Analysis fingerprints at retrieval baseline a6a517ed and current HEAD both 83263ce40fd3751135226f76a8d75195a91ac043d6fa9380083c272b6ae61510.
- Persisted candidate inventory: analysis fingerprint dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f, 785/785 completed, 0 remaining; 65+92+14=171 focused tests passed.
- Stage 10.2 acceptance (retrieval-only invariance + inventory integrity) verified. Historical candidate semantic equivalence to current analyzer is NOT asserted; stale/provenance guards must remain fail-closed. No tracing dispatched.
- Stage 10 remains open because authenticated deployed MCP smoke and Claude client evidence-consumption/end-to-end behavior are not verified with current access.

## 2026-12-12 — Claude production answer review and graph normalization fix
- User-provided Claude production output: answer_gate.ready=true, mandatory_unmet=[], four evidence families consumed, graph provenance verified, 28 source citations; however complete_process_coverage=false, response_index.partial=true, step_budget_reached, runtime_verified=false, claims_semantically_verified=0. These distinguish evidence-source readiness from full business-process coverage. Claude did explicitly disclose incompleteness; cannot close full reconstruction.
- Diagnosed exact casefolded graph correlation mismatch for NAV object IDs such as Codeunit5763 versus Codeunit 5763. Commit 3bc2c0559aeef9e69d5fba19c093d5b5627d8170 normalizes type+numeric ID for correlation hints only; root identity remains explicitly NOT reachability proof. Test contract updated commit 52963911ebcfbc8f917a9dab87e4673152f90393. CI trigger 0aad6a95ca8157c9d9c0b0311b4a3b833de6fc9d; result pending at checkpoint.
- Outstanding: verify CI, targeted test for format alias, check budget handling and trace policy, authenticate live MCP smoke, re-run Claude after deployment. Do not mark Stage 10 closed.

## 2026-12-12 — Stage 10.7 gate semantics and CI
- Previous graph normalization focused CI 48939633402 job 150521184180 SUCCESS (65 orchestrator, 92 reader, 14 MCP integration = 171 passed). Candidate inventory remains 785/785, retrieval-only Global Analysis fingerprint invariant.
- Updated answer_gate to expose `scope=mandatory_evidence_readiness_not_complete_process_coverage`, `complete_process_coverage=false`, `response_partial`, `unresolved_reasons`, `claims_semantically_verified=0`, preserving existing `ready` contract for mandatory evidence. Commit 5e4566f3322318936b42f8195a2a6ab9664a1754, focused test 89d0b875ef5df3c5153d580527f08cc311f2e68f.
- New focused CI 48939839635 triggered by commit 02200f5af57b9b109103a20a19259e8d3a745367, queued at checkpoint. Remaining: verify new CI, production redeploy and Claude end-to-end behavior; no tracing dispatched.

## 2026-12-12 — Claude production follow-up verification
- Focused CI 48939839635 job 150521844229 SUCCESS: 66 orchestrator + 92 reader + 14 MCP integration = 172 tests; fingerprint 83263ce... invariant, persisted inventory 785/785 complete.
- Railway deployment 7addecbe-6aeb-4c7f-8e78-a3f3dac6541f SUCCESS at commit 5e4566f3 includes graph normalization and coverage-aware answer gate.
- User-supplied Claude production answer explicitly reports canonical_catalog, RBP, graph and source consumed; graph canonical object matching 8/8; answer_gate.ready=true limited to mandatory evidence readiness, complete_process_coverage=false, runtime_verified=false, claims_semantically_verified=0; partial step_budget_reached; trace_executed=false, targeted_trace.status=not_needed. This validates client-facing source consumption, object correlation and coverage disclosure for the reported sales_order case, not complete source semantic proof, ledger posting, or alternate targeted-trace scenario.
- Remaining Stage 10: independent authenticated smoke details if required, actionable-gap targeted tracing scenario, production evidence capture of tracing when appropriate, and final acceptance matrix. No expensive full suite or retracing dispatched.

## 2026-12-12 — Budget continuation and focused CI acceptance
- Added `targeted_trace.coverage_continuation` with explicit reader budget reasons, `increase_bounded_reader_budget_or_narrow_query`, and `recursive_trace_for_budget_only=false`. A budget limit alone never authorizes tracing; existing procedure-gap and graph-provenance conditions remain unchanged.
- First focused run 48940474671 failed 1 legacy contract assertion because `targeted_trace.status` changed from `not_needed`. Corrected to preserve stable status and expose continuation separately (commit 6bb930b39b0be072510c02638cc83917f4a9363e).
- Rerun 48940590003 job 150524319136 SUCCESS: 67 orchestrator + 92 reader + 14 MCP integration = 173 tests passed; persisted candidate inventory 785/785 unchanged. Railway production deployment 4e7e3bc2-b992-4453-8905-6d49c294e1f0 SUCCESS at 6bb930b3.
- Still outstanding: real Claude production confirmation of coverage_continuation and a separately actionable procedure-gap tracing scenario; do not claim complete business-process coverage or runtime verification.

## 2026-12-12 — Real Datascrip budget policy regression
- Added a real Datascrip source-inspection regression asserting max_steps=1 yields explicit `targeted_trace.coverage_continuation` and does not treat reader budget exhaustion as recursive trace eligibility (commit d1bf65b996e807e5e8949902dd231bcde95402fe).
- Focused CI 48940885265 job 150525304325 SUCCESS: 68 orchestrator + 92 reader + 14 MCP integration = 174 tests passed. Persisted candidate inventory 785/785 unchanged. Existing targeted-trace unit/integration regression includes an actionable procedure gap and real recursive engine, so positive trace behavior is covered in CI, but not yet in an actual Claude production session.
- Remaining external acceptance: Claude production observation of coverage_continuation and of actionable-gap targeted tracing (with bounded source-backed evidence). Stage 10 remains open until actual client evidence is captured.

## 2026-12-12 — Claude production Stage 10.7 acceptance evidence
- User supplied two Claude MCP production scenarios. Budget continuation (`max_steps=1`, inspect_source=true): PASS, `coverage_continuation.required=true`, reason `step_budget_reached`, action `increase_bounded_reader_budget_or_narrow_query`, trace_executed=false, answer_gate.ready=false due missing mandatory graph/source consumption. One-step graph root `Codeunit 100` unrelated to sales order: investigate, not automatically a graph corruption finding.
- Focused Ship/Invoice (`max_steps=8`, max_source_reads=5): no `procedure_correlation_missing`, eligible_phase_count=0, targeted_trace.status=not_needed, trace_executed=false, answer_gate.ready=true but coverage false. Negative/no-trace policy PASS; positive targeted tracing NOT APPLICABLE and production acceptance remains open.
- Claude directly read Codeunit 80 and reported unverified risks: COMMIT before ledger, SendEmailFP pre-posting, stamp-duty setup vs hardcoded header value, missing detailed source spans and posting routines. These are static investigation candidates, not validated runtime defects.
- Stage 10 plan and state updated with explicit pending positive trace and graph-root relevance gate. No source fingerprint or candidate inventory modifications.

## 2026-12-12 — NAV graph consumption normalization and unrelated roots
- Diagnosed Codeunit 100 on max_steps=1 as a generic graph lookup root with no canonical Sales Order correlation; a retrieved root is not reachability proof. Added `canonical_graph_relevant`, `unrelated_indexed_roots`, `unrelated_root_is_process_evidence=false` diagnostics.
- Corrected actual per-step graph evidence matching to use the existing NAV type+numeric ID normalization; previously only summary diagnostics normalized identities, while per-step consumption still compared raw casefolded strings.
- Focused CI 48948764913 job 150550737747 SUCCESS: 69 orchestrator + 92 reader + 14 MCP integration = 175 tests passed; candidate inventory 785/785 and baseline fingerprint unchanged. Railway deployment 4a78c1d7-a2ca-468c-88cd-036549e95634 SUCCESS for runtime commit ac3b7cd.
- Positive targeted tracing in Claude production still pending; existing tests validate the positive path with a real recursive engine. Do not mark full Stage 10 closed.

## 2026-12-12 — Positive targeted tracing automated acceptance
- Strengthened real Datascrip recursive engine integration test to require eligible_phase_count>=1, exactly one attempt, status=consumed, trace_executed=true, and bounded depth=2/nodes=40/timeout=10. This is a real engine call against indexed Datascrip data, not a fabricated production MCP invocation.
- Focused CI 48952186159 job 150561780654 SUCCESS: 69 orchestrator + 92 reader + 14 MCP integration = 175 passed. Candidate inventory 785/785 and baseline fingerprint unchanged.
- External blocker remains: observed Claude production queries have no actionable procedure_correlation_missing, so positive production tracing is NOT APPLICABLE. Authenticated production MCP smoke is also not independently verified; Stage 10 cannot be honestly closed without these evidence gates. No new retracing, full suite, or runtime change required for the test-only commit.

## 2026-12-12 — Stage 10 external acceptance audit
- Published reports/datascrip/business_process/STAGE10_PRODUCTION_ACCEPTANCE.md with pass/partial/open evidence and explicit production access gates.
- Clarification: CI positive trace uses a deliberately injected procedure reference gap and replaced generic graph lookup in the test, while invoking the actual Datascrip recursive engine. It verifies conditional bounded tracing, not an organic Claude production positive trace.
- Authenticated local MCP HTTP parity is already tested; authenticated request to deployed Railway MCP endpoint cannot be performed with the currently available tools/credentials. Claude's production observations were supplied by the user, not directly captured in this session. Stage 10 remains open. No further code or fingerprint-affecting changes made.

## 2026-12-12 — Claude final acceptance exported transcript and remediation
- User-provided Claude transcript (2026-12-12 15:49 WIB) records main max_steps=12/max_source_reads=8 request FAIL invalid_limit; fallback max_source_reads=5 SUCCESS, 7.397ms server-reported, 12 report phases, 36/36 source spans verified, 0 eligible trace phases, complete_process_coverage=false, 0 semantically verified claims. Claude reports 5/6 unique canonical objects correlated, Codeunit 12 unmatched, and empty procedure_references. This is user-supplied client evidence, not direct server execution from this session.
- Root cause of invalid_limit: orchestrator hardcoded max_source_reads<=5. Raised bounded maximum to 8 and added parameter, received, min/max and next_actions on invalid_limit. Expanded reconstruction_index procedure extraction to include explicitly qualified NAV object.method references, retaining conservative no-inference policy; does not guarantee CheckDeptMAS is in report with an explicit qualified reference.
- First CI 48954512131 FAILED: regression test itself used double-escaped raw regex; corrected and reran focused CI 48954632660 SUCCESS: 70 orchestrator + 92 reader + 14 MCP integration = 176 tests. Candidate inventory 785/785 and Global Analysis fingerprint invariant.
- Railway production deployment 08ddaa8e-5dd6-49e7-830a-263c17d0ffcb SUCCESS for runtime commit 5211c90; subsequent test-only/CI commits SKIPPED. Production Claude retest remains necessary for previously failing exact parameter contract and organic procedure gap behavior. Stage 10 remains open.

## 2026-12-12 — Second Claude production acceptance and targeted parser fix
- User-provided Claude production rerun exact max_steps=12/max_source_reads=8 returned success (invalid_limit resolved), 7073.279ms server elapsed, mandatory catalog/RBP/graph/source consumed, 36 verified citation spans, source_reads=0, answer_gate.ready=true but coverage incomplete, runtime_verified=false and zero semantic claims.
- Found parser false positive: procedure_references=['txt'] extracted from Codeunit5763.txt source paths; 8 procedure_correlation_missing phases, eligible_phase_count=8 but trace status not_needed and attempt_count=0. No actual indexed procedure root was selected, so this is not evidence that tracing should be forced.
- Excluded .txt extensions from qualified NAV procedure extraction; retained actual qualified Codeunit 5763.CheckDeptMAS references if explicitly present. Added explicit unresolved_no_indexed_procedure_target status and per-phase diagnostics when a procedure gap has no eligible indexed root; no forced trace or altered fingerprint.
- CI 48956007804 SUCCESS, 70 orchestrator + 92 reader + 14 MCP integration = 176 passed; inventory 785/785 and fingerprint invariant. Railway deployment 54b49330-181c-40b1-9e13-08d56a11d235 SUCCESS for runtime commit cca247fa. Production Claude retest required; Stage 10 still open.

## 2026-12-12 — Third Claude production acceptance and explicit procedure format
- User-provided Claude production test (16:18 WIB) confirms exact request success, all mandatory evidence sources consumed, no invalid_limit, 36/36 citation spans verified, eligible_phase_count=0, trace_attempt_count=0, 6.80s server and ~11.2s client wall time. Source reads=0 (citation span verification, not direct source read); answer_gate.ready=true but coverage incomplete, semantic_verified=0, runtime_verified=false.
- Open issue: RBP references CheckDeptMAS on Codeunit 5763 in a comma/backtick prose format while 51 procedure reference lists were empty. Existing parser only supported object.method and PROCEDURE declarations. Added conservative explicit Codeunit 5763, `CheckDeptMAS` extraction, excluding source path .txt false positives; no inferred call graph edges and no forced recursive trace.
- Focused CI 48957047861 SUCCESS (70 orchestrator + 92 reader + 14 MCP integration = 176 passed), candidate inventory 785/785, fingerprint unchanged. Railway deployment 4af33132-ea08-47a6-bdda-c2f25e2ec195 SUCCESS at runtime commit 4cca7e1. Claude production retest still needed to prove report's actual syntax is captured; Stage 10 not closed.

## 2026-12-12 — Fourth Claude production acceptance (16:32 WIB)
- User-provided Claude export reports PASS for exact production orchestrate_business_process(query='posting Sales Order di Datascrip', inspect_source=true, max_steps=12, max_source_reads=8), status success, server elapsed_ms=7951.808.
- Mandatory canonical catalog, 12 RBP sections, graph and source citation evidence consumed; procedure_references now include CheckDeptMAS and qualified Codeunit 5763.CheckDeptMAS root match, with source span Codeunit5763.txt:1205-1209 line verified. This is not verified call-path reachability; graph match depth=0.
- targeted_trace status not_needed, eligible_phase_count=0, attempt_count=0, reused_verified_graph_evidence=8; budget-only continuation, no forced trace. Direct source_reads=0, direct_source=null; span verification is not direct source read. answer_gate.ready=true but complete_process_coverage=false, claims_semantically_verified=0, runtime_verified=false; 5/12 phases with gaps, ledger 0/6 source-token correlations, 7 narrative potential conflicts unconfirmed.
- Notable production graph root shift compared to prior client report (now Codeunit 82.Code, Codeunit 80.PostItemJnlLine, Codeunit 5763.CheckDeptMAS); investigate source of root selection/correlation before asserting stable process coverage. This is client evidence, not authenticated direct MCP smoke by this session. Stage 10 evidence integration/trace negative gate PASS; production positive organic tracing and full acceptance closure remain open.

## 2026-12-12 — Stage 10.12 code inspection: graph root shift and source read policy
- Inspected current src/nav_ai/business_process_orchestrator.py on datascrip. Generic analyze_business_process graph is replaced by bounded fallback if no initial graph nodes correlate with canonical source pointers; fallback roots are formed from resolve_indexed_procedure_roots (based on indexed procedure_references) followed by verified source pointer objects, deduplicated and truncated to 3. Consequently, adding explicit CheckDeptMAS extraction can change the chosen three roots without changing depgraph database or analysis fingerprint. These are per-request selection roots, not proof of cross-object call reachability. Whether this fully explains the observed production root shift still needs same-deployment repeat/detailed graph_fallback evidence.
- In source inspection, a verified citation pointer appends source_excerpt and continues before direct get_object_source. Therefore source_reads=0 with 36 verified citations is intentional citation-first behavior; max_source_reads is an upper bound, not a minimum. Direct source reading remains available for unmatched citation pointers and explicit object/source queries. Source_statement_verified remains false, so this is not semantic validation.
- No code changes or tests needed for this inspection. Keep Stage 10 direct authenticated deployed smoke and organic positive targeted tracing open.

## 2026-12-12 — Stage 10 scoped MCP integration CLOSED
- Reviewed fresh Claude production client closure transcript (17:32 WIB): 31 Nav2015 tools available, two successful identical orchestrate_business_process calls; graph fallback roots, graph correlation, targeted trace, answer gate, steps and evidence fusion identical. Direct raw JSON-RPC auth handshake/build ID not exposed; client success supports authenticated connector operation, not independent Railway build attestation.
- Canonical catalog, RBP, graph and 36 citation spans consumed; Codeunit 5763.CheckDeptMAS matched; citation-first source_reads=0. Eligible trace count zero, positive organic trace NOT APPLICABLE. Coverage incomplete, semantic claims 0, NAV runtime not verified.
- Accepted Stage 10 MCP integration scope and preserved RBP reconstruction quality/runtime work as a separate open workstream. Updated acceptance matrix, plan, state and log. No code changes, no analysis fingerprint changes, no new CI required for documentation-only updates.

## 2026-12-12 — Stage 11 started
- Stage 10 scoped integration remains closed. Opened Stage 11 source-backed RBP quality workstream (8 acceptance subtasks) for Page 42 custom Ship handoff, Codeunit 5763, Codeunit 12/22 ledger effects, 5 report gaps, 7 narrative conflicts, tests, and updated source-cited reconstruction.
- Inspected orchestrator implementation: `procedure_matches` currently compares unqualified method suffix against graph matched nodes; root matches alone are not call-edge proof. Treat as retrieval correlation only and audit object qualification before asserting a procedure link.
- No source object IDs or CALL edges asserted from the Claude client narrative alone; require indexed registry or source verification. No code/fingerprint changes or CI runs in this checkpoint.

## 2026-12-12 — Claude client limit, Stage 11 repository-first continuation
- User reports Claude usage limit. Claude production corroboration is DEFERRED, not a failing acceptance test and not a blocker for repository-backed static evidence.
- Continue Stage 11.1–11.7 with GitHub source, indexed artifacts and focused CI; Stage 11.8 NAV runtime remains independently NOT AVAILABLE without an authorized nonproduction NAV environment.
- No source code, graph data or analysis fingerprint changes in this checkpoint.

## 2026-12-12 — Stage 11.1–11.2 source-backed resolution completed
- Inspected current `reports/datascrip/business_process/sales_order_stage1_evidence.md` (not just the Claude transcript). Existing original-ZIP CI 48550665510 (34/34) and 48551144296 (35/35) had already identified custom `Sales-Post (Y/N) Ship` as Codeunit 50081, not Codeunit 82, and verified Page42:2137 → Codeunit50081:50-51/100 → Codeunit80 SalesPost source-static dispatch.
- Also documented invoice Codeunit50082 and combined/print Codeunit50084 as distinct routes. The current graph roots omit Codeunit50081 and do not independently verify this exact CALL edge; source callsite is stronger than root-name inference, runtime remains unverified.
- Stage 11.1 and 11.2 checked off, reusing previously verified CI without rerun. No fingerprint changes or code changes.

## 2026-12-12 — Stage 11.3–11.4 original-source evidence verified
- Reopened original `sales_order_stage1_evidence.md` on datascrip: CI 48552036476 (37/37) verifies Codeunit7307 registered pick quantity/key lineage to Codeunit5763 shipment and Codeunit5763:385 conditional SalesPost dispatch; CheckDeptMAS guard is 5763:1205-1209, not proof of universal reachability.
- CI 48552259955 (38/38) verifies Codeunit80 typed calls to Codeunit22 and Codeunit12 and persistent item/value/customer/G/L ledger INSERT witnesses. Missing bounded Codeunit12 graph match does not negate typed source calls; no NAV runtime claim.
- CI 48553930433 (41/41) verifies persistent ReservationEntry writers separate from temporary inserts. Closed Stage 11.3–11.4 for source-static scope. No new CI or fingerprint change.

## 2026-12-12 — Stage 11.7 narrative updated
- Updated primary `reconstructed/sales_order_process_narrative.md` to explicitly separate original-source typed posting callsites and ledger INSERT witnesses from bounded MCP graph-root and token-correlation gaps. This preserves source-static scope and runtime_verified=false.
- Stage 11.3, 11.4, 11.7 complete for evidence/documentation scope; 11.5 seven conflict records still need individually grounded audit and 11.6 focused regressions remain. No code, analysis fingerprint or CI changes.

## 2026-12-12 — Stage 11.6 conflict provenance regression dispatched
- Modified `src/nav_ai/business_process_orchestrator.py` to emit bounded `observation_provenance` and truncation flag for each potential evidence_fusion conflict, retaining existing `observations`, classification and semantic uncertainty (commit 225de24c).
- Extended `tests/test_business_process_orchestrator.py` existing fusion regression with per-observation artifact/report/source-span assertions (commit 9db176e7).
- Updated focused CI marker `ci/mcp-reader-test-batch.json` (commit b070be07); workflow 48968014029 `MCP Reconstruction Reader Tests`, job 150612146133 was IN_PROGRESS on last check. No PASS claim before conclusion. Retrieval-only code change; no source fingerprint or candidate trace changes.
- Seven original production conflict observation pairs remain unavailable in the saved Claude transcript, which only records the count. New response provenance will make future local/production reproduction auditable.

## 2026-12-12 — Stage 11.6 focused regression PASS after manifest repair
- Commit 225de24c adds bounded per-observation artifact/report/source provenance to potential `evidence_fusion.conflicts`; commit 9db176e7 extends focused regression assertions.
- First workflow 48968014029 failed in `test_real_integrated_narrative_registered_and_indexed`: orchestrator 70 passed, reader 91 passed/1 failed because the Stage 11.7 edited canonical narrative's Git blob SHA was stale in `canonical_evidence_manifest.json`.
- Fixed manifest narrative Git blob SHA to `a05c9fbdc78802f63c9f9a8882260fefc2ac3351` (commit d9a4314a), preserving original source ZIP checksum and analysis fingerprint. Triggered focused rerun at commit 5babe2a.
- Workflow **48968146262 SUCCESS**: 70 orchestrator tests (16.14s), 92 reader tests (1.78s), 14 MCP integration tests (8.20s): **176/176 passed**. Stage 11.6 accepted; Stage 11.5 exact seven-pair semantic audit remains pending, Stage 11.8 runtime environment unavailable.

## 2026-12-12 — Stage 11.5 seven conflicts and five phase gaps closed (static audit)
- Workflow 48968735472 initially showed 0 conflicts with a non-production report-only query; corrected diagnostic to exact production query `posting Sales Order di Datascrip`, inspect_source=true, max_steps=12, max_source_reads=8.
- Workflow 48968889051 SUCCESS reproduced 7/7 potential conflicts with full provenance. All were same-artifact overlapping observation bullets: 2 CU5763 COMMIT descriptions and 5 CU80/CU22/CU12 mixed-object groupings. No semantic contradiction confirmed.
- Commit 4d1a7ef1 limits conflict flagging to distinct artifact IDs, retaining deduplicated provenance; commit d909f473 adds production-equivalent regression. Workflow 48969077399 SUCCESS: 71+92+14=177/177 tests, conflict count now 0.
- Workflow 48969243622 SUCCESS: 177/177 tests and five phase gap diagnostics: four structural sections without source pointers, one Page42 shipping section with 4/4 verified source spans but bounded graph correlation missing. Audited and documented in STAGE11_CONFLICT_AUDIT.md.
- Stage 11.5 accepted for static evidence quality. Stage 11 overall 7/8: optional 11.8 NAV nonproduction runtime validation remains externally blocked; no runtime or complete process coverage claims. Source ZIP and fingerprint unchanged.

## 2026-12-12 — Stage 11 static closure; optional NAV runtime test deferred by user
- User explicitly requested skipping NAV runtime validation for now. Stage 11.8 is DEFERRED / NOT RUN (not PASS); no NAV non-production runtime environment or transaction fixture was used.
- Stage 11 static source/MCP scope (11.1–11.7) is accepted as complete. Latest relevant CI 48969243622 SUCCESS, 177/177 focused tests; seven fusion false positives audited and five phase flags classified.
- Deferred runtime validation moved to non-blocking external follow-up. Preserve `runtime_verified=false`, `complete_process_coverage=false`, and semantic uncertainty; continue next static workstream without changing source fingerprint or retracing candidates.
- Plan closure commit f7021221; state checkpoint commit d6e2057e.

## 2026-12-12 — Stage 11 static closure; runtime deferred by user
- User explicitly requested skipping NAV runtime tests for now. Optional 11.8 marked DEFERRED (not passed); Stage 11 static acceptance 11.1–11.7 closed 7/7 based on workflow 48969243622 SUCCESS, 177/177 focused tests.
- Retain `runtime_verified=false` and `complete_process_coverage=false`; no NAV runtime test performed and no change to source fingerprint or candidate inventory.
- Future NAV runtime verification requires an authorized non-production environment and test fixtures, and may be resumed independently of the static RBP/MCP workstream.

## 2026-12-12 — Stage 12.1 canonical coverage audit
- Read INDEX.md, PROCESS_REGISTRY.md, canonical_evidence_manifest.json, all eight canonical evidence reports, FINAL_COVERAGE_AND_MCP_HANDOFF.md and custom_inventory_stage8_triage.md.
- Verified **8/8 canonical report Git blob SHAs** match manifest. No claim of newly verified source C/AL lines or NAV runtime.
- Eight static process families registered; 527 custom objects lexically triaged (20 P1, 308 P2, 199 P3), not 527 reconstructed processes.
- New audit `reports/datascrip/business_process/STAGE12_COVERAGE_AUDIT.md`; suggested first source audit Feedback Sales Delivery CU50000/CU50002, with custom WMS, Sales Return undo and P2B ledger as alternatives. Candidate not yet source-validated.
- Stage 12.1 accepted as repository document/identity audit, **no CI executed** and no source/candidate fingerprint change. Next 12.2 source-backed prioritization.

## 2026-12-12 — Stage 12.2 priority selection
- Reviewed Stage 8 unresolved U8-05 feedback path, CU50000 FBCancel:58 and Pages130/142/50168 references; compared custom inventory CU50000 (P2, 3 refs, 6 write signals), CU50002 (P2, 0 refs, 3 write signals), custom WMS, Sales Return undo and P2B.
- Selected Feedback Sales Delivery/Undo for bounded Stage 12.3 source inspection. No source-level execution or graph edge claim until original ZIP callsites checked.
- Updated coverage audit, plan and state; no CI executed, no fingerprint change.

## 2026-12-12 — Stage 12.3 Feedback/Undo original source checkpoint
- Source-only workflow 48989611612 SUCCESS verified original Datascrip ZIP SHA256 and inspected Codeunit50000/50002 and Page130/142/50168. Exact Page130/142 Feedback→CU50000, Undo→CU50002 and Cancel→CU50000.FBCancel typed dispatch confirmed.
- Source evidence report `feedback_sales_delivery_stage12_evidence.md` records persisted Table110/111/37 field updates and distinguishes Cancel from Undo. Batch Page50168 remains a separate unverified branch; repeated increments, graph correlation and runtime effects remain open.
- Added `tests/test_stage12_feedback_source.py` (7 original-ZIP focused unittest cases) and lightweight CI workflow `rbp-stage12-feedback-source-probe.yml`. First test run 48989747860 failed due to literal escaped newline in workflow YAML; fixed YAML and reran **48989814551 SUCCESS, 7/7**. No full suite, no candidate retracing, no source fingerprint changes.
- Stage 12.3 is PARTIAL pending graph, complete guards and batch semantics. Do not mark complete.

## 2026-12-12 — Stage 12.3 batch/guard deeper source validation
- Workflow 48990065748 SUCCESS inspected full original-ZIP CU50000/CU50002 branch contexts and Page50168 UpdateTTF. **Correction to earlier bounded report:** Page50168:302 declares Codeunit50000; UpdateTTF:304-311 loops filtered Record110 and calls `cuFeedbackSalesDelivery.RUN` at :309. Full action trigger reachability still unverified.
- CU50000.FBCancel:65 compares global SalesShptHeader instead of local TableSSH/RecSSH, potential incorrect-record guard and duplicate increments; **static risk only**, not proven runtime defect.
- Added two focused regression tests. Workflow **48990148650 SUCCESS, 9/9**. No source/fingerprint changes, full suite, candidate retracing or NAV runtime tests.
- Stage 12.3 still partial pending graph and action trigger; Stage12.4 pending.

## 2026-12-12 — Stage12.3 bounded source reconstruction closed
- Original ZIP workflow 48990413102 SUCCESS: Page50168 batch OnAction:53 directly calls UpdateTTF; UpdateTTF:302-311 typed Codeunit50000 RUN. Nearby CONFIRM is commented out. This closes batch source reachability, not runtime behavior.
- Added focused test for action trigger and inactive confirmation. Initial workflow 48990530118 failed due to an incorrectly escaped **test regex**, not source behavior; corrected test and workflow **48990603670 SUCCESS, 10/10**.
- Stage12.3 checked complete for bounded source evidence; graph correlation, cross-object risks and source/graph attestation remain Stage12.4. No NAV runtime testing, fingerprint changes or candidate retracing.


## 2026-12-12 — RBP Stage 12 static closure
- Stage 12.4–12.8 closed for bounded source-static/MCP scope. Source/graph probe 48992410485 SUCCESS (14/14); final reader workflow 48993149555 SUCCESS (71 orchestrator, 94 reader, 15 MCP integration tests). Updated Feedback evidence under existing `cross_cutting` key; canonical manifest/report blob identity synchronized. Eight canonical IDs and candidate inventory 785/785 preserved; no candidate retrace or full suite.
- Source ZIP identity, Page50168.UpdateTTF → Codeunit50000 CALL and typed Table37/110/111 usage were verified. Page130/142 direct calls are source-cited but not upgraded to graph CALLs. Repeated shipment/undo effects and caller transaction/runtime behavior remain unknown; keep `runtime_verified=false`.
- Earlier focused failures were test defects: fixture access across test classes (48992325909), a bounded excerpt assertion (48992680546), and a literal escaped newline (48992842731). Corrected tests passed in the final 48993149555 workflow. No source or candidate fingerprint changes.

## 2026-12-12 — Stage 10.12 graph roots and source-read accounting
- Added `test_stage10_12_graph_roots_are_stable_and_span_verification_is_not_direct_read` and triggered workflow 48994027951; SUCCESS. Results: 72 orchestrator tests, 94 focused reader tests, 15 MCP transport/integration tests. Fingerprint gates passed, candidate inventory remained 785/785, and benchmark artifact upload passed.
- Two identical local calls produced roots Codeunit 82.Code, Codeunit 80.PostItemJnlLine, and Codeunit 5763.CheckDeptMAS with equal graph-fallback shapes. Verified report citation spans yielded `source_objects.status=span_verified`; `source_reads=0` and `fallback_reads_attempted=0` indicate no direct source-reader fallback. Independent direct source hash verification and runtime verification remain false. Root equality does not establish a cross-object call path.
- Stage 10 remains in progress: authenticated production MCP and final client evidence gates remain open. No production deployment identity or NAV runtime result is inferred from local CI.


## 2026-12-12 — End-to-end RBP acceptance audit and reporting correction
- Audited baseline eadbc0f0d181087247e461e0ce0c642044ffd0c3; report commit 32bd4aee6e4cf5123d879c9e70a8383c73fb5a08. All 12 stage records, 8 canonical families/narrative, master/roadmap boundaries reviewed; 9/9 registered report blob identities matched.
- Rechecked 15 selected workflow job records (candidate run connector exposes first 30 jobs only) and six relevant logs. Latest unchanged implementation remains verified by 48994027951, 72+94+15=181 tests, and Feedback source probe 48992410485, 14 tests. Compared test snapshot f53d5fcb to pre-audit HEAD: 7 tracking/documentation files only. No new test/pipeline execution.
- CORRECTION: previous entries reopened Stage 10 production/client acceptance despite the recorded 17:32 WIB scoped closure. Accept that client-level scope while retaining raw HTTP/build identity, precise latency and runtime limitations. Remove stale global 53/57 and 9/10 progress; do not claim full project completion.
- Findings: retrieval-visible reports retain superseded historical assertions; structural headings are counted among phase gaps; cross-artifact conflict hints do not prove semantic consistency; 785/785 is inventory completion only; broader incremental-equivalence/coverage and runtime evidence remain open.
- Updated plan/state/status/handoff/production matrix/master audit overlay. Canonical reports, source, tests and fingerprints were not modified. Next independent static task: A02 canonical narrative/history consolidation with digest synchronization and focused regressions.


## Stage13.1–13.2 canonical consolidation — local validation
- Reconciled superseded Sales Order/warehouse/cross-cutting claims and seven-conflict narrative against already verified witnesses; manifest blob identities updated atomically with reports.
- Focused registry/search/retrieval/provenance/orchestrator: 142 passed, 20.79s. Subsequent exact workflow MCP selection: 15 passed, 9.17s. No new runtime claims. CI pending.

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

## Current checkpoint — ordered audit remediation accepted (2026-12-12)

All five authorized Stage13 follow-ups are verified within their bounded scope. Tested implementation `8549cc99645fd3463d910873621e685deec6063f`; [CI 49002532263](https://github.com/ayabenz/nav2015-agent/actions/runs/49002532263) **SUCCESS**: 73 orchestrator + 98 reader + 5 original-source/graph + 58 incremental + 15 MCP = **249 passed**. Benchmark, fingerprint preservation, inventory identity and MCP registration steps succeeded.

Canonical consolidation/manifest, structural phase classification, four bounded source paths, and controlled incremental/full equivalence are complete. [Detailed acceptance](reports/datascrip/business_process/STAGE13_ORDERED_REMEDIATION.md). Nine canonical report/narrative blobs match; source ZIP, graph, analyzer and 785-candidate outputs are unchanged. No wider selective reuse was enabled.

This completes the ordered audit follow-up, not the whole Nav2015 project. Remaining limits: broader candidate/branch/dynamic-dispatch coverage, semantic contradiction detection, exhaustive equivalence, optional independent deployment/HTTP evidence and matching authorized NAV runtime validation. Do not repeat the completed Stage13 batch or run full inventory solely for these documentation/retrieval changes. Next broader work is an explicit coverage-gap inventory for unresolved/dynamic paths before expanding reuse; runtime remains deferred.

Earlier checkpoint sections below are historical.

---

## 2026-12-13 Stage14 autonomous continuation

Authorized scope: complete remaining repository-verifiable work without user action; NAV/SQL execution remains externally gated. Baseline HEAD 88377563f8ba35a8ca0f78a11ef02291e65bb19a; latest remote CI 49002532263 was successful. Current source ZIP has 4696 per-object members; historical extended validation ZIP used old AllObjects source identity and is not reused as current evidence.

Current repairs: actual newline offsets and newline-preserving lexical masks; comment apostrophe regression on original CU1317; explicit Query column export layout (original Query7150); direct-ZIP validation SHA256; historical purchase acceptance test path. Added conservative same-line boolean disagreement review (including same artifact), with semantic/runtime proof deliberately false. Expanded real parser/graph/planner differential tests to cycle/root-target/procedure-rename scenarios. Existing validator/planner/merger reuse gates remain enabled only with compatible semantic fingerprints and source dependency proofs; no blanket cross-version reuse or new cache engine.

Full baseline suite: 1055 passed, 2 skipped, 4 failed historical-plan subtests. Corrected-path focused case passes all 25 subtests. Intermediate full suite: 1066 passed, 2 skipped, 6931 subtests passed. Final lexical version/full-source callsite audit and CI are pending. Independent remote evidence probe uses existing GitHub secret, records observed deployment identity, actual HTTP status and measured request latency; absent credential remains a blocker, not a test pass.

### Stage14 local verification — 2026-12-13

Repaired real source callsite masking, explicit Query layout and archive provenance; all 12,540 source-line checks pass. Full suite 1,069 passed/2 skipped/6,931 subtests; both skipped Datascrip tests now pass against ZIP source with optional symbols. Added conservative literal disagreements, nine differential cases, reproducible candidate/gap audit, accepted analyzer baseline and independent CI/remote probe. Gates14.1–14.4 accepted locally;14.5–14.6 pending remote CI and checkpoint reconciliation.

### Stage14 independent CI and deployment identity follow-up

CI49005932443 SUCCESS: 70 focused tests; complete suite1,071 passed,0 skipped,6,931 subtests. Full source audit byte-identical; artifact16630092408. Remote probe passed authenticated health/initialize/list/two orchestrations (5.788s,5.2776s), artifact16629979717, but health returned empty commit. Railway platform independently confirms deployment9396f3cd-be6e-4471-9e2d-bae62c469b95 SUCCESS on d280e39. Corrected HTTP health to use Railway-provided commit when explicit override is absent; four precedence/fallback regressions added. Separate focused CI checks exact deployed SHA, avoiding another full-source rerun for this adapter-only change.

Stage14 CI compatibility review: include the authoritative archived Purchase checklist in both sparse-checkout full-suite workflows; otherwise the repaired historical-evidence test cannot access its fixture. No test assertion weakened.

### Stage14 final acceptance — 2026-12-13

All6 scoped gates accepted. Fullsource49005932443 SUCCESS1,071 tests/0 skipped/6,931 subtests; sparse49006795028 SUCCESS1,074 tests/1 opt-in skip; liveidentity49006924522 SUCCESS32 tests and exact ef1c7a3 SHA plus consumed graph/source evidence. Failed transitionprobe49006701894 superseded; old recursive49006701913 auto-cancelled by corrected sparse checkout. Plan/state/status/master/handoff reconciled and exact evidence persisted. Runtime and general semantic/index-reuse limitations remain explicit; no whole-project completion claim.


## README user guide refresh — 2026-12-13

Replaced obsolete Phase-1 README with Indonesian user documentation grounded in current source and Stage14 checkpoint. Includes 31 MCP tools, CLI purpose/prerequisites, 26 single-line PowerShell examples, installation, graph/reconstruction architecture, glossary, evidence semantics, deployment, incremental limits, troubleshooting, and document navigation. Corrected stale claims that MCP/AI sessions were not implemented and removed malformed literal newline table rows.

Validation: all local Markdown links resolve; AST registration comparison covers 31/31 MCP tools; 26/26 PowerShell blocks single-line; five CLI help smoke checks plus search-index/depgraph help passed; git diff --check passed. First uninstalled module probe required PYTHONPATH=src, then passed. No source/analyzer/data changes, no full inventory or full-suite rerun justified. Baseline 6cdf006; documentation commit is discoverable with git log -1 -- README.md. No workflow dispatched for this docs-only task.


## Stage 15 planning — 2026-12-13

P0 planned, 0/12 accepted. User prioritized selective candidate rebuild and verified cross-fingerprint reuse as mandatory gates for automatic end-to-end knowledge base rebuild. See EXECUTION_PLAN.md Stage 15. Existing Stage14 acceptance remains unchanged; no implementation, workflow dispatch or fingerprint change performed by this planning update. Next: 15.1 audit existing fingerprint and reuse contracts.


### Stage 15 migration guardrail — 2026-12-13

User-approved mandatory P0 Fingerprint Preservation & Backward-Compatible Migration gate added to existing 12 steps. Baseline capture, legacy provenance, historical candidate compatibility audit, additive identities, unexpected-drift dispatch block, isolated validation, rollback and delayed automatic production activation are required. Planning only; no implementation or rebuild dispatched. See EXECUTION_PLAN.md.


### Stage 15 lean scope decision — 2026-12-13

User requested essential improvements only, avoiding overengineering. Mandatory lean guardrails integrated into existing 12 steps; reuse existing manifests, planner, Hardened and GitHub Actions. Dry run, idempotent recovery, concurrency safety, differential/integrity gates and minimal receipts required. Dedicated CAS migration, separate graph service, adaptive sharding, custom dashboard, automatic GC and advanced cost optimization deferred pending measured need. Planning only; see EXECUTION_PLAN.md. Stage15 remains 0/12.

## Stage 15 migration started — 2026-12-13

User authorized implementation. Recorded baseline at 1ed7036; current Global identity fd1c45c6 differs from historical reports, so no historical compatibility is assumed. All 785 report digests/terminal statuses verified. Added read-only candidate decision plan and immutable-generation/checkpoint primitives. 42 focused tests passed locally. Production integration and end-to-end acceptance remain pending; automatic production dispatch remains disabled. Git CLI push lacks credentials; publish via connected GitHub API.

## Stage 15 integrated migration checkpoint — 2026-12-13

Initial commit 2e2a25b, CI49016920733 SUCCESS, 42 tests and unchanged identities/785 reports. Added real-source differential proof (source edit reuses one of two candidates; analyzer mismatch, corrupt payload, added/deleted roots fall back), generation-bound authenticated MCP, search full fallback, new generated partial evidence instead of relabelling historical reports, Hardened decision receipts and immutable checkout. Fixed Global dispatch's obsolete five-candidate selection to full catalog reconciliation. 81 focused and 20 reconciliation/reader tests passed. Full suite running. Real-source generation builder consumed authenticated context, canonical Sales Order and symbol search successfully. Remote generation, trigger integration, failure/recovery and rollout acceptance still open.

One new differential fixture initially selected empty Codeunit430, which the existing tracer correctly rejects; replaced it with real Codeunit5603 containing indexed procedures. Corrected test passes; no analyzer semantics changed.

Full local regression: 1110 passed, 1 skipped, 6931 subtests; one obsolete checkout-string assertion failed. Updated assertion to explicit expected_commit_sha fallback; 108 focused tests then passed. Real staged HTTP also consumed full orchestrator canonical/graph/source evidence. Integrated full CI is next.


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


## 2026-12-14 — Stage 15.5 Hardened optimization and execution-plan/state synchronization

- Execution plan updated at commit `9df55be7c00abbfb4883069df2cc8bee990cb430` with a Stage 15.5 throughput implementation ledger, eight ordered acceptance gates, immutable baseline requirements, and explicit production hold.
- Implemented: explicit 24-worker shard planner; upload ZIP compression level 0; newest-first lazy manifest history with fallback; manifest discovery round/elapsed metrics; bounded 24-default aggregate verified ZIP downloads with elapsed metric; strict manifest receipt comparison of requested/selected counts, history policy and exact candidate identities; risk-based focused regression.
- Verified successful CI runs: `49146277705` (full skipped), `49177662710` (full passed), `49181259499` (full skipped), `49182409410` (full skipped), `49183132469` (full passed), `49183883489` (full skipped). Latest comparability CI `49186024317` was in progress when checked; not recorded as passed.
- Comparator code/test commits: `f40e4a0be2b91cff36db6227c32631fb2af89741`, `efcc67d5a55f501811c15ed838d7df2075b6e8b3`. The discovery speedup ratio is suppressed when evidence is not comparable. Discovery-stage metrics cannot establish end-to-end speedup or output equivalence.
- State synchronized at `030db65faf30fb120acb8775a97270de3af6ec67`. Stage 15 remains **4/12 accepted**, active Stage 15.5; no stage closure claimed.
- OPEN: real Hardened baseline/optimized run pair with identical immutable inputs and controlled cache/reuse, job-level timings, manifest and candidate ZIP/registry/summary equivalence, final full regression and explicit acceptance decision. **10× unverified; production promotion/automatic rebuild not authorized.**


## 2026-12-15 — Stage 16 execution planning checkpoint
- Workstream: Stage 16 MCP Production Readiness & Functional Validation; newly documented tasks 16.1–16.8 in `MASTER_PLAN.md`, with execution queue in `EXECUTION_STATUS.md` and handoff in `HANDOFF.md`.
- Scope: plan/state/log documentation only. No source, fingerprints, knowledge artifacts, Railway settings, MCP configuration, tests, CI workflow or deployment modified by this planning checkpoint.
- Baseline: branch `datascrip`; source baseline SHA not independently re-fetched in this checkpoint; no new tests/workflow run IDs/artifacts. Prior Railway service health is not authenticated MCP functional proof.
- Stage 15 strict migration is user-deferred and remains blocked; production automatic rebuild remains OFF. Do not interpret Stage 16 plan as strict Stage 15 acceptance.
- Next: Stage 16.1 remote MCP tool inventory and authenticated protocol verification; record exact tool contracts and deployed identity before subsequent functional validation.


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


### 2026-12-16 — Codeunit 80 scoped condition/CALL optimization and validation
1. Profiled prior run `49624054574`: CALL effects 16.6s, condition 16.84s, interprocedural filters 7.37s.
2. Implemented parsed procedure/globals/source-table cache and repeated VAR lookup indexes (`548e224e`, `ceb75587`), propagated source patches to worker runtime (`7bce2f1a`). Tested run `49625517978`: all required jobs SUCCESS; condition 15.51s, CALL 18.2s.
3. Identified repeated per-edge caller receiver-type, direct-call candidate, callee procedure and same-object unqualified-call rescans. Added bounded per-worker metadata indexes (`1f1d31da`), preserved exact callee spelling (`eb5d0172`) and propagated patched `interprocedural.py` (`8bab6b86`). Targeted trigger `39e8ae5e` → run `49626545094`: all required jobs SUCCESS; CALL 13.8s, condition 15.66s, traced 128 objects/998 procedures/1628 edges, analyzed 1480.
4. Retrieved archived result/manifests from baseline `49624054574` and optimized `49626545094`. Parsed all 3,104 checkpoint-local cache entries and compared SHA256 of canonical JSON payloads by identical key; 0 missing/changed entries. Compared remaining bytes of 439 MB checkpoint and 1.15 GB object report outside cache: identical. Two Markdown reports and candidate metadata: exact hashes equal. Progress and inventory: only elapsed duration differs. Debug diagnostics: expected per-run timestamp/PID differences. Manifest differences limited to ZIP ID/size/SHA; therefore normalized semantic equivalence VERIFIED but raw ZIP byte equality NOT claimed.
5. No new Hardened run, full regression, production rebuild or deployment. Optimization remains on testing branch. Record evidence: `/mnt/data/nav2015_codeunit80_optimization_evidence.json` (conversation artifact); external run IDs above.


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

### 2026-12-16 — Summary aggregation improvement attempt
- Inspected last all-candidate run `49629678319`: aggregate step `Build consolidated candidate inventory summary` 19:47:11–19:50:18 UTC (~187s); aggregate job 19:46:41–19:50:22 (~221s).
- Changed `scripts/workflows/build_candidate_inventory_summary.py` to process independent ZIPs using four bounded threads and reduce results in sorted candidate order; commit `36b2d54597cfcb61c2e199b05cb4cc608cc066e3`.
- Triggered full candidate benchmark with commit `50e943595879ede7fc3a50ff58b569e07c28053b` (workflow run `49634307905`). Outcome pending; do not classify as validated yet.

### 2026-12-16 — Summary aggregation final verification
- Run `49634307905`: 4-thread bounded processing, aggregate summary 20:06:14–20:09:08 UTC = 174s, success; reusable download 170s.
- Added optional `orjson` for archive JSON decoding (`e922689643df23bfa1c60f940a80c41c863f4c25`) and aggregate-only setup (`43ca73cd692802429c0b6fbfbd07438b2b0a5cbe`); triggered 785-candidate benchmark `49636407348` via `fc6a32e1c574fcebfee21fba219b3f8ff32f6305`.
- Run `49636407348`: native parser installation 1s; consolidated summary 20:14:18–20:16:40 UTC = 142s; reusable ZIP download 64s; success.
- Downloaded/inspected GitHub snapshot ZIP artifacts `16924670241`, `16925755081`, `16923629872`: all 790 file names equal; summary JSON/MD bytes equal; cache metrics/clusters equal; 785 completed, 0 remaining. Only registry, cache identity, receipt differ. Accepted summary computation optimization, ~24% lower step duration. This is not production deployment.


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


## 2026-12-17 — Focused verification of timeout root-cause fix
- Run [#50029819063](https://github.com/ayabenz/nav2015-agent/actions/runs/50029819063) completed SUCCESS at commit `9535aa1fde90b7b02a1005c9999bc0e0c7e71208`. Rust release cargo build, canonical condition/semantic tests, and explicitly added `canonical_direct_binding::tests` passed. The prepared-vs-legacy direct binding tests assert full JSON value equality on same-object and cross-object examples.
- The focused CI verifies compilation and unit behavior **only**. It did NOT rerun standalone 1000-node Codeunit80 analysis, so performance impact cannot yet be quantified. Previous measurements remain 357.097s `procedure_prepare`, 97.067s `compose_filter`, 28.540s `compose_var`, 39.831s source preparation and 3.340s cached `filter_local`. Previous real run was cancelled and produced no 998/998 parity evidence.
- Next exact action: single profiled Codeunit80 run with latest lightweight procedure and cached direct binding implementation, capped to project workflow policy; inspect individual `shallow_procedure_ms`, `provenance_ms`, `var_seed_ms`, `direct_bindings_ms`, `compose_var_ms`, `compose_filter_ms`, `condition_analyze_ms`; reduce remaining expensive phase if still >5 minutes; validate strict pinned Python equality. Do not enable production promotion or run full Hardened/785 candidate rebuild.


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


## 2026-12-17 — Optimized pinned Codeunit80 condition follow-up
- Last accepted focused CI #50031249350 attempt 2 SUCCESS, source-bound Rust binary cache HIT (no toolchain/Cargo); branch `optimize-candidate-pipeline` checkpoint source before this run `0b0bde0`.
- Exactly one real pinned diagnostic workflow [#50032235162](https://github.com/ayabenz/nav2015-agent/actions/runs/50032235162) triggered by `84fad45395c6b9ae677942fb71208e1875f4a4c9`, using `canonical-condition-only`, pinned Python Codeunit80, exact previously verified filter_local 953/953 and new shallow-procedure/prepared-direct-binding optimizations. At checkpoint workflow was IN_PROGRESS at `Generate native condition using verified filter cache`; shared Rust binary cache, pinned dependency/candidate downloads, comparator syntax, and provenance checks completed successfully. No second workflow triggered.
- Results not yet known: separate `NAV_CONDITION_PHASE` timings and 998/998 strict condition_cache Python equality; do not claim improved runtime or parity without logs/artifacts. Existing baseline: procedure_prepare_ms=357097, compose_var_ms=28540, compose_filter_ms=97067, cached filter_local_ms=3340.
- Next exact action: inspect #50032235162 job result and completed step logs; diagnose first failing phase / compare per-node mismatch report if generated. If still >5 minutes, optimize condition analyzer itself; avoid full Hardened or automatic production rebuild.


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


## 2026-12-17 — Pinpointed Rust Option-member semantic mismatch
- Downloaded existing immutable diagnostics artifact #17103714666 from run #50032235162 and inspected `codeunit80-condition-parity.json`. Proven: 998/998 common procedure nodes; `record_filter_analysis` exact on 998/998, `assignment_flow_analysis` exact on 990/998, full `nodes` arrays exact on 866/998, full preview objects 0/998 due native-only diagnostics fields. Bounded first real mismatch includes `condition_explanation.right.option` Python `""` vs Rust `" "`; analogous `semantic_assignment.value_resolution.option` mismatches affect Codeunit 22/7302/80/825.
- Compared Python authoritative `src/nav_ai/analysis/semantic_conditions.py`: it applies `_unquote(...).strip()` for both explicit/implicit option resolution and assignment option value. Native Rust was missing the final trimming step. Fixed all 3 member parsing sites in `canonical_semantic.rs` and added tests for quoted space Option in explicit, implicit SourceTable, and assignment forms, commit `63a0078`. This commit occurred **after** #50034280765 checked out source and has NOT been compiled or tested in CI yet. It will intentionally invalidate the prior native binary/exact generation cache (fingerprint safety).
- Added comparator core-domain match count in `9d96977`; bounded mismatch logging in `f304c18` is also post-workflow checkout. DO NOT claim updated comparator/test coverage from #50034280765 until a later focused run. Run #50034280765 remains the single real pinned generation/cache seeding workflow in this session; record its eventual `Save completed condition generation` and raw artifact result, but avoid another long workflow now.
- Next: inspect #50034280765 completion and core-domain metrics, run ONE focused compilation/Option test on latest Rust commit only when proceeding to next session, then compare residual 132 node/8 assignment mismatches against pinned Python; do not re-run entire Hardened or promote until strict 998/998 cache key/value equivalence.

## 2026-12-21 — Latest verified AQ E2E after cross-domain CFG obligations

- [Authenticated original-source E2E #50780890371](https://github.com/ayabenz/nav2015-agent/actions/runs/50780890371) **SUCCESS**, branch-local Docker build, ephemeral bearer auth, pinned knowledge generation `4673c74b2d531a81939d915956034d9129fbd551095755b60805776abbc960f3`. No image registry publishing or Railway mutation.
- Four cross-domain diagnostic questions: indexed candidates 6/13/19/23; independently source-attested procedure lines 1/1/4/27; conditional source findings 1/0/0/14. Manufacturing (fourth) recovered native CFG and original procedure evidence after generalized `path_conditions` proof obligation for forward/impact/data-lineage (previously 0 CFG). Transfer still has source evidence but unknown semantic relevance; no domain-specific answer mapping.
- [Focused CI #50780890322](https://github.com/ayabenz/nav2015-agent/actions/runs/50780890322) **SUCCESS 94 AQ + 3 selected legacy tests**.
- These are E2E evidence-mechanism metrics, not claim-by-claim answer semantic scores. Not all source findings are relevant to the question, and runtime conditions/VAR transitivity are unknown. No untouched independent 10-question 8-domain expected-answer gold or >=90% correctness established. **PARTIAL / NOT ACCEPTED**.

## 2026-12-21 — AQ Generalization continuing: CALL/CFG source proof, cross-domain E2E

- Implemented source-first conditional findings with exact original NAV procedure line citations; `aq-proof-v1` preserved across MCP HTTP, separately from legacy. Fixed source-tool misuse (canonical-only `search_nav_object_source_previews`), cross-language indexed-symbol discovery, and legacy BPR-only status gating.
- Authenticated branch-built Docker E2E (private image never published) verified code/knowledge generation/OAuth: #50775256357 initially showed 0 source candidates; #50776565265 recovered 6/13; #50777118031 reserved original procedure source reads; #50777771159 surfaced audited procedure inventory but invalid canonical target; #50778327027 pinpointed target spacing; #50779200990 verified normalized CFG; #50779593763 SUCCESS with partial source evidence and attested source lines. Original source is never committed as gold.
- Generic recovery from empty indexed CALL edge now uses original `inspect_nav_object_structure` procedure declarations; canonical `Codeunit 408.Procedure`-style identifiers are mandatory for tool input. CFG-first source auditing prioritizes bounded observed operations; never equates CALL with runtime execution. Procedure rank uses task role (validation/mutation) and generic verb morphology, not business object IDs or question mapping.
- New isolated authenticated cross-domain diagnostics [#50780341336](https://github.com/ayabenz/nav2015-agent/actions/runs/50780341336) SUCCESS: 4 questions (prior Inventory/Purchase diagnostics plus first-run Transfer/Manufacturing), static source candidate counts 6/13/19/23, attested procedure lines 1/1/4/0. Manufacturing had no CFG; this identified a general missing proof obligation for impact, forward and data-lineage. Planner now demands path_conditions for all three. These probes are **NOT** independently scored semantic holdouts.
- [Focused CI #50780890322](https://github.com/ayabenz/nav2015-agent/actions/runs/50780890322) **SUCCESS: 94 AQ contracts + 3 selected legacy**. New isolated authenticated E2E [#50780890371](https://github.com/ayabenz/nav2015-agent/actions/runs/50780890371) was running at this checkpoint.
- Answer Quality remains **PARTIAL / NOT ACCEPTED**: no independent >=10 untouched original-source questions across >=8 NAV domains with >=90% semantic/causal/completeness, no complete CFG/VAR, and no matched Railway staging deployment. Authenticated local Docker E2E verifies integration, not business correctness. Production OAuth and Hardened unchanged.

## 2026-12-21 — AQ Generalization: authenticated MCP E2E root-cause recovery

- **Observed systemic bugs, no question/object-specific fixes:** (1) MCP HTTP server replaced P6–P9 `aq-proof-v1` with a legacy answer contract; (2) planner sent free-form questions to canonical-only `search_nav_object_source_previews`, triggering tool errors; (3) symbol ranker discarded valid English NAV compounds for Indonesian queries, producing zero candidates; (4) legacy BPR absent caused `unresolved` despite original-source proof; (5) indexed CALL results were treated as an object's entire procedure inventory; (6) procedure target omitted required space after object type; (7) source budget was exhausted before original procedure lines could be verified.
- **Reusable fixes:** preserve both new and legacy MCP response contracts, reject invalid target-free tool calls, bounded query decomposition and weak-candidate recovery, source-evidence status independent of BPR, generic audited procedure inventory when CALL edges empty, canonical procedure names, source-read reservation and CFG-first prioritization, original-procedure line attestation, task-intent operation-role ranking. No hardcoded NAV object ID/business answer logic.
- **Focused CI:** [#50779963693](https://github.com/ayabenz/nav2015-agent/actions/runs/50779963693) SUCCESS: 91 AQ + 3 selected legacy tests, including procedure inventory and generic validation/mutation morphology.
- **Real original-source isolated authenticated E2E:** [#50779593763](https://github.com/ayabenz/nav2015-agent/actions/runs/50779593763) SUCCESS, code from PR branch, immutable generation `003ac7071284edf85b49d768ac273698328e15016fe88491e446489a56751476`; source candidate counts 6/13, original procedure line attestation 1/1, both `partial_source_evidence` rather than `unresolved`. This is **not** semantic correctness: relevance to user's business question, transitive VAR, runtime condition and completeness still unverified.
- **New E2E questions:** once-only transfer and manufacturing diagnostic questions added to isolated branch image smoke [#50780341336](https://github.com/ayabenz/nav2015-agent/actions/runs/50780341336) (queued at checkpoint). They are diagnostics only, not independent expected answers.
- **Security/operations:** the Docker image is built only on isolated GitHub runner, not pushed to public GHCR; no Railway staging/production mutation, OAuth change, or Hardened rebuild. PR #61 remains draft/unmerged.
- Stage AQ remains **PARTIAL / NOT ACCEPTED**. Need independent original-source expected answers for >=10 untouched questions across >=8 domains; semantic, causal and completeness >=90%; image generation and commit provenance, authenticated staging E2E, complete CFG/VAR/symbol resolution. CI green and citations are not semantic correctness.

## 2026-12-21 — source-attested conditional explanation + isolated authenticated source E2E

- Root cause fixed: native CFG condition/source metadata alone was used as if every event source line were independently verified; original procedure reader now performs exact numbered statement matching, target identity, file path canonicalization and source SHA. Static P6 claims with no matched original line become Unknown, not Verified/Conditional.
- Generic guarded source findings preserve preceding SETRANGE/SETFILTER operations by record identity, conditional path and original citations; data flow and runtime remain explicitly unresolved. P8 exposes a provisional source-grounded explanation without promoting it to an independently accepted business answer.
- Source-bound original NAV smoke reads actual datascrip.zip (two object categories, no object ID/answer maps). [Focused #50774018979](https://github.com/ayabenz/nav2015-agent/actions/runs/50774018979) SUCCESS 82 AQ + 3 selected legacy; post-documentation #50774278690 SUCCESS, same counts.
- Added scripts/workflows/aq_isolated_authenticated_smoke.py and .github/workflows/answer-quality-isolated-e2e.yml to build the exact branch Docker image **locally without publishing** and probe authentication, pinned knowledge generation and the AQ contract. First E2E #50774471055 failed before build because ignored data/search/datascrip/search.db was absent; the build now permits selective search index generation using the existing Dockerfile path (NOT Hardened). E2E [#50774676520](https://github.com/ayabenz/nav2015-agent/actions/runs/50774676520) was **in progress** at documentation checkpoint; do not claim result before checking.
- Staging Railway still uses previous immutable GHCR digest; no staging or production deployment, OAuth modification, original-source publication, automatic Hardened rebuild or merge. Untouched original-source semantic 9/10 not yet measured; overall **PARTIAL / NOT ACCEPTED**.

## 2026-12-21 — AQ source-backed causal findings / original-source smoke (PARTIAL)
- Root cause: native CFG events were matched only to object SHA metadata, not the independently read exact procedure source line. This allowed raw source structure to appear as verified without line attestation, and left genuine conditional effects Unknown when procedure source was present.
- Implemented `answer_quality_source_line_audit.py`: compare exact procedure identity, canonical source archive path, original source SHA-256 and numbered statement lines. Fail closed on missing/mismatched statement. Procedure reads consume existing source-read budget; no unbounded fallback or Hardened rebuild.
- Extended generic CFG walker to preserve branch-scoped SETRANGE/SETFILTER record context separately from mutation events. Added `answer_quality_conditional_findings.py`: generic conditional operation/filter findings with source citations and explicit unresolved record data-flow, reachability and runtime.
- `answer_quality_claim_verifier.py` now refuses Verified, Conditional or Possible without an exact original-source line-attested event. P8 exposes `conditional_source_findings` and a clearly provisional Indonesian source account separately from `answer=None` and independent semantic acceptance.
- Focused CI [#50774018979](https://github.com/ayabenz/nav2015-agent/actions/runs/50774018979) **SUCCESS 82 AQ + 3 legacy**, including original Datascrip NAV ZIP archive smoke across two object categories; no object ID or question/answer mappings in production implementation. This validates source-line structural proof mechanics, **not** complete business semantic correctness.
- Railway staging was verified as fixed GHCR image digest, not PR #61 branch. No new public image published (original NAV source is sensitive), no staging/production deployment, no OAuth change, no Hardened rebuild. Exact-generation authenticated staging and private independent untouched semantic 9/10 holdout still NOT measured.
- Acceptance **PARTIAL / NOT ACCEPTED**.

## 2026-12-21 — P5–P9 continuation (source correctness, VAR binding, acceptance gates)
- Branch-only draft PR #61; no Hardened rebuild, no production deploy or OAuth/config mutation.
- **P5 root cause:** native C/AL mutations frequently omit parentheses, e.g. Record.MODIFY; / Record.INSERT; / COMMIT;. General static source effect parser now recognizes them, while filtering string literals. Focused CI #50766597359 SUCCESS (70 AQ + 3 legacy).
- **P5 interprocedural:** generic VAR formal/actual positional candidate binding from declared procedure signature + CALL source expression, requiring indexed CALL identity with 64-digit provenance SHA. Expressions and ambiguous alias/record types remain unknown, never marked transitive VAR verified. Focused CI #50767098245 SUCCESS (74 AQ + 3 legacy).
- **P6 source grounding:** exact object, source file and matching indexed/source-reader SHA now passed to native CFG event analysis; matching guarded effects become Conditional structural claims. Mismatch/no source remains Unknown. This is NOT independent original-source line-byte audit or executed runtime proof.
- **P7 systemic correctness:** previously static completeness could pass with no verified claims or conditional/partial CFG evidence. New completeness gate rejects empty claims, conditional/possible/unknown claims, truncated CFG and unresolved targets.
- **P9 acceptance policy:** no single or tiny synthetic example can count as unseen Answer Quality. Real acceptance requires >=10 untouched questions across >=8 domains, independently reviewed semantic accuracy >=90%, causal correctness >=90% on causal questions, completeness >=90%, zero unsupported claims, private original-source SHA+line checks, pinned source generation and matching exact Git commit.
- **Staging:** Railway staging currently runs fixed `ghcr.io/ayabenz/nav2015-agent-mcp@sha256:...` image, not automatically PR #61; no authenticated branch-matched E2E can be claimed from connected MCP responses. No image/credential changes attempted.
- **Pending:** real original NAV source backed unseen holdout, matching staging build/image provenance, end-to-end business synthesis, complete loop CFG/VAR propagation. Status PARTIAL / NOT ACCEPTED.

# Answer Quality P0-P2 — 2026-12-21

Scope: branch `aq-universal-p0-p2-20261221`, draft PR #61.
Production deploy **OFF**; Hardened rebuild **NOT RUN**. Existing OAuth and native artifacts untouched.

## Implementation
- **P0**: `src/nav_ai/answer_quality_evaluation.py`. Independent JSONL gold/observations, development/regression/holdout partitions, duplicate-question leakage guard, pinned source commit, SHA-256-pinned holdout gold, independent claim-ID scoring, fail-closed unobserved cases and unsupported claims.
- **P1**: `src/nav_ai/answer_quality_planner.py`. Compositional intent detection (enumeration, discovery, reverse/forward, impact, lineage, conditional, comparison, process, source). Generic Indonesian/English grammar and morphological normalization; no NAV object/business question mapping. Proof obligations generated before evidence lookup.
- **P2**: Planner emits bounded, target-aware tool tasks and re-plans from explicitly verified requirement states. `business_process_orchestrator.py` executes independent target-free discovery via `discover_nav_entrypoint_candidates`, `analyze_nav_entrypoint_call_graph`, `search_nav_source_symbols`, `search_nav_object_source_previews` when requested; all tool responses are returned as observations with `semantic_verified=false`. Object-dependent tasks without resolved targets remain unmet, rather than calling with fabricated targets. Composite questions force `answer_gate.ready=false` when source-level proof remains unmet.

## Focused verification
- CI [50725623426](https://github.com/ayabenz/nav2015-agent/actions/runs/50725623426): SUCCESS initial contracts.
- CI [50725769200](https://github.com/ayabenz/nav2015-agent/actions/runs/50725769200): SUCCESS 12 tests, including live orchestrator dispatch using test stubs.
- CI [50725884208](https://github.com/ayabenz/nav2015-agent/actions/runs/50725884208): FAILURE first unseen intent 7/12 = 58.3%.
- CI [50726026209](https://github.com/ayabenz/nav2015-agent/actions/runs/50726026209): FAILURE next unseen intent 10/16 = 62.5%.
- CI [50726191308](https://github.com/ayabenz/nav2015-agent/actions/runs/50726191308): FAILURE next unseen intent 16/20 = 80%; earlier unseen set was already regression.
- CI [50726282805](https://github.com/ayabenz/nav2015-agent/actions/runs/50726282805): SUCCESS regression following generic lexical/morphological and polysemy fixes.
- CI [50726329084](https://github.com/ayabenz/nav2015-agent/actions/runs/50726329084): SUCCESS, 16 tests passed including **first-run untouched intent holdout v4 20/20**.

Each once-observed holdout becomes regression after its initial run. Its improved rerun is NOT counted as unseen generalization. The final 20/20 is **intent classification only**; it is NOT semantic NAV answer accuracy.

## Root-cause categories resolved or improved
1. Three-category single-intent router silently defaulted to process for unspecified questions.
2. Planner had no explicit multi-intent proof requirements or evidence-gap ledger.
3. Source retrieval success and citations could be misconstrued as complete proof.
4. Indonesian inflectional normalization had an escaping bug (fixed, tested); lexical polysemy required context separation (e.g., aggregate counts vs calculated field values, business field codes vs program source).
5. Generic unknown/entity enumeration did not execute semantic/symbol/source discovery on the orchestration path.

## Remaining gates — NOT ACCEPTED
- Independently authored expected NAV business answers backed by original source on unseen questions; semantic correctness, causal correctness and answer completeness are NOT scored.
- Complete planning for object-dependent tasks, automatic evidence-gap recovery, actual CFG/data-flow/interprocedural verification.
- Integration/regression across original source and authenticated staging knowledge generation. New native 785 catalog deployment to staging remains blocked separately; do NOT conflate old connected MCP output with this branch's runtime.
- Performance and source SHA/provenance binding for production promotion.

The connected MCP baseline on two new causal questions returned `partial_source_evidence`, `claims_semantically_verified=0`, and missing CFG/VAR/lineage verification. That baseline was NOT the P0-P2 branch deployed.

Next: independently source-verify expected answers, pin evaluation generation and commit, run untouched NAV semantic holdout in staging and inspect evidence tasks; keep acceptance PARTIAL until proof is independently established.

## 2026-12-21 — Continuation: source-first recovery and independent semantic gate

- New generic `answer_quality_source_discovery.py` ranks source candidates from actual symbol search and source-search tool envelopes, retains original source identity and SHA, and never upgrades lexical matches to proof. No specific NAV object IDs, named procedures, or business-answer routing added.
- Orchestrator now schedules implicit-object symbol discovery for nontrivial causal/composite questions; reads top ranked source candidates within `max_source_reads`; when BPR's top contextual sections lack source references it expands to other indexed sections. This is bounded and returns unverified source rather than asserting runtime.
- P0 evaluator now requires separately SHA-pinned independent source-review records tied to immutable exact observations before reporting `independent_semantic_accuracy`. A self-reported verified claim ID never suffices. This is independently **attested**, NOT runtime proof or SHA-verification of original private source bytes by CI.
- First connected MCP semantic baseline: two new Item Tracking configuration questions returned `partial_source_evidence` with zero independent semantic claim verification, and irrelevant candidates despite original source containing corresponding object/field trigger. This was the **pre-PR connected MCP**, not the new branch. Original source was read privately through authenticated NAV connector and was NOT copied into public GitHub repository.
- Root cause exposed by focused regression: first 8 BPR report sections had **zero source pointers**, making prior reader budget invisible; generic expansion to other indexed section identities was added and verified.
- Focused CI **#50727980364 SUCCESS**: 21 P0-P2 tests and 3 prior orchestration regression tests passed; 72 unrelated large legacy tests deselected. The temporary diagnostic step was removed afterward. No full NAV tests, no Hardened rebuild, no production deploy.
- **NOT ACCEPTED**: No matched branch-backed authenticated staging E2E, no independently source-validated *untouched* semantic answer accuracy, no universal CFG/data flow/interprocedural proof. Do not claim >=9/10 Answer Quality; previous 20/20 holdout is only intent accuracy.

## 2026-12-21 — P2 dependency-bound execution and indexed CALL frontier

- Implemented reusable `answer_quality_dependency_executor.py`: accepts verified-format object identities from actual `search_nav_source_symbols`/`search_nav_object_source_previews` outputs; binds bounded target-required tools, rejects guessed procedure identities, reports blocked target types, never promotes tool success to semantic proof.
- Orchestrator now executes bounded target-bound tasks and, if procedure-condition evidence is required but only an object is discovered, invokes a single indexed `find_nav_direct_callees` frontier followed by `analyze_nav_procedure_conditions` on an explicitly returned procedure node (if present). Retains false `runtime_verified`/`semantic_verified` fields, no hardcoded NAV object IDs, no question mapping.
- Corrected source-reader absolute-line vs object-relative-line mismatch: object-relative offsets are computed only when source index has independent object-origin metadata; otherwise read from object start. Rejected zero-budget CALL frontier emissions.
- Focused CI [50731052294](https://github.com/ayabenz/nav2015-agent/actions/runs/50731052294) SUCCESS: 26 AQ contracts + 3 compatibility. [50731161035](https://github.com/ayabenz/nav2015-agent/actions/runs/50731161035) SUCCESS: 29 AQ + 3 compatibility, including 3 first-run synthetic dependency-planning holdout cases. [50731359775](https://github.com/ayabenz/nav2015-agent/actions/runs/50731359775) SUCCESS: 32 AQ + 3 compatibility. [50731530790](https://github.com/ayabenz/nav2015-agent/actions/runs/50731530790) SUCCESS: 32 AQ + 3 compatibility after zero-budget fix.
- New private-source-reviewed semantic baseline used **two previously unused finance/item master questions** on the connected, pre-PR MCP. Both returned `partial_source_evidence` and zero independently semantically verified claims, with relevant original NAV source available by authenticated retrieval. These failures are not scored as the PR branch's answer quality and not used as question-specific implementation targets.
- CI and synthetic holdout validate orchestration mechanics, not answer semantics. No matched-generation staging, independent full original-source semantic holdout, or universal CFG/data-flow proof yet. Remains **PARTIAL / NOT ACCEPTED**; do not report 9/10 end-to-end answer quality or green workflow as stage completion. Original NAV source excerpts are not committed to the public repository; source fingerprint/provenance remains private.

## 2026-12-21 — P3–P5 focused implementation and holdout outcomes

**Root failure classes:** Initial full-question lookup can rank unrelated candidates; native original-source lines and symbol-index lines use different coordinate systems; CALL discovery alone does not justify causal claims; native CFG and assignment evidence were not being turned into question-specific proof obligations; unsupported CFG constructs risk silent omission.

**Implementation:**
1. `answer_quality_source_discovery.py`: bounded generic lexical/quoted/title-case query variants, source identity deduplication and original-source SHA provenance.
2. `answer_quality_evidence_fusion.py`: distinguish original source SHA-consistent evidence from symbol-only hits; emit missing provenance and tool gaps, retain partial results.
3. `answer_quality_cfg_reasoning.py`: interpret native IF/ELSE/CASE (supported schema) CFG, emit guard-qualified syntactic effects, path-qualified symbolic assignment/field candidate dependencies, preserve native path-sensitive diagnostics, flag unsupported loop/CASE nodes as partial and NEVER infer runtime or branch feasibility.
4. `answer_quality_interprocedural.py`: join only exact indexed CALL callee identities with their CFG source events; labels `possible_static` with caller reachability, VAR and execution unverified.
5. `business_process_orchestrator.py`: wire P3–P5 to generic bounded source discovery, targeted condition calls and proof-gap replanning. Mandatory original-source span proof added to every intent.

**Focused verification:**
- [#50737355958](https://github.com/ayabenz/nav2015-agent/actions/runs/50737355958): 37 AQ + 3 legacy PASS (first P3–P5 fixtures).
- [#50737556971](https://github.com/ayabenz/nav2015-agent/actions/runs/50737556971): 40 AQ + 3 legacy PASS, first-run untouched synthetic P3–P5 retrieval/CFG holdout 3/3. Once executed this set is regression, NOT fresh holdout.
- [#50737590592](https://github.com/ayabenz/nav2015-agent/actions/runs/50737590592): 41 AQ + 3 legacy PASS, source-bound CFG integration.
- [#50737823719](https://github.com/ayabenz/nav2015-agent/actions/runs/50737823719): 43 AQ + 3 legacy PASS, symbolic lineage and indexed CALL–CFG join.
- [#50737950652](https://github.com/ayabenz/nav2015-agent/actions/runs/50737950652): FAIL because reverse intent did not require source spans. Root cause P1 proof contract; corrected universally, not with domain/question mapping.
- [#50738060115](https://github.com/ayabenz/nav2015-agent/actions/runs/50738060115): **44 AQ + 3 legacy PASS**, all focused checks.

**Limits and acceptance:** This is static evidence interpretation and planning, not an independently validated semantic NAV answer engine. Original NAV source was consulted through the authenticated MCP in preceding baseline probes but private original-source gold and exact branch-matched staging E2E are not yet available. No confidence of 9/10 or complete recursive VAR/data-flow/CFG should be implied. **PARTIAL / NOT ACCEPTED**. Hardened, OAuth and production unchanged.

## 2026-12-21 — P5 Completion attempt, P6–P9 focused implementation

- Repaired actual native MCP `analyze_nav_procedure_conditions` envelope (`result.evidence.control_flow`), added CASE `arms/labels/default` parsing, and incomplete-loop markers. Added bounded backward symbolic assignment slices with source order, branch compatibility and unknown VAR/scope tracking. This is not complete CFG/transitive VAR proof.
- Added `answer_quality_claim_verifier.py`: exact source event matching, Verified for unconditional static statements only, Conditional for guarded effects, Possible for runtime effects, Unknown otherwise. `Contradicted` requires independent contradictory evidence, not inferred from a missing match.
- Added `answer_quality_contract.py`: P7 static proof completeness, enumeration coverage gate and P8 model-agnostic `aq-proof-v1` with null business answer while semantic verification is insufficient.
- Added `answer_quality_private_source_audit.py`, tightened `answer_quality_evaluation.py`: reviewer-provided citations/SHA alone cannot certify acceptance. Original byte SHA-256, line spans and expected statement must match private immutable source. Proprietary original source and expected business answers are not published here.
- CI #50740823431 SUCCESS 63 AQ + 3 legacy; #50740926996 SUCCESS nested native CFG. CI #50741249485 failed 1/69 due incorrect loop regex escaping; fixed generically in ef50385. CI [#50741331061](https://github.com/ayabenz/nav2015-agent/actions/runs/50741331061) SUCCESS: 69 focused AQ + 3 selected legacy.
- First-run synthetic P6–P9 proof/attestation holdout: 11 generic cases passed. This does **NOT** measure NAV semantic answer correctness.
- No branch-matched authenticated staging test; no untouched original-source NAV answer accuracy measured; full CFG, transitive VAR, scope resolution and P8 business synthesis not accepted. Overall **PARTIAL / NOT ACCEPTED**. No Hardened rebuild, production deployment or OAuth change.

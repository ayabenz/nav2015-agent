## 2026-12-22 — P0/P1 focused CI and authenticated original-source E2E (CONTRACT VERIFIED, SEMANTIC HOLDOUT PENDING)

- Baseline checkpoint before changes: `2a0354dcc90309700c9e4e43697c4b398ec052a2`. Only development branch `aq-universal-p0-p2-20261221` modified; `datascrip`, OAuth, production and automatic source-push workflows untouched.
- Manual workflow trigger policy followed: edited ONLY dedicated files `.github/manual-triggers/aq-p0-focused.trigger` and `.github/manual-triggers/aq-source-e2e.trigger`. Scoped workflow `answer-quality-p0-p2-focused.yml` now explicitly calls five contract test files plus the single relevant `tests/test_mcp_server.py::test_mcp_stdio_discovers_and_invokes_nav_tools` function; no whole test folder or full suite.
- First focused run [#50942114161](https://github.com/ayabenz/nav2015-agent/actions/runs/50942114161): 34 passed, one unrelated prior-source dependent BPR test failed (`test_real_datascrip_hidden_orchestration_backend_retains_evidence_contract`, empty old source_objects.citations). This failure is retained as separate unverified legacy BPR behavior; no question-specific or production patch applied. Narrowed explicit scope rather than treating unrelated BPR as P0 contract.
- Rerun [#50942262177](https://github.com/ayabenz/nav2015-agent/actions/runs/50942262177), trigger SHA `d49e27394c6683184e1b4528d089d736bca2c3ec`: **SUCCESS, 34 passed in 2.55s**. Source syntax/compilation and named P0/P1 contract suites passed.
- E2E updated to invoke optional `assess_nav_evidence_sufficiency` over real Table291 original C/AL via authenticated HTTP and pinned immutable generation, confirming valid source line SHA attestation, tampered SHA rejection, incomplete CALL graph requirement and `model_owned` stop decision. [#50942433392](https://github.com/ayabenz/nav2015-agent/actions/runs/50942433392), trigger SHA `a3c3030b43d77e7ad3e807102c7483a16f1291a5`: **SUCCESS**; returned `contract_passed`, `answer_quality_acceptance=NOT_ACCEPTED`, generation `4e2bdf31d75e76f9be81ae058f935e8371bb4dcbee3a17ae219a5141cd870d7b`; image cache miss, built local unpublished Docker image, no staging/production deploy.
- **Verified scope:** optional model-visible tool, source-line attestation, fail-closed hash check, per-subquestion gap reporting, documentation/registration parity, bearer-auth MCP integration. **Unverified:** independent causal/semantic correctness, exhaustive membership proof, model selection/recovery compliance, untouched cross-model holdout, runtime behavior. AQ stays **PARTIAL / NOT ACCEPTED**. Next: independently prepared unseen questions and expected answer audit across domains; deploy staging only with permitted authorization.

## 2026-12-22 — P0/P1 evidence sufficiency checkpoint continuation (PARTIAL / NOT ACCEPTED)

- Baseline checkpoint frozen by commit reference: `2a0354dcc90309700c9e4e43697c4b398ec052a2` on `aq-universal-p0-p2-20261221`. This session modifies ONLY that dev branch; no tag, `datascrip` change, automatic workflow, OAuth change, or production deployment.
- P0 introduced `src/nav_ai/evidence_sufficiency.py` and **optional** `assess_nav_evidence_sufficiency` public MCP tool. AI supplies proof obligations independently, and MCP re-reads original source for canonical object, absolute export line, exact source SHA-256 and literal statement substring. Returns per-requirement line attestation, explicit unresolved causal/coverage gaps, optional tool families and stop_decision=model_owned. The module cannot certify business-language semantic entailment, exhaustive enumeration, live configuration, or runtime execution, and explicitly marks these unverified.
- P1: expanded the model-visible tool descriptions and `describe_datascrip_source_inventory.guidance`: identify distinct subquestions, continue across caller/callee, CFG, data flow, lineage and source pagination/checkpoint recovery as relevant; avoid forced order and BPR-only routing. Added `docs/MCP_EVIDENCE_SUFFICIENCY.md` and synchronized `MCP_TOOLS.md`.
- Tool inventory static cross-check from GitHub source: 40 registered functions (32 public, 8 hidden), 40 Markdown sections, exact 40/40 docstring-description matches, exact consecutive numbering, evaluator capability set includes new tool. Existing fixed-count regression tests and manually invoked authenticated smoke were adjusted; no workflow triggers modified.
- Added `tests/test_evidence_sufficiency.py`: generic parametrized source attestation across NAV object categories, mismatched source hash/text/out-of-range line/unknown target, uncovered proof requirements and invalid contracts. Extended real stdio client integration fixture to call new tool and check source reference coverage without semantic approval. **Tests are committed but not executed in this session**, due lack of workflow_dispatch through available GitHub connector and no network-enabled checkout.
- Next required: focused pytest and SDK/schema validation on exact dev SHA via manually triggered CI, authenticated branch-built staging E2E tool call with pinned source, independent multi-model untouched holdouts with expected business answers. Semantic correctness and AQ acceptance remain **PARTIAL / NOT ACCEPTED**.

## 2026-12-22 — Self-describing cross-model MCP tools + candidate vocabulary (STATIC CONTRACT VERIFIED, E2E PENDING)

- Architecture unchanged: **AI is investigation controller**, free to select independent NAV tools. MCP does not hardcode questions/business answers or require composite orchestration.
- Updated **all 39** registered `src/nav_ai/mcp_server.py` tool docstrings, retaining signatures/output, with self-contained `Use when`, `Contrast`, `Inputs`, `Returns`, `Evidence boundary` sections. Matched source-index metadata vs original-source readers, caller/callee, candidate index vs NAV symbols, and native evidence vs raw C/AL. Candidate-named tools clarify this is an internal persisted NAV source-analysis unit, NOT NAV object type or transaction; entrypoint ranking candidates are hypotheses, distinct from persisted analysis candidates.
- `get_datascrip_context` now optionally exposes `terminology` and model-neutral guidance. Removed its earlier forced FIRST/BPR path. Refined legacy `agent_contract.TOOL_DEFINITIONS` descriptions and inputSchema guidance so `data_dir` is an **optional advanced backend source/index root**, default `data`; immutable snapshot restricts paths to active generation. Keep `data_dir` for backwards-compatible local/test callers; AI ordinarily omits it. No filesystem path disclosure or requirement for business questions.
- `MCP_TOOLS.md` synchronized with **all 39 live source docstrings**, parameter signatures, source-vs-metadata comparisons, full internal vocabulary, backend directory note and cold-start guidance. Source `mcp_server.py` remains reference.
- Added `scripts/workflows/evaluate_mcp_cold_start.py`, accepting independent external AI-session JSONL (model, cases, generation, expected evidence capability labels, observed tool calls, independently assessed semantic score, unsupported claims). Tool-family coverage **is not evidence recall**; no development question mappings or model-specific tool routing. Cross-model comparability requires same cases, expected capability objectives and generation. Added `docs/MCP_AI_COLD_START_EVALUATION.md`.
- Added `tests/test_mcp_ai_tool_discoverability.py` (39 descriptions, relative tool distinctions, all candidate glossary use, path policy, docs parity, evaluator taxonomy). Extended authenticated source smoke to inspect actual `tools/list` and returned terminology. Focused workflow includes exact-file test. Both focused and isolated E2E GitHub workflows changed to **workflow_dispatch only**, removing previous trigger-file push events. No new workflow and **none launched automatically**.
- In-session source-level/static validation from GitHub connector: **39/39** registrations have required sections; **39/39** descriptions exactly synchronized with Markdown; **20** tool signatures use optional `data_dir`; **10** candidate-name tools explain internal semantics; all **39** covered by external evaluator's capability taxonomy; both relevant workflow files have manual dispatch only; zero static contract inconsistencies. This is **NOT a pytest/SDK/authenticated or fresh-model holdout pass**.
- **Pending:** focused pytest via explicit workflow_dispatch at commit SHA, authenticated `tools/list` E2E with branch-built image, genuine independent fresh ChatGPT/Claude/Gemini runs with P1 traces, untouched holdout semantic ≥9/10. Do not claim these occurred. No deployment, no change to `datascrip` or OAuth. **Overall Answer Quality PARTIAL / NOT ACCEPTED**.

## 2026-12-21 — AQ Generalization continuing: CALL/CFG source proof, cross-domain E2E

- Implemented source-first conditional findings with exact original NAV procedure line citations; `aq-proof-v1` preserved across MCP HTTP, separately from legacy. Fixed source-tool misuse (canonical-only `search_object_source`), cross-language indexed-symbol discovery, and legacy BPR-only status gating.
- Authenticated branch-built Docker E2E (private image never published) verified code/knowledge generation/OAuth: #50775256357 initially showed 0 source candidates; #50776565265 recovered 6/13; #50777118031 reserved original procedure source reads; #50777771159 surfaced audited procedure inventory but invalid canonical target; #50778327027 pinpointed target spacing; #50779200990 verified normalized CFG; #50779593763 SUCCESS with partial source evidence and attested source lines. Original source is never committed as gold.
- Generic recovery from empty indexed CALL edge now uses original `audit_object` procedure declarations; canonical `Codeunit 408.Procedure`-style identifiers are mandatory for tool input. CFG-first source auditing prioritizes bounded observed operations; never equates CALL with runtime execution. Procedure rank uses task role (validation/mutation) and generic verb morphology, not business object IDs or question mapping.
- New isolated authenticated cross-domain diagnostics [#50780341336](https://github.com/ayabenz/nav2015-agent/actions/runs/50780341336) SUCCESS: 4 questions (prior Inventory/Purchase diagnostics plus first-run Transfer/Manufacturing), static source candidate counts 6/13/19/23, attested procedure lines 1/1/4/0. Manufacturing had no CFG; this identified a general missing proof obligation for impact, forward and data-lineage. Planner now demands path_conditions for all three. These probes are **NOT** independently scored semantic holdouts.
- [Focused CI #50780890322](https://github.com/ayabenz/nav2015-agent/actions/runs/50780890322) **SUCCESS: 94 AQ contracts + 3 selected legacy**. New isolated authenticated E2E [#50780890371](https://github.com/ayabenz/nav2015-agent/actions/runs/50780890371) was running at this checkpoint.
- Answer Quality remains **PARTIAL / NOT ACCEPTED**: no independent >=10 untouched original-source questions across >=8 NAV domains with >=90% semantic/causal/completeness, no complete CFG/VAR, and no matched Railway staging deployment. Authenticated local Docker E2E verifies integration, not business correctness. Production OAuth and Hardened unchanged.

## 2026-12-21 — AQ Generalization: authenticated MCP E2E root-cause recovery

- **Observed systemic bugs, no question/object-specific fixes:** (1) MCP HTTP server replaced P6–P9 `aq-proof-v1` with a legacy answer contract; (2) planner sent free-form questions to canonical-only `search_object_source`, triggering tool errors; (3) symbol ranker discarded valid English NAV compounds for Indonesian queries, producing zero candidates; (4) legacy BPR absent caused `unresolved` despite original-source proof; (5) indexed CALL results were treated as an object's entire procedure inventory; (6) procedure target omitted required space after object type; (7) source budget was exhausted before original procedure lines could be verified.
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

## 2026-12-21 — AQ P5 completion attempt + P6–P9 focused implementation (NOT ACCEPTED)
- Reused draft PR #61 branch `aq-universal-p0-p2-20261221` without Hardened rebuild, OAuth change, source-publication, datascrip merge, or production deploy.
- P5: fixed actual MCP `explain_condition` output nesting (`result.evidence.control_flow`), added native CASE arms/labels/default parsing, explicit unmodeled loop detection (also when represented as a statement), bounded branch-aware backward symbolic assignment slicing. Transitive interprocedural VAR, full loops and runtime path feasibility remain unresolved.
- P6: exact source-file/SHA/line/operation/guard matching for narrowly scoped static claims; states Verified (static only), Conditional, Possible, Unknown. Contradiction requires independent evidence; no runtime claim promotion.
- P7: completeness gate for outstanding proof requirements, unsupported claims, and exhaustive enumeration. P8: `aq-proof-v1` model-neutral contract, no fabricated answer; semantically unverified until original evidence and independent review.
- P9: improved independent evaluation by requiring **actual private original source bytes**, SHA-256, exact numbered source spans and expected statement; reviewer assertions alone CANNOT make an evaluation accepted. Private source is not committed. One new synthetic holdout contains 11 operation/provenance contract cases; not actual NAV answer accuracy.
- CI #50740823431 SUCCESS (63 AQ + 3 legacy), #50740926996 SUCCESS nested real MCP envelope. CI #50741249485 failed 1/69 on escaped loop regex; repaired generic bug at ef50385, final **#50741331061 SUCCESS: 69 AQ + 3 legacy**. No full test suite.
- Stage remains **PARTIAL / NOT ACCEPTED**: native data-flow/VAR/CFG coverage incomplete and no independently reviewed NAV semantic holdout on matched branch staging; no measured 9/10 real answer quality. Next: original-source-backed private gold and authenticated matched-branch staging, then untouched cross-domain semantic evaluation with general failure recovery.

## 2026-12-21 — P3-P5 scoped Answer Quality implementation (PARTIAL / NOT ACCEPTED)
- Reused draft PR #61 branch `aq-universal-p0-p2-20261221` without a Hardened rebuild, production deployment, OAuth modification, or publishing proprietary source.
- **P3 hybrid retrieval:** bounded source-query reformulations when initial identity rank is weak; deduplicated cross-query candidates; original source read and SHA-256 identity agreement; mismatches explicit, source presence never semantic proof.
- **P4 evidence expansion:** existing symbol/object discovery -> target-aware procedure, caller/callee and condition evidence -> bounded indexed CALL frontier; reports blocked target types and proof gaps; feeds SHA-proven source identity and conditional static CFG observations back into planner.
- **P5 static semantic observations:** consumes existing native explain_condition CFG (not a second NAV parser); preserves branch predicates and source lines on ERROR/TESTFIELD/EXIT/mutations; records symbolic assignment origins as unverified symbol candidates; joins indexed callee identities to CFG effects with `possible_static` and unknown reachability/VAR; unsupported loop/CASE schemas flagged partial rather than silently complete.
- First-run new cross-domain synthetic P3–P5 holdout 3/3 on CI #50737556971 SUCCESS (mechanical contract only). Follow-up integration/regressions #50737590592 SUCCESS, #50737823719 SUCCESS, final #50738060115 SUCCESS: **44 focused AQ + 3 selected legacy**. Earlier CI #50737950652 failed because reverse reasoning omitted universal source proof obligation; fixed generically at 18019e2, not by question mapping. No 9/10 NAV semantic score.
- **Remaining:** no independently original-source verified untouched NAV answer correctness on this branch, no matched-generation authenticated staging E2E, no complete CFG/branch feasibility/field-scope resolution/transitive VAR proof. Do not equate synthetic CI or static source citations with correctness.
- Continue with private gold and staging, then new untouched cross-domain semantic evaluation; Stage AQ remains **PARTIAL / NOT ACCEPTED**. See `docs/answer-quality-p0-p2-20261221.md`.

## 2026-12-21 — Answer Quality P0-P2 completion path (branch-only, source-first)
1. **Completed scoped implementation:** independent split evaluator with SHA-pinned external reviews; multi-intent proof obligations; discovered symbol/object retrieval; bounded target-dependent CALL/caller/callee/condition/impact task execution and one-level indexed procedure frontier.
2. **Verified focused CI:** #50731530790 SUCCESS 32 AQ contracts + 3 legacy, #50731651646 SUCCESS post-documentation; earlier synthetic unseen dependency planning 3/3. All semantic evidence output remains unverified until independently proved.
3. **Next source-backed evaluation:** prepare independent expected answers from original private NAV source, bind exact source/analysis generation SHA, and run first-run untouched cross-domain questions on matching PR staging service; do not publish proprietary source to this public repo.
4. **Next reasoning implementation:** advance generic CFG, assignment/field lineage, transitive CALL/VAR propagation, proof completeness and bounded recovery. Never equate CALL graph indexing or citations to executed business behavior.
5. **Acceptance gate:** real untouched semantic accuracy >=90%, independent expected answers, zero critical unsupported claims, focused and original-source integration, authenticated staging E2E, maintained provenance and OAuth. Until then **PARTIAL / NOT ACCEPTED**, staging/production migration not authorized; Hardened auto rebuild OFF.

## 2026-12-18 — Final focused validation of Hardened Worker-metrics path
- Last implementation commit before focused trigger: b86391390920188d00a245156a0d415de2910dce; optimized workflow/producer library at 9e6bbda9d3f9fac04b953eda085a5cef9bf313df and e0a2ebc7d240a832152801ae235106608a8440f6.
- CI #50282363438 SUCCESS at 1bcd69145653e1f322bf555ee1b2559e71d4fd22: 52 focused tests PASSED, syntax/import checks passed, including synthetic canonical SQLite -> Worker metrics -> SHA-authenticated candidate-manifest -> Aggregate metrics parity without downloading SQLite.
- CI #50282203221 FAILED only from Python-vs-JSON tuple/list representation in the new test assertion (51 passed, one failed), resolved in b86391390920188d00a245156a0d415de2910dce; no production algorithm change was required. Previous CI #50282059411 SUCCESS before the extended assertion.
- Scope accepted for focused source/CI integration; full real 785 candidate Worker→Aggregate→Stage Knowledge→Finalize evidence on this implementation is NOT verified. This task deliberately ignores the previous full Hardened outcome per user direction. Stage 15 strict acceptance, authenticated remote promotion, rollback, and automatic production rebuild remain OPEN/OFF.
- Next: verify a real bounded new Worker manifest under controlled workflow and its Aggregate consumption; then only if explicitly required run full pipeline Stage 15 acceptance. Preserve exact receipts and per-candidate SQLite for recovery, do not rerun prior 785-byte comparison.

## 2026-12-18 — Hardened Prepare→Finalize no-SQLite-download optimization (focused validated, stage acceptance OPEN)
- User instructed to ignore the preceding full Hardened workflow outcome; do not use it as optimization baseline and do not dispatch another full rebuild for these focused changes.
- Implemented on datascrip through 9e6bbda9d3f9fac04b953eda085a5cef9bf313df: Prepare shares its artifact discovery inventory with consolidated-manifest restore (fewer historical GitHub API lookups) and entirely skips historical manifest discovery with an exact empty reuse index for explicit full rebuild (push marker [full-rebuild] or workflow_dispatch skip_completed=false). Fingerprint, Global Analysis, lifecycle plan, SHA and Extended Validation gates remain.
- Bootstrap restores immutable tracing/uploader runtime bundle from cache keyed to source, instrumentation/Worker sources and workflow definition, reusing cached Node/Python runtime and source-object cache; exact source ZIP blob reused in Bootstrap and Stage Knowledge when identical.
- Worker generates canonical SQLite from the original candidate ZIP as before, and now folds exact 11 Aggregate condition metrics per candidate directly from SQLite; attaches a fingerprint/ZIP/SQLite-SHA bound metrics receipt in the small Worker manifest. Immutable ZIP and SQLite artifact retained for recovery, MCP/BPR future use.
- Aggregate downloads only already-required result ZIPs plus tiny authenticated candidate-manifest artifacts from the same paginated discovery, verifies GitHub archive digest and candidate/source fingerprints + candidate ZIP SHA, then folds stored Worker metrics. SQLite artifact download step is removed from main Hardened; legacy/recovery artifacts without metrics use original bounded ijson ZIP streaming and do not re-create SQLite. Extra manifest downloading is explicitly opt-in for main Hardened, not legacy recovery.
- Stage Knowledge retains fingerprint-matched Incremental Analysis graph/index reuse and verified immutable snapshot path, with exact source blob re-materialization avoided. Push [full-rebuild] enables staged validation; Finalize dispatch to BPR requires successful Stage Knowledge and successful Aggregate (or verified zero-work).
- Focused CI run #50281548996 SUCCESS for existing summary/archive/Worker artifact regression suite, including Worker metrics manifest, mismatch and digest rejection. Later Bootstrap/source-reuse/workflow-gate changes have not yet been revalidated by focused CI. No current full Hardened 785-worker / Aggregate / staged-generation E2E acceptance and no authenticated remote deployment or rollback proof. Stage 15 strict acceptance OPEN; automatic_production_rebuild remains OFF.
- Next: trigger focused CI at latest head and inspect jobs/tests; fix any failure; optionally verify new Worker-manifest → Aggregate real candidate evidence without full rebuild. Do not promote production without authenticated Stage15 acceptance. Do not re-run old 785 byte-equivalence tests.

## 2026-12-18 — Hardened 785 SQLite full-parity and immutable recovery execution
- User authorized 785-candidate SQLite equivalence, Hardened default migration and production acceptance; do not bypass Stage15 gate. Guarded SQLite modules integrated to datascrip at 65644c7e2fa9900f25efab0439867b0ffbd3dfa5; focused #50271163305 SUCCESS. Default SQLite remains OFF until full A/B parity and strict acceptance are verified.
- Hardened #50268998858 32/32 workers SUCCESS; Aggregate FAILED before consuming ZIPs because reusable-availability count=785 was confused with actual scheduled reuse=0. Fixed producer/consumer outputs on datascrip e9f20fe4257329e74909edf26718fb017b499903, 2adbfbd8b6a3876fa5bfa3810cc87bca186fa2a3 and preserved the original optional reuse index for immutable lifecycle attestation at c153c52e81833febe891e2141c5be82111026aca. Knowledge Lifecycle #50272358368 and #50272375723 SUCCESS; latest c153 CI pending.
- No tracing rerun. Authenticated immutable recovery #50272479440 currently assembling 785 ijson baseline summary from original candidate ZIPs; publishing staging artifact only, not candidate registry or production. Original worker run source_sha 79c09836866bd2e68fd27e1cf2d9cb5d28ed04e4, Global fingerprint 17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b, Analysis e348cd5396eeaeb3449e8d2533adfe3f559a4d0bd67b41516f1a8263590f9e2d.
- Branch feature/hardened-sqlite-785-20261218: canonical converter generalized to all NAV candidate types; Codeunit 80, Page 7364, Report 492 exact verified #50272040650; sparse 13/0-field Codeunit 103 roundtrip and metric parity verified #50273276922 (do not fabricate 27/17 missing from original). Full 32-shard immutable 785 SQLite SHA/metric proof #50273357966 RUNNING, earlier invalid runs #50272204290 failed pre-contract, #50272586389 safely cancelled after known sparse-parser failures.
- Acceptance OPEN: require 785 authenticated ZIP SHA+canonical SQLite byte/metric parity; classify native sparse source schemas, full 785 summary JSON/Markdown/cache A/B, peak RSS, generation staging, authenticated remote deployment/rollback and independent strict Stage15 acceptance. automatic_production_rebuild=false; no production promotion.
- Next: inspect #50272479440 and #50273357966, diagnose every failing candidate rather than rerun tracing, then integrate gated default and perform full-source acceptance.


## 2026-12-18 — Hardened #50207355657 aggregate OOM diagnosis and recovery
- Source run #50207355657: prepare SUCCESS, bootstrap SUCCESS, 32/32 worker shards SUCCESS, aggregate FAILED while `build_candidate_inventory_summary.py` decoded `objects/<candidate>.json` with `orjson.JSONDecodeError: Not enough memory to allocate buffer for parsing`; preceding merge logged 785/785 candidate registry updated. Failed aggregate did NOT upload final aggregate snapshot or publish candidate manifest; do not claim Stage15 acceptance.
- Root cause: previous ThreadPoolExecutor(max_workers=4) independently uncompressed and materialized very large detailed JSON candidate traces simultaneously. Fix branch `fix-hardened-aggregate-memory-20261218` introduces deterministic sequential digest-bound summary fold and streaming JSON one procedure at a time via `ijson==3.4.0.post0` (aggregate-only pinned dependency, analyzer unchanged), with exactly equivalent condition metrics and checksum/status verification.
- Focused CI #50210441737 FAILED: uv command absent from restored runtime; #50210646764 FAILED: `python -m pip` resolved to pip-free .venv; repaired by using `$pythonLocation/bin/python -m pip install uv==0.9.21` only when required. Focused CI #50210759487 SUCCESS with 45 tests passed (stream-vs-reference counters and download/recovery contracts). The existing 32 worker outputs are immutable; they must not be retraced.
- Recovery workflow `hardened-aggregate-recovery.yml` gates on focused regression and authenticated original workflow jobs/artifacts; source HEAD 3e69... differs from tested source SHA d9a034..., so requires independently digest-verified original Global artifact with exact catalog SHA, global fingerprint 17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b and source SHA d9a034dbde770e9dcdd2033bccd1b02e65055c6b. Recovery downloader verifies all 785 result/manifest artifact pairs and digests; merger preserves source run ID #50207355657 instead of new coordinator ID. Recovery produces immutable staged snapshot only; production promotion/automatic rebuild stays OFF. Pending real recovery run, complete 785/785 summary and final artifact verification, then controlled publication.

## 2026-12-18 — Restore Datascrip depgraph scan to 4 workers
- Operator-requested rollback 6 -> 4 workers applied to `.github/workflows/nav-incremental-analysis.yml` at commit 947a365f5bd01b26a47d781466e30632ef2b73e1 (datascrip); exact remote file verified NAV_DEPGRAPH_SCAN_WORKERS='4'. Same-runner benchmark #50205641288 SUCCESS (4 CPUs, cold/full: analyze 4=21.079s, 6=21.296s, 8=21.222s, all 5 graph table hashes exact; 1 trial each). This is configuration-only; previously verified source semantics unchanged. No additional pipeline or Hardened manually started. Automatic production rebuild remains disabled.

## 2026-12-18 — Six-worker depgraph scan requested and tested
- Operator requested 6 workers in NAV Incremental depgraph. Focused CI #50205125448 SUCCESS: 21 regression tests passed, full real source verified against immutable original #50201128712. Exact canonical SQLite: 4696 objects, 20293 procedures, 77482 edges, 54491 table usage, 5031 custom-to-standard; all seven XLSX worksheet cell values identical. Cold run cache hits=0, recomputed 4696 company objects + 525 baseline objects using 6 workers.
- Timing comparison across distinct runners: 4-worker #50204496125 company 18.897s, baseline 3.568s, analyze 25.757s; 6-worker #50205125448 company 26.327s, baseline 4.965s, analyze 35.530s. Six workers were slower in this run; cannot infer causal regression without controlled hardware comparison. Use 6 as explicitly requested; no changes to output and no Hardened deployment. Production automatic rebuild stays disabled.

## 2026-12-18 — Company scan 4-worker optimization integrated and production gate verified
- Fast-forward to datascrip verified at 4e9d3a7a85de632d5313572aeea04845b77f0723; no force push. Focused real-source CI #50204496125 SUCCESS (21 tests, exact 4696 objects/20293 procedures/77482 edges/54491 table usage/5031 custom-to-standard and all 7 XLSX worksheets). Cold company scan 45.318s previous -> 18.897s, full graph analyze 57.000s previous -> 25.757s, 4 forked workers; cache hits 0 on real cold run. Exact source/analyzer/resolver SHA-bound per-object cache with warm/invalidation test integrated. Source change fingerprints need fresh upstream validation for subsequent Hardened.
- Stage15 Conservative Dispatch #50204793365 SUCCESS and logs confirm strict acceptance absent; automatic production dispatch BLOCKED. Policy validation_only; automatic_production_rebuild=false. No Hardened, deployment, or production promotion. No additional workflow should be launched automatically. Future step only if needed: warm real-source cache benchmark on approved focused CI, and fresh pinned pipeline when operator authorizes.

## 2026-12-18 — Company scan parallel + exact cache + parsing optimization verified
- Isolated branch optimize-depgraph-scan-parallel-cache-20261218. Implements ordered per-object multiprocessing fork (4 workers for CI Incremental), SHA256-keyed cache with full analyzer source hash and resolver index identity, per-record output SHA256 verification and atomic publication, and first-match trigger parsing (no extra full regex enumeration). Full mode explicitly disables per-object cache, preserving actual full rebuild. Incremental mode restores/saves fingerprint-namespaced cache; cache invalidation includes source body and symbol resolver context. Original scan behavior retained via workers=1/cache disabled. No changes to canonical DB or Excel formats.
- CI #50204383925 FAILED at test checkout before executing graph (tests omitted from sparse checkout). Restored test/scripts paths and reran one focused workflow #50204496125 SUCCESS: 21 regression tests passed, including cold/warm and changed-source invalidation. Full Datascrip raw ZIP and baseline artifact #50201128712 exact SHA matched; all 5 canonical SQLite tables and 7 Excel worksheets exact: objects 4696, procedures 20293, edges 77482, table_usage 54491, custom_to_standard 5031. Cold source real scan: company 45.318s (prior) -> 18.897s (4 workers), baseline 8.389 -> 3.568s, analyze 57.000 -> 25.757s; full graph load 2.534s, SQLite 0.513s, Excel 7.143s. Cache hits 0 on real cold run, so speedup does not depend on reuse. Runner differences and cache-on-real-run warm benchmark remain limitations.
- Only depgraph full-source parity is proven, not complete Stage15 acceptance. Prior Hardened #50201828217 cancelled. Automatic production rebuild/promotion remains OFF; no unrequested Hardened dispatched. A source analyzer change requires fresh fingerprint evidence before future candidate reuse. Next action: merge as a non-force fast forward after checking HEAD, then audit production gate and checkpoint.

## 2026-12-18 — P1–P7 optimized analyzer integrated to datascrip
- Fast-forward no-force push verified: datascrip now includes optimization feature branch commit 44f8fcbe1b6f9d3f9e8dabcfaede968d4bb418de. Focused #50202725169 SUCCESS (33 tests + bounded exact SQL/Excel/parser/audit). Full real Datascrip graph parity #50202999837 SUCCESS (4696 objects, 20293 procedures, 77482 edges, 54491 table usages, 5031 custom-to-standard rows; seven Excel worksheets all cell-exact). Analyze 79.961s baseline to 57.000s optimized, 28.7% lower; optimizer company scan 45.318s is remaining bottleneck. Baseline source ZIP sha256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86.
- Automatic Stage15 conservative gate #50203425087 SUCCESS but explicitly logged 'Strict migration acceptance is absent; automatic production dispatch blocked'. Policy acceptance_mode validation_only and automatic_production_rebuild false. No new full pipeline manually dispatched. Prior Hardened #50201828217 CANCELLED after prepare/bootstrap success and worker cancellation; no 785-candidate acceptance.
- Remaining parity gaps: full-source Audit workbook, Semantic Diff workbook, parsed ingestion and symbol index exact equivalence not independently demonstrated beyond bounded oracle/existing tests. An optimizer source fingerprint change requires fresh pinned upstream evidence for later chain. Preserve production promotion OFF and existing historical artifacts. Next if requested: focused remaining artifact parity and benchmark or new pinned pipeline; do not automatically rerun Hardened.

## 2026-12-18 — P1–P7 real Datascrip depgraph parity SUCCESS
- Focused #50202725169 SUCCESS (33 tests, bounded canonical hashes exact). Real-source #50202999837 SUCCESS using baseline full-rebuild #50201128712; source ZIP sha256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86 exact. SQLite rows identical across all five canonical tables: objects 4696, procedures 20293, edges 77482, table_usage 54491, custom_to_standard 5031. Seven Dependency Report worksheet cell values all exact (Summary, Objects, Caller-Callee, Procedure Calls, Table Usage, Custom to Standard, Standard Hotspots).
- Baseline depgraph analyze 79.961s -> optimized 57.000s (-22.961s / -28.7%); baseline overall depgraph command ~105.9s -> optimized component timings load 2.536s + analyze 57s + SQLite 0.606s + Excel 7.005s (~67.1s). Runner differences make timings indicative, not controlled same-run speedup proof. New measured phases: index 2.397s, company scans 45.318s, baseline scans 8.389s, baseline procedure IDs 0.524s, row assembly 0.357s.
- P1–P7 implemented; full-source equality PROVEN for Dependency Graph and workbook only. Full-scale Audit, Semantic Diff, ingestion and symbol index parity/performance not independently proven (bounded regression only). Do not claim Stage15 acceptance. After integration into datascrip fingerprints may change; require newly pinned upstream evidence before any Hardened production candidate reuse/promotion. Hardened #50201828217 previously cancelled; automatic production promotion unchanged.

## 2026-12-18 — P1–P7 focused acceptance checkpoint
- Focused CI #50202725169 SUCCESS, 33 existing targeted tests passed, baseline-vs-optimized bounded SQLite logical rows, Excel workbook cell values, parser objects and audit summary hashes exact. This is bounded evidence, not 4696-object proof.
- Real full Datascrip depgraph parity CI #50202999837 has been triggered on feature branch, using immutable full-rebuild artifact from Incremental #50201128712 and exact original source archive SHA-256. It regenerates graph from all source and compares all canonical SQLite tables and every report workbook cell; timing is collected. Result pending at this checkpoint.
- Production datascrip HEAD untouched by optimizations. Hardened #50201828217 was CANCELLED and is not accepted. No production rebuild or promotion enabled. Next: inspect #50202999837, repair if needed without rerunning unrelated workflows, then integrate only with source/fingerprint compatibility and safety checks.

## 2026-12-18 — Incremental Analysis P1–P7 optimization on isolated branch
- Branch `optimize-incremental-p1-p7-20261218` forked from datascrip while pipeline on pinned commit 065e140 was active. Baseline Incremental #50201128712 SUCCESS; depgraph analyze 79.961s, load 3.117s, SQLite 0.499s, Excel 10.976s; audit ~31.2s, semantic diff ~23.5s, symbol index ~18.7s, ingestion ~21.9s, 121 tests passed. Full mode forces rebuild; 3643 identical baseline graph scans reused internally.
- P1 instrument depgraph index/company scan/baseline scan/origin+row assembly, semantic diff parse/workbook, audit compare/grouping. P2 memoize bounded object identity, resolution, origin. P3 retain exact per-object procedure blocks from merged Index and linear line counting. P4 preserve audit diff text while counting token lengths without re-splitting; bounded exact element cache. P5 avoid unrelated Excel sheets and linear semantic procedure line counting. P6 bulk-build symbol index before creating equivalent SQL indexes, open ZIP once for multiple ingestion snapshots. P7 explicitly declare forced-full vs exact verified incremental reuse in CI summary; all prior fail-closed SHA/fingerprint/SQLite checks retained.
- Focused opt-in CI workflow added using existing tests and bounded baseline-to-optimized SQLite row/Excel cell/parser parity oracle. Not yet triggered/accepted. Do not integrate to datascrip without passing evidence. Hardened #50201828217 was observed CANCELLED independently; do not claim candidate acceptance or restart it. Production promotion remains disabled.

## 2026-12-18 — Global Analysis ONLY all 785 candidates: VERIFIED
- Operator request executed using successful Extended #50199872369 and pinned validated source SHA 2fa57950726d9294677de502bc8f835ff78f3f81. Lightweight dispatcher #50200564540 SUCCESS, Global Analysis #50200590195 SUCCESS, candidate catalog count 785, six-worker limit, global fingerprint a6a57fd237fe025de97414dcfe1fb040f2d77260a8a275157c917e0e8adb0782. Fingerprint/provenance and matching Extended attestation checks all passed. Compatible immutable Global computation cache was restored and validated; this run did not need full recomputation. Global artifact ID 17183892562, archive digest sha256:f6f424b37dbb454661734d972cc4cc22da4833bc3dbaa643cbeafb51fd9e5ee2 (GitHub artifact digest); size 12326370 bytes.
- Global job step 'Dispatch Candidate Inventory after Global Analysis' SKIPPED by explicit dispatch_candidate_inventory=false. No Hardened/candidate tracing triggered. Persisted batch_state.json points to global run 50200590195, total_candidate_count 785, next_offset 0, last_offset -1, complete false. Do NOT mistake Global success for per-candidate tracing or full Stage15 acceptance. Shared Python/provenance and production gating preserved. Source analysis SHA pinned old; control-plane-only changes after validation explicitly verified. Next action only if requested: dispatch isolated Hardened after new authorization, otherwise no further pipeline.

## 2026-12-18 — Verified NAV Test through Extended only
- Operator-requested pinned commit 2fa57950726d9294677de502bc8f835ff78f3f81 with `[nav-through-extended-only]`. NAV Tests #50199638633 SUCCESS (125 passed), Source Object Cache #50199715522 SUCCESS, Incremental Analysis #50199777994 SUCCESS (121 focused regression passed), Extended Validation #50199872369 SUCCESS (70 tests passed). Extended evidence ZIP `unzip -t` passed, SHA256 `88e43d3a7e6a7a315a2da9036400f179cef2f2e6009a74471e0517b34f4103d7`, uploaded Actions artifact ID 17181964672 (`nav-extended-entrypoint-runtime-validation`).
- Extended dispatch log explicitly states Global Analysis skipped because tested commit subject contains `[nav-through-extended-only]`. No Hardened triggered. Default chain remains enabled for requests without marker; production promotion unchanged. All 4 workflows have completed successfully; acceptance limited to requested NAV→Extended portion, not Stage15 full pipeline acceptance.

## 2026-12-18 — Scope-selected NAV Test checkout accepted
- Focused NAV Agent Tests #50198964170 at 22de8b79031ab6c6a03b7f38022f55dcc947bb6d SUCCESS: 125 passed, 0 failed, warm runtime cache exact reuse=true, 5 Stage15 test files restored from pinned HEAD, initial checkout 1084 files / 160037404 bytes; no downstream pipeline. Measured log span approximately 26 seconds (runner startup through cleanup), pytest 11.10s, comparable to baseline warm #50197470653 ~26s/8.62s pytest; no proven end-to-end speedup. Earlier checkout had 1210 files; selected test checkout reduced initial file count 126 (10.4%).
- Scope-aware materialization uses git cat-file verification and git restore --ignore-skip-worktree-bits for exactly selected tests; full mode materializes all tests. Baseline data/reports and provenance checks retained. P1 tests-only reduction accepted for focused Stage15; P2/P3/P4/P5 remain implemented and covered by focused run, but performance targets (<18s) not achieved or benchmarked across repeated samples. Preserve production gating. No additional workflow dispatched.

## 2026-12-18 — Scope-selected NAV test materialization
- Preserve original validated checkout of src/scripts/data/reports/stage14/stage15/completed and exact Git SHA. Do not materialize entire tests directory during initial checkout; selector validates scoped tests from pinned Git tree using NAV_SPARSE_TEST_SELECTION=1. After scope selection restore only selected tests through git restore --ignore-skip-worktree-bits with exact HEAD blob checks; full regression uses git sparse-checkout add tests. Other scope modes get their explicit required test list. Do not omit baseline data or reports; retain all test cases, failure propagation, receipt validation, pipeline hold and performance measurements.
- Pending one NAV-only focused CI, 125/125 acceptance and comparison to warm baseline #50197470653. Shared runtime cache may be cold because selector changes but runtime cache inputs unchanged.

## 2026-12-18 — NAV Test focused run #50198522182
- Run 50198522182 on 5512b60 failed: 124 passed, 1 failed. Missing Stage14 baseline verification receipt under reports/datascrip/runtime_validation/stage14/verification-receipt.json after P1 scoped checkout. Verified runtime cache hit/reuse=true. No downstream triggered.
- Restored canonical original Stage15 sparse-checkout scope (including data, reports stage14/stage15, completed/business-process-reconstruction) at 9042a6f. P1 checkout speedup not accepted: real immutable baseline requires comprehensive evidence; avoid repeating omission-driven failures. P2/P3/P4/P5 changes remain implementation pending clean 125/125 CI and duration benchmark. No new workflow in this session. Next: one focused NAV-only trigger after statically verifying baseline paths; compare against 50197470653.

## 2026-12-18 — P1–P5 verification checkpoint after 2 focused CI runs
- Focused #50197995657 failed (124 passed/1 missing data/depgraph/datascrip/depgraph.db). Corrected scoped depgraph path. #50198195952 failed (124 passed/1 missing data/input/original/original.zip), proving Stage15 immutable baseline requires broader data fixtures. Restore full `data` tree for Stage15 at commit 2935726; retain removal of unused stage14 and completed trees, Stage15 isolated pytest shards, measured checkout footprint and verified shared runtime. #50198195952 verified `reuse=true` on exact 53 MB warm cache; both failed runs are NOT acceptance.
- Do not run a third CI in this session. Next exact action: trigger one NAV Test only using `.github/nav-pipeline-request.txt` and `[nav-test-only]`, verify 125/125 tests, runtime receipt and full job timings, compare warm baseline #50197470653. If it fails for another missing source, fail closed and restore canonical checkout. Preserve downstream disabled and no production promotion.

## 2026-12-18 — NAV Agent Tests startup P1–P5
- Baseline cold #50197032584 (125 passed, ~36.6s log span, cache miss) and warm #50197470653 (125 passed, ~26.0s log span, 53MB cache hit, reuse=true). Warm checkout ~9.9s, shared runtime ~5.2s, pytest 8.62s.
- P1 restricted checkout to input/datascrip and stage15/business-process fixtures; preserve exact SHA checkout and runtime requirements. P2 reduced receipt verification heavy imports to module existence checks while retaining orjson import, exact package inventory/receipt, executable shebang, editable nav_ai and interpreter checks. P3 reuse only exact uv 0.9.21 on runner, otherwise install pinned version. P4 run two isolated Stage 15 pytest shards, propagate both failures and capture test counts; other scopes unchanged. P5 capture checkout footprint, cache reuse and GitHub Actions step timing in job summary.
- Status: implementation pending focused NAV Test CI; changed runtime/action invalidates existing immutable runtime cache by design. First run may be cold. Subsequent exact-key warm check required before speedup acceptance. No downstream pipeline or production promotion requested.
## 2026-12-18 — Incremental warm path P1–P7
- P1 sparse checkout. P2/P3 content-bound ingestion receipt, exact source/analyzer/source-object fingerprints and hashes of parsed/snapshot files; refresh only run metadata on match, skip source restore and ingestion, otherwise original verified ingestion. P4 prior snapshot includes index manifest; validate existing indexes before fallback download. P5 skip snapshot save when exact prior snapshot reused. P6 upload compression level 1. P7 reject missing runtime receipt before expensive import validation; retain all warm checks. No production rebuild enablement. First run migrates cache; subsequent warm validation required. Baselines #50190857814 and #50195163180. No manual workflow dispatch.

## 2026-12-18 — Extended Validation overhead optimization
- Baseline #50190983928 passed, 70 tests, warm runtime reuse, validation cache hit. Approximate log step intervals checkout 7.8s, NAV Test attestation 15.6s, shared runtime 7.8s, packaging 6s; not official job duration.
- Use sparse checkout retaining source, tests, scripts, ci, input archives, validation reports and local actions. Pass exact upstream NAV Test run ID from Incremental, authenticate it or use bounded latest-success lookup when missing; keep current-branch compatibility checks. ZIP level 1 instead of 9, remove stale ZIP first, retain unzip integrity test and SHA256 evidence; outer artifact compression level 1. Shared runtime unchanged pending profiling: already reused; no weakened validation.
- Validation fingerprint binds workflow content, so new first run may miss report cache. No manual workflow dispatch; verify prior Hardened completion before next pinned pipeline. Production hold unchanged.

## 2026-12-18 — Verify cross-workflow shared runtime pipeline
- NAV-only run #50190097236 passed 125 tests, cache v2 hit and verified reuse=true, setup substeps ~2.99s vs cold #50189760775 ~10.23s. User-reported official workflow/job durations 31s/27s; log span 24.55s is not official workflow duration. Downstream dispatch skipped as requested.
- Operator now requests NAV pipeline. Trigger normal focused pipeline with [codeunit-80-only] marker, no production promotion or full candidate rebuild. Verify cross-workflow reuse and exact Bootstrap/worker receipt before acceptance. Prior Global #50189864480 failed safe provenance gate after code changes; new pinned chain required.

## 2026-12-18 — Shared runtime cold/warm analysis
- NAV #50188914985 and #50189116633 both passed 125 tests. Cold build+save succeeded; warm restore downloaded same 53MB cache but receipt differed and rebuilt. Source Cache #50189002842 also succeeded after same fallback. Cause of receipt mismatch not yet proven; previous distribution enumeration included ambient paths and duplicates. Normalize inventory to virtualenv purelib only with canonical distribution names, isolate user site/PYTHONPATH, record package list and log exact differences; bump cache namespace v2 to avoid immutable rejected cache. Preserve exact worker receipt gate. Existing Incremental #50189130530 active; no extra pipeline dispatch to avoid stale/duplicate runs. Next validate new cold and warm receipts.

## 2026-12-18 — Direct shared runtime restore for Hardened workers
- Remove candidate-python-env packaging, upload, worker download/link and extraction. Bootstrap restores/builds verified runtime; workers independently restore exact shared cache and must match Bootstrap runtime receipt. Cache miss rebuild is permitted only if receipt matches; no dependency drift accepted.
- BPR #50188129349 failed on uv venv unsupported --copies flag; remove flag. Knowledge Lifecycle #50188129337 succeeded. No change to OAuth, fingerprints or production hold. Pending cold/warm runtime validation, actual worker receipt match and timing. No manual full rebuild.

## 2026-12-18 — Shared Python runtime across Hardened pipeline
- Integrate setup-nav-ai-runtime composite action into NAV Tests, Source Object Cache, Incremental, Extended Validation, Global, Hardened prepare/bootstrap/workers/aggregate/staging and BPR. Standardize these jobs to Ubuntu 24.04. Runtime key binds Python patch/ABI/interpreter, OS release/architecture/libc, checkout location and dependency/action content. Install with pinned uv only on missing/invalid runtime; verify package inventory, imports, executable shebangs and editable source location. Worker retains same-run bootstrap artifact with verification and exact-cache fallback. No cache restore-prefix or semantic evidence bypass.
- Full dependency profile includes dev/MCP, PyYAML and pinned orjson; installed versions recorded in receipt, not yet a separately committed transitive lock. Cold install and warm reuse require CI verification. No manual pipeline dispatch or production activation; OAuth unchanged. Next: focused runtime cold/warm test and pipeline validation on pinned commit, compare actual setup duration and artifact equivalence. Existing active runs can reject newer workflow provenance.

## 2026-12-18 — Integrate Incremental optimization into datascrip
- Operator explicitly requested integration now. Fast-forward-compatible optimization snapshot 643daae based on dcba5f1; preserve Global optimization and OAuth. Extended #50187016469 succeeded, Global #50187274696 was running on prior pinned commit at inspection. New analyzer identity can invalidate old downstream dispatch/publication; no bypass or cancellation requested.
- No additional workflow request in this commit. Pending focused regression and exact graph/report equivalence on new snapshot; inspect active chain before restarting. Production hold unchanged.

## 2026-12-18 — Incremental Analysis optimization checkpoint
- Successful full baseline #50107110141: ~297s, depgraph 111.3s, audit 52.3s, semantic diff 42.6s. Latest incremental #50186516373 succeeded, ~190s, 4696 files reused, downstream index miss; depgraph 75.2s, audit 34.2s, diff 27.6s, 121 tests passed. Extended Validation #50187016469 in progress on datascrip pinned dcba5f1.
- Optimize exact identical baseline object scan reuse under same merged graph index, linear placeholder restoration with legacy fallback, identical raw object audit skip and semantic diff token reuse, partial checkout and uv dependencies. Add depgraph subphase timing. Preserve all provenance checks, full mode, canonical outputs, OAuth and production hold. No Rust.
- Save implementation on optimize-incremental-analysis-20261218 to avoid superseding active Global/Hardened snapshot. Pending focused CI and exact SQLite logical row / workbook cell equivalence; then fast-forward or reconcile datascrip after active chain completes. No new workflow dispatched.

## 2026-12-18 — Global Analysis Python optimization P1–P10
- Baseline successful Global #50108470291: job ~260s, six-worker scan 120.521s, mapping 51.9s, tracing 11.8s. Port invocation-local exact SQL memoization, shared read-only graph index, cached procedure regex and table usage, single receiver scan per scope, weighted six-worker partition, shared CALL rows, partial checkout and uv install, optional orjson diagnostics only (canonical bytes unchanged). Preserve source and validation provenance, OAuth and production hold.
- Request verified NAV chain for changed analyzer fingerprint, downstream Codeunit 80 only. Previous Hardened #50184954140 rejected old Global #50108470291 on source-object builder fingerprint mismatch; lifecycle and trigger checks passed. No full candidate rebuild or publication. Pending focused tests, real Global payload equivalence and timing against prior baseline. No speedup or acceptance claimed.

## 2026-12-18 — Hardened consolidated manifest and aggregate snapshot reuse
- Hardened prepare restores consolidated manifests only from successful Hardened runs on datascrip, verifies archive SHA-256 against GitHub artifact metadata, and invokes existing per-candidate validation against live artifact discovery; publish changed cache only. Cache name is isolated from Standalone Testing. Missing or invalid cache falls back to normal downloads.
- Hardened aggregate may restore prior successful same-branch Hardened snapshot before reusable ZIP download. Require archive and publication/report digests, exact global/analysis/source identity, compatible summary cache identity, matching currently verified candidate ZIP digests for non-pending rows, and no replacement of differing non-pending canonical records. Missing/incompatible snapshot falls back to ordinary aggregation. Keep canonical Git refresh and zero-work verification in prepare unchanged: a snapshot is not proof of publication. Targeted runs skip aggregate snapshot restoration. Keep stale publication guard, staging/BPR, OAuth and production hold unchanged.
- Pending focused CI and actual cold/warm reuse evidence; no performance or Stage15 acceptance claim. Next: verify workflow and compare artifact receipts.

## 2026-12-18 — Restore original Hardened lifecycle with Standalone transport optimizations
- Route Global Analysis, NAV Test compatible-global fast path and recovery chain back to original Hardened. Retain canonical publication, stale-input checks, original staging and BPR dispatch; no production promotion authorized. Preserve OAuth and Stage15 strict production hold.
- Port 2648826 bootstrap uv (explicit pinned install; copies), pinned npm cache and parallel installs, gzip-1 packaging, four concurrent bootstrap uploads, concurrent worker artifact downloads with required directory checks, scoped artifact cache skip and optional orjson summary parser. Keep bootstrap index artifact available to stage-knowledge; retain original production provenance/reuse gates.
- Runtime overlay memoization/parallel tracing and testing-only consolidated cache/aggregate restoration not enabled in production yet: need verified semantic/checkpoint equivalence and fingerprint identity, plus safe publication compatibility. Pending focused CI and Codeunit 80 actual benchmark; do not assert speedup or stage acceptance.

## 2026-12-18 — Route candidate pipeline to Standalone Testing
- Operator requested replacing the pipeline candidate destination with Candidate Inventory Standalone Testing. Global Analysis dispatch, NAV Test compatible-global fast path and recovery chain now target datascrip-candidate-inventory-testing.yml. Standalone accepts datascrip workflow_dispatch with pinned SHA; original optimize-candidate-pipeline push behavior unchanged. Global dispatch honors [codeunit-80-only] with zero reuse; ordinary catalog dispatch remains unchanged in scope.
- Standalone contents permission remains read-only; candidate outputs are Actions artifacts, not canonical Git registry promotion. Legacy Hardened definition retained for explicit use. Existing fingerprint, checksum and upstream evidence gates retained. OAuth unchanged; automatic production rebuild remains disabled.
- Pending: CI route contract and end-to-end artifact validation; no explicit workflow dispatch requested. Do not treat route edit as stage acceptance.

## 2026-12-18 — Reapply 2648826 optimization snapshot to datascrip
- Source `26488264b4aec4ef88694b16e5c1a63cdb7acc18`; target parent `6fed86e9aad79393fc4f8305cf0df2522d297c93` restored to 926af24. Source-side code, tests and standalone workflows reapplied against common ancestor 395b597; source commit is already in Git ancestry, so a normal merge would be a no-op. Preserve datascrip OAuth middleware, smoke workflow, PyJWT dependency, canonical reports, and production workflow configuration. No Rust migration from later source commits imported.
- Preserve historical datascrip execution documents; imported source documents remain available at source SHA. Standalone testing branch restriction unchanged. Automatic production rebuild must remain disabled; no deployment or stage acceptance authorized. No explicit workflow dispatch. Next: verify imported blobs, OAuth identity, CI and fingerprint compatibility before using new artifacts.

# EXECUTION_PLAN — Unified Knowledge Retrieval & Business Process Orchestration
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

## 2026-12-19 — Full Hardened benchmark optimization integration into isolated datascrip branch
- Scope: complete port of consolidated manifest v3, CU80/CU90 priority workers, optimized tracing/runtime, SHA-bound native MCP evidence, zero-work/delta/snapshot recovery, metadata parity and manual native catalog/parity tooling. Preserve original OAuth/Stage15 deployment gates; do not merge/promote automatically.
- Code port verified by focused CI [50483841693](https://github.com/ayabenz/nav2015-agent/actions/runs/50483841693) SUCCESS (15 tests plus exact source blob and original MCP/OAuth prefix invariants). Global Analysis fingerprint 17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b missing from retained successful datascrip artifact; real E2E blocked before workers. Next obtain authenticated exact GA artifact, perform warm/5-object/full equivalence and strict Stage15 remote acceptance. Automatic production rebuild remains off.

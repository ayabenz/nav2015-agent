# Answer Quality P0-P2 — 2026-12-21

Scope: branch `aq-universal-p0-p2-20261221`, draft PR #61.
Production deploy **OFF**; Hardened rebuild **NOT RUN**. Existing OAuth and native artifacts untouched.

## Implementation
- **P0**: `src/nav_ai/answer_quality_evaluation.py`. Independent JSONL gold/observations, development/regression/holdout partitions, duplicate-question leakage guard, pinned source commit, SHA-256-pinned holdout gold, independent claim-ID scoring, fail-closed unobserved cases and unsupported claims.
- **P1**: `src/nav_ai/answer_quality_planner.py`. Compositional intent detection (enumeration, discovery, reverse/forward, impact, lineage, conditional, comparison, process, source). Generic Indonesian/English grammar and morphological normalization; no NAV object/business question mapping. Proof obligations generated before evidence lookup.
- **P2**: Planner emits bounded, target-aware tool tasks and re-plans from explicitly verified requirement states. `business_process_orchestrator.py` executes independent target-free discovery via `discover_business_process`, `analyze_business_process`, `search_symbols`, `search_object_source` when requested; all tool responses are returned as observations with `semantic_verified=false`. Object-dependent tasks without resolved targets remain unmet, rather than calling with fabricated targets. Composite questions force `answer_gate.ready=false` when source-level proof remains unmet.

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

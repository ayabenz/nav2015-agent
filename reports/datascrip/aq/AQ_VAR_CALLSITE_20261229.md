# NAV procedure argument investigation — 2026-12-29

## 2026-12-29 — Safer NAV procedure parameter investigation (PARTIAL / NOT ACCEPTED)

- Root cause: `VAR` binding used plain text matching for the callee name, so a name in C/AL comments/string literals or multiple same-named calls could be mistaken for executable evidence. The binder could also use a declaration for the wrong procedure.
- Reusable fix: mask quoted NAV strings/identifiers and nested comments while preserving offsets, parse balanced arguments including array subscripts, require a unique executable callsite, and require the declaration name to match the resolved procedure target. Unbalanced or ambiguous source yields unresolved rather than invented parameter effects. No question, procedure ID, or business value hardcoded.
- Manual focused CI [#52520315245](https://github.com/ayabenz/nav2015-agent/actions/runs/52520315245) at `fc56b50ee2ea50cf19e6bfc220c1f36c064a12b4` **SUCCESS: 240 passed**; [#52519644512](https://github.com/ayabenz/nav2015-agent/actions/runs/52519644512) previous phase **SUCCESS: 237 passed**. Explicit `tests/test_answer_quality_var_bindings.py` included in scope.
- Isolated original-source E2E [#52520015360](https://github.com/ayabenz/nav2015-agent/actions/runs/52520015360) and staging deployment `34ed9467-1e89-464f-8815-36bbd88313a5` were pending at this checkpoint, both using previous code SHA `66945aac66867fd3b520ddb26f83a448441877a7`, so do not claim latest declaration-identity change is staging verified.
- Answer quality on unseen original NAV questions has not been measured independently; **PARTIAL / NOT ACCEPTED**. Branch `datascrip`, OAuth, Hardened, and production not modified.

## Remaining verification

1. Confirm completed E2E and staging outcome for source-call parsing.
2. Validate the latest exact-declaration change in the same isolated staging environment before counting deployment acceptance.
3. Continue reusable CFG and data-flow improvements and evaluate genuine unseen questions with independent correct answers; do not reuse spent examples for generalization claims.

## Verified external source check

- Isolated authenticated original-source E2E [#52520015360](https://github.com/ayabenz/nav2015-agent/actions/runs/52520015360): **SUCCESS**, checked earlier callsite revision at `6e1e2c66565973fbd82273076c7c57f6e8f3ad53`.
- Focused tests on final procedure-identity implementation [#52520315245](https://github.com/ayabenz/nav2015-agent/actions/runs/52520315245): **SUCCESS, 240 passed** at `fc56b50ee2ea50cf19e6bfc220c1f36c064a12b4`.
- Railway staging `34ed9467-1e89-464f-8815-36bbd88313a5` was **BUILDING** at final inspection; deployment is for earlier revision `66945aac...`, not the final identity check. Do not call the final revision staging-verified.
- Semantic answer acceptance remains **NOT ACCEPTED**.

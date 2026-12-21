# AQ P0 — Source-backed entity recovery (work in progress)

Scope: `aq-universal-p0-p2-20261221` only. Do not change `datascrip`. No GitHub Actions run, new workflow, Hardened rebuild, deployment or OAuth change.

## Systemic root causes

- Natural-language query was sent to symbol index as a whole; follow-ups prioritized trailing words and long incidental tokens instead of the named business entity.
- A provider-only candidate could enter the graph and source-read budget even without semantic alignment, producing exact citations for irrelevant objects.
- Procedure/CALL-centric reasoning did not distinguish a Table/Page entity from its declared lifecycle trigger.
- A successful source read or original SHA is not a business answer; the P0 identity must be a source-backed target proposal with explicit unresolved obligations.

## Generic P0 contract

1. Extract quoted, capitalized, CamelCase or explicit NAV object identity anchors without any hardcoded business object IDs or question answers.
2. Search indexed source by the entity anchor before generic tokens. Only grounded matches are eligible for target-bound investigation. Unrelated provider results remain weak hints, never source/CFG targets.
3. Rank original object identity over incidental symbol references. Prefer Table for lifecycle mutations and an explicitly requested object type when present.
4. Validate selected object and declared lifecycle trigger against original `audit_object` source SHA/file. Keep effect, branch reachability and business answer explicitly unverified.
5. Budget original audit reads separately and never imply source coverage or semantic completeness from a matched object or trigger.

## Tests and acceptance

- Local development prototype: 9/9 synthetic/recovery checks pass. These do not count toward independent untouched NAV-source acceptance.
- Added focused regression/development tests for entity alignment, irrelevant retrieval exclusion, lifecycle declaration and orchestrator dispatch. Existing CI was not invoked.
- `P0 = NOT ACCEPTED` until the integrated branch shows grounded entity/operation/trigger selection on an independently constructed untouched cross-domain NAV-source holdout (target >=90% accuracy with false positives/abstentions reported). Correct P0 targets alone do not establish complete P1/P2 reasoning or business-answer correctness.
- No production changes or branch promotion.

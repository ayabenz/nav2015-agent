# GitHub Actions Failure Ledger

Snapshot audited: 2026-11-30; 888 workflow runs returned across the repository history.

## Policy
A historical failure remains recorded. It is considered superseded only when a later successful run on a newer revision validates the same workflow purpose. Do not rerun every historical development failure against today's code.

## Failure classes

| Workflow | Historical failures | Latest failure | Root cause / recovery | Current interpretation |
|---|---:|---|---|---|
| NAV Agent Tests | 327 | 46454765250 | NameError: invocation traversal root variable was not initialized. Fixed in invocation_graph.py; later run 46454905628 passed 231 tests, 1 skipped. Earlier recent revision also had a SyntaxError in business_inventory.py; fixed in a later commit. | Latest test failure superseded by successful later run; current HEAD still requires new validation workflow/tests. |
| NAV Datascrip Business Process Inventory | 7 | 46454124171 | SyntaxError from escaped newline literals in business_inventory.py. Later source fix committed. | Stale run 46454439338 on commit 77663a4e remains in progress and must reach terminal status; latest-code rerun not yet verified. |
| NAV Datascrip Custom Process Wave 005 | 2 | 46392299714 | Rebase conflict while applying cohort-generation commit after ZIP was generated and verified. | Dedicated retry workflow later succeeded; inspect artifact/commit evidence. |
| NAV Datascrip Custom Process Wave 004 | 1 | 46385684348 | Trace step exited 2; subsequent rerun 46391397503 succeeded. | Superseded by success. |
| NAV Datascrip Custom Process Wave 002 | 1 | 46391040549 | Git push rejected after publication race. | Subsequent rerun 46391381126 succeeded. |
| Archive Datascrip Inventory Artifact | 1 | 46379338604 | Commit ZIP archive step exited 1 after successful artifact download and ZIP integrity check; a later archive run succeeded. | Superseded by success. |
| NAV transfer posting caller audit | 2 | 45743823858 | Caller discovery succeeded; commit/push failed due non-fast-forward race. | Later run 45744097558 succeeded. |
| NAV object extraction | 7 | 45743594183 | Extraction and caller exports succeeded; commit/push failed. | Later run 45743977133 succeeded. |

## Active or unsuperseded items
- 46454439338: inventory workflow on stale commit 77663a4e; inspect to terminal state.
- 46457553084: full-source extended entry-point validation; inspect result and artifact.
- New test workflow after ee34f7d9: verify final test suite.

## Retry accounting
- No blind retries were initiated for historical failures that have a later successful successor.
- Code failures were fixed before new verification.
- Push/rebase failures were addressed by later successful workflow runs.
- New failures are limited to 3 attempts per failure class, with a corrective approach between code attempts.


## 2026-12-04 — Hardened inventory zero-pending recovery

- Initial failure: NAV Datascrip Candidate-Level Business Process Inventory - Hardened run [47256832172](https://github.com/ayabenz/nav2015-agent/actions/runs/47256832172), commit `18a825bbb253`, failed in `plan_candidate_matrix.py`. The current candidate checkpoint already had 785/785 completed, but the planner treated an empty pending set with no reusable artifact ZIPs as an error.
- Repair 1: commit `d7f0e76ddddd` changed zero pending candidates into a valid empty matrix with `pending_count=0`; added `tests/test_plan_candidate_matrix.py`.
- Follow-on failure: rerun [47257611937](https://github.com/ayabenz/nav2015-agent/actions/runs/47257611937) passed prepare after repair 1, then exposed two downstream assumptions:
  1. `merge_candidate_results.py` rejected zero ZIPs even when zero candidates were pending. Commits `9bc5425e58bd` and `89112d63692a` added `EXPECTED_PENDING_COUNT` and allow an empty merge only when it is exactly zero. Added `tests/test_merge_candidate_results.py`. Existing completed records are preserved; nonzero pending with no ZIPs still fails.
  2. `build_candidate_inventory_summary.py` required one candidate ZIP per completed candidate. Old ZIP artifacts had expired/been cleaned while the 785 candidate reports and completed checkpoint remained. Commits `4e60c645e10a`, `959b7f387efd`, and `7e2e3078b167` added guarded reuse of the existing summary only when both fingerprints, 100% catalog coverage, every candidate status/trace status/report mapping, and every report file validate. The existing detailed metrics are preserved; the summary source SHA is synchronized to the current Global Analysis manifest. Added a regression test to `tests/test_candidate_inventory_summary.py`.
- Verification:
  - NAV Agent Tests [47258102973](https://github.com/ayabenz/nav2015-agent/actions/runs/47258102973): **274 passed, 1 skipped**.
  - Extended Entry-point Runtime Validation [47258200434](https://github.com/ayabenz/nav2015-agent/actions/runs/47258200434): success; validation evidence restored from the matching cache.
  - Hardened Inventory [47258327706](https://github.com/ayabenz/nav2015-agent/actions/runs/47258327706): **success**. Prepare: 785 catalog candidates, 0 pending; workers correctly skipped; aggregate and finalizer succeeded.
  - Final repository manifest and consolidated summary both verified at 785/785 completed, 0 remaining, Global Analysis fingerprint `32262408504bf1c420efa2144d146b1244c96b89581e5472bfb65db26bc3edaf`.
- Interpretation: this was a zero-work checkpoint reconciliation, not a new 785-candidate tracing pass. No candidate was retraced; the prior detailed summary was reused only after its coverage and report references were verified.

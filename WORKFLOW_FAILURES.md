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

# Datascrip Job Queue — Static Evidence Audit

**Source validation:** [GitHub Actions run 46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108)  
**Validated commit:** `d7bb2168411ab2e8f91d4c0b107206c329db722f`  
**Artifact:** `15430049064`

## Findings

The complete source scan found **21 Job Queue evidence records**:
- 20 objects reference Job Queue Entry / Codeunit 448 source behavior.
- Table 472 is also independently recognized as the standard Job Queue Entry table.
- No configured Job Queue Entry record, schedule, execution status, or runtime invocation was extracted.

### Source-consumer candidates

| Object | Evidence |
|---|---|
| Table 36 | Job Queue Entry / Codeunit 448 source reference |
| Table 38 | Job Queue Entry / Codeunit 448 source reference |
| Table 472 | Standard Job Queue Entry table and source reference |
| Table 474 | Job Queue Entry / Codeunit 448 source reference |
| Table 9059 | Job Queue Entry / Codeunit 448 source reference |
| Table 50046 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 88 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 98 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 448 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 449 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 451 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 453 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 454 | Job Queue Entry / Codeunit 448 source reference |
| Codeunit 455 | Job Queue Entry / Codeunit 448 source reference |
| Page 672 | Job Queue Entry / Codeunit 448 source reference |
| Page 673 | Job Queue Entry / Codeunit 448 source reference |
| Page 674 | Job Queue Entry / Codeunit 448 source reference |
| Page 681 | Job Queue Entry / Codeunit 448 source reference |
| Page 682 | Job Queue Entry / Codeunit 448 source reference |
| Page 9072 | Job Queue Entry / Codeunit 448 source reference |

## Runtime verification sequence

1. Confirm the exact NAV 2015 build and Table 472 metadata from the matching source export.
2. Resolve the exact SQL physical table name from the test database catalog; do not guess the company prefix.
3. Use the SELECT-only SQL snapshot extractor to collect a narrowly filtered Table 472 record set from the non-production company. Keep connection credentials outside Git and redact user-identifying fields.
4. Identify the configured object type/ID, recurrence settings, user, status, next run time, and any parameter string using the actual Table 472 metadata.
5. Disable unrelated recurring entries and external integrations. Execute one explicitly approved test entry.
6. Capture the Job Queue Entry ID, configured object type/ID, start/end timestamps, status transition, full error text, and resulting database changes.
7. Confirm whether the target object was invoked and whether it completed; do not infer execution from the source reference or a configured entry alone.

## Evidence boundary

A reference to Table 472 or Codeunit 448 is static source evidence only. It does not prove that a Job Queue Entry is configured, enabled, due, executed, or successful. No NAV Job Queue runtime execution has been verified by the current GitHub-hosted CI.

# Datascrip Custom Dynamic RUN — Unresolved Target Audit

**Source validation:** [GitHub Actions run 46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108)  
**Validated commit:** `d7bb2168411ab2e8f91d4c0b107206c329db722f`  
**Artifact:** `15430049064`

## Scope

The complete source scan found 1,504 Dynamic RUN expressions:
- 810 resolve to non-zero indexed objects.
- 473 resolve to object ID 0; these are not indexed concrete targets.
- 221 remain unresolved.
- The readiness audit identifies **10 unresolved expressions in CUSTOM objects**. The remaining unresolved expressions are outside the custom-object subset.

## Custom unresolved expressions

| Caller object | Scope | RUN kind | Source expression | Count |
|---|---|---|---|---:|
| Table 50003 | SendRecords@12 | Report | `ReportSelections."Report ID"` | 1 |
| Table 50043 | SendRecords@12 | Report | `ReportSelections."Report ID"` | 1 |
| Table 50060 | SendRecords@12 | Report | `ReportSelections."Report ID"` | 1 |
| Codeunit 50053 | RegisterPrintPenerimaanBarang@10 | Report | `GetReportID(par_User, ...)` | 1 |
| Codeunit 50053 | RegisterPrintPackingList@4 | Report | `GetReportID(par_User, ...)` | 1 |
| Codeunit 50053 | PrintPackingList@18 | Report | `GetReportID(par_User, ...)` | 1 |
| Codeunit 50084 | PrintReport@1 | Report | `ReportSelection."Report ID"` | 4 |
| **Total** | | | | **10** |

## Resolution requirements

### Report Selection table values
The expressions using `ReportSelections."Report ID"` are data-driven. A static object ID cannot be selected safely without:
1. The exact Report Selection table used by the caller.
2. The active document usage / report usage and relevant company record.
3. The user/customer/vendor or document-type filters applied before the lookup.
4. A read-only snapshot of the matching record(s), with ambiguity reported rather than guessed.

The next extraction should follow the caller's SETRANGE/SETFILTER/GET lineage to the Report Selection record, then use the SQL snapshot mechanism to inspect the selected Report ID.

### GetReportID helper
The three `GetReportID(par_User, ...)` expressions require:
1. Resolving the exact `GetReportID` procedure declaration and owning object.
2. Inspecting all return assignments and branch conditions.
3. Binding the caller's actual arguments to the procedure parameters.
4. Resolving any downstream Report Selection lookup from explicit snapshot data.

The current RUN expression scanner stops the target expression at a top-level comma. It therefore records the beginning of the nested call expression, not a fully parsed argument tree. Do not infer the report ID from the truncated expression.

## Evidence boundary

These are unresolved static targets, not execution failures. No report was claimed to have run. Keep the target UNKNOWN until the source return path and/or matching non-production configuration snapshot resolves it uniquely. Any runtime verification must capture the actual selected report ID and resulting report invocation in the safe NAV 2015 test company.
undefined

**Follow-up note:** `PAGE.RUN(0)` is now reported separately as special default-page dispatch, not as a missing indexed object. The next full validation artifact will contain the corrected breakdown.

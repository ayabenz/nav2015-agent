# NAV Business Process: Codeunit 8

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 8`
- Maximum call depth: `5`
- Procedures discovered: `82`
- CALL edges: `92`
- Procedures with condition analysis: `82`
- Table metadata loaded: `27`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 82 |
| Call edges | 92 |
| Tables referenced | 26 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 7 |
| Table usage MODIFY | 1 |
| Table usage READ | 256 |
| Table usage RELATION | 5 |
| Table usage SOURCE | 6 |
| Table usage VAR | 137 |
| Table usage WRITE | 10 |
| Source effect commit | 2 |
| Source effect error | 7 |
| Source effect exit | 88 |
| Source effect message | 2 |
| Source effect object_run | 3 |
| Source effect record_calculation | 9 |
| Source effect record_filter | 135 |
| Source effect record_lookup | 27 |
| Source effect record_validation | 1 |
| Source effect record_write | 11 |

## 3. Procedure call paths

### Codeunit 8.AccPeriodEndDate

- Depth: 0
- Call path: Codeunit 8.AccPeriodEndDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:315` — `EXIT(AccountingPeriod."Starting Date" - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:316` — `EXIT(12319999D);`

---

### Codeunit 8.AccPeriodGetPeriod

- Depth: 0
- Call path: Codeunit 8.AccPeriodGetPeriod
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 5 |

**Source-level effects by branch**

- **exit** — CASE (TRUE) = AccPeriodNo > 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:325` — `EXIT;`
- **exit** — CASE (TRUE) = AccPeriodNo = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:328` — `EXIT;`
- **record_filter** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:331` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — CASE (TRUE) = AccPeriodNo < 0 → IF (NOT AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:333` — `AccountingPeriod.RESET;`
- **record_lookup** — CASE (TRUE) = AccPeriodNo < 0 → IF (NOT AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:334` — `AccountingPeriod.FIND('+');`
- **exit** — CASE (TRUE) = AccPeriodNo < 0 → IF (NOT AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:335` — `EXIT;`
- **record_filter** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:337` — `AccountingPeriod.RESET;`
- **record_lookup** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:338` — `AccountingPeriod.FIND('<');`
- **exit** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:339` — `EXIT;`

---

### Codeunit 8.AccPeriodStartEnd

- Depth: 0
- Call path: Codeunit 8.AccPeriodStartEnd
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:268` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:274` — `AccountingPeriod.SETFILTER("Starting Date",'<=%1',Date);`
- **record_filter** — IF (NOT AccountingPeriod.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:276` — `AccountingPeriod.RESET;`
- **record_lookup** — IF (NOT AccountingPeriod.FIND('+')) THEN → IF (Steps < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:278` — `AccountingPeriod.FIND('-')`
- **record_lookup** — IF (NOT AccountingPeriod.FIND('+')) THEN → IF (Steps < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:280` — `AccountingPeriod.FIND('+')`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:282` — `AccountingPeriod.RESET;`
- **record_lookup** — CASE (Type) = Type::"Fiscal year" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:295-297` — `WHILE NOT AccountingPeriodFY."New Fiscal Year" DO
              IF AccountingPeriodFY.FIND('<') THEN
                CurrentPeriodNo += 1`
- **record_filter** — CASE (Type) = Type::"Fiscal year" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:300` — `AccountingPeriodFY.SETRANGE("New Fiscal Year",TRUE);`

---

### Codeunit 8.AccPeriodStartOrEnd

- Depth: 0
- Call path: Codeunit 8.AccPeriodStartOrEnd
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.CalcCell

- Depth: 0
- Call path: Codeunit 8.CalcCell
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR
         (OldColumnLayoutFilters <> ColumnLayout.GETFILTERS) OR
         (OldAccSchedLineName <> AccSchedLine."Schedule Name") OR
         (OldColumnLayoutName <> ColumnLayout."Column Layout Name") OR
         (OldCalcAddCurr <> CalcAddCurr) OR
         Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:437` — `AccSchedCellValue.RESET;`
- **record_write** — IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR
         (OldColumnLayoutFilters <> ColumnLayout.GETFILTERS) OR
         (OldAccSchedLineName <> AccSchedLine."Schedule Name") OR
         (OldColumnLayoutName <> ColumnLayout."Column Layout Name") OR
         (OldCalcAddCurr <> CalcAddCurr) OR
         Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:438` — `AccSchedCellValue.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:462` — `EXIT(Result);`

---

### Codeunit 8.CalcCellValue

- Depth: 0
- Call path: Codeunit 8.CalcCellValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1103 | READ | 2 |
| Table 15 | READ | 2 |
| Table 841 | READ | 2 |

**Source-level effects by branch**

- **record_write** — IF (AccSchedLine.Totaling <> '') THEN → IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:560` — `AccSchedCellValue.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:562` — `EXIT(Result);`

---

### Codeunit 8.CalcCFAccount

- Depth: 0
- Call path: Codeunit 8.CalcCFAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 84 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AccSchedName.Name <> AccSchedLine."Schedule Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:938` — `AccSchedName.GET(AccSchedLine."Schedule Name");`
- **exit** — IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:941` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1013` — `EXIT(ColValue);`

---

### Codeunit 8.CalcColumnDates

- Depth: 0
- Call path: Codeunit 8.CalcColumnDates
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.CalcCostType

- Depth: 0
- Call path: Codeunit 8.CalcCostType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1104 | READ | 8 |
| Table 1109 | READ | 1 |
| Table 84 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AccSchedName.Name <> AccSchedLine."Schedule Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1612` — `AccSchedName.GET(AccSchedLine."Schedule Name");`
- **exit** — IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1615` — `EXIT(0);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Net Amount" → IF (CalcAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1647` — `CostEntry.CALCSUMS("Additional-Currency Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Net Amount" → IF (CalcAddCurr) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1650` — `CostEntry.CALCSUMS(Amount);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Debit Amount" → IF (CalcAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1658` — `CostEntry.CALCSUMS("Add.-Currency Debit Amount","Additional-Currency Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Debit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1664` — `CostEntry.CALCSUMS("Debit Amount",Amount);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Debit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1667` — `CostEntry.CALCSUMS("Debit Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Credit Amount" → IF (CalcAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1674` — `CostEntry.CALCSUMS("Add.-Currency Credit Amount","Additional-Currency Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Credit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1680` — `CostEntry.CALCSUMS("Credit Amount",Amount);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Credit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1683` — `CostEntry.CALCSUMS("Credit Amount");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1713` — `CostBudgEntry.CALCSUMS(Amount);`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") THEN → IF (Balance < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1731` — `EXIT(0);`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") THEN → IF (Balance > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1734` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1737` — `EXIT(ColValue);`

---

### Codeunit 8.CalcFieldError

- Depth: 0
- Call path: Codeunit 8.CalcFieldError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2112` — `AccSchedCellValue.SETRANGE("Row No.",RowNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2113` — `AccSchedCellValue.SETRANGE("Column No.",ColumnNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2125` — `AccSchedCellValue.SETRANGE("Row No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2126` — `AccSchedCellValue.SETRANGE("Column No.");`

---

### Codeunit 8.CalcGLAcc

- Depth: 0
- Call path: Codeunit 8.CalcGLAcc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 84 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AccSchedName.Name <> AccSchedLine."Schedule Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:580` — `AccSchedName.GET(AccSchedLine."Schedule Name");`
- **exit** — IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:583` — `EXIT(0);`
- **record_lookup** — IF (CalcAddCurr) THEN → IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:906` — `GLSetup.GET;`
- **record_lookup** — IF (CalcAddCurr) THEN → IF (NOT GLSetupRead) THEN → IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:909` — `AddRepCurrency.GET(GLSetup."Additional Reporting Currency");`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") THEN → IF (Balance < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:921` — `EXIT(0);`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") THEN → IF (Balance > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:924` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:927` — `EXIT(ColValue);`

---

### Codeunit 8.CheckAnalysisView

- Depth: 0
- Call path: Codeunit 8.CheckAnalysisView
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 333 | READ | 1 |
| Table 334 | READ | 3 |
| Table 363 | READ | 1 |
| Table 365 | READ | 1 |
| Table 84 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (CurrentSchedName <> AccSchedName.Name) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:190` — `AccSchedName.GET(CurrentSchedName);`
- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (TestColumnName) THEN → IF (CurrentColumnName <> ColumnLayoutName.Name) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:195` — `ColumnLayoutName.GET(CurrentColumnName);`
- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" = '') THEN → IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:199` — `GLSetup.GET;`
- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:205` — `AnalysisView.GET(AccSchedName."Analysis View Name");`
- **record_filter** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:208` — `ColumnLayout2.SETRANGE("Column Layout Name",ColumnLayoutName.Name);`
- **error** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") THEN → IF (AnyColumnDimensions) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:218-225` — `ERROR(
              Text024,
              AccSchedName.FIELDCAPTION("Analysis View Name"),
              AccSchedName.TABLECAPTION,
              AccSchedName."Analysis View Name",
              ColumnLayoutName.FIELDCAPTION("Analysis View Name"),
              ColumnLayoutName.TABLECAPTION,
              ColumnLayoutName."Analysis View Name");`

---

### Codeunit 8.CheckColumnName

- Depth: 0
- Call path: Codeunit 8.CheckColumnName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 333 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:144` — `ColumnLayoutName.GET(CurrentColumnName);`

---

### Codeunit 8.CheckColumnTemplateName

- Depth: 0
- Call path: Codeunit 8.CheckColumnTemplateName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 333 | INSERT | 1 |
| Table 333 | READ | 2 |
| Table 333 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT ColumnLayoutName.GET(CurrentColumnName)) THEN → IF (NOT ColumnLayoutName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:133` — `ColumnLayoutName.INSERT;`
- **commit** — IF (NOT ColumnLayoutName.GET(CurrentColumnName)) THEN → IF (NOT ColumnLayoutName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:134` — `COMMIT;`

---

### Codeunit 8.CheckName

- Depth: 0
- Call path: Codeunit 8.CheckName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 84 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:93` — `AccSchedName.GET(CurrentSchedName);`

---

### Codeunit 8.CheckTemplateName

- Depth: 0
- Call path: Codeunit 8.CheckTemplateName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 84 | INSERT | 1 |
| Table 84 | READ | 2 |
| Table 84 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT AccSchedName.GET(CurrentSchedName)) THEN → IF (NOT AccSchedName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:82` — `AccSchedName.INSERT;`
- **commit** — IF (NOT AccSchedName.GET(CurrentSchedName)) THEN → IF (NOT AccSchedName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:83` — `COMMIT;`

---

### Codeunit 8.ConflictAmountType

- Depth: 0
- Call path: Codeunit 8.ConflictAmountType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ColumnLayoutAmtType = AccSchedLine."Amount Type") OR
         (AccSchedLine."Amount Type" = AccSchedLine."Amount Type"::"Net Amount")) ELSE → IF (ColumnLayoutAmtType = ColumnLayoutAmtType::"Net Amount") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1907` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1908` — `EXIT(FALSE);`

---

### Codeunit 8.ConvDimTotalingFilter

- Depth: 0
- Call path: Codeunit 8.ConvDimTotalingFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |
| Table 349 | READ | 4 |

**Source-level effects by branch**

- **exit** — IF (DimTotaling = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1558` — `EXIT(DimTotaling);`
- **exit** — IF (DimCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1577` — `EXIT(DimTotaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1579` — `DimVal.SETRANGE("Dimension Code",DimCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1580` — `DimVal.SETFILTER(Code,DimTotaling);`
- **error** — IF (DimValTotaling AND (DimVal.Totaling <> '')) THEN → IF (STRLEN(ResultFilter) + STRLEN(DimVal.Totaling) + 1 > MAXSTRLEN(ResultFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1588` — `ERROR(Text021,DimTotaling);`
- **exit** — IF (DimValTotaling) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1596` — `EXIT(ResultFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1598` — `EXIT(DimTotaling);`

---

### Codeunit 8.CopyColumnsToTemp

- Depth: 0
- Call path: Codeunit 8.CopyColumnsToTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | DELETEALL | 1 |
| Table 334 | INSERT | 1 |
| Table 334 | READ | 4 |
| Table 334 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:159` — `TempColumnLayout.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:160` — `ColumnLayout.SETRANGE("Column Layout Name",NewColumnName);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:164` — `TempColumnLayout.INSERT;`

---

### Codeunit 8.DrillDown

- Depth: 0
- Call path: Codeunit 8.DrillDown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **message** — IF (ErrorType <> ErrorType::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1920` — `MESSAGE(STRSUBSTNO(ColumnFormulaErrorMsg,TempColumnLayout.Formula,FORMAT(ErrorType)))`
- **message** — IF (ErrorType <> ErrorType::None) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1922` — `MESSAGE(ColumnFormulaMsg,TempColumnLayout.Formula);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1923` — `EXIT;`
- **exit** — IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1932` — `EXIT;`
- **exit** — IF (Totaling = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1936` — `EXIT;`

---

### Codeunit 8.DrillDownOnCFAccount

- Depth: 0
- Call path: Codeunit 8.DrillDownOnCFAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 376 | READ | 9 |
| Table 84 | READ | 1 |
| Table 841 | READ | 4 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2040` — `AccSchedName.GET("Schedule Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2045` — `CFAccount.SETFILTER("Global Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2046` — `CFAccount.SETFILTER("Global Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2048-2050` — `CFAccount.SETFILTER(
            "Global Dimension 1 Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2051-2053` — `CFAccount.SETFILTER(
            "Global Dimension 2 Filter",
            GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **object_run** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2055` — `PAGE.RUN(PAGE::"Chart of Cash Flow Accounts",CFAccount)`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2059` — `GLAccAnalysisView.SETRANGE("Analysis View Filter",AccSchedName."Analysis View Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2065` — `GLAccAnalysisView.SETFILTER("Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2066` — `GLAccAnalysisView.SETFILTER("Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2067` — `GLAccAnalysisView.SETFILTER("Dimension 3 Filter",GetDimTotalingFilter(3,"Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2068` — `GLAccAnalysisView.SETFILTER("Dimension 4 Filter",GetDimTotalingFilter(4,"Dimension 4 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2070-2072` — `GLAccAnalysisView.SETFILTER(
            "Dimension 1 Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2073-2075` — `GLAccAnalysisView.SETFILTER(
            "Dimension 2 Filter",
            GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2076-2078` — `GLAccAnalysisView.SETFILTER(
            "Dimension 3 Filter",
            GetDimTotalingFilter(3,TempColumnLayout."Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2079-2081` — `GLAccAnalysisView.SETFILTER(
            "Dimension 4 Filter",
            GetDimTotalingFilter(4,TempColumnLayout."Dimension 4 Totaling"));`

---

### Codeunit 8.DrillDownOnGLAccount

- Depth: 0
- Call path: Codeunit 8.DrillDownOnGLAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1103 | READ | 4 |
| Table 15 | READ | 5 |
| Table 376 | READ | 10 |
| Table 84 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1960` — `CostType.SETFILTER("Cost Center Filter",GetDimTotalingFilter(1,"Cost Center Totaling"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1961` — `CostType.SETFILTER("Cost Object Filter",GetDimTotalingFilter(1,"Cost Object Totaling"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1963-1965` — `CostType.SETFILTER(
            "Cost Center Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Cost Center Totaling"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1966-1968` — `CostType.SETFILTER(
            "Cost Object Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Cost Object Totaling"));`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1970` — `PAGE.RUN(PAGE::"Chart of Cost Types",CostType);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1976` — `AccSchedName.GET("Schedule Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1982` — `GLAcc.SETFILTER("Global Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1983` — `GLAcc.SETFILTER("Global Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1985` — `GLAcc.SETFILTER("Business Unit Filter",TempColumnLayout."Business Unit Totaling");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1986-1987` — `GLAcc.SETFILTER(
              "Global Dimension 1 Filter",GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1988-1989` — `GLAcc.SETFILTER(
              "Global Dimension 2 Filter",GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **object_run** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1991` — `PAGE.RUN(PAGE::"Chart of Accounts (G/L)",GLAcc)`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1996` — `GLAccAnalysisView.SETRANGE("Analysis View Filter",AccSchedName."Analysis View Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2002` — `GLAccAnalysisView.SETFILTER("Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2003` — `GLAccAnalysisView.SETFILTER("Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2004` — `GLAccAnalysisView.SETFILTER("Dimension 3 Filter",GetDimTotalingFilter(3,"Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2005` — `GLAccAnalysisView.SETFILTER("Dimension 4 Filter",GetDimTotalingFilter(4,"Dimension 4 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2007-2009` — `GLAccAnalysisView.SETFILTER(
              "Dimension 1 Filter",
              GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2010-2012` — `GLAccAnalysisView.SETFILTER(
              "Dimension 2 Filter",
              GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2013-2015` — `GLAccAnalysisView.SETFILTER(
              "Dimension 3 Filter",
              GetDimTotalingFilter(3,TempColumnLayout."Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2016-2018` — `GLAccAnalysisView.SETFILTER(
              "Dimension 4 Filter",
              GetDimTotalingFilter(4,TempColumnLayout."Dimension 4 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2019` — `GLAccAnalysisView.SETFILTER("Business Unit Filter",TempColumnLayout."Business Unit Totaling");`

---

### Codeunit 8.EvaluateExpression

- Depth: 0
- Call path: Codeunit 8.EvaluateExpression
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | READ | 4 |
| Table 85 | READ | 5 |

**Source-level effects by branch**

- **record_lookup** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) THEN → IF ((RightOperand = '') AND (Operator = '%') AND NOT IsAccSchedLineExpression AND
             (AccSchedLine."Totaling Type" <> AccSchedLine."Totaling Type"::"Set Base For Percent")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1263` — `AccSchedLine2.FIND;`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1311` — `AccSchedLine.SETRANGE("Schedule Name",AccSchedLine."Schedule Name");`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1312` — `AccSchedLine.SETFILTER("Row No.",Expression);`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1323` — `ColumnLayout.SETRANGE("Column Layout Name",ColumnLayout."Column Layout Name");`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1324` — `ColumnLayout.SETFILTER("Column No.",Expression);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1338` — `EXIT(Result);`

---

### Codeunit 8.ExchangeAmtAddCurrToLCY

- Depth: 0
- Call path: Codeunit 8.ExchangeAmtAddCurrToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1500` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1504-1507` — `EXIT(
        CurrExchRate.ExchangeAmtLCYToFCY(
          WORKDATE,GLSetup."Additional Reporting Currency",AmountLCY,
          CurrExchRate.ExchangeRate(WORKDATE,GLSetup."Additional Reporting Currency")));`

---

### Codeunit 8.FindEndOfFiscalYear

- Depth: 0
- Call path: Codeunit 8.FindEndOfFiscalYear
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:247` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:248` — `AccountingPeriod.SETFILTER("Starting Date",'>%1',FindFiscalYear(BalanceDate));`
- **exit** — IF (AccountingPeriod.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:250` — `EXIT(CALCDATE('<-1D>',AccountingPeriod."Starting Date"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:251` — `EXIT(12319999D);`

---

### Codeunit 8.FindFiscalYear

- Depth: 0
- Call path: Codeunit 8.FindFiscalYear
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:234` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:235` — `AccountingPeriod.SETRANGE("Starting Date",0D,BalanceDate);`
- **exit** — IF (AccountingPeriod.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:237` — `EXIT(AccountingPeriod."Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:238` — `AccountingPeriod.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:239` — `AccountingPeriod.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:240` — `EXIT(AccountingPeriod."Starting Date");`

---

### Codeunit 8.FindPeriod

- Depth: 0
- Call path: Codeunit 8.FindPeriod
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2096-2098` — `WITH AccScheduleLine DO BEGIN
        IF GETFILTER("Date Filter") <> '' THEN BEGIN
          Calendar.SETFILTER("Period Start",GETFILTER("Date Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:2101` — `Calendar.SETRANGE("Period Start");`

---

### Codeunit 8.ForceRecalculate

- Depth: 0
- Call path: Codeunit 8.ForceRecalculate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.FormatCellAsText

- Depth: 0
- Call path: Codeunit 8.FormatCellAsText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1353` — `EXIT(ValueAsText);`

---

### Codeunit 8.GetAnalysisAmount

- Depth: 0
- Call path: Codeunit 8.GetAnalysisAmount
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 2 |
| Table 365 | READ | 2 |

---

### Codeunit 8.GetBasePercentLine

- Depth: 0
- Call path: Codeunit 8.GetBasePercentLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:398-401` — `REPEAT
        IF BasePercentLine[BaseIdx] <> 0 THEN
          IF BasePercentLine[BaseIdx] < AccSchedLine."Line No." THEN
            EXIT(BasePercentLine[BaseIdx]);`

---

### Codeunit 8.GetDimTotalingFilter

- Depth: 0
- Call path: Codeunit 8.GetDimTotalingFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (DimTotaling = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1524` — `EXIT(DimTotaling);`
- **error** — IF (ResultFilter2 <> '') THEN → IF (STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1539` — `ERROR(Text021,DimTotaling);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1545` — `EXIT(ResultFilter);`

---

### Codeunit 8.GetDivisionError

- Depth: 0
- Call path: Codeunit 8.GetDivisionError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1358` — `EXIT(DivisionError);`

---

### Codeunit 8.GetPeriodError

- Depth: 0
- Call path: Codeunit 8.GetPeriodError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1363` — `EXIT(PeriodError);`

---

### Codeunit 8.HasCostDimFilter

- Depth: 0
- Call path: Codeunit 8.HasCostDimFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1845-1848` — `EXIT((AccSchedLine."Cost Center Totaling" <> '') OR
        (AccSchedLine."Cost Object Totaling" <> '') OR
        (AccSchedLine.GETFILTER("Cost Center Filter") <> '') OR
        (AccSchedLine.GETFILTER("Cost Object Filter") <> ''));`

---

### Codeunit 8.HasDimFilter

- Depth: 0
- Call path: Codeunit 8.HasDimFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1827-1840` — `EXIT((AccSchedLine."Dimension 1 Totaling" <> '') OR
        (AccSchedLine."Dimension 2 Totaling" <> '') OR
        (AccSchedLine."Dimension 3 Totaling" <> '') OR
        (AccSchedLine."Dimension 4 Totaling" <> '') OR
        (AccSchedLine.GETFILTER("Dimension 1 Filter") <> '') OR
        (AccSchedLine.GETFILTER("Dimension 2 Filter") <> '') OR
        (AccSchedLine.GETFILTER("Dimension 3 Filter") <> '') OR
        (AccSchedLine.GETFILTER("Dimension 4 Filter") <> '') OR
        (ColumnLayout."Dimension 1 Totaling" <> '') OR
        (ColumnLayout."Dimension 2 Totaling" <> '') OR
        (ColumnLayout."Dimension 3 Totaling" <> '') OR
        (ColumnLayout."Dimension 4 Totaling" <> '') OR
        (ColumnLayout."Cost Center Totaling" <> '') OR
        (ColumnLayout."Cost Object Totaling" <> ''));`

---

### Codeunit 8.InitBasePercents

- Depth: 0
- Call path: Codeunit 8.InitBasePercents
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.InsertCFAccounts

- Depth: 0
- Call path: Codeunit 8.InsertCFAccounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | INSERT | 1 |
| Table 841 | READ | 3 |
| Table 85 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1431` — `AccCounter := CashFlowAcc.COUNT;`
- **record_write** — IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) THEN → IF (AccCounter > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1453` — `AccSchedLine.INSERT;`

---

### Codeunit 8.InsertCostTypes

- Depth: 0
- Call path: Codeunit 8.InsertCostTypes
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | INSERT | 1 |
| Table 1103 | READ | 3 |
| Table 85 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CostTypeList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1469` — `AccCounter := CostType.COUNT;`
- **record_write** — IF (CostTypeList.RUNMODAL = ACTION::LookupOK) THEN → IF (AccCounter > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1491` — `AccSchedLine.INSERT;`

---

### Codeunit 8.InsertGLAccounts

- Depth: 0
- Call path: Codeunit 8.InsertGLAccounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | INSERT | 1 |
| Table 15 | READ | 3 |
| Table 85 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (GLAccList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1393` — `AccCounter := GLAcc.COUNT;`
- **record_write** — IF (GLAccList.RUNMODAL = ACTION::LookupOK) THEN → IF (AccCounter > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1415` — `AccSchedLine.INSERT;`

---

### Codeunit 8.LookupColumnName

- Depth: 0
- Call path: Codeunit 8.LookupColumnName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PAGE.RUNMODAL(0,ColumnLayoutName) <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:175` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:178` — `EXIT(TRUE);`

---

### Codeunit 8.LookupName

- Depth: 0
- Call path: Codeunit 8.LookupName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PAGE.RUNMODAL(0,AccSchedName) <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:110` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:113` — `EXIT(TRUE);`

---

### Codeunit 8.MoveAccSchedLines

- Depth: 0
- Call path: Codeunit 8.MoveAccSchedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | DELETE | 1 |
| Table 85 | INSERT | 1 |
| Table 85 | READ | 3 |
| Table 85 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1879` — `AccSchedLine.SETRANGE("Schedule Name",AccSchedLine."Schedule Name");`
- **record_write** — IF (I > AccSchedLineNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1884` — `AccSchedLine.DELETE;`
- **record_write** — IF (I > AccSchedLineNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1886` — `AccSchedLine.INSERT;`

---

### Codeunit 8.OpenColumns

- Depth: 0
- Call path: Codeunit 8.OpenColumns
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:120` — `ColumnLayout.SETRANGE("Column Layout Name",CurrentColumnName);`

---

### Codeunit 8.OpenSchedule

- Depth: 0
- Call path: Codeunit 8.OpenSchedule
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:69` — `AccSchedLine.SETRANGE("Schedule Name",CurrentSchedName);`

---

### Codeunit 8.SetAccSchedName

- Depth: 0
- Call path: Codeunit 8.SetAccSchedName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.SetCFAccColumnFilter

- Depth: 0
- Call path: Codeunit 8.SetCFAccColumnFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 841 | READ | 16 |

**Source-level effects by branch**

- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1147` — `CFAccount.SETRANGE("Date Filter",FromDate,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1149` — `CFAccount.SETFILTER("Date Filter",'..%1',FromDate - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1151` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1155` — `CFAccount.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1157` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1160` — `CFAccount.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1162-1163` — `CFAccount.SETRANGE(
                "Date Filter",0D,CALCDATE('<-1D>',FromDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1167` — `CFAccount.SETRANGE("Date Filter",FiscalStartDate2,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1169` — `CFAccount.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1171` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1176-1178` — `CFAccount.SETRANGE(
                  "Date Filter",
                  CALCDATE('<+1D>',ToDate),FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1180` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1182` — `CFAccount.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1187-1189` — `CFAccount.SETRANGE(
                  "Date Filter",
                  FiscalStartDate2,FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1191` — `CFAccount.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1193` — `CFAccount.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`

---

### Codeunit 8.SetCFAccRowFilter

- Depth: 0
- Call path: Codeunit 8.SetCFAccRowFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 841 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Entry Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1041` — `CFAccount.SETFILTER("No.",Totaling);`
- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Entry Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1042` — `CFAccount.SETRANGE("Account Type",CFAccount."Account Type"::Entry);`
- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Total Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1046` — `CFAccount.SETFILTER("No.",Totaling);`
- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Total Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1047` — `CFAccount.SETFILTER("Account Type",'<>%1',CFAccount."Account Type"::Entry);`

---

### Codeunit 8.SetColumnName

- Depth: 0
- Call path: Codeunit 8.SetColumnName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:149` — `ColumnLayout.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:151` — `ColumnLayout.SETRANGE("Column Layout Name",CurrentColumnName);`

---

### Codeunit 8.SetCostTypeColumnFilters

- Depth: 0
- Call path: Codeunit 8.SetCostTypeColumnFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1103 | READ | 16 |

**Source-level effects by branch**

- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1775` — `CostType.SETRANGE("Date Filter",FromDate,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1777` — `CostType.SETFILTER("Date Filter",'<%1',FromDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1779` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1783` — `CostType.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1785` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1788` — `CostType.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1790-1791` — `CostType.SETRANGE(
                "Date Filter",0D,CALCDATE('<-1D>',FromDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1795` — `CostType.SETRANGE("Date Filter",FiscalStartDate2,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1797` — `CostType.SETFILTER("Date Filter",'<%1',FiscalStartDate2);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1799` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1804-1805` — `CostType.SETRANGE(
                  "Date Filter",CALCDATE('<+1D>',ToDate),FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1807` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1809` — `CostType.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1814-1815` — `CostType.SETRANGE(
                  "Date Filter",FiscalStartDate2,FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1817` — `CostType.SETFILTER("Date Filter",'<%1',FiscalStartDate2);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1819` — `CostType.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`

---

### Codeunit 8.SetCostTypeRowFilters

- Depth: 0
- Call path: Codeunit 8.SetCostTypeRowFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1103 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1742-1746` — `WITH AccSchedLine2 DO BEGIN
        CASE "Totaling Type" OF
          "Totaling Type"::"Cost Type":
            BEGIN
              CostType.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1747` — `CostType.SETRANGE(Type,CostType.Type::"Cost Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1749-1751` — `"Totaling Type"::"Cost Type Total":
            BEGIN
              CostType.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1752` — `CostType.SETFILTER(Type,'<>%1',CostType.Type::"Cost Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1756` — `CostType.SETFILTER("Cost Center Filter",GETFILTER("Cost Center Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1757` — `CostType.SETFILTER("Cost Object Filter",GETFILTER("Cost Object Filter"));`
- **record_filter** — IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1759` — `CostType.SETFILTER("Budget Filter",GETFILTER("Cost Budget Filter"));`

---

### Codeunit 8.SetGLAccColumnFilters

- Depth: 0
- Call path: Codeunit 8.SetGLAccColumnFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 16 |

**Source-level effects by branch**

- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1065` — `GLAcc.SETRANGE("Date Filter",FromDate,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1067` — `GLAcc.SETFILTER("Date Filter",'..%1',FromDate - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1069` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1073` — `GLAcc.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1075` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1078` — `GLAcc.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1080-1081` — `GLAcc.SETRANGE(
                "Date Filter",0D,CLOSINGDATE(FromDate - 1));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1085` — `GLAcc.SETRANGE("Date Filter",FiscalStartDate2,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1087` — `GLAcc.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1089` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1094-1095` — `GLAcc.SETRANGE(
                  "Date Filter",CALCDATE('<+1D>',ToDate),FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1097` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1099` — `GLAcc.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1104-1107` — `GLAcc.SETRANGE(
                  "Date Filter",
                  FiscalStartDate2,
                  FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1109` — `GLAcc.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1111` — `GLAcc.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`

---

### Codeunit 8.SetGLAccRowFilters

- Depth: 0
- Call path: Codeunit 8.SetGLAccRowFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1018-1022` — `WITH AccSchedLine2 DO
        CASE "Totaling Type" OF
          "Totaling Type"::"Posting Accounts":
            BEGIN
              GLAcc.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1023` — `GLAcc.SETRANGE("Account Type",GLAcc."Account Type"::Posting);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1025-1027` — `"Totaling Type"::"Total Accounts":
            BEGIN
              GLAcc.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1028` — `GLAcc.SETFILTER("Account Type",'<>%1',GLAcc."Account Type"::Posting);`

---

### Codeunit 8.SetName

- Depth: 0
- Call path: Codeunit 8.SetName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:99` — `AccSchedLine.SETRANGE("Schedule Name",CurrentSchedName);`

---

### Codeunit 8.SetStartDateEndDate

- Depth: 0
- Call path: Codeunit 8.SetStartDateEndDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.ShowError

- Depth: 0
- Call path: Codeunit 8.ShowError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | READ | 3 |
| Table 85 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1368` — `AccSchedLine.SETRANGE("Schedule Name",AccSchedLine."Schedule Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1369` — `AccSchedLine.SETRANGE("Line No.",CallingAccSchedLineID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1371` — `ColumnLayout.SETRANGE("Column Layout Name",ColumnLayout."Column Layout Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1372` — `ColumnLayout.SETRANGE("Line No.",CallingColumnLayoutID);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1374-1380` — `ERROR(
        STRSUBSTNO(
          Text016,
          MessageLine,
          Text017,
          STRSUBSTNO(Text018,AccSchedLine."Row No.",AccSchedLine."Line No.",AccSchedLine.Totaling),
          STRSUBSTNO(Text019,ColumnLayout."Column No.",ColumnLayout."Line No.",ColumnLayout.Formula)));`

---

### Codeunit 359.FindDate

- Depth: 1
- Call path: Codeunit 8.FindPeriod → Codeunit 359.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit359.txt:28` — `Calendar.SETRANGE("Period Type",PeriodType);`
- **record_lookup** — IF (PeriodType = PeriodType::"Accounting Period") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit359.txt:36` — `Found := AccountingPeriod.FIND(SearchString);`
- **record_lookup** — IF (PeriodType = PeriodType::"Accounting Period") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit359.txt:40` — `Found := Calendar.FIND(SearchString);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit359.txt:44` — `EXIT(Found);`

---

### Codeunit 9200.FormatValue

- Depth: 1
- Call path: Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Value <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:584` — `EXIT(FORMAT(Value,0,GetFormatString(RoundingFactor,AddCurrency)));`

---

### Page 1124.SetSelection

- Depth: 1
- Call path: Codeunit 8.InsertCostTypes → Page 1124.SetSelection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 18.SetSelection

- Depth: 1
- Call path: Codeunit 8.InsertGLAccounts → Page 18.SetSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 490.SetAccSchedName

- Depth: 1
- Call path: Codeunit 8.DrillDown → Page 490.SetAccSchedName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 84 | READ | 1 |

---

### Page 490.SetPeriodType

- Depth: 1
- Call path: Codeunit 8.DrillDown → Page 490.SetPeriodType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 569.InsertTempCFAccountAnalysisVie

- Depth: 1
- Call path: Codeunit 8.DrillDownOnCFAccount → Page 569.InsertTempCFAccountAnalysisVie
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 841 | READ | 2 |

---

### Page 569.InsertTempGLAccAnalysisViews

- Depth: 1
- Call path: Codeunit 8.DrillDownOnGLAccount → Page 569.InsertTempGLAccAnalysisViews
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |

---

### Page 855.SetSelection

- Depth: 1
- Call path: Codeunit 8.InsertCFAccounts → Page 855.SetSelection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 1
- Call path: Codeunit 8.ExchangeAmtAddCurrToLCY → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:137` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:178` — `EXIT(Amount);`

---

### Table 330.ExchangeRate

- Depth: 1
- Call path: Codeunit 8.ExchangeAmtAddCurrToLCY → Table 330.ExchangeRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:251` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:280` — `EXIT(CurrencyFactor);`

---

### Table 334.ParsePeriodFormula

- Depth: 1
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — IF (NOT ParseFormula(Formula,Steps,Type)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:145` — `ERROR(Text001,OriginalFormula);`
- **error** — IF (Type = Type::"Fiscal Year") THEN → IF (NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:149` — `ERROR(Text001,OriginalFormula);`
- **error** — IF (Formula <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:152` — `ERROR(Text001,OriginalFormula);`

---

### Codeunit 359.CopyAccountingPeriod

- Depth: 2
- Call path: Codeunit 8.FindPeriod → Codeunit 359.FindDate → Codeunit 359.CopyAccountingPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

---

### Codeunit 359.SetAccountingPeriodFilter

- Depth: 2
- Call path: Codeunit 8.FindPeriod → Codeunit 359.FindDate → Codeunit 359.SetAccountingPeriodFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit359.txt:88` — `AccountingPeriod.SETFILTER("Starting Date",Calendar.GETFILTER("Period Start"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit359.txt:89` — `AccountingPeriod.SETFILTER(Name,Calendar.GETFILTER("Period Name"));`

---

### Codeunit 9200.GetFormatString

- Depth: 2
- Call path: Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue → Codeunit 9200.GetFormatString
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:618` — `EXIT(STRSUBSTNO(RoundingFormatTxt,AmountDecimal));`

---

### Codeunit 9200.RoundValue

- Depth: 2
- Call path: Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue → Codeunit 9200.RoundValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (Value <> 0) THEN → CASE (RoundingFactor) = RoundingFactor::"1" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:569` — `EXIT(ROUND(Value,1));`
- **exit** — IF (Value <> 0) THEN → CASE (RoundingFactor) = RoundingFactor::"1000" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:571` — `EXIT(ROUND(Value / 1000,0.1));`
- **exit** — IF (Value <> 0) THEN → CASE (RoundingFactor) = RoundingFactor::"1000000" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:573` — `EXIT(ROUND(Value / 1000000,0.1));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:576` — `EXIT(Value);`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Codeunit 8.ExchangeAmtAddCurrToLCY → Table 330.ExchangeAmtLCYToFCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 334.ParseFormula

- Depth: 2
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseFormula
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:161` — `EXIT(TRUE);`
- **exit** — IF (NOT ParseSignedInteger(Formula,Steps)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:164` — `EXIT(FALSE);`
- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:167` — `EXIT(FALSE);`
- **exit** — IF (NOT ParseType(Formula,Type)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:170` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:172` — `EXIT(TRUE);`

---

### Table 334.ParseRange

- Depth: 2
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseRange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:237` — `EXIT(TRUE);`
- **exit** — IF (NOT ParseToken(Formula,'[')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:240` — `EXIT(FALSE);`
- **exit** — IF (NOT ParseIndex(Formula,FromType,FromInt)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:243` — `EXIT(FALSE);`
- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:245` — `EXIT(FALSE);`
- **exit** — IF (COPYSTR(Formula,1,1) = '.') THEN → IF (NOT ParseToken(Formula,'..')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:249` — `EXIT(FALSE);`
- **exit** — IF (COPYSTR(Formula,1,1) = '.') THEN → IF (NOT ParseIndex(Formula,ToType,ToInt)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:251` — `EXIT(FALSE);`
- **exit** — IF (NOT ParseToken(Formula,']')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:258` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:260` — `EXIT(TRUE);`

---

### Codeunit 9200.ReadNormalDecimalFormat

- Depth: 3
- Call path: Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue → Codeunit 9200.GetFormatString → Codeunit 9200.ReadNormalDecimalFormat
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:592` — `GeneralLedgerSetup.GET;`
- **record_validation** — IF (NOT GLSetupRead) THEN → IF (AddCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:595` — `GeneralLedgerSetup.TESTFIELD("Additional Reporting Currency");`
- **exit** — IF (AddCurrency AND
         Currency.GET(GeneralLedgerSetup."Additional Reporting Currency")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:601` — `EXIT(Currency."Amount Decimal Places");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:603` — `EXIT(GeneralLedgerSetup."Amount Decimal Places");`

---

### Table 334.ParseIndex

- Depth: 3
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseRange → Table 334.ParseIndex
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:266` — `EXIT(FALSE);`
- **exit** — IF (ParseInt(Formula,Index,FALSE)) ELSE → CASE (ReadToken(Formula)) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:277` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:280` — `EXIT(TRUE);`

---

### Table 334.ParseSignedInteger

- Depth: 3
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseFormula → Table 334.ParseSignedInteger
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — CASE (COPYSTR(Formula,1,1)) = '-' → IF (NOT ParseInt(Formula,Int,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:184` — `EXIT(FALSE);`
- **exit** — CASE (COPYSTR(Formula,1,1)) = '+' → IF (NOT ParseInt(Formula,Int,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:191` — `EXIT(FALSE);`
- **exit** — CASE (COPYSTR(Formula,1,1)) ELSE → IF (NOT ParseInt(Formula,Int,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:195` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:198` — `EXIT(TRUE);`

---

### Table 334.ParseToken

- Depth: 3
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseRange → Table 334.ParseToken
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (COPYSTR(Formula,1,STRLEN(Token)) <> Token) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:286` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:288` — `EXIT(TRUE)`

---

### Table 334.ParseType

- Depth: 3
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseFormula → Table 334.ParseType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE (ReadToken(Formula)) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:226` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:228` — `EXIT(TRUE);`

---

### Table 334.ParseInt

- Depth: 4
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseFormula → Table 334.ParseSignedInteger → Table 334.ParseInt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table334.txt:210` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:213` — `EXIT(AllowNotInt);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:215` — `EXIT(TRUE);`

---

### Table 334.ReadToken

- Depth: 4
- Call path: Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula → Table 334.ParseFormula → Table 334.ParseType → Table 334.ReadToken
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:299` — `EXIT(Token);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table334.txt:305` — `EXIT(Token);`

---

## 4. Condition-to-data lineage

### Codeunit 8.AccPeriodEndDate

IF condition: AccountingPeriod.FIND('>')
- Source: Codeunit8.txt:314
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodGetPeriod

CASE condition: TRUE
- Source: Codeunit8.txt:321
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccountingPeriod.FIND('>')
- Source: Codeunit8.txt:332
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (AccPeriodNo < 0)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodStartEnd

IF condition: Formula = ''
- Source: Codeunit8.txt:267
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccountingPeriod.FIND('+')
- Source: Codeunit8.txt:275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
  - Incoming path 2: IF (Formula = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Steps < 0
- Source: Codeunit8.txt:277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT AccountingPeriod.FIND('+')) = True
    - Unresolved incoming values: Steps
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT AccountingPeriod.FIND('+')) = True
    - Unresolved incoming values: Steps
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Type
- Source: Codeunit8.txt:284
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT(Steps) <> Steps
- Source: Codeunit8.txt:287
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = False -> IF (NOT AccountingPeriod.FIND('+')) = False -> CASE Type IN (Type::Period)
    - Unresolved incoming values: Steps
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodStartOrEnd

CASE condition: RangeType
- Source: Codeunit8.txt:346
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndDate
- Source: Codeunit8.txt:354
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE RangeType IN (RangeType::CP)
    - Unresolved incoming values: EndDate
  - Incoming path 2: CASE RangeType IN (RangeType::LP)
    - Unresolved incoming values: EndDate
  - Incoming path 3: CASE RangeType IN (RangeType::Int)
    - Unresolved incoming values: EndDate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcCell

IF condition: EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")
- Source: Codeunit8.txt:420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLayout.GETFILTERS) OR          (OldAccSchedLineName <> AccSchedLine."Schedule Name") OR          (OldColumnLayoutName <> ColumnLayout."Column …
- Source: Codeunit8.txt:430
- Table field references:
  - AccSchedLine.GETFILTERS: unresolved (field_not_found)
  - ColumnLayout.GETFILTERS: unresolved (field_not_found)
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
  - ColumnLayout -> Table 334 (Column Layout).Column Layout Name [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True
    - Unresolved incoming values: OldAccSchedLineFilters, AccSchedLine.GETFILTERS, OldColumnLayoutFilters, ColumnLayout.GETFILTERS, OldAccSchedLineName, AccSchedLine."Schedule Name", OldColumnLayoutName, ColumnLayout."Column Layout Name" (+3 more)
  - Incoming path 2: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = False
    - Unresolved incoming values: OldAccSchedLineFilters, AccSchedLine.GETFILTERS, OldColumnLayoutFilters, ColumnLayout.GETFILTERS, OldAccSchedLineName, AccSchedLine."Schedule Name", OldColumnLayoutName, ColumnLayout."Column Layout Name" (+3 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Show Opposite Sign"
- Source: Codeunit8.txt:457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = True
  - Incoming path 2: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = False -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = True
  - Incoming path 3: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Show Opposite Sign"
- Source: Codeunit8.txt:460
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Show Opposite Sign [Field 26, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = True -> IF ("Show Opposite Sign") = True
    - Unresolved incoming values: AccSchedLine."Show Opposite Sign"
  - Incoming path 2: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = False -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = True -> IF ("Show Opposite Sign") = True
    - Unresolved incoming values: AccSchedLine."Show Opposite Sign"
  - Incoming path 3: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = False -> IF ("Show Opposite Sign") = True
    - Unresolved incoming values: AccSchedLine."Show Opposite Sign"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcCellValue

IF condition: AccSchedLine.Totaling <> ''
- Source: Codeunit8.txt:473
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling [Field 5, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedLine.Totaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")
- Source: Codeunit8.txt:474
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Line No. [Field 2, Integer]
  - ColumnLayout -> Table 334 (Column Layout).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True
    - Unresolved incoming values: AccSchedLine."Line No.", ColumnLayout."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula
- Source: Codeunit8.txt:479
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Column Type [Field 5, Option]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False
    - Unresolved incoming values: ColumnLayout."Column Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine."Totaling Type"::"Set Base For Percent"]
- Source: Codeunit8.txt:484
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Formula - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Option member: Totaling Type::Set Base For Percent - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False
    - Unresolved incoming values: AccSchedLine."Totaling Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)
- Source: Codeunit8.txt:491
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False
    - Unresolved incoming values: StartDate, EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts",AccSchedLine."Totaling Type"::"Total Accounts"]
- Source: Codeunit8.txt:495
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Posting Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Option member: Totaling Type::Total Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False
    - Unresolved incoming values: AccSchedLine."Totaling Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND                      (STRLEN(AccSchedLine.Totaling) <= MAXSTRLEN(GLAcc.Totaling)) AND (STRPOS(AccSchedLine.Totaling,'*') = 0)
- Source: Codeunit8.txt:501
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling [Field 5, Text250]
  - GLAcc -> Table 15 (G/L Account).Totaling [Field 34, Text250]
- Option member: Totaling Type::Posting Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling, GLAcc.Totaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.FIND('-')
- Source: Codeunit8.txt:508
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSchedLine."Totaling Type"::"Cost Type Total"]
- Source: Codeunit8.txt:514
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Cost Type - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Option member: Totaling Type::Cost Type Total - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type"
  - Incoming path 2: IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type"
  - Incoming path 3: IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False
    - Unresolved incoming values: AccSchedLine."Totaling Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                      (STRLEN(AccSchedLine.Totaling) <= MAXSTRLEN(GLAcc.Totaling)) AND (STRPOS(AccSchedLine.Totaling,'*') = 0)
- Source: Codeunit8.txt:521
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling [Field 5, Text250]
  - GLAcc -> Table 15 (G/L Account).Totaling [Field 34, Text250]
- Option member: Totaling Type::Cost Type - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling, GLAcc.Totaling
  - Incoming path 2: IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling, GLAcc.Totaling
  - Incoming path 3: IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling, GLAcc.Totaling
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.FIND('-')
- Source: Codeunit8.txt:528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = False
  - Incoming path 2: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = False
  - Incoming path 3: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts",AccSchedLine."Totaling Type"::"Cash Flow Total Accounts"]
- Source: Codeunit8.txt:535
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Cash Flow Entry Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Option member: Totaling Type::Cash Flow Total Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type"
  - Incoming path 2: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type"
  - Incoming path 3: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND                      (STRLEN(AccSchedLine.Totaling) <= 30)
- Source: Codeunit8.txt:541
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling [Field 5, Text250]
- Option member: Totaling Type::Cash Flow Entry Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling
  - Incoming path 2: IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling
  - Incoming path 3: IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True
    - Unresolved incoming values: AccSchedLine."Totaling Type", AccSchedLine.Totaling
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CFAccount.FIND('-')
- Source: Codeunit8.txt:548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND      …) = False
  - Incoming path 2: IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND      …) = False
  - Incoming path 3: IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND      …) = False
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcCFAccount

IF condition: AccSchedName.Name <> AccSchedLine."Schedule Name"
- Source: Codeunit8.txt:937
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName.Name, AccSchedLine."Schedule Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)
- Source: Codeunit8.txt:940
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula
- Source: Codeunit8.txt:943
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Column Type [Field 5, Option]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True
    - Unresolved incoming values: ColumnLayout."Column Type"
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True
    - Unresolved incoming values: ColumnLayout."Column Type"
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False
    - Unresolved incoming values: ColumnLayout."Column Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ColumnLayout."Ledger Entry Type"
- Source: Codeunit8.txt:944
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" = ''
- Source: Codeunit8.txt:947
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries)
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CFAccount.Totaling = ''
- Source: Codeunit8.txt:952
- Table field references:
  - CFAccount -> Table 841 (Cash Flow Account).Totaling [Field 34, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: CFAccount.Totaling
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False
    - Unresolved incoming values: CFAccount.Totaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ColumnLayout."Amount Type"
- Source: Codeunit8.txt:967
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ColumnLayout."Amount Type"
- Source: Codeunit8.txt:1002
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcColumnDates

IF condition: (FORMAT(ComparisonDateFormula) <> '0') AND (FORMAT(ComparisonDateFormula) <> '')
- Source: Codeunit8.txt:1853
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ComparisonDateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StartDate = CALCDATE('<-CM>',StartDate)) AND            (FromDate = CALCDATE('<-CM>',FromDate)) AND            (EndDate = CALCDATE('<CM>',EndDate))
- Source: Codeunit8.txt:1856
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((FORMAT(ComparisonDateFormula) <> '0') AND (FORMAT(ComparisonDateFormula) <> '')) = True
    - Unresolved incoming values: StartDate, FromDate, EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ComparisonPeriodFormula <> ''
- Source: Codeunit8.txt:1863
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((FORMAT(ComparisonDateFormula) <> '0') AND (FORMAT(ComparisonDateFormula) <> '')) = False
    - Unresolved incoming values: ComparisonPeriodFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcCostType

IF condition: AccSchedName.Name <> AccSchedLine."Schedule Name"
- Source: Codeunit8.txt:1611
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName.Name, AccSchedLine."Schedule Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)
- Source: Codeunit8.txt:1614
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula
- Source: Codeunit8.txt:1620
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Column Type [Field 5, Option]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True
    - Unresolved incoming values: ColumnLayout."Column Type"
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True
    - Unresolved incoming values: ColumnLayout."Column Type"
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False
    - Unresolved incoming values: ColumnLayout."Column Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries
- Source: Codeunit8.txt:1622
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Option member: Ledger Entry Type::Entries - resolved; allowed values: Entries, Budget Entries
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.Totaling = ''
- Source: Codeunit8.txt:1628
- Table field references:
  - CostType -> Table 1103 (Cost Type).Totaling [Field 34, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True
    - Unresolved incoming values: CostType.Totaling
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True
    - Unresolved incoming values: CostType.Totaling
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True
    - Unresolved incoming values: CostType.Totaling
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: Codeunit8.txt:1643
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:1646
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:1657
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:1659
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:1663
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:1673
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:1675
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:1679
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries"
- Source: Codeunit8.txt:1690
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Option member: Ledger Entry Type::Budget Entries - resolved; allowed values: Entries, Budget Entries
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE AmountType IN (AmountType::"Net Amount") -> CASE 
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
  - Incoming path 2: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = True -> CASE 
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
  - Incoming path 3: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = False -> CASE 
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.Totaling = ''
- Source: Codeunit8.txt:1694
- Table field references:
  - CostType -> Table 1103 (Cost Type).Totaling [Field 34, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE AmountType IN (AmountType::"Net Amount") -> CASE  -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries") = True
    - Unresolved incoming values: CostType.Totaling
  - Incoming path 2: IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = True -> CASE  -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries") = True
    - Unresolved incoming values: CostType.Totaling
  - Incoming path 3: IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = False -> CASE  -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries") = True
    - Unresolved incoming values: CostType.Totaling
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: Codeunit8.txt:1715
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostBudgEntry.Amount > 0
- Source: Codeunit8.txt:1719
- Table field references:
  - CostBudgEntry -> Table 1109 (Cost Budget Entry).Amount [Field 7, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CostBudgEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostBudgEntry.Amount < 0
- Source: Codeunit8.txt:1722
- Table field references:
  - CostBudgEntry -> Table 1109 (Cost Budget Entry).Amount [Field 7, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CostBudgEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:1728
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: TestBalance
  - Incoming path 2: CASE 
    - Unresolved incoming values: TestBalance
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TestBalance
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance"
- Source: Codeunit8.txt:1729
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Show [Field 16, Option]
- Option member: Show::When Positive Balance - resolved; allowed values: Yes, No, If Any Column Not Zero, When Positive Balance, When Negative Balance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = True -> IF (CostType.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (TestBalance) = True
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 2: CASE  -> IF (TestBalance) = True
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 3: CASE  -> CASE  -> IF (TestBalance) = True
    - Unresolved incoming values: AccSchedLine.Show
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Balance < 0
- Source: Codeunit8.txt:1730
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostType.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Balance := CostBudgEntry.Amount (source line 1725)
      - Upstream CostBudgEntry.Amount has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Balance := CostBudgEntry.Amount (source line 1725)
      - Upstream CostBudgEntry.Amount has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Balance := CostBudgEntry.Amount (source line 1725)
      - Upstream CostBudgEntry.Amount has no tracked assignment on this path
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance"
- Source: Codeunit8.txt:1732
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Show [Field 16, Option]
- Option member: Show::When Negative Balance - resolved; allowed values: Yes, No, If Any Column Not Zero, When Positive Balance, When Negative Balance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 2: CASE 
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 3: CASE 
    - Unresolved incoming values: AccSchedLine.Show
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Balance > 0
- Source: Codeunit8.txt:1733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") = True
    - Unresolved incoming values: Balance
  - Incoming path 2: CASE  -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") = True
    - Unresolved incoming values: Balance
  - Incoming path 3: CASE  -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") = True
    - Unresolved incoming values: Balance
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcFieldError

IF condition: AccSchedCellValue.FINDFIRST
- Source: Codeunit8.txt:2115
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedCellValue.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit8.txt:2116
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcGLAcc

IF condition: AccSchedName.Name <> AccSchedLine."Schedule Name"
- Source: Codeunit8.txt:579
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName.Name, AccSchedLine."Schedule Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)
- Source: Codeunit8.txt:582
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula
- Source: Codeunit8.txt:586
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Column Type [Field 5, Option]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True
    - Unresolved incoming values: ColumnLayout."Column Type"
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True
    - Unresolved incoming values: ColumnLayout."Column Type"
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False
    - Unresolved incoming values: ColumnLayout."Column Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ColumnLayout."Ledger Entry Type"
- Source: Codeunit8.txt:589
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" = ''
- Source: Codeunit8.txt:592
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries)
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseDimFilter
- Source: Codeunit8.txt:602
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: UseDimFilter
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False
    - Unresolved incoming values: UseDimFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.Totaling = ''
- Source: Codeunit8.txt:606
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Totaling [Field 34, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (UseDimFilter) = True
    - Unresolved incoming values: GLAcc.Totaling
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = True
    - Unresolved incoming values: GLAcc.Totaling
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (UseDimFilter) = False
    - Unresolved incoming values: GLAcc.Totaling
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: Codeunit8.txt:622
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:625
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:636
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:637
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:644
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:654
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:655
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:662
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: Codeunit8.txt:699
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:753
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (AmountType::"Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:770
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:778
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (ColumnLayout."Amount Type"::"Eliminated Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:785
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (ColumnLayout."Amount Type"::"Eliminated Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:792
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (ColumnLayout."Amount Type"::"Eliminated Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.Totaling = ''
- Source: Codeunit8.txt:813
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Totaling [Field 34, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (UseDimFilter) = True -> IF (GLAcc.Totaling = '') = True -> CASE  -> CASE 
    - Unresolved incoming values: GLAcc.Totaling
  - Incoming path 2: IF (AccSchedName."Analysis View Name" = '') = True -> IF (UseDimFilter) = True -> IF (GLAcc.Totaling = '') = True -> CASE AmountType IN (AmountType::"Debit Amount") -> CASE  -> CASE 
    - Unresolved incoming values: GLAcc.Totaling
  - Incoming path 3: IF (AccSchedName."Analysis View Name" = '') = True -> IF (UseDimFilter) = True -> IF (GLAcc.Totaling = '') = True -> CASE AmountType IN (AmountType::"Credit Amount") -> CASE  -> CASE 
    - Unresolved incoming values: GLAcc.Totaling
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: Codeunit8.txt:831
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: Codeunit8.txt:841
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - ColValue := Amount (source line 840)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: Codeunit8.txt:848
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - ColValue := -Amount (source line 847)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: Codeunit8.txt:881
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: Codeunit8.txt:891
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - ColValue := Amount (source line 890)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: Codeunit8.txt:898
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - ColValue := -Amount (source line 897)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: Codeunit8.txt:904
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName."Analysis View Name" = '') = True -> IF (UseDimFilter) = True -> IF (GLAcc.Totaling = '') = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: CalcAddCurr
  - Incoming path 2: IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: CalcAddCurr
  - Incoming path 3: CASE  -> CASE  -> IF (GLAcc.Totaling = '') = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: CalcAddCurr
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetupRead
- Source: Codeunit8.txt:905
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseDimFilter) = True -> IF (GLAcc.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (CalcAddCurr) = True
    - Unresolved incoming values: GLSetupRead
  - Incoming path 2: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> CASE  -> CASE  -> CASE  -> IF (CalcAddCurr) = True
    - Unresolved incoming values: GLSetupRead
  - Incoming path 3: CASE  -> IF (GLAcc.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (CalcAddCurr) = True
    - Unresolved incoming values: GLSetupRead
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Codeunit8.txt:908
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (CalcAddCurr) = True -> IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> CASE  -> CASE  -> CASE  -> IF (CalcAddCurr) = True -> IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (GLAcc.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (CalcAddCurr) = True -> IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Codeunit8.txt:911
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> CASE  -> CASE 
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> CASE  -> CASE 
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = True -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> CASE  -> CASE 
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: Codeunit8.txt:918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TestBalance
  - Incoming path 2: CASE 
    - Unresolved incoming values: TestBalance
  - Incoming path 3: CASE 
    - Unresolved incoming values: TestBalance
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance"
- Source: Codeunit8.txt:919
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Show [Field 16, Option]
- Option member: Show::When Positive Balance - resolved; allowed values: Yes, No, If Any Column Not Zero, When Positive Balance, When Negative Balance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TestBalance) = True
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 2: CASE  -> IF (TestBalance) = True
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 3: CASE  -> IF (TestBalance) = True
    - Unresolved incoming values: AccSchedLine.Show
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Balance < 0
- Source: Codeunit8.txt:920
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Unresolved incoming values: Balance
  - Incoming path 2: CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Unresolved incoming values: Balance
  - Incoming path 3: CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Unresolved incoming values: Balance
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance"
- Source: Codeunit8.txt:922
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Show [Field 16, Option]
- Option member: Show::When Negative Balance - resolved; allowed values: Yes, No, If Any Column Not Zero, When Positive Balance, When Negative Balance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 2: CASE 
    - Unresolved incoming values: AccSchedLine.Show
  - Incoming path 3: CASE 
    - Unresolved incoming values: AccSchedLine.Show
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Balance > 0
- Source: Codeunit8.txt:923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") = True
    - Unresolved incoming values: Balance
  - Incoming path 2: CASE  -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") = True
    - Unresolved incoming values: Balance
  - Incoming path 3: CASE  -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") = True
    - Unresolved incoming values: Balance
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CheckAnalysisView

IF condition: NOT AnalysisViewRead
- Source: Codeunit8.txt:186
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSchedName <> AccSchedName.Name
- Source: Codeunit8.txt:188
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True
    - Unresolved incoming values: CurrentSchedName, AccSchedName.Name
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestColumnName
- Source: Codeunit8.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True
    - Unresolved incoming values: TestColumnName
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False
    - Unresolved incoming values: TestColumnName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentColumnName <> ColumnLayoutName.Name
- Source: Codeunit8.txt:193
- Table field references:
  - ColumnLayoutName -> Table 333 (Column Layout Name).Name [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True
    - Unresolved incoming values: CurrentColumnName, ColumnLayoutName.Name
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True
    - Unresolved incoming values: CurrentColumnName, ColumnLayoutName.Name
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" = ''
- Source: Codeunit8.txt:197
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True
    - Unresolved incoming values: AccSchedName."Analysis View Name"
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True
    - Unresolved incoming values: AccSchedName."Analysis View Name"
  - Incoming path 3: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = False
    - Unresolved incoming values: AccSchedName."Analysis View Name"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetupRead
- Source: Codeunit8.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: GLSetupRead
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: GLSetupRead
  - Incoming path 3: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = False -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: GLSetupRead
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name"
- Source: Codeunit8.txt:206
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
  - ColumnLayoutName -> Table 333 (Column Layout Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True
    - Unresolved incoming values: AccSchedName."Analysis View Name", ColumnLayoutName."Analysis View Name"
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True
    - Unresolved incoming values: AccSchedName."Analysis View Name", ColumnLayoutName."Analysis View Name"
  - Incoming path 3: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = False -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True
    - Unresolved incoming values: AccSchedName."Analysis View Name", ColumnLayoutName."Analysis View Name"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout2.FIND('-')
- Source: Codeunit8.txt:209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True
  - Incoming path 2: IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True
  - Incoming path 3: IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = False -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnyColumnDimensions
- Source: Codeunit8.txt:217
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True -> IF (ColumnLayout2.FIND('-')) = True
    - Unresolved incoming values: AnyColumnDimensions
  - Incoming path 2: IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True -> IF (ColumnLayout2.FIND('-')) = True
    - Unresolved incoming values: AnyColumnDimensions
  - Incoming path 3: IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = False -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True -> IF (ColumnLayout2.FIND('-')) = True
    - Unresolved incoming values: AnyColumnDimensions
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CheckColumnTemplateName

IF condition: NOT ColumnLayoutName.GET(CurrentColumnName)
- Source: Codeunit8.txt:128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentColumnName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ColumnLayoutName.FINDFIRST
- Source: Codeunit8.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ColumnLayoutName.GET(CurrentColumnName)) = True
    - Unresolved incoming values: ColumnLayoutName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CheckTemplateName

IF condition: NOT AccSchedName.GET(CurrentSchedName)
- Source: Codeunit8.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSchedName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccSchedName.FINDFIRST
- Source: Codeunit8.txt:78
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AccSchedName.GET(CurrentSchedName)) = True
    - Unresolved incoming values: AccSchedName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ConflictAmountType

IF condition: (ColumnLayoutAmtType = AccSchedLine."Amount Type") OR          (AccSchedLine."Amount Type" = AccSchedLine."Amount Type"::"Net Amount")
- Source: Codeunit8.txt:1899
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Amount Type [Field 28, Option]
- Option member: Amount Type::Net Amount - resolved; allowed values: Net Amount, Debit Amount, Credit Amoun
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayoutAmtType, AccSchedLine."Amount Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutAmtType = ColumnLayoutAmtType::"Net Amount"
- Source: Codeunit8.txt:1904
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ColumnLayoutAmtType = AccSchedLine."Amount Type") OR          (AccSchedLine."Amount Type" = AccSch…) = False
    - Unresolved incoming values: ColumnLayoutAmtType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ConvDimTotalingFilter

IF condition: CostAccSetup.GET
- Source: Codeunit8.txt:1556
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostAccSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimTotaling = ''
- Source: Codeunit8.txt:1557
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True
    - Unresolved incoming values: DimTotaling
  - Incoming path 2: IF (CostAccSetup.GET) = False
    - Unresolved incoming values: DimTotaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DimNo
- Source: Codeunit8.txt:1562
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimCode = ''
- Source: Codeunit8.txt:1576
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (1)
    - DimCode := AnalysisView."Dimension 1 Code" (source line 1564)
      - Upstream AnalysisView."Dimension 1 Code" has no tracked assignment on this path
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (2)
    - DimCode := AnalysisView."Dimension 2 Code" (source line 1566)
      - Upstream AnalysisView."Dimension 2 Code" has no tracked assignment on this path
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (3)
    - DimCode := AnalysisView."Dimension 3 Code" (source line 1568)
      - Upstream AnalysisView."Dimension 3 Code" has no tracked assignment on this path
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FIND('-')
- Source: Codeunit8.txt:1581
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (1) -> IF (DimCode = '') = True
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (2) -> IF (DimCode = '') = True
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (3) -> IF (DimCode = '') = True
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValTotaling AND (DimVal.Totaling <> '')
- Source: Codeunit8.txt:1586
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Totaling [Field 5, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (1) -> IF (DimCode = '') = True -> IF (DimVal.FIND('-')) = True
    - Unresolved incoming values: DimValTotaling, DimVal.Totaling
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (2) -> IF (DimCode = '') = True -> IF (DimVal.FIND('-')) = True
    - Unresolved incoming values: DimValTotaling, DimVal.Totaling
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (3) -> IF (DimCode = '') = True -> IF (DimVal.FIND('-')) = True
    - Unresolved incoming values: DimValTotaling, DimVal.Totaling
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(ResultFilter) + STRLEN(DimVal.Totaling) + 1 > MAXSTRLEN(ResultFilter)
- Source: Codeunit8.txt:1587
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Totaling [Field 5, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (1) -> IF (DimCode = '') = True -> IF (DimVal.FIND('-')) = True -> IF (DimValTotaling AND (DimVal.Totaling <> '')) = True
    - Unresolved incoming values: ResultFilter, DimVal.Totaling
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (2) -> IF (DimCode = '') = True -> IF (DimVal.FIND('-')) = True -> IF (DimValTotaling AND (DimVal.Totaling <> '')) = True
    - Unresolved incoming values: ResultFilter, DimVal.Totaling
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (3) -> IF (DimCode = '') = True -> IF (DimVal.FIND('-')) = True -> IF (DimValTotaling AND (DimVal.Totaling <> '')) = True
    - Unresolved incoming values: ResultFilter, DimVal.Totaling
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultFilter <> ''
- Source: Codeunit8.txt:1589
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE 
    - Unresolved incoming values: ResultFilter
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE 
    - Unresolved incoming values: ResultFilter
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE 
    - Unresolved incoming values: ResultFilter
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValTotaling
- Source: Codeunit8.txt:1595
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DimValTotaling
  - Incoming path 2: CASE 
    - Unresolved incoming values: DimValTotaling
  - Incoming path 3: CASE 
    - Unresolved incoming values: DimValTotaling
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CopyColumnsToTemp

IF condition: ColumnLayout.FIND('-')
- Source: Codeunit8.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempColumnLayout.FIND('-')
- Source: Codeunit8.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout.FIND('-')) = True
  - Incoming path 2: IF (ColumnLayout.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.DrillDown

IF condition: ErrorType <> ErrorType::None
- Source: Codeunit8.txt:1919
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ErrorType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]
- Source: Codeunit8.txt:1926
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ErrorType <> ErrorType::None) = True
  - Incoming path 2: IF (ErrorType <> ErrorType::None) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Totaling = ''
- Source: Codeunit8.txt:1935
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ErrorType <> ErrorType::None) = True -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = True
    - Unresolved incoming values: Totaling
  - Incoming path 2: IF (ErrorType <> ErrorType::None) = False -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = True
    - Unresolved incoming values: Totaling
  - Incoming path 3: IF (ErrorType <> ErrorType::None) = True -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = False
    - Unresolved incoming values: Totaling
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Totaling Type" IN ["Totaling Type"::"Cash Flow Entry Accounts","Totaling Type"::"Cash Flow Total Accounts"]
- Source: Codeunit8.txt:1938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ErrorType <> ErrorType::None) = True -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = True -> IF (Totaling = '') = True
  - Incoming path 2: IF (ErrorType <> ErrorType::None) = False -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = True -> IF (Totaling = '') = True
  - Incoming path 3: IF (ErrorType <> ErrorType::None) = True -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = False -> IF (Totaling = '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.DrillDownOnCFAccount

IF condition: AccSchedName."Analysis View Name" = ''
- Source: Codeunit8.txt:2041
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.DrillDownOnGLAccount

IF condition: AccSchedName."Analysis View Name" = ''
- Source: Codeunit8.txt:1977
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.EvaluateExpression

IF condition: CallLevel > 25
- Source: Codeunit8.txt:1219
- Assignment provenance: path_specific; symbolic only, not evaluated
    - CallLevel := CallLevel + 1 (source line 1218)
      - Depends on CallLevel assigned CallLevel + 1 at line 1218
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(Expression) > 0
- Source: Codeunit8.txt:1224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True
    - Expression := DELCHR(Expression,'<>',' ') (source line 1223)
      - Depends on Expression assigned DELCHR(Expression,'<>',' ') at line 1223
  - Incoming path 2: IF (CallLevel > 25) = False
    - Expression := DELCHR(Expression,'<>',' ') (source line 1223)
      - Depends on Expression assigned DELCHR(Expression,'<>',' ') at line 1223
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Expression[i] = ')'
- Source: Codeunit8.txt:1235
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True
    - Unresolved incoming values: Expression, i
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True
    - Unresolved incoming values: Expression, i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])
- Source: Codeunit8.txt:1237
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True
    - Parantheses := Parantheses - 1 (source line 1236)
      - Depends on Parantheses assigned Parantheses - 1 at line 1236
    - Unresolved incoming values: Expression, i, Operators, OperatorNo
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True
    - Parantheses := Parantheses - 1 (source line 1236)
      - Depends on Parantheses assigned Parantheses - 1 at line 1236
    - Unresolved incoming values: Expression, i, Operators, OperatorNo
  - Incoming path 3: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False
    - Unresolved incoming values: Parantheses, Expression, i, Operators, OperatorNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsExpression
- Source: Codeunit8.txt:1242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True
    - Unresolved incoming values: IsExpression
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True
    - Unresolved incoming values: IsExpression
  - Incoming path 3: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True
    - Unresolved incoming values: IsExpression
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsExpression
- Source: Codeunit8.txt:1245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True
    - Unresolved incoming values: IsExpression
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True
    - Unresolved incoming values: IsExpression
  - Incoming path 3: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True
    - Unresolved incoming values: IsExpression
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 1
- Source: Codeunit8.txt:1246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True
    - Unresolved incoming values: i
  - Incoming path 3: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True
    - Unresolved incoming values: i
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i < STRLEN(Expression)
- Source: Codeunit8.txt:1250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True -> IF (i > 1) = True
    - Unresolved incoming values: i, Expression
  - Incoming path 2: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True -> IF (i > 1) = True
    - Unresolved incoming values: i, Expression
  - Incoming path 3: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True -> IF (i > 1) = True
    - Unresolved incoming values: i, Expression
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (RightOperand = '') AND (Operator = '%') AND NOT IsAccSchedLineExpression AND              (AccSchedLine."Totaling Type" <> AccSchedLine."Totaling Type"::"Set Base For Percent")
- Source: Codeunit8.txt:1258
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Set Base For Percent - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True -> IF (i > 1) = True -> IF (i < STRLEN(Expression)) = True
    - Unresolved incoming values: RightOperand, Operator, IsAccSchedLineExpression, AccSchedLine."Totaling Type"
  - Incoming path 2: IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True -> IF (i > 1) = True -> IF (i < STRLEN(Expression)) = True
    - Unresolved incoming values: RightOperand, Operator, IsAccSchedLineExpression, AccSchedLine."Totaling Type"
  - Incoming path 3: IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = True -> IF (i > 1) = True -> IF (i < STRLEN(Expression)) = True
    - Unresolved incoming values: RightOperand, Operator, IsAccSchedLineExpression, AccSchedLine."Totaling Type"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Operator
- Source: Codeunit8.txt:1271
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RightResult = 0
- Source: Codeunit8.txt:1275
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsExpression) = False -> IF (IsExpression) = True -> IF (i > 1) = False -> IF (i < STRLEN(Expression)) = False -> IF ((RightOperand = '') AND (Operator = '%') AND NOT IsAccSchedLineExpression AND              (AccSche…) = False -> CASE Operator IN ('%')
    - RightResult := EvaluateExpression(                 IsAccSchedLineExpression,RightOperand,AccSchedLine,ColumnLayout,CalcAddCurr) (source line 1268)
      - Upstream IsAccSchedLineExpression has no tracked assignment on this path
      - Upstream RightOperand has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RightResult = 0
- Source: Codeunit8.txt:1283
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsExpression) = False -> IF (IsExpression) = True -> IF (i > 1) = False -> IF (i < STRLEN(Expression)) = False -> IF ((RightOperand = '') AND (Operator = '%') AND NOT IsAccSchedLineExpression AND              (AccSche…) = False -> CASE Operator IN ('/')
    - RightResult := EvaluateExpression(                 IsAccSchedLineExpression,RightOperand,AccSchedLine,ColumnLayout,CalcAddCurr) (source line 1268)
      - Upstream IsAccSchedLineExpression has no tracked assignment on this path
      - Upstream RightOperand has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')
- Source: Codeunit8.txt:1294
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False
    - Unresolved incoming values: Expression
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False
    - Unresolved incoming values: Expression
  - Incoming path 3: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False
    - Unresolved incoming values: Expression
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (STRLEN(Expression) > 10) AND (NOT IsFilter)
- Source: Codeunit8.txt:1307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False
    - IsFilter := (STRPOS(Expression,'..') +                STRPOS(Expression,'|') +                STRPOS(Expression,'<') +                STRPOS(Expression,'>') +                STRPOS(Expression,'&') +                STRPOS(Expression,'=') > 0) (source line 1300)
      - Upstream Expression has no tracked assignment on this path
    - Unresolved incoming values: Expression
  - Incoming path 2: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False
    - IsFilter := (STRPOS(Expression,'..') +                STRPOS(Expression,'|') +                STRPOS(Expression,'<') +                STRPOS(Expression,'>') +                STRPOS(Expression,'&') +                STRPOS(Expression,'=') > 0) (source line 1300)
      - Upstream Expression has no tracked assignment on this path
    - Unresolved incoming values: Expression
  - Incoming path 3: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False
    - IsFilter := (STRPOS(Expression,'..') +                STRPOS(Expression,'|') +                STRPOS(Expression,'<') +                STRPOS(Expression,'>') +                STRPOS(Expression,'&') +                STRPOS(Expression,'=') > 0) (source line 1300)
      - Upstream Expression has no tracked assignment on this path
    - Unresolved incoming values: Expression
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAccSchedLineExpression
- Source: Codeunit8.txt:1310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False
    - Unresolved incoming values: IsAccSchedLineExpression
  - Incoming path 2: IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False
    - Unresolved incoming values: IsAccSchedLineExpression
  - Incoming path 3: IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False
    - Unresolved incoming values: IsAccSchedLineExpression
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine.FIND('-')
- Source: Codeunit8.txt:1314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True
  - Incoming path 2: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True
  - Incoming path 3: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsFilter OR (NOT EVALUATE(Result,Expression))
- Source: Codeunit8.txt:1320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True -> IF (AccSchedLine.FIND('-')) = True
    - Unresolved incoming values: IsFilter, Result, Expression
  - Incoming path 2: IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True -> IF (AccSchedLine.FIND('-')) = True
    - Unresolved incoming values: IsFilter, Result, Expression
  - Incoming path 3: IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True -> IF (AccSchedLine.FIND('-')) = True
    - Unresolved incoming values: IsFilter, Result, Expression
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout.FIND('-')
- Source: Codeunit8.txt:1326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False
  - Incoming path 2: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False
  - Incoming path 3: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsFilter OR (NOT EVALUATE(Result,Expression))
- Source: Codeunit8.txt:1332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False -> IF (ColumnLayout.FIND('-')) = True
    - Unresolved incoming values: IsFilter, Result, Expression
  - Incoming path 2: IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False -> IF (ColumnLayout.FIND('-')) = True
    - Unresolved incoming values: IsFilter, Result, Expression
  - Incoming path 3: IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False -> IF (ColumnLayout.FIND('-')) = True
    - Unresolved incoming values: IsFilter, Result, Expression
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ExchangeAmtAddCurrToLCY

IF condition: NOT GLSetupRead
- Source: Codeunit8.txt:1499
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FindEndOfFiscalYear

IF condition: AccountingPeriod.FINDFIRST
- Source: Codeunit8.txt:249
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FindFiscalYear

IF condition: AccountingPeriod.FINDLAST
- Source: Codeunit8.txt:236
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FindPeriod

IF condition: NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)
- Source: Codeunit8.txt:2099
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Calendar, PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GETRANGEMIN("Date Filter") = GETRANGEMAX("Date Filter")
- Source: Codeunit8.txt:2105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True
  - Incoming path 2: IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FormatCellAsText

IF condition: (ValueAsText <> '') AND          (ColumnLayout2."Column Type" = ColumnLayout2."Column Type"::Formula) AND          (STRPOS(ColumnLayout2.Formula,'%') > 1)
- Source: Codeunit8.txt:1347
- Table field references:
  - ColumnLayout2 -> Table 334 (Column Layout).Column Type [Field 5, Option]
  - ColumnLayout2 -> Table 334 (Column Layout).Formula [Field 8, Code80]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ValueAsText := MatrixMgt.FormatValue(Value,ColumnLayout2."Rounding Factor",CalcAddCurr) (source line 1345)
      - Upstream Value has no tracked assignment on this path
      - Upstream ColumnLayout2."Rounding Factor" has no tracked assignment on this path
    - Unresolved incoming values: ColumnLayout2."Column Type", ColumnLayout2.Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.GetAnalysisAmount

IF condition: AnalysisView.FIND('-')
- Source: Codeunit8.txt:2137
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.GetBasePercentLine

IF condition: BasePercentLine[1] = 0
- Source: Codeunit8.txt:394
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BasePercentLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.GetDimTotalingFilter

IF condition: DimTotaling = ''
- Source: Codeunit8.txt:1523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimTotaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 0
- Source: Codeunit8.txt:1528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (DimTotaling = '') = False
    - Unresolved incoming values: i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i < STRLEN(DimTotaling2)
- Source: Codeunit8.txt:1530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True
    - Unresolved incoming values: i, DimTotaling2
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True
    - Unresolved incoming values: i, DimTotaling2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultFilter2 <> ''
- Source: Codeunit8.txt:1537
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 1536)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 1536)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
  - Incoming path 3: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = False
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 1536)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)
- Source: Codeunit8.txt:1538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True -> IF (ResultFilter2 <> '') = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 1536)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
    - Unresolved incoming values: ResultFilter
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True -> IF (ResultFilter2 <> '') = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 1536)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
    - Unresolved incoming values: ResultFilter
  - Incoming path 3: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = False -> IF (ResultFilter2 <> '') = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 1536)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
    - Unresolved incoming values: ResultFilter
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultFilter <> ''
- Source: Codeunit8.txt:1541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True -> IF (ResultFilter2 <> '') = True -> IF (STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)) = True
    - Unresolved incoming values: ResultFilter
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True -> IF (ResultFilter2 <> '') = True -> IF (STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)) = True
    - Unresolved incoming values: ResultFilter
  - Incoming path 3: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = False -> IF (ResultFilter2 <> '') = True -> IF (STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)) = True
    - Unresolved incoming values: ResultFilter
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.InitBasePercents

IF condition: FIND('-')
- Source: Codeunit8.txt:369
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BaseIdx > ARRAYLEN(BasePercentLine)
- Source: Codeunit8.txt:373
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: BaseIdx, BasePercentLine
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: BaseIdx, BasePercentLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BaseIdx = 0
- Source: Codeunit8.txt:382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (BaseIdx > ARRAYLEN(BasePercentLine)) = True
    - Unresolved incoming values: BaseIdx
  - Incoming path 2: IF (FIND('-')) = False -> IF (BaseIdx > ARRAYLEN(BasePercentLine)) = True
    - Unresolved incoming values: BaseIdx
  - Incoming path 3: IF (FIND('-')) = True -> IF (BaseIdx > ARRAYLEN(BasePercentLine)) = False
    - Unresolved incoming values: BaseIdx
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.InsertCFAccounts

IF condition: CashFlowAccList.RUNMODAL = ACTION::LookupOK
- Source: Codeunit8.txt:1429
- Table field references:
  - CashFlowAccList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CashFlowAccList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccCounter > 0
- Source: Codeunit8.txt:1432
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True
    - AccCounter := CashFlowAcc.COUNT (source line 1431)
      - Upstream CashFlowAcc.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowAcc.FINDSET
- Source: Codeunit8.txt:1435
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True
    - Unresolved incoming values: CashFlowAcc.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowAcc."Account Type" IN                  [CashFlowAcc."Account Type"::Entry,CashFlowAcc."Account Type"::Total,CashFlowAcc."Account Type"::"End-Total"]
- Source: Codeunit8.txt:1441
- Table field references:
  - CashFlowAcc -> Table 841 (Cash Flow Account).Account Type [Field 4, Option]
- Option member: Account Type::Entry - resolved; allowed values: Entry, Heading, Total, Begin-Total, End-Total
- Option member: Account Type::Total - resolved; allowed values: Entry, Heading, Total, Begin-Total, End-Total
- Option member: Account Type::End-Total - resolved; allowed values: Entry, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CashFlowAcc.FINDSET) = True
    - Unresolved incoming values: CashFlowAcc."Account Type"
  - Incoming path 2: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CashFlowAcc.FINDSET) = False
    - Unresolved incoming values: CashFlowAcc."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowAcc."Account Type" IN                  [CashFlowAcc."Account Type"::Total,CashFlowAcc."Account Type"::"End-Total"]
- Source: Codeunit8.txt:1447
- Table field references:
  - CashFlowAcc -> Table 841 (Cash Flow Account).Account Type [Field 4, Option]
- Option member: Account Type::Total - resolved; allowed values: Entry, Heading, Total, Begin-Total, End-Total
- Option member: Account Type::End-Total - resolved; allowed values: Entry, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CashFlowAcc.FINDSET) = True -> IF (CashFlowAcc."Account Type" IN                  [CashFlowAcc."Account Type"::Entry,CashFlowAcc."Acco…) = True
    - Unresolved incoming values: CashFlowAcc."Account Type"
  - Incoming path 2: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CashFlowAcc.FINDSET) = False -> IF (CashFlowAcc."Account Type" IN                  [CashFlowAcc."Account Type"::Entry,CashFlowAcc."Acco…) = True
    - Unresolved incoming values: CashFlowAcc."Account Type"
  - Incoming path 3: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CashFlowAcc.FINDSET) = True -> IF (CashFlowAcc."Account Type" IN                  [CashFlowAcc."Account Type"::Entry,CashFlowAcc."Acco…) = False
    - Unresolved incoming values: CashFlowAcc."Account Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.InsertCostTypes

IF condition: CostTypeList.RUNMODAL = ACTION::LookupOK
- Source: Codeunit8.txt:1467
- Table field references:
  - CostTypeList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostTypeList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccCounter > 0
- Source: Codeunit8.txt:1470
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True
    - AccCounter := CostType.COUNT (source line 1469)
      - Upstream CostType.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.FINDSET
- Source: Codeunit8.txt:1473
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True
    - Unresolved incoming values: CostType.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.Type IN                  [CostType.Type::"Cost Type",CostType.Type::Total,CostType.Type::"End-Total"]
- Source: Codeunit8.txt:1479
- Table field references:
  - CostType.Type IN: unresolved (field_not_found)
  - CostType -> Table 1103 (Cost Type).Type [Field 4, Option]
- Option member: Type::Cost Type - resolved; allowed values: Cost Type, Heading, Total, Begin-Total, End-Total
- Option member: Type::Total - resolved; allowed values: Cost Type, Heading, Total, Begin-Total, End-Total
- Option member: Type::End-Total - resolved; allowed values: Cost Type, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CostType.FINDSET) = True
    - Unresolved incoming values: CostType.Type IN, CostType.Type
  - Incoming path 2: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CostType.FINDSET) = False
    - Unresolved incoming values: CostType.Type IN, CostType.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.Type IN                  [CostType.Type::Total,CostType.Type::"End-Total"]
- Source: Codeunit8.txt:1485
- Table field references:
  - CostType.Type IN: unresolved (field_not_found)
  - CostType -> Table 1103 (Cost Type).Type [Field 4, Option]
- Option member: Type::Total - resolved; allowed values: Cost Type, Heading, Total, Begin-Total, End-Total
- Option member: Type::End-Total - resolved; allowed values: Cost Type, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CostType.FINDSET) = True -> IF (CostType.Type IN                  [CostType.Type::"Cost Type",CostType.Type::Total,CostType.Type::"…) = True
    - Unresolved incoming values: CostType.Type IN, CostType.Type
  - Incoming path 2: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CostType.FINDSET) = False -> IF (CostType.Type IN                  [CostType.Type::"Cost Type",CostType.Type::Total,CostType.Type::"…) = True
    - Unresolved incoming values: CostType.Type IN, CostType.Type
  - Incoming path 3: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (CostType.FINDSET) = True -> IF (CostType.Type IN                  [CostType.Type::"Cost Type",CostType.Type::Total,CostType.Type::"…) = False
    - Unresolved incoming values: CostType.Type IN, CostType.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.InsertGLAccounts

IF condition: GLAccList.RUNMODAL = ACTION::LookupOK
- Source: Codeunit8.txt:1391
- Table field references:
  - GLAccList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAccList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccCounter > 0
- Source: Codeunit8.txt:1394
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True
    - AccCounter := GLAcc.COUNT (source line 1393)
      - Upstream GLAcc.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.FINDSET
- Source: Codeunit8.txt:1397
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True
    - Unresolved incoming values: GLAcc.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."Account Type" IN                  [GLAcc."Account Type"::Posting,GLAcc."Account Type"::Total,GLAcc."Account Type"::"End-Total"]
- Source: Codeunit8.txt:1403
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Account Type [Field 4, Option]
- Option member: Account Type::Posting - resolved; allowed values: Posting, Heading, Total, Begin-Total, End-Total
- Option member: Account Type::Total - resolved; allowed values: Posting, Heading, Total, Begin-Total, End-Total
- Option member: Account Type::End-Total - resolved; allowed values: Posting, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (GLAcc.FINDSET) = True
    - Unresolved incoming values: GLAcc."Account Type"
  - Incoming path 2: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (GLAcc.FINDSET) = False
    - Unresolved incoming values: GLAcc."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."Account Type" IN                  [GLAcc."Account Type"::Total,GLAcc."Account Type"::"End-Total"]
- Source: Codeunit8.txt:1409
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Account Type [Field 4, Option]
- Option member: Account Type::Total - resolved; allowed values: Posting, Heading, Total, Begin-Total, End-Total
- Option member: Account Type::End-Total - resolved; allowed values: Posting, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (GLAcc.FINDSET) = True -> IF (GLAcc."Account Type" IN                  [GLAcc."Account Type"::Posting,GLAcc."Account Type"::Total…) = True
    - Unresolved incoming values: GLAcc."Account Type"
  - Incoming path 2: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (GLAcc.FINDSET) = False -> IF (GLAcc."Account Type" IN                  [GLAcc."Account Type"::Posting,GLAcc."Account Type"::Total…) = True
    - Unresolved incoming values: GLAcc."Account Type"
  - Incoming path 3: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True -> IF (GLAcc.FINDSET) = True -> IF (GLAcc."Account Type" IN                  [GLAcc."Account Type"::Posting,GLAcc."Account Type"::Total…) = False
    - Unresolved incoming values: GLAcc."Account Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.LookupColumnName

IF condition: PAGE.RUNMODAL(0,ColumnLayoutName) <> ACTION::LookupOK
- Source: Codeunit8.txt:174
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayoutName, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.LookupName

IF condition: PAGE.RUNMODAL(0,AccSchedName) <> ACTION::LookupOK
- Source: Codeunit8.txt:109
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.MoveAccSchedLines

IF condition: AccSchedLine.FIND('+')
- Source: Codeunit8.txt:1880
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I > AccSchedLineNo
- Source: Codeunit8.txt:1883
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.FIND('+')) = True
    - AccSchedLineNo := AccSchedLine."Line No." (source line 1878)
      - Upstream AccSchedLine."Line No." has no tracked assignment on this path
    - Unresolved incoming values: I
  - Incoming path 2: IF (AccSchedLine.FIND('+')) = False
    - AccSchedLineNo := AccSchedLine."Line No." (source line 1878)
      - Upstream AccSchedLine."Line No." has no tracked assignment on this path
    - Unresolved incoming values: I
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCFAccColumnFilter

IF condition: (StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) AND              (EndDate = CALCDATE('<CM>',EndDate))
- Source: Codeunit8.txt:1126
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate, FromDate, EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Comparison Period Formula" <> ''
- Source: Codeunit8.txt:1135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = True
  - Incoming path 2: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Column Type"
- Source: Codeunit8.txt:1143
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1145
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance"
- Source: Codeunit8.txt:1154
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Beginning Balance - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = False -> IF ("Comparison Period Formula" <> '') = False -> CASE "Column Type" IN ("Column Type"::"Balance at Date")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date"
- Source: Codeunit8.txt:1159
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Balance at Date - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = False -> IF ("Comparison Period Formula" <> '') = False -> CASE "Column Type" IN ("Column Type"::"Beginning Balance")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1165
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1174
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1185
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCFAccRowFilter

CASE condition: "Totaling Type"
- Source: Codeunit8.txt:1038
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCostTypeColumnFilters

CASE condition: "Column Type"
- Source: Codeunit8.txt:1771
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1773
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance"
- Source: Codeunit8.txt:1782
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Beginning Balance - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Balance at Date")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date"
- Source: Codeunit8.txt:1787
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Balance at Date - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Beginning Balance")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1793
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1802
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1812
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCostTypeRowFilters

IF condition: ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries"
- Source: Codeunit8.txt:1758
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Option member: Ledger Entry Type::Budget Entries - resolved; allowed values: Entries, Budget Entries
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetGLAccColumnFilters

CASE condition: "Column Type"
- Source: Codeunit8.txt:1061
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1063
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance"
- Source: Codeunit8.txt:1072
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Beginning Balance - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Balance at Date")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date"
- Source: Codeunit8.txt:1077
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Balance at Date - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Beginning Balance")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1083
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1092
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: Codeunit8.txt:1102
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetName

IF condition: AccSchedLine.FIND('-')
- Source: Codeunit8.txt:101
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ShowError

IF condition: AccSchedLine.FINDFIRST
- Source: Codeunit8.txt:1370
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout.FINDFIRST
- Source: Codeunit8.txt:1373
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.FINDFIRST) = True
    - Unresolved incoming values: ColumnLayout.FINDFIRST
  - Incoming path 2: IF (AccSchedLine.FINDFIRST) = False
    - Unresolved incoming values: ColumnLayout.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 359.FindDate

IF condition: Calendar."Period Start" = 0D
- Source: Codeunit359.txt:30
- Table field references:
  - Calendar.Period Start: unresolved (table_metadata_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Calendar."Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchString IN ['','=><']
- Source: Codeunit359.txt:32
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True
    - Unresolved incoming values: SearchString
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False
    - Unresolved incoming values: SearchString
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PeriodType = PeriodType::"Accounting Period"
- Source: Codeunit359.txt:34
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True
    - Unresolved incoming values: PeriodType
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True
    - Unresolved incoming values: PeriodType
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False
    - Unresolved incoming values: PeriodType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Codeunit359.txt:37
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 36)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 36)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 36)
      - Upstream SearchString has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Codeunit359.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 40)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 40)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 40)
      - Upstream SearchString has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.FormatValue

IF condition: Value <> 0
- Source: Codeunit9200.txt:583
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Value := RoundValue(Value,RoundingFactor) (source line 581)
      - Depends on Value assigned RoundValue(Value,RoundingFactor) at line 581
      - Upstream RoundingFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 490.SetAccSchedName

IF condition: AccSchedName.GET(NewCurrentSchedName)
- Source: Page490.txt:675
- Assignment provenance: path_specific; symbolic only, not evaluated
    - NewCurrentSchedName := NewAccSchedName (source line 674)
      - Upstream NewAccSchedName has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Default Column Layout" <> ''
- Source: Page490.txt:676
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Default Column Layout [Field 3, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.GET(NewCurrentSchedName)) = True
    - Unresolved incoming values: AccSchedName."Default Column Layout"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 569.InsertTempCFAccountAnalysisVie

IF condition: CFAccount.FIND('-')
- Source: Page569.txt:233
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 569.InsertTempGLAccAnalysisViews

IF condition: GLAcc.FIND('-')
- Source: Page569.txt:222
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: Table330.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParsePeriodFormula

IF condition: NOT ParseFormula(Formula,Steps,Type)
- Source: Table334.txt:144
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Formula := DELCHR(Formula) (source line 142)
      - Depends on Formula assigned DELCHR(Formula) at line 142
    - Unresolved incoming values: Steps, Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Fiscal Year"
- Source: Table334.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseFormula(Formula,Steps,Type)) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (NOT ParseFormula(Formula,Steps,Type)) = False
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)
- Source: Table334.txt:148
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseFormula(Formula,Steps,Type)) = True -> IF (Type = Type::"Fiscal Year") = True
    - Unresolved incoming values: Formula, RangeFromType, RangeFromInt, RangeToType, RangeToInt
  - Incoming path 2: IF (NOT ParseFormula(Formula,Steps,Type)) = False -> IF (Type = Type::"Fiscal Year") = True
    - Formula := DELCHR(Formula) (source line 142)
      - Depends on Formula assigned DELCHR(Formula) at line 142
    - Unresolved incoming values: RangeFromType, RangeFromInt, RangeToType, RangeToInt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Formula <> ''
- Source: Table334.txt:151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseFormula(Formula,Steps,Type)) = True -> IF (Type = Type::"Fiscal Year") = True -> IF (NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (NOT ParseFormula(Formula,Steps,Type)) = False -> IF (Type = Type::"Fiscal Year") = True -> IF (NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (NOT ParseFormula(Formula,Steps,Type)) = True -> IF (Type = Type::"Fiscal Year") = True -> IF (NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)) = False
    - Unresolved incoming values: Formula
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 359.CopyAccountingPeriod

IF condition: AccountingPeriod.NEXT = 0
- Source: Codeunit359.txt:98
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.GetFormatString

CASE condition: RoundingFactor
- Source: Codeunit9200.txt:610
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.RoundValue

IF condition: Value <> 0
- Source: Codeunit9200.txt:566
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: RoundingFactor
- Source: Codeunit9200.txt:567
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: Table330.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Table330.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseFormula

IF condition: Formula = ''
- Source: Table334.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseSignedInteger(Formula,Steps)
- Source: Table334.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
    - Unresolved incoming values: Formula, Steps
  - Incoming path 2: IF (Formula = '') = False
    - Steps := 0 (source line 157)
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Formula = ''
- Source: Table334.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseSignedInteger(Formula,Steps)) = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseSignedInteger(Formula,Steps)) = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseSignedInteger(Formula,Steps)) = False
    - Unresolved incoming values: Formula
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseType(Formula,Type)
- Source: Table334.txt:169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseSignedInteger(Formula,Steps)) = True -> IF (Formula = '') = True
    - Unresolved incoming values: Formula, Type
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseSignedInteger(Formula,Steps)) = True -> IF (Formula = '') = True
    - Unresolved incoming values: Formula, Type
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseSignedInteger(Formula,Steps)) = False -> IF (Formula = '') = True
    - Unresolved incoming values: Formula, Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseRange

IF condition: Formula = ''
- Source: Table334.txt:236
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseToken(Formula,'[')
- Source: Table334.txt:239
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (Formula = '') = False
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseIndex(Formula,FromType,FromInt)
- Source: Table334.txt:242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = True
    - Unresolved incoming values: Formula, FromType, FromInt
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseToken(Formula,'[')) = True
    - Unresolved incoming values: Formula, FromType, FromInt
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = False
    - Unresolved incoming values: Formula, FromType, FromInt
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Formula = ''
- Source: Table334.txt:244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = False -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True
    - Unresolved incoming values: Formula
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: COPYSTR(Formula,1,1) = '.'
- Source: Table334.txt:247
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = False -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True
    - Unresolved incoming values: Formula
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseToken(Formula,'..')
- Source: Table334.txt:248
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = False -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True
    - Unresolved incoming values: Formula
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseIndex(Formula,ToType,ToInt)
- Source: Table334.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True
    - Unresolved incoming values: Formula, ToType, ToInt
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True
    - Unresolved incoming values: Formula, ToType, ToInt
  - Incoming path 3: IF (Formula = '') = True -> IF (NOT ParseToken(Formula,'[')) = False -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True
    - Unresolved incoming values: Formula, ToType, ToInt
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseToken(Formula,']')
- Source: Table334.txt:257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True -> IF (NOT ParseIndex(Formula,ToType,ToInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True -> IF (NOT ParseIndex(Formula,ToType,ToInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (NOT ParseToken(Formula,'[')) = False -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True -> IF (NOT ParseIndex(Formula,ToType,ToInt)) = True
    - Unresolved incoming values: Formula
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.ReadNormalDecimalFormat

IF condition: NOT GLSetupRead
- Source: Codeunit9200.txt:591
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrency
- Source: Codeunit9200.txt:594
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetupRead) = True
    - Unresolved incoming values: AddCurrency
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrency AND          Currency.GET(GeneralLedgerSetup."Additional Reporting Currency")
- Source: Codeunit9200.txt:598
- Table field references:
  - GeneralLedgerSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetupRead) = True -> IF (AddCurrency) = True
    - Unresolved incoming values: AddCurrency, GeneralLedgerSetup."Additional Reporting Currency"
  - Incoming path 2: IF (NOT GLSetupRead) = True -> IF (AddCurrency) = False
    - Unresolved incoming values: AddCurrency, GeneralLedgerSetup."Additional Reporting Currency"
  - Incoming path 3: IF (NOT GLSetupRead) = False
    - Unresolved incoming values: AddCurrency, GeneralLedgerSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseIndex

IF condition: Formula = ''
- Source: Table334.txt:265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ParseInt(Formula,Index,FALSE)
- Source: Table334.txt:268
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
    - Unresolved incoming values: Formula, Index
  - Incoming path 2: IF (Formula = '') = False
    - Unresolved incoming values: Formula, Index
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReadToken(Formula)
- Source: Table334.txt:271
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseSignedInteger

CASE condition: COPYSTR(Formula,1,1)
- Source: Table334.txt:179
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseInt(Formula,Int,FALSE)
- Source: Table334.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE COPYSTR(Formula,1,1) IN ('-')
    - Formula := COPYSTR(Formula,2) (source line 182)
      - Depends on Formula assigned COPYSTR(Formula,2) at line 182
    - Unresolved incoming values: Int
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseInt(Formula,Int,FALSE)
- Source: Table334.txt:190
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE COPYSTR(Formula,1,1) IN ('+')
    - Formula := COPYSTR(Formula,2) (source line 189)
      - Depends on Formula assigned COPYSTR(Formula,2) at line 189
    - Unresolved incoming values: Int
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseInt(Formula,Int,TRUE)
- Source: Table334.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE COPYSTR(Formula,1,1) unmatched
    - Int := 0 (source line 177)
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseToken

IF condition: COPYSTR(Formula,1,STRLEN(Token)) <> Token
- Source: Table334.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula, Token
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseType

CASE condition: ReadToken(Formula)
- Source: Table334.txt:220
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseInt

IF condition: COPYSTR(Formula,1,1) IN ['1'..'9']
- Source: Table334.txt:205
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Formula = ''
- Source: Table334.txt:209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (COPYSTR(Formula,1,1) IN ['1'..'9']) = True
    - Formula := COPYSTR(Formula,2) (source line 208)
      - Depends on Formula assigned COPYSTR(Formula,2) at line 208
  - Incoming path 2: IF (COPYSTR(Formula,1,1) IN ['1'..'9']) = False
    - Formula := COPYSTR(Formula,2) (source line 208)
      - Depends on Formula assigned COPYSTR(Formula,2) at line 208
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 85 — Acc. Schedule Line | DELETE | 1 | 0 |
| Table 334 — Column Layout | DELETEALL | 1 | 0 |
| Table 333 — Column Layout Name | INSERT | 1 | 0 |
| Table 334 — Column Layout | INSERT | 1 | 0 |
| Table 84 — Acc. Schedule Name | INSERT | 1 | 0 |
| Table 85 — Acc. Schedule Line | INSERT | 4 | 0 |
| Table 333 — Column Layout Name | MODIFY | 1 | 0 |
| Table 1103 — Cost Type | READ | 32 | 0 |
| Table 1104 — Cost Entry | READ | 8 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 2 | 0 |
| Table 1109 — Cost Budget Entry | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 32 | 0 |
| Table 333 — Column Layout Name | READ | 5 | 0 |
| Table 334 — Column Layout | READ | 16 | 0 |
| Table 349 — Dimension Value | READ | 36 | 0 |
| Table 363 — Analysis View | READ | 6 | 1 |
| Table 365 — Analysis View Entry | READ | 3 | 1 |
| Table 376 — G/L Account (Analysis View) | READ | 19 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 30 | 0 |
| Table 84 — Acc. Schedule Name | READ | 12 | 0 |
| Table 841 — Cash Flow Account | READ | 31 | 0 |
| Table 85 — Acc. Schedule Line | READ | 14 | 0 |
| Table 98 — General Ledger Setup | READ | 6 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 333 — Column Layout Name | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 1103 — Cost Type | SOURCE | 1 | 0 |
| Table 15 — G/L Account | SOURCE | 1 | 0 |
| Table 376 — G/L Account (Analysis View) | SOURCE | 1 | 0 |
| Table 841 — Cash Flow Account | SOURCE | 1 | 0 |
| Table 85 — Acc. Schedule Line | SOURCE | 2 | 0 |
| Table 1103 — Cost Type | VAR | 8 | 0 |
| Table 1104 — Cost Entry | VAR | 1 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 2 | 0 |
| Table 1109 — Cost Budget Entry | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 1 | 0 |
| Table 1113 — Cost Object | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 10 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 333 — Column Layout Name | VAR | 5 | 0 |
| Table 334 — Column Layout | VAR | 21 | 0 |
| Table 349 — Dimension Value | VAR | 9 | 0 |
| Table 363 — Analysis View | VAR | 4 | 0 |
| Table 365 — Analysis View Entry | VAR | 3 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 376 — G/L Account (Analysis View) | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 50 — Accounting Period | VAR | 9 | 0 |
| Table 84 — Acc. Schedule Name | VAR | 8 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 9 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 1 | 0 |
| Table 85 — Acc. Schedule Line | VAR | 30 | 0 |
| Table 96 — G/L Budget Entry | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 333 — Column Layout Name | WRITE | 2 | 0 |
| Table 334 — Column Layout | WRITE | 2 | 0 |
| Table 84 — Acc. Schedule Name | WRITE | 1 | 0 |
| Table 85 — Acc. Schedule Line | WRITE | 5 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 8.CalcCellValue | MODIFIED_STANDARD | Codeunit 8.CalcGLAcc | CHANGED |
| Codeunit 8.CalcGLAcc | CHANGED | Codeunit 8.ConflictAmountType | MODIFIED_STANDARD |
| Codeunit 8.CalcGLAcc | CHANGED | Codeunit 8.ExchangeAmtAddCurrToLCY | MODIFIED_STANDARD |
| Codeunit 8.CalcGLAcc | CHANGED | Codeunit 8.GetAnalysisAmount | ADDED |
| Codeunit 8.CalcGLAcc | CHANGED | Codeunit 8.GetDimTotalingFilter | MODIFIED_STANDARD |
| Codeunit 8.CalcGLAcc | CHANGED | Codeunit 8.HasDimFilter | MODIFIED_STANDARD |
| Codeunit 8.DrillDown | MODIFIED_STANDARD | Page 490.SetAccSchedName | STANDARD_UNCHANGED |
| Codeunit 8.DrillDown | MODIFIED_STANDARD | Page 490.SetPeriodType | STANDARD_UNCHANGED |
| Codeunit 8.DrillDownOnCFAccount | MODIFIED_STANDARD | Page 569.InsertTempCFAccountAnalysisVie | STANDARD_UNCHANGED |
| Codeunit 8.DrillDownOnGLAccount | MODIFIED_STANDARD | Page 569.InsertTempGLAccAnalysisViews | STANDARD_UNCHANGED |
| Codeunit 8.FindPeriod | MODIFIED_STANDARD | Codeunit 359.FindDate | STANDARD_UNCHANGED |
| Codeunit 8.FormatCellAsText | MODIFIED_STANDARD | Codeunit 9200.FormatValue | STANDARD_UNCHANGED |
| Codeunit 8.InsertCFAccounts | MODIFIED_STANDARD | Page 855.SetSelection | STANDARD_UNCHANGED |
| Codeunit 8.InsertCostTypes | MODIFIED_STANDARD | Page 1124.SetSelection | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.
- Only CALL targets absent from both the procedure and object indexes are classified as unresolved.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.
- Assignment provenance reports visible symbolic assignments only; unknown calls, VAR side effects, and implicit NAV behavior may make values unresolved.

## 9. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.

# NAV Business Process: Codeunit 8

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 8`
- Maximum call depth: `2`
- Procedures discovered: `75`
- CALL edges: `83`
- Procedures with condition analysis: `75`
- Table metadata loaded: `23`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 75 |
| Call edges | 83 |
| Tables referenced | 26 |
| Unresolved call targets | 3 |
| Table usage READ | 256 |
| Table usage RELATION | 5 |
| Table usage SOURCE | 6 |
| Table usage VAR | 137 |
| Table usage WRITE | 10 |
| Source effect commit | 2 |
| Source effect error | 7 |
| Source effect exit | 70 |
| Source effect message | 2 |
| Source effect object_run | 3 |
| Source effect record_calculation | 9 |
| Source effect record_filter | 135 |
| Source effect record_lookup | 26 |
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
  - Evidence: `AllObjects.txt:2745383` — `EXIT(AccountingPeriod."Starting Date" - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745384` — `EXIT(12319999D);`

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
  - Evidence: `AllObjects.txt:2745393` — `EXIT;`
- **exit** — CASE (TRUE) = AccPeriodNo = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745396` — `EXIT;`
- **record_filter** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745399` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — CASE (TRUE) = AccPeriodNo < 0 → IF (NOT AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745401` — `AccountingPeriod.RESET;`
- **record_lookup** — CASE (TRUE) = AccPeriodNo < 0 → IF (NOT AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745402` — `AccountingPeriod.FIND('+');`
- **exit** — CASE (TRUE) = AccPeriodNo < 0 → IF (NOT AccountingPeriod.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745403` — `EXIT;`
- **record_filter** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745405` — `AccountingPeriod.RESET;`
- **record_lookup** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745406` — `AccountingPeriod.FIND('<');`
- **exit** — CASE (TRUE) = AccPeriodNo < 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745407` — `EXIT;`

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
  - Evidence: `AllObjects.txt:2745336` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745342` — `AccountingPeriod.SETFILTER("Starting Date",'<=%1',Date);`
- **record_filter** — IF (NOT AccountingPeriod.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745344` — `AccountingPeriod.RESET;`
- **record_lookup** — IF (NOT AccountingPeriod.FIND('+')) THEN → IF (Steps < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745346` — `AccountingPeriod.FIND('-')`
- **record_lookup** — IF (NOT AccountingPeriod.FIND('+')) THEN → IF (Steps < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745348` — `AccountingPeriod.FIND('+')`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745350` — `AccountingPeriod.RESET;`
- **record_lookup** — CASE (Type) = Type::"Fiscal year" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745363-2745365` — `WHILE NOT AccountingPeriodFY."New Fiscal Year" DO
              IF AccountingPeriodFY.FIND('<') THEN
                CurrentPeriodNo += 1`
- **record_filter** — CASE (Type) = Type::"Fiscal year" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745368` — `AccountingPeriodFY.SETRANGE("New Fiscal Year",TRUE);`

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
  - Evidence: `AllObjects.txt:2745505` — `AccSchedCellValue.RESET;`
- **record_write** — IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR
         (OldColumnLayoutFilters <> ColumnLayout.GETFILTERS) OR
         (OldAccSchedLineName <> AccSchedLine."Schedule Name") OR
         (OldColumnLayoutName <> ColumnLayout."Column Layout Name") OR
         (OldCalcAddCurr <> CalcAddCurr) OR
         Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745506` — `AccSchedCellValue.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745530` — `EXIT(Result);`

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
  - Evidence: `AllObjects.txt:2745628` — `AccSchedCellValue.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745630` — `EXIT(Result);`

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
  - Evidence: `AllObjects.txt:2746006` — `AccSchedName.GET(AccSchedLine."Schedule Name");`
- **exit** — IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746009` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746081` — `EXIT(ColValue);`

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
  - Evidence: `AllObjects.txt:2746680` — `AccSchedName.GET(AccSchedLine."Schedule Name");`
- **exit** — IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746683` — `EXIT(0);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Net Amount" → IF (CalcAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746715` — `CostEntry.CALCSUMS("Additional-Currency Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Net Amount" → IF (CalcAddCurr) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746718` — `CostEntry.CALCSUMS(Amount);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Debit Amount" → IF (CalcAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746726` — `CostEntry.CALCSUMS("Add.-Currency Debit Amount","Additional-Currency Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Debit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746732` — `CostEntry.CALCSUMS("Debit Amount",Amount);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Debit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746735` — `CostEntry.CALCSUMS("Debit Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Credit Amount" → IF (CalcAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746742` — `CostEntry.CALCSUMS("Add.-Currency Credit Amount","Additional-Currency Amount");`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Credit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746748` — `CostEntry.CALCSUMS("Credit Amount",Amount);`
- **record_calculation** — IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) THEN → CASE (AmountType) = AmountType::"Credit Amount" → IF (CalcAddCurr) ELSE → IF (TestBalance) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746751` — `CostEntry.CALCSUMS("Credit Amount");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746781` — `CostBudgEntry.CALCSUMS(Amount);`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") THEN → IF (Balance < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746799` — `EXIT(0);`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") THEN → IF (Balance > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746802` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746805` — `EXIT(ColValue);`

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
  - Evidence: `AllObjects.txt:2747180` — `AccSchedCellValue.SETRANGE("Row No.",RowNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747181` — `AccSchedCellValue.SETRANGE("Column No.",ColumnNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747193` — `AccSchedCellValue.SETRANGE("Row No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747194` — `AccSchedCellValue.SETRANGE("Column No.");`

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
  - Evidence: `AllObjects.txt:2745648` — `AccSchedName.GET(AccSchedLine."Schedule Name");`
- **exit** — IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745651` — `EXIT(0);`
- **record_lookup** — IF (CalcAddCurr) THEN → IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745974` — `GLSetup.GET;`
- **record_lookup** — IF (CalcAddCurr) THEN → IF (NOT GLSetupRead) THEN → IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745977` — `AddRepCurrency.GET(GLSetup."Additional Reporting Currency");`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") THEN → IF (Balance < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745989` — `EXIT(0);`
- **exit** — IF (TestBalance) THEN → IF (AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance") THEN → IF (Balance > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745992` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745995` — `EXIT(ColValue);`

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
  - Evidence: `AllObjects.txt:2745258` — `AccSchedName.GET(CurrentSchedName);`
- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (TestColumnName) THEN → IF (CurrentColumnName <> ColumnLayoutName.Name) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745263` — `ColumnLayoutName.GET(CurrentColumnName);`
- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" = '') THEN → IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745267` — `GLSetup.GET;`
- **record_lookup** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745273` — `AnalysisView.GET(AccSchedName."Analysis View Name");`
- **record_filter** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745276` — `ColumnLayout2.SETRANGE("Column Layout Name",ColumnLayoutName.Name);`
- **error** — IF (NOT AnalysisViewRead) THEN → IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") THEN → IF (AnyColumnDimensions) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745286-2745293` — `ERROR(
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
  - Evidence: `AllObjects.txt:2745212` — `ColumnLayoutName.GET(CurrentColumnName);`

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
| Table 333 | READ | 2 |
| Table 333 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT ColumnLayoutName.GET(CurrentColumnName)) THEN → IF (NOT ColumnLayoutName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745201` — `ColumnLayoutName.INSERT;`
- **commit** — IF (NOT ColumnLayoutName.GET(CurrentColumnName)) THEN → IF (NOT ColumnLayoutName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745202` — `COMMIT;`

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
  - Evidence: `AllObjects.txt:2745161` — `AccSchedName.GET(CurrentSchedName);`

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
| Table 84 | READ | 2 |
| Table 84 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT AccSchedName.GET(CurrentSchedName)) THEN → IF (NOT AccSchedName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745150` — `AccSchedName.INSERT;`
- **commit** — IF (NOT AccSchedName.GET(CurrentSchedName)) THEN → IF (NOT AccSchedName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745151` — `COMMIT;`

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
  - Evidence: `AllObjects.txt:2746975` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746976` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2746626` — `EXIT(DimTotaling);`
- **exit** — IF (DimCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746645` — `EXIT(DimTotaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746647` — `DimVal.SETRANGE("Dimension Code",DimCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746648` — `DimVal.SETFILTER(Code,DimTotaling);`
- **error** — IF (DimValTotaling AND (DimVal.Totaling <> '')) THEN → IF (STRLEN(ResultFilter) + STRLEN(DimVal.Totaling) + 1 > MAXSTRLEN(ResultFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746656` — `ERROR(Text021,DimTotaling);`
- **exit** — IF (DimValTotaling) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746664` — `EXIT(ResultFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746666` — `EXIT(DimTotaling);`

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
| Table 334 | READ | 4 |
| Table 334 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745227` — `TempColumnLayout.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745228` — `ColumnLayout.SETRANGE("Column Layout Name",NewColumnName);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745232` — `TempColumnLayout.INSERT;`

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
  - Evidence: `AllObjects.txt:2746988` — `MESSAGE(STRSUBSTNO(ColumnFormulaErrorMsg,TempColumnLayout.Formula,FORMAT(ErrorType)))`
- **message** — IF (ErrorType <> ErrorType::None) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746990` — `MESSAGE(ColumnFormulaMsg,TempColumnLayout.Formula);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746991` — `EXIT;`
- **exit** — IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747000` — `EXIT;`
- **exit** — IF (Totaling = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747004` — `EXIT;`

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
  - Evidence: `AllObjects.txt:2747108` — `AccSchedName.GET("Schedule Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747113` — `CFAccount.SETFILTER("Global Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747114` — `CFAccount.SETFILTER("Global Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747116-2747118` — `CFAccount.SETFILTER(
            "Global Dimension 1 Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747119-2747121` — `CFAccount.SETFILTER(
            "Global Dimension 2 Filter",
            GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **object_run** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747123` — `PAGE.RUN(PAGE::"Chart of Cash Flow Accounts",CFAccount)`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747127` — `GLAccAnalysisView.SETRANGE("Analysis View Filter",AccSchedName."Analysis View Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747133` — `GLAccAnalysisView.SETFILTER("Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747134` — `GLAccAnalysisView.SETFILTER("Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747135` — `GLAccAnalysisView.SETFILTER("Dimension 3 Filter",GetDimTotalingFilter(3,"Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747136` — `GLAccAnalysisView.SETFILTER("Dimension 4 Filter",GetDimTotalingFilter(4,"Dimension 4 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747138-2747140` — `GLAccAnalysisView.SETFILTER(
            "Dimension 1 Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747141-2747143` — `GLAccAnalysisView.SETFILTER(
            "Dimension 2 Filter",
            GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747144-2747146` — `GLAccAnalysisView.SETFILTER(
            "Dimension 3 Filter",
            GetDimTotalingFilter(3,TempColumnLayout."Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747147-2747149` — `GLAccAnalysisView.SETFILTER(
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
  - Evidence: `AllObjects.txt:2747028` — `CostType.SETFILTER("Cost Center Filter",GetDimTotalingFilter(1,"Cost Center Totaling"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747029` — `CostType.SETFILTER("Cost Object Filter",GetDimTotalingFilter(1,"Cost Object Totaling"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747031-2747033` — `CostType.SETFILTER(
            "Cost Center Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Cost Center Totaling"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747034-2747036` — `CostType.SETFILTER(
            "Cost Object Filter",
            GetDimTotalingFilter(1,TempColumnLayout."Cost Object Totaling"));`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747038` — `PAGE.RUN(PAGE::"Chart of Cost Types",CostType);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747044` — `AccSchedName.GET("Schedule Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747050` — `GLAcc.SETFILTER("Global Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747051` — `GLAcc.SETFILTER("Global Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747053` — `GLAcc.SETFILTER("Business Unit Filter",TempColumnLayout."Business Unit Totaling");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747054-2747055` — `GLAcc.SETFILTER(
              "Global Dimension 1 Filter",GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747056-2747057` — `GLAcc.SETFILTER(
              "Global Dimension 2 Filter",GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **object_run** — IF (AccSchedName."Analysis View Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747059` — `PAGE.RUN(PAGE::"Chart of Accounts (G/L)",GLAcc)`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747064` — `GLAccAnalysisView.SETRANGE("Analysis View Filter",AccSchedName."Analysis View Name");`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747070` — `GLAccAnalysisView.SETFILTER("Dimension 1 Filter",GetDimTotalingFilter(1,"Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747071` — `GLAccAnalysisView.SETFILTER("Dimension 2 Filter",GetDimTotalingFilter(2,"Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747072` — `GLAccAnalysisView.SETFILTER("Dimension 3 Filter",GetDimTotalingFilter(3,"Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747073` — `GLAccAnalysisView.SETFILTER("Dimension 4 Filter",GetDimTotalingFilter(4,"Dimension 4 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747075-2747077` — `GLAccAnalysisView.SETFILTER(
              "Dimension 1 Filter",
              GetDimTotalingFilter(1,TempColumnLayout."Dimension 1 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747078-2747080` — `GLAccAnalysisView.SETFILTER(
              "Dimension 2 Filter",
              GetDimTotalingFilter(2,TempColumnLayout."Dimension 2 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747081-2747083` — `GLAccAnalysisView.SETFILTER(
              "Dimension 3 Filter",
              GetDimTotalingFilter(3,TempColumnLayout."Dimension 3 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747084-2747086` — `GLAccAnalysisView.SETFILTER(
              "Dimension 4 Filter",
              GetDimTotalingFilter(4,TempColumnLayout."Dimension 4 Totaling"));`
- **record_filter** — IF (AccSchedName."Analysis View Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747087` — `GLAccAnalysisView.SETFILTER("Business Unit Filter",TempColumnLayout."Business Unit Totaling");`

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
  - Evidence: `AllObjects.txt:2746331` — `AccSchedLine2.FIND;`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746379` — `AccSchedLine.SETRANGE("Schedule Name",AccSchedLine."Schedule Name");`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746380` — `AccSchedLine.SETFILTER("Row No.",Expression);`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746391` — `ColumnLayout.SETRANGE("Column Layout Name",ColumnLayout."Column Layout Name");`
- **record_filter** — IF (STRLEN(Expression) > 0) THEN → IF (IsExpression) ELSE → IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) ELSE → IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) ELSE → IF (IsAccSchedLineExpression) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746392` — `ColumnLayout.SETFILTER("Column No.",Expression);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746406` — `EXIT(Result);`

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
  - Evidence: `AllObjects.txt:2746568` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746572-2746575` — `EXIT(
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
  - Evidence: `AllObjects.txt:2745315` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745316` — `AccountingPeriod.SETFILTER("Starting Date",'>%1',FindFiscalYear(BalanceDate));`
- **exit** — IF (AccountingPeriod.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745318` — `EXIT(CALCDATE('<-1D>',AccountingPeriod."Starting Date"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745319` — `EXIT(12319999D);`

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
  - Evidence: `AllObjects.txt:2745302` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745303` — `AccountingPeriod.SETRANGE("Starting Date",0D,BalanceDate);`
- **exit** — IF (AccountingPeriod.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745305` — `EXIT(AccountingPeriod."Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745306` — `AccountingPeriod.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745307` — `AccountingPeriod.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745308` — `EXIT(AccountingPeriod."Starting Date");`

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
  - Evidence: `AllObjects.txt:2747164-2747166` — `WITH AccScheduleLine DO BEGIN
        IF GETFILTER("Date Filter") <> '' THEN BEGIN
          Calendar.SETFILTER("Period Start",GETFILTER("Date Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747169` — `Calendar.SETRANGE("Period Start");`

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
  - Evidence: `AllObjects.txt:2746421` — `EXIT(ValueAsText);`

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
  - Evidence: `AllObjects.txt:2745466-2745469` — `REPEAT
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
  - Evidence: `AllObjects.txt:2746592` — `EXIT(DimTotaling);`
- **error** — IF (ResultFilter2 <> '') THEN → IF (STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746607` — `ERROR(Text021,DimTotaling);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746613` — `EXIT(ResultFilter);`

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
  - Evidence: `AllObjects.txt:2746426` — `EXIT(DivisionError);`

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
  - Evidence: `AllObjects.txt:2746431` — `EXIT(PeriodError);`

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
  - Evidence: `AllObjects.txt:2746913-2746916` — `EXIT((AccSchedLine."Cost Center Totaling" <> '') OR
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
  - Evidence: `AllObjects.txt:2746895-2746908` — `EXIT((AccSchedLine."Dimension 1 Totaling" <> '') OR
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
| Table 841 | READ | 3 |
| Table 85 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746499` — `AccCounter := CashFlowAcc.COUNT;`
- **record_write** — IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) THEN → IF (AccCounter > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746521` — `AccSchedLine.INSERT;`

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
| Table 1103 | READ | 3 |
| Table 85 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CostTypeList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746537` — `AccCounter := CostType.COUNT;`
- **record_write** — IF (CostTypeList.RUNMODAL = ACTION::LookupOK) THEN → IF (AccCounter > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746559` — `AccSchedLine.INSERT;`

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
| Table 15 | READ | 3 |
| Table 85 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (GLAccList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746461` — `AccCounter := GLAcc.COUNT;`
- **record_write** — IF (GLAccList.RUNMODAL = ACTION::LookupOK) THEN → IF (AccCounter > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746483` — `AccSchedLine.INSERT;`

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
  - Evidence: `AllObjects.txt:2745243` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745246` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2745178` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745181` — `EXIT(TRUE);`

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
| Table 85 | READ | 3 |
| Table 85 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746947` — `AccSchedLine.SETRANGE("Schedule Name",AccSchedLine."Schedule Name");`
- **record_write** — IF (I > AccSchedLineNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746952` — `AccSchedLine.DELETE;`
- **record_write** — IF (I > AccSchedLineNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746954` — `AccSchedLine.INSERT;`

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
  - Evidence: `AllObjects.txt:2745188` — `ColumnLayout.SETRANGE("Column Layout Name",CurrentColumnName);`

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
  - Evidence: `AllObjects.txt:2745137` — `AccSchedLine.SETRANGE("Schedule Name",CurrentSchedName);`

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
  - Evidence: `AllObjects.txt:2746215` — `CFAccount.SETRANGE("Date Filter",FromDate,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746217` — `CFAccount.SETFILTER("Date Filter",'..%1',FromDate - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746219` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746223` — `CFAccount.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746225` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746228` — `CFAccount.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746230-2746231` — `CFAccount.SETRANGE(
                "Date Filter",0D,CALCDATE('<-1D>',FromDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746235` — `CFAccount.SETRANGE("Date Filter",FiscalStartDate2,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746237` — `CFAccount.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746239` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746244-2746246` — `CFAccount.SETRANGE(
                  "Date Filter",
                  CALCDATE('<+1D>',ToDate),FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746248` — `CFAccount.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746250` — `CFAccount.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746255-2746257` — `CFAccount.SETRANGE(
                  "Date Filter",
                  FiscalStartDate2,FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746259` — `CFAccount.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746261` — `CFAccount.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`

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
  - Evidence: `AllObjects.txt:2746109` — `CFAccount.SETFILTER("No.",Totaling);`
- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Entry Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746110` — `CFAccount.SETRANGE("Account Type",CFAccount."Account Type"::Entry);`
- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Total Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746114` — `CFAccount.SETFILTER("No.",Totaling);`
- **record_filter** — CASE ("Totaling Type") = "Totaling Type"::"Cash Flow Total Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746115` — `CFAccount.SETFILTER("Account Type",'<>%1',CFAccount."Account Type"::Entry);`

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
  - Evidence: `AllObjects.txt:2745217` — `ColumnLayout.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745219` — `ColumnLayout.SETRANGE("Column Layout Name",CurrentColumnName);`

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
  - Evidence: `AllObjects.txt:2746843` — `CostType.SETRANGE("Date Filter",FromDate,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746845` — `CostType.SETFILTER("Date Filter",'<%1',FromDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746847` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746851` — `CostType.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746853` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746856` — `CostType.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746858-2746859` — `CostType.SETRANGE(
                "Date Filter",0D,CALCDATE('<-1D>',FromDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746863` — `CostType.SETRANGE("Date Filter",FiscalStartDate2,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746865` — `CostType.SETFILTER("Date Filter",'<%1',FiscalStartDate2);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746867` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746872-2746873` — `CostType.SETRANGE(
                  "Date Filter",CALCDATE('<+1D>',ToDate),FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746875` — `CostType.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746877` — `CostType.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746882-2746883` — `CostType.SETRANGE(
                  "Date Filter",FiscalStartDate2,FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746885` — `CostType.SETFILTER("Date Filter",'<%1',FiscalStartDate2);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746887` — `CostType.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`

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
  - Evidence: `AllObjects.txt:2746810-2746814` — `WITH AccSchedLine2 DO BEGIN
        CASE "Totaling Type" OF
          "Totaling Type"::"Cost Type":
            BEGIN
              CostType.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746815` — `CostType.SETRANGE(Type,CostType.Type::"Cost Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746817-2746819` — `"Totaling Type"::"Cost Type Total":
            BEGIN
              CostType.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746820` — `CostType.SETFILTER(Type,'<>%1',CostType.Type::"Cost Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746824` — `CostType.SETFILTER("Cost Center Filter",GETFILTER("Cost Center Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746825` — `CostType.SETFILTER("Cost Object Filter",GETFILTER("Cost Object Filter"));`
- **record_filter** — IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746827` — `CostType.SETFILTER("Budget Filter",GETFILTER("Cost Budget Filter"));`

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
  - Evidence: `AllObjects.txt:2746133` — `GLAcc.SETRANGE("Date Filter",FromDate,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746135` — `GLAcc.SETFILTER("Date Filter",'..%1',FromDate - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Net Change" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746137` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746141` — `GLAcc.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Balance at Date" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746143` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746146` — `GLAcc.SETRANGE("Date Filter",0D)`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Beginning Balance" → IF (AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746148-2746149` — `GLAcc.SETRANGE(
                "Date Filter",0D,CLOSINGDATE(FromDate - 1));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746153` — `GLAcc.SETRANGE("Date Filter",FiscalStartDate2,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746155` — `GLAcc.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Year to Date" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746157` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746162-2746163` — `GLAcc.SETRANGE(
                  "Date Filter",CALCDATE('<+1D>',ToDate),FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746165` — `GLAcc.SETRANGE("Date Filter",0D,ToDate);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Rest of Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746167` — `GLAcc.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Net Change" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746172-2746175` — `GLAcc.SETRANGE(
                  "Date Filter",
                  FiscalStartDate2,
                  FindEndOfFiscalYear(FiscalStartDate2));`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Beginning Balance" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746177` — `GLAcc.SETFILTER("Date Filter",'..%1',FiscalStartDate2 - 1);`
- **record_filter** — CASE ("Column Type") = "Column Type"::"Entire Fiscal Year" → CASE (AccSchedLine2."Row Type") = AccSchedLine2."Row Type"::"Balance at Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746179` — `GLAcc.SETRANGE("Date Filter",0D,FindEndOfFiscalYear(ToDate));`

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
  - Evidence: `AllObjects.txt:2746086-2746090` — `WITH AccSchedLine2 DO
        CASE "Totaling Type" OF
          "Totaling Type"::"Posting Accounts":
            BEGIN
              GLAcc.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746091` — `GLAcc.SETRANGE("Account Type",GLAcc."Account Type"::Posting);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746093-2746095` — `"Totaling Type"::"Total Accounts":
            BEGIN
              GLAcc.SETFILTER("No.",Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746096` — `GLAcc.SETFILTER("Account Type",'<>%1',GLAcc."Account Type"::Posting);`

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
  - Evidence: `AllObjects.txt:2745167` — `AccSchedLine.SETRANGE("Schedule Name",CurrentSchedName);`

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
  - Evidence: `AllObjects.txt:2746436` — `AccSchedLine.SETRANGE("Schedule Name",AccSchedLine."Schedule Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746437` — `AccSchedLine.SETRANGE("Line No.",CallingAccSchedLineID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746439` — `ColumnLayout.SETRANGE("Column Layout Name",ColumnLayout."Column Layout Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746440` — `ColumnLayout.SETRANGE("Line No.",CallingColumnLayoutID);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746442-2746448` — `ERROR(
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
  - Evidence: `AllObjects.txt:2791301` — `Calendar.SETRANGE("Period Type",PeriodType);`
- **record_lookup** — IF (PeriodType = PeriodType::"Accounting Period") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791309` — `Found := AccountingPeriod.FIND(SearchString);`
- **record_lookup** — IF (PeriodType = PeriodType::"Accounting Period") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791313` — `Found := Calendar.FIND(SearchString);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791317` — `EXIT(Found);`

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
  - Evidence: `AllObjects.txt:2972789` — `EXIT(FORMAT(Value,0,GetFormatString(RoundingFactor,AddCurrency)));`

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
  - Evidence: `AllObjects.txt:69783` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69824` — `EXIT(Amount);`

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
  - Evidence: `AllObjects.txt:69897` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69926` — `EXIT(CurrencyFactor);`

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
  - Evidence: `AllObjects.txt:70589` — `ERROR(Text001,OriginalFormula);`
- **error** — IF (Type = Type::"Fiscal Year") THEN → IF (NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70593` — `ERROR(Text001,OriginalFormula);`
- **error** — IF (Formula <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70596` — `ERROR(Text001,OriginalFormula);`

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
  - Evidence: `AllObjects.txt:2791361` — `AccountingPeriod.SETFILTER("Starting Date",Calendar.GETFILTER("Period Start"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791362` — `AccountingPeriod.SETFILTER(Name,Calendar.GETFILTER("Period Name"));`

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
  - Evidence: `AllObjects.txt:2972823` — `EXIT(STRSUBSTNO(RoundingFormatTxt,AmountDecimal));`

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
  - Evidence: `AllObjects.txt:2972774` — `EXIT(ROUND(Value,1));`
- **exit** — IF (Value <> 0) THEN → CASE (RoundingFactor) = RoundingFactor::"1000" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2972776` — `EXIT(ROUND(Value / 1000,0.1));`
- **exit** — IF (Value <> 0) THEN → CASE (RoundingFactor) = RoundingFactor::"1000000" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2972778` — `EXIT(ROUND(Value / 1000000,0.1));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2972781` — `EXIT(Value);`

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
  - Evidence: `AllObjects.txt:70605` — `EXIT(TRUE);`
- **exit** — IF (NOT ParseSignedInteger(Formula,Steps)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70608` — `EXIT(FALSE);`
- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70611` — `EXIT(FALSE);`
- **exit** — IF (NOT ParseType(Formula,Type)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70614` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70616` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:70681` — `EXIT(TRUE);`
- **exit** — IF (NOT ParseToken(Formula,'[')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70684` — `EXIT(FALSE);`
- **exit** — IF (NOT ParseIndex(Formula,FromType,FromInt)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70687` — `EXIT(FALSE);`
- **exit** — IF (Formula = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70689` — `EXIT(FALSE);`
- **exit** — IF (COPYSTR(Formula,1,1) = '.') THEN → IF (NOT ParseToken(Formula,'..')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70693` — `EXIT(FALSE);`
- **exit** — IF (COPYSTR(Formula,1,1) = '.') THEN → IF (NOT ParseIndex(Formula,ToType,ToInt)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70695` — `EXIT(FALSE);`
- **exit** — IF (NOT ParseToken(Formula,']')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70702` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70704` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 8.AccPeriodEndDate

IF condition: AccountingPeriod.FIND('>')
- Source: AllObjects.txt:2745382
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodGetPeriod

CASE condition: TRUE
- Source: AllObjects.txt:2745389
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccountingPeriod.FIND('>')
- Source: AllObjects.txt:2745400
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (AccPeriodNo < 0)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodStartEnd

IF condition: Formula = ''
- Source: AllObjects.txt:2745335
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccountingPeriod.FIND('+')
- Source: AllObjects.txt:2745343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
  - Incoming path 2: IF (Formula = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Steps < 0
- Source: AllObjects.txt:2745345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True -> IF (NOT AccountingPeriod.FIND('+')) = True
    - Unresolved incoming values: Steps
  - Incoming path 2: IF (Formula = '') = False -> IF (NOT AccountingPeriod.FIND('+')) = True
    - Unresolved incoming values: Steps
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Type
- Source: AllObjects.txt:2745352
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT(Steps) <> Steps
- Source: AllObjects.txt:2745355
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = False -> IF (NOT AccountingPeriod.FIND('+')) = False -> CASE Type IN (Type::Period)
    - Unresolved incoming values: Steps
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodStartOrEnd

CASE condition: RangeType
- Source: AllObjects.txt:2745414
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndDate
- Source: AllObjects.txt:2745422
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
- Source: AllObjects.txt:2745488
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLayout.GETFILTERS) OR          (OldAccSchedLineName <> AccSchedLine."Schedule Name") OR          (OldColumnLayoutName <> ColumnLayout."Column …
- Source: AllObjects.txt:2745498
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
- Source: AllObjects.txt:2745525
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = True
  - Incoming path 2: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = False -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = True
  - Incoming path 3: IF (EndDate <> AccountScheduleLine.GETRANGEMAX("Date Filter")) = True -> IF ((OldAccSchedLineFilters <> AccSchedLine.GETFILTERS) OR          (OldColumnLayoutFilters <> ColumnLa…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Show Opposite Sign"
- Source: AllObjects.txt:2745528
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
- Source: AllObjects.txt:2745541
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling [Field 5, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedLine.Totaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")
- Source: AllObjects.txt:2745542
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Line No. [Field 2, Integer]
  - ColumnLayout -> Table 334 (Column Layout).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True
    - Unresolved incoming values: AccSchedLine."Line No.", ColumnLayout."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula
- Source: AllObjects.txt:2745547
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Column Type [Field 5, Option]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False
    - Unresolved incoming values: ColumnLayout."Column Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine."Totaling Type"::"Set Base For Percent"]
- Source: AllObjects.txt:2745552
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Formula - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Option member: Totaling Type::Set Base For Percent - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False
    - Unresolved incoming values: AccSchedLine."Totaling Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)
- Source: AllObjects.txt:2745559
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False
    - Unresolved incoming values: StartDate, EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts",AccSchedLine."Totaling Type"::"Total Accounts"]
- Source: AllObjects.txt:2745563
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Totaling Type [Field 6, Option]
- Option member: Totaling Type::Posting Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Option member: Totaling Type::Total Accounts - resolved; allowed values: Posting Accounts, Total Accounts, Formula, , , Set Base For Percent, Cost Type, Cost Type Total, Cash Flow Entry Accounts, Cash Flow Total Accounts
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.Totaling <> '') = True -> IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False
    - Unresolved incoming values: AccSchedLine."Totaling Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND                      (STRLEN(AccSchedLine.Totaling) <= MAXSTRLEN(GLAcc.Totaling)) AND (STRPOS(AccSchedLine.Totaling,'*') = 0)
- Source: AllObjects.txt:2745569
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
- Source: AllObjects.txt:2745576
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedCellValue.GET(AccSchedLine."Line No.",ColumnLayout."Line No.")) = False -> IF (ColumnLayout."Column Type" = ColumnLayout."Column Type"::Formula) = False -> IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSchedLine."Totaling Type"::"Cost Type Total"]
- Source: AllObjects.txt:2745582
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
- Source: AllObjects.txt:2745589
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
- Source: AllObjects.txt:2745596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine."Totaling Type" IN                [AccSchedLine."Totaling Type"::Formula,AccSchedLine.…) = False -> IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = False
  - Incoming path 2: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = False
  - Incoming path 3: IF ((StartDate = 0D) OR (EndDate = 0D) OR (EndDate = 12319999D)) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts",AccSchedLine."Totaling Type"::"Cash Flow Total Accounts"]
- Source: AllObjects.txt:2745603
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
- Source: AllObjects.txt:2745609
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
- Source: AllObjects.txt:2745616
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Posting Accounts…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND      …) = False
  - Incoming path 2: IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND      …) = False
  - Incoming path 3: IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Posting Accounts") AND              …) = False -> IF (GLAcc.FIND('-')) = False -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cost Type",AccSc…) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cost Type") AND                     …) = True -> IF (AccSchedLine."Totaling Type" IN                    [AccSchedLine."Totaling Type"::"Cash Flow Entry …) = True -> IF ((AccSchedLine."Totaling Type" = AccSchedLine."Totaling Type"::"Cash Flow Entry Accounts") AND      …) = False
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcCFAccount

IF condition: AccSchedName.Name <> AccSchedLine."Schedule Name"
- Source: AllObjects.txt:2746005
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName.Name, AccSchedLine."Schedule Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)
- Source: AllObjects.txt:2746008
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula
- Source: AllObjects.txt:2746011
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
- Source: AllObjects.txt:2746012
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" = ''
- Source: AllObjects.txt:2746015
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries)
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CFAccount.Totaling = ''
- Source: AllObjects.txt:2746020
- Table field references:
  - CFAccount -> Table 841 (Cash Flow Account).Totaling [Field 34, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: CFAccount.Totaling
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False
    - Unresolved incoming values: CFAccount.Totaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ColumnLayout."Amount Type"
- Source: AllObjects.txt:2746035
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ColumnLayout."Amount Type"
- Source: AllObjects.txt:2746070
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcColumnDates

IF condition: (FORMAT(ComparisonDateFormula) <> '0') AND (FORMAT(ComparisonDateFormula) <> '')
- Source: AllObjects.txt:2746921
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ComparisonDateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StartDate = CALCDATE('<-CM>',StartDate)) AND            (FromDate = CALCDATE('<-CM>',FromDate)) AND            (EndDate = CALCDATE('<CM>',EndDate))
- Source: AllObjects.txt:2746924
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((FORMAT(ComparisonDateFormula) <> '0') AND (FORMAT(ComparisonDateFormula) <> '')) = True
    - Unresolved incoming values: StartDate, FromDate, EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ComparisonPeriodFormula <> ''
- Source: AllObjects.txt:2746931
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((FORMAT(ComparisonDateFormula) <> '0') AND (FORMAT(ComparisonDateFormula) <> '')) = False
    - Unresolved incoming values: ComparisonPeriodFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcCostType

IF condition: AccSchedName.Name <> AccSchedLine."Schedule Name"
- Source: AllObjects.txt:2746679
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName.Name, AccSchedLine."Schedule Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)
- Source: AllObjects.txt:2746682
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula
- Source: AllObjects.txt:2746688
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
- Source: AllObjects.txt:2746690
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
- Source: AllObjects.txt:2746696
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
- Source: AllObjects.txt:2746711
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2746714
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2746725
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2746727
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2746731
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2746741
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2746743
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2746747
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> IF (ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::Entries) = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries"
- Source: AllObjects.txt:2746758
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
- Source: AllObjects.txt:2746762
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
- Source: AllObjects.txt:2746783
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostBudgEntry.Amount > 0
- Source: AllObjects.txt:2746787
- Table field references:
  - CostBudgEntry -> Table 1109 (Cost Budget Entry).Amount [Field 7, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CostBudgEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostBudgEntry.Amount < 0
- Source: AllObjects.txt:2746790
- Table field references:
  - CostBudgEntry -> Table 1109 (Cost Budget Entry).Amount [Field 7, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CostBudgEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2746796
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
- Source: AllObjects.txt:2746797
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
- Source: AllObjects.txt:2746798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostType.Totaling = '') = True -> CASE  -> CASE  -> CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Balance := CostBudgEntry.Amount (source line 2746793)
      - Upstream CostBudgEntry.Amount has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Balance := CostBudgEntry.Amount (source line 2746793)
      - Upstream CostBudgEntry.Amount has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> IF (TestBalance) = True -> IF (AccSchedLine.Show = AccSchedLine.Show::"When Positive Balance") = True
    - Balance := CostBudgEntry.Amount (source line 2746793)
      - Upstream CostBudgEntry.Amount has no tracked assignment on this path
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine.Show = AccSchedLine.Show::"When Negative Balance"
- Source: AllObjects.txt:2746800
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
- Source: AllObjects.txt:2746801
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
- Source: AllObjects.txt:2747183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedCellValue.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2747184
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CalcGLAcc

IF condition: AccSchedName.Name <> AccSchedLine."Schedule Name"
- Source: AllObjects.txt:2745647
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Schedule Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName.Name, AccSchedLine."Schedule Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)
- Source: AllObjects.txt:2745650
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Amount Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = True
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False
    - Unresolved incoming values: AccSchedLine, ColumnLayout."Amount Type", AmountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula
- Source: AllObjects.txt:2745654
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
- Source: AllObjects.txt:2745657
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" = ''
- Source: AllObjects.txt:2745660
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries)
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseDimFilter
- Source: AllObjects.txt:2745670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = True
    - Unresolved incoming values: UseDimFilter
  - Incoming path 2: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False
    - Unresolved incoming values: UseDimFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.Totaling = ''
- Source: AllObjects.txt:2745674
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
- Source: AllObjects.txt:2745690
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745693
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745704
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2745705
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2745712
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Debit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745722
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2745723
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = True
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestBalance
- Source: AllObjects.txt:2745730
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ColumnLayout."Ledger Entry Type" IN (ColumnLayout."Ledger Entry Type"::Entries) -> IF (AccSchedName."Analysis View Name" = '') = False -> IF (UseDimFilter) = False -> IF (GLAcc.Totaling = '') = False -> CASE AmountType IN (AmountType::"Credit Amount") -> IF (CalcAddCurr) = False
    - Unresolved incoming values: TestBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: AllObjects.txt:2745767
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745821
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (AmountType::"Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745830
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745838
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745846
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (ColumnLayout."Amount Type"::"Eliminated Net Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745853
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (ColumnLayout."Amount Type"::"Eliminated Debit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745860
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.Name <> AccSchedLine."Schedule Name") = False -> IF (ConflictAmountType(AccSchedLine,ColumnLayout."Amount Type",AmountType)) = False -> IF (ColumnLayout."Column Type" <> ColumnLayout."Column Type"::Formula) = True -> CASE  -> CASE AmountType IN (ColumnLayout."Amount Type"::"Eliminated Credit Amount")
    - Unresolved incoming values: CalcAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.Totaling = ''
- Source: AllObjects.txt:2745881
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
- Source: AllObjects.txt:2745899
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: AllObjects.txt:2745909
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - ColValue := Amount (source line 2745908)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: AllObjects.txt:2745916
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - ColValue := -Amount (source line 2745915)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AmountType
- Source: AllObjects.txt:2745949
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: AllObjects.txt:2745959
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE AmountType IN (AmountType::"Debit Amount")
    - ColValue := Amount (source line 2745958)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColValue < 0
- Source: AllObjects.txt:2745966
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE AmountType IN (AmountType::"Credit Amount")
    - ColValue := -Amount (source line 2745965)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurr
- Source: AllObjects.txt:2745972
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
- Source: AllObjects.txt:2745973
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
- Source: AllObjects.txt:2745976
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
- Source: AllObjects.txt:2745979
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
- Source: AllObjects.txt:2745986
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
- Source: AllObjects.txt:2745987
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
- Source: AllObjects.txt:2745988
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
- Source: AllObjects.txt:2745990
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
- Source: AllObjects.txt:2745991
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
- Source: AllObjects.txt:2745254
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSchedName <> AccSchedName.Name
- Source: AllObjects.txt:2745256
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Name [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True
    - Unresolved incoming values: CurrentSchedName, AccSchedName.Name
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestColumnName
- Source: AllObjects.txt:2745260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True
    - Unresolved incoming values: TestColumnName
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False
    - Unresolved incoming values: TestColumnName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentColumnName <> ColumnLayoutName.Name
- Source: AllObjects.txt:2745261
- Table field references:
  - ColumnLayoutName -> Table 333 (Column Layout Name).Name [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True
    - Unresolved incoming values: CurrentColumnName, ColumnLayoutName.Name
  - Incoming path 2: IF (NOT AnalysisViewRead) = True -> IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True
    - Unresolved incoming values: CurrentColumnName, ColumnLayoutName.Name
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Analysis View Name" = ''
- Source: AllObjects.txt:2745265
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
- Source: AllObjects.txt:2745266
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
- Source: AllObjects.txt:2745274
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
- Source: AllObjects.txt:2745277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True
  - Incoming path 2: IF (CurrentSchedName <> AccSchedName.Name) = False -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = True -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True
  - Incoming path 3: IF (CurrentSchedName <> AccSchedName.Name) = True -> IF (TestColumnName) = True -> IF (CurrentColumnName <> ColumnLayoutName.Name) = False -> IF (AccSchedName."Analysis View Name" = '') = True -> IF (NOT GLSetupRead) = True -> IF (AccSchedName."Analysis View Name" <> ColumnLayoutName."Analysis View Name") = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnyColumnDimensions
- Source: AllObjects.txt:2745285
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
- Source: AllObjects.txt:2745196
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentColumnName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ColumnLayoutName.FINDFIRST
- Source: AllObjects.txt:2745197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ColumnLayoutName.GET(CurrentColumnName)) = True
    - Unresolved incoming values: ColumnLayoutName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CheckTemplateName

IF condition: NOT AccSchedName.GET(CurrentSchedName)
- Source: AllObjects.txt:2745145
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSchedName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccSchedName.FINDFIRST
- Source: AllObjects.txt:2745146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AccSchedName.GET(CurrentSchedName)) = True
    - Unresolved incoming values: AccSchedName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ConflictAmountType

IF condition: (ColumnLayoutAmtType = AccSchedLine."Amount Type") OR          (AccSchedLine."Amount Type" = AccSchedLine."Amount Type"::"Net Amount")
- Source: AllObjects.txt:2746967
- Table field references:
  - AccSchedLine -> Table 85 (Acc. Schedule Line).Amount Type [Field 28, Option]
- Option member: Amount Type::Net Amount - resolved; allowed values: Net Amount, Debit Amount, Credit Amoun
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayoutAmtType, AccSchedLine."Amount Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutAmtType = ColumnLayoutAmtType::"Net Amount"
- Source: AllObjects.txt:2746972
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ColumnLayoutAmtType = AccSchedLine."Amount Type") OR          (AccSchedLine."Amount Type" = AccSch…) = False
    - Unresolved incoming values: ColumnLayoutAmtType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ConvDimTotalingFilter

IF condition: CostAccSetup.GET
- Source: AllObjects.txt:2746624
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostAccSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimTotaling = ''
- Source: AllObjects.txt:2746625
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True
    - Unresolved incoming values: DimTotaling
  - Incoming path 2: IF (CostAccSetup.GET) = False
    - Unresolved incoming values: DimTotaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DimNo
- Source: AllObjects.txt:2746630
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimCode = ''
- Source: AllObjects.txt:2746644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (1)
    - DimCode := AnalysisView."Dimension 1 Code" (source line 2746632)
      - Upstream AnalysisView."Dimension 1 Code" has no tracked assignment on this path
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (2)
    - DimCode := AnalysisView."Dimension 2 Code" (source line 2746634)
      - Upstream AnalysisView."Dimension 2 Code" has no tracked assignment on this path
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (3)
    - DimCode := AnalysisView."Dimension 3 Code" (source line 2746636)
      - Upstream AnalysisView."Dimension 3 Code" has no tracked assignment on this path
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FIND('-')
- Source: AllObjects.txt:2746649
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (1) -> IF (DimCode = '') = True
  - Incoming path 2: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (2) -> IF (DimCode = '') = True
  - Incoming path 3: IF (CostAccSetup.GET) = True -> IF (DimTotaling = '') = True -> CASE DimNo IN (3) -> IF (DimCode = '') = True
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValTotaling AND (DimVal.Totaling <> '')
- Source: AllObjects.txt:2746654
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
- Source: AllObjects.txt:2746655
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
- Source: AllObjects.txt:2746657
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
- Source: AllObjects.txt:2746663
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
- Source: AllObjects.txt:2745229
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempColumnLayout.FIND('-')
- Source: AllObjects.txt:2745234
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayout.FIND('-')) = True
  - Incoming path 2: IF (ColumnLayout.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.DrillDown

IF condition: ErrorType <> ErrorType::None
- Source: AllObjects.txt:2746987
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ErrorType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]
- Source: AllObjects.txt:2746994
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ErrorType <> ErrorType::None) = True
  - Incoming path 2: IF (ErrorType <> ErrorType::None) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Totaling = ''
- Source: AllObjects.txt:2747003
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
- Source: AllObjects.txt:2747006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ErrorType <> ErrorType::None) = True -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = True -> IF (Totaling = '') = True
  - Incoming path 2: IF (ErrorType <> ErrorType::None) = False -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = True -> IF (Totaling = '') = True
  - Incoming path 3: IF (ErrorType <> ErrorType::None) = True -> IF ("Totaling Type" IN ["Totaling Type"::Formula,"Totaling Type"::"Set Base For Percent"]) = False -> IF (Totaling = '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.DrillDownOnCFAccount

IF condition: AccSchedName."Analysis View Name" = ''
- Source: AllObjects.txt:2747109
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.DrillDownOnGLAccount

IF condition: AccSchedName."Analysis View Name" = ''
- Source: AllObjects.txt:2747045
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Analysis View Name [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName."Analysis View Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.EvaluateExpression

IF condition: CallLevel > 25
- Source: AllObjects.txt:2746287
- Assignment provenance: path_specific; symbolic only, not evaluated
    - CallLevel := CallLevel + 1 (source line 2746286)
      - Depends on CallLevel assigned CallLevel + 1 at line 2746286
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(Expression) > 0
- Source: AllObjects.txt:2746292
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True
    - Expression := DELCHR(Expression,'<>',' ') (source line 2746291)
      - Depends on Expression assigned DELCHR(Expression,'<>',' ') at line 2746291
  - Incoming path 2: IF (CallLevel > 25) = False
    - Expression := DELCHR(Expression,'<>',' ') (source line 2746291)
      - Depends on Expression assigned DELCHR(Expression,'<>',' ') at line 2746291
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Expression[i] = ')'
- Source: AllObjects.txt:2746303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True
    - Unresolved incoming values: Expression, i
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True
    - Unresolved incoming values: Expression, i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])
- Source: AllObjects.txt:2746305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True
    - Parantheses := Parantheses - 1 (source line 2746304)
      - Depends on Parantheses assigned Parantheses - 1 at line 2746304
    - Unresolved incoming values: Expression, i, Operators, OperatorNo
  - Incoming path 2: IF (CallLevel > 25) = False -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True
    - Parantheses := Parantheses - 1 (source line 2746304)
      - Depends on Parantheses assigned Parantheses - 1 at line 2746304
    - Unresolved incoming values: Expression, i, Operators, OperatorNo
  - Incoming path 3: IF (CallLevel > 25) = True -> IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False
    - Unresolved incoming values: Parantheses, Expression, i, Operators, OperatorNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsExpression
- Source: AllObjects.txt:2746310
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
- Source: AllObjects.txt:2746313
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
- Source: AllObjects.txt:2746314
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
- Source: AllObjects.txt:2746318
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
- Source: AllObjects.txt:2746326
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
- Source: AllObjects.txt:2746339
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RightResult = 0
- Source: AllObjects.txt:2746343
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsExpression) = False -> IF (IsExpression) = True -> IF (i > 1) = False -> IF (i < STRLEN(Expression)) = False -> IF ((RightOperand = '') AND (Operator = '%') AND NOT IsAccSchedLineExpression AND              (AccSche…) = False -> CASE Operator IN ('%')
    - RightResult := EvaluateExpression(                 IsAccSchedLineExpression,RightOperand,AccSchedLine,ColumnLayout,CalcAddCurr) (source line 2746336)
      - Upstream IsAccSchedLineExpression has no tracked assignment on this path
      - Upstream RightOperand has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RightResult = 0
- Source: AllObjects.txt:2746351
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsExpression) = False -> IF (IsExpression) = True -> IF (i > 1) = False -> IF (i < STRLEN(Expression)) = False -> IF ((RightOperand = '') AND (Operator = '%') AND NOT IsAccSchedLineExpression AND              (AccSche…) = False -> CASE Operator IN ('/')
    - RightResult := EvaluateExpression(                 IsAccSchedLineExpression,RightOperand,AccSchedLine,ColumnLayout,CalcAddCurr) (source line 2746336)
      - Upstream IsAccSchedLineExpression has no tracked assignment on this path
      - Upstream RightOperand has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')
- Source: AllObjects.txt:2746362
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
- Source: AllObjects.txt:2746375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False
    - IsFilter := (STRPOS(Expression,'..') +                STRPOS(Expression,'|') +                STRPOS(Expression,'<') +                STRPOS(Expression,'>') +                STRPOS(Expression,'&') +                STRPOS(Expression,'=') > 0) (source line 2746368)
      - Upstream Expression has no tracked assignment on this path
    - Unresolved incoming values: Expression
  - Incoming path 2: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = True -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False
    - IsFilter := (STRPOS(Expression,'..') +                STRPOS(Expression,'|') +                STRPOS(Expression,'<') +                STRPOS(Expression,'>') +                STRPOS(Expression,'&') +                STRPOS(Expression,'=') > 0) (source line 2746368)
      - Upstream Expression has no tracked assignment on this path
    - Unresolved incoming values: Expression
  - Incoming path 3: IF (STRLEN(Expression) > 0) = True -> IF (Expression[i] = ')') = False -> IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False
    - IsFilter := (STRPOS(Expression,'..') +                STRPOS(Expression,'|') +                STRPOS(Expression,'<') +                STRPOS(Expression,'>') +                STRPOS(Expression,'&') +                STRPOS(Expression,'=') > 0) (source line 2746368)
      - Upstream Expression has no tracked assignment on this path
    - Unresolved incoming values: Expression
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAccSchedLineExpression
- Source: AllObjects.txt:2746378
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
- Source: AllObjects.txt:2746382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True
  - Incoming path 2: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True
  - Incoming path 3: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsFilter OR (NOT EVALUATE(Result,Expression))
- Source: AllObjects.txt:2746388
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
- Source: AllObjects.txt:2746394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False
  - Incoming path 2: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False
  - Incoming path 3: IF ((Parantheses = 0) AND (Expression[i] = Operators[OperatorNo])) = True -> IF (NOT IsExpression) = True -> IF (IsExpression) = False -> IF ((Expression[1] = '(') AND (Expression[STRLEN(Expression)] = ')')) = False -> IF ((STRLEN(Expression) > 10) AND (NOT IsFilter)) = False -> IF (IsAccSchedLineExpression) = False
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsFilter OR (NOT EVALUATE(Result,Expression))
- Source: AllObjects.txt:2746400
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
- Source: AllObjects.txt:2746567
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FindEndOfFiscalYear

IF condition: AccountingPeriod.FINDFIRST
- Source: AllObjects.txt:2745317
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FindFiscalYear

IF condition: AccountingPeriod.FINDLAST
- Source: AllObjects.txt:2745304
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FindPeriod

IF condition: NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)
- Source: AllObjects.txt:2747167
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Calendar, PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GETRANGEMIN("Date Filter") = GETRANGEMAX("Date Filter")
- Source: AllObjects.txt:2747173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True
  - Incoming path 2: IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.FormatCellAsText

IF condition: (ValueAsText <> '') AND          (ColumnLayout2."Column Type" = ColumnLayout2."Column Type"::Formula) AND          (STRPOS(ColumnLayout2.Formula,'%') > 1)
- Source: AllObjects.txt:2746415
- Table field references:
  - ColumnLayout2 -> Table 334 (Column Layout).Column Type [Field 5, Option]
  - ColumnLayout2 -> Table 334 (Column Layout).Formula [Field 8, Code80]
- Option member: Column Type::Formula - resolved; allowed values: Formula, Net Change, Balance at Date, Beginning Balance, Year to Date, Rest of Fiscal Year, Entire Fiscal Year
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ValueAsText := MatrixMgt.FormatValue(Value,ColumnLayout2."Rounding Factor",CalcAddCurr) (source line 2746413)
      - Upstream Value has no tracked assignment on this path
      - Upstream ColumnLayout2."Rounding Factor" has no tracked assignment on this path
    - Unresolved incoming values: ColumnLayout2."Column Type", ColumnLayout2.Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.GetAnalysisAmount

IF condition: AnalysisView.FIND('-')
- Source: AllObjects.txt:2747205
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.GetBasePercentLine

IF condition: BasePercentLine[1] = 0
- Source: AllObjects.txt:2745462
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BasePercentLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.GetDimTotalingFilter

IF condition: DimTotaling = ''
- Source: AllObjects.txt:2746591
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimTotaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 0
- Source: AllObjects.txt:2746596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (DimTotaling = '') = False
    - Unresolved incoming values: i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i < STRLEN(DimTotaling2)
- Source: AllObjects.txt:2746598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True
    - Unresolved incoming values: i, DimTotaling2
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True
    - Unresolved incoming values: i, DimTotaling2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultFilter2 <> ''
- Source: AllObjects.txt:2746605
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 2746604)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 2746604)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
  - Incoming path 3: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = False
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 2746604)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(ResultFilter) + STRLEN(ResultFilter2) + 1 > MAXSTRLEN(ResultFilter)
- Source: AllObjects.txt:2746606
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True -> IF (ResultFilter2 <> '') = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 2746604)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
    - Unresolved incoming values: ResultFilter
  - Incoming path 2: IF (DimTotaling = '') = False -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = True -> IF (ResultFilter2 <> '') = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 2746604)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
    - Unresolved incoming values: ResultFilter
  - Incoming path 3: IF (DimTotaling = '') = True -> IF (i > 0) = True -> IF (i < STRLEN(DimTotaling2)) = False -> IF (ResultFilter2 <> '') = True
    - ResultFilter2 := ConvDimTotalingFilter(DimNo,DimTotalPart) (source line 2746604)
      - Upstream DimNo has no tracked assignment on this path
      - Upstream DimTotalPart has no tracked assignment on this path
    - Unresolved incoming values: ResultFilter
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultFilter <> ''
- Source: AllObjects.txt:2746609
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
- Source: AllObjects.txt:2745437
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BaseIdx > ARRAYLEN(BasePercentLine)
- Source: AllObjects.txt:2745441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: BaseIdx, BasePercentLine
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: BaseIdx, BasePercentLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BaseIdx = 0
- Source: AllObjects.txt:2745450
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
- Source: AllObjects.txt:2746497
- Table field references:
  - CashFlowAccList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CashFlowAccList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccCounter > 0
- Source: AllObjects.txt:2746500
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True
    - AccCounter := CashFlowAcc.COUNT (source line 2746499)
      - Upstream CashFlowAcc.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowAcc.FINDSET
- Source: AllObjects.txt:2746503
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CashFlowAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True
    - Unresolved incoming values: CashFlowAcc.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowAcc."Account Type" IN                  [CashFlowAcc."Account Type"::Entry,CashFlowAcc."Account Type"::Total,CashFlowAcc."Account Type"::"End-Total"]
- Source: AllObjects.txt:2746509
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
- Source: AllObjects.txt:2746515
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
- Source: AllObjects.txt:2746535
- Table field references:
  - CostTypeList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostTypeList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccCounter > 0
- Source: AllObjects.txt:2746538
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True
    - AccCounter := CostType.COUNT (source line 2746537)
      - Upstream CostType.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.FINDSET
- Source: AllObjects.txt:2746541
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CostTypeList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True
    - Unresolved incoming values: CostType.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType.Type IN                  [CostType.Type::"Cost Type",CostType.Type::Total,CostType.Type::"End-Total"]
- Source: AllObjects.txt:2746547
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
- Source: AllObjects.txt:2746553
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
- Source: AllObjects.txt:2746459
- Table field references:
  - GLAccList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAccList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccCounter > 0
- Source: AllObjects.txt:2746462
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True
    - AccCounter := GLAcc.COUNT (source line 2746461)
      - Upstream GLAcc.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.FINDSET
- Source: AllObjects.txt:2746465
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccList.RUNMODAL = ACTION::LookupOK) = True -> IF (AccCounter > 0) = True
    - Unresolved incoming values: GLAcc.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."Account Type" IN                  [GLAcc."Account Type"::Posting,GLAcc."Account Type"::Total,GLAcc."Account Type"::"End-Total"]
- Source: AllObjects.txt:2746471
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
- Source: AllObjects.txt:2746477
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
- Source: AllObjects.txt:2745242
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayoutName, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.LookupName

IF condition: PAGE.RUNMODAL(0,AccSchedName) <> ACTION::LookupOK
- Source: AllObjects.txt:2745177
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedName, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.MoveAccSchedLines

IF condition: AccSchedLine.FIND('+')
- Source: AllObjects.txt:2746948
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I > AccSchedLineNo
- Source: AllObjects.txt:2746951
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.FIND('+')) = True
    - AccSchedLineNo := AccSchedLine."Line No." (source line 2746946)
      - Upstream AccSchedLine."Line No." has no tracked assignment on this path
    - Unresolved incoming values: I
  - Incoming path 2: IF (AccSchedLine.FIND('+')) = False
    - AccSchedLineNo := AccSchedLine."Line No." (source line 2746946)
      - Upstream AccSchedLine."Line No." has no tracked assignment on this path
    - Unresolved incoming values: I
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCFAccColumnFilter

IF condition: (StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) AND              (EndDate = CALCDATE('<CM>',EndDate))
- Source: AllObjects.txt:2746194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate, FromDate, EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Comparison Period Formula" <> ''
- Source: AllObjects.txt:2746203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = True
  - Incoming path 2: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Column Type"
- Source: AllObjects.txt:2746211
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746213
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance"
- Source: AllObjects.txt:2746222
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Beginning Balance - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = False -> IF ("Comparison Period Formula" <> '') = False -> CASE "Column Type" IN ("Column Type"::"Balance at Date")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date"
- Source: AllObjects.txt:2746227
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Balance at Date - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((StartDate = CALCDATE('<-CM>',StartDate)) AND              (FromDate = CALCDATE('<-CM>',FromDate)) …) = False -> IF ("Comparison Period Formula" <> '') = False -> CASE "Column Type" IN ("Column Type"::"Beginning Balance")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746233
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746242
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746253
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCFAccRowFilter

CASE condition: "Totaling Type"
- Source: AllObjects.txt:2746106
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCostTypeColumnFilters

CASE condition: "Column Type"
- Source: AllObjects.txt:2746839
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746841
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance"
- Source: AllObjects.txt:2746850
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Beginning Balance - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Balance at Date")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date"
- Source: AllObjects.txt:2746855
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Balance at Date - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Beginning Balance")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746861
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746870
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746880
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetCostTypeRowFilters

IF condition: ColumnLayout."Ledger Entry Type" = ColumnLayout."Ledger Entry Type"::"Budget Entries"
- Source: AllObjects.txt:2746826
- Table field references:
  - ColumnLayout -> Table 334 (Column Layout).Ledger Entry Type [Field 6, Option]
- Option member: Ledger Entry Type::Budget Entries - resolved; allowed values: Entries, Budget Entries
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayout."Ledger Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetGLAccColumnFilters

CASE condition: "Column Type"
- Source: AllObjects.txt:2746129
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746131
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Beginning Balance"
- Source: AllObjects.txt:2746140
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Beginning Balance - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Balance at Date")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedLine2."Row Type" = AccSchedLine2."Row Type"::"Balance at Date"
- Source: AllObjects.txt:2746145
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Option member: Row Type::Balance at Date - resolved; allowed values: Net Change, Balance at Date, Beginning Balance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Column Type" IN ("Column Type"::"Beginning Balance")
    - Unresolved incoming values: AccSchedLine2."Row Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746151
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746160
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccSchedLine2."Row Type"
- Source: AllObjects.txt:2746170
- Table field references:
  - AccSchedLine2 -> Table 85 (Acc. Schedule Line).Row Type [Field 27, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.SetName

IF condition: AccSchedLine.FIND('-')
- Source: AllObjects.txt:2745169
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.ShowError

IF condition: AccSchedLine.FINDFIRST
- Source: AllObjects.txt:2746438
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayout.FINDFIRST
- Source: AllObjects.txt:2746441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedLine.FINDFIRST) = True
    - Unresolved incoming values: ColumnLayout.FINDFIRST
  - Incoming path 2: IF (AccSchedLine.FINDFIRST) = False
    - Unresolved incoming values: ColumnLayout.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 359.FindDate

IF condition: Calendar."Period Start" = 0D
- Source: AllObjects.txt:2791303
- Table field references:
  - Calendar.Period Start: unresolved (table_metadata_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Calendar."Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchString IN ['','=><']
- Source: AllObjects.txt:2791305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True
    - Unresolved incoming values: SearchString
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False
    - Unresolved incoming values: SearchString
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PeriodType = PeriodType::"Accounting Period"
- Source: AllObjects.txt:2791307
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
- Source: AllObjects.txt:2791310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 2791309)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 2791309)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 2791309)
      - Upstream SearchString has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:2791314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 2791313)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 2791313)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 2791313)
      - Upstream SearchString has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.FormatValue

IF condition: Value <> 0
- Source: AllObjects.txt:2972788
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Value := RoundValue(Value,RoundingFactor) (source line 2972786)
      - Depends on Value assigned RoundValue(Value,RoundingFactor) at line 2972786
      - Upstream RoundingFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 490.SetAccSchedName

IF condition: AccSchedName.GET(NewCurrentSchedName)
- Source: AllObjects.txt:3135700
- Assignment provenance: path_specific; symbolic only, not evaluated
    - NewCurrentSchedName := NewAccSchedName (source line 3135699)
      - Upstream NewAccSchedName has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Default Column Layout" <> ''
- Source: AllObjects.txt:3135701
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Default Column Layout [Field 3, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.GET(NewCurrentSchedName)) = True
    - Unresolved incoming values: AccSchedName."Default Column Layout"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 569.InsertTempCFAccountAnalysisVie

IF condition: CFAccount.FIND('-')
- Source: AllObjects.txt:3151798
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 569.InsertTempGLAccAnalysisViews

IF condition: GLAcc.FIND('-')
- Source: AllObjects.txt:3151787
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: AllObjects.txt:69788
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: AllObjects.txt:69800
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: AllObjects.txt:69810
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69896
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69915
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
- Source: AllObjects.txt:70588
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Formula := DELCHR(Formula) (source line 70586)
      - Depends on Formula assigned DELCHR(Formula) at line 70586
    - Unresolved incoming values: Steps, Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Fiscal Year"
- Source: AllObjects.txt:70591
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseFormula(Formula,Steps,Type)) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (NOT ParseFormula(Formula,Steps,Type)) = False
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseRange(Formula,RangeFromType,RangeFromInt,RangeToType,RangeToInt)
- Source: AllObjects.txt:70592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseFormula(Formula,Steps,Type)) = True -> IF (Type = Type::"Fiscal Year") = True
    - Unresolved incoming values: Formula, RangeFromType, RangeFromInt, RangeToType, RangeToInt
  - Incoming path 2: IF (NOT ParseFormula(Formula,Steps,Type)) = False -> IF (Type = Type::"Fiscal Year") = True
    - Formula := DELCHR(Formula) (source line 70586)
      - Depends on Formula assigned DELCHR(Formula) at line 70586
    - Unresolved incoming values: RangeFromType, RangeFromInt, RangeToType, RangeToInt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Formula <> ''
- Source: AllObjects.txt:70595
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
- Source: AllObjects.txt:2791371
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.GetFormatString

CASE condition: RoundingFactor
- Source: AllObjects.txt:2972815
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.RoundValue

IF condition: Value <> 0
- Source: AllObjects.txt:2972771
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: RoundingFactor
- Source: AllObjects.txt:2972772
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: AllObjects.txt:69969
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:69972
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 334.ParseFormula

IF condition: Formula = ''
- Source: AllObjects.txt:70604
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseSignedInteger(Formula,Steps)
- Source: AllObjects.txt:70607
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
    - Unresolved incoming values: Formula, Steps
  - Incoming path 2: IF (Formula = '') = False
    - Steps := 0 (source line 70601)
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Formula = ''
- Source: AllObjects.txt:70610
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
- Source: AllObjects.txt:70613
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
- Source: AllObjects.txt:70680
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseToken(Formula,'[')
- Source: AllObjects.txt:70683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Formula = '') = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (Formula = '') = False
    - Unresolved incoming values: Formula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ParseIndex(Formula,FromType,FromInt)
- Source: AllObjects.txt:70686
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
- Source: AllObjects.txt:70688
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
- Source: AllObjects.txt:70691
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
- Source: AllObjects.txt:70692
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
- Source: AllObjects.txt:70694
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
- Source: AllObjects.txt:70701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True -> IF (NOT ParseIndex(Formula,ToType,ToInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 2: IF (NOT ParseToken(Formula,'[')) = True -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True -> IF (NOT ParseIndex(Formula,ToType,ToInt)) = True
    - Unresolved incoming values: Formula
  - Incoming path 3: IF (NOT ParseToken(Formula,'[')) = False -> IF (NOT ParseIndex(Formula,FromType,FromInt)) = True -> IF (Formula = '') = True -> IF (COPYSTR(Formula,1,1) = '.') = True -> IF (NOT ParseToken(Formula,'..')) = True -> IF (NOT ParseIndex(Formula,ToType,ToInt)) = True
    - Unresolved incoming values: Formula
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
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

- `Codeunit 8.DrillDown` → `Page 490`: CALL edge targets an object/non-procedure graph node
- `Codeunit 8.DrillDownOnCFAccount` → `Page 569`: CALL edge targets an object/non-procedure graph node
- `Codeunit 8.DrillDownOnGLAccount` → `Page 569`: CALL edge targets an object/non-procedure graph node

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
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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

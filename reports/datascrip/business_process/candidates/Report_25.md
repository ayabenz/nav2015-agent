# NAV Business Process: Report 25

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 25`
- Maximum call depth: `5`
- Procedures discovered: `75`
- CALL edges: `98`
- Procedures with condition analysis: `75`
- Table metadata loaded: `56`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 75 |
| Call edges | 98 |
| Tables referenced | 54 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 5 |
| Table usage INSERT | 7 |
| Table usage MODIFY | 2 |
| Table usage READ | 307 |
| Table usage REF | 6 |
| Table usage RELATION | 13 |
| Table usage SOURCE | 9 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 188 |
| Table usage WRITE | 15 |
| Source effect error | 7 |
| Source effect exit | 101 |
| Source effect record_calculation | 9 |
| Source effect record_filter | 89 |
| Source effect record_lookup | 25 |
| Source effect record_validation | 1 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Report 25.FormGetCaptionClass

- Depth: 0
- Call path: Report 25.FormGetCaptionClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **exit** — CASE (DimNo) = 1 → IF (AnalysisView."Dimension 1 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:802` — `EXIT('1,6,' + AnalysisView."Dimension 1 Code");`
- **exit** — CASE (DimNo) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:803` — `EXIT(STRSUBSTNO(Text005,DimNo));`
- **exit** — CASE (DimNo) = 2 → IF (AnalysisView."Dimension 2 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:808` — `EXIT('1,6,' + AnalysisView."Dimension 2 Code");`
- **exit** — CASE (DimNo) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:809` — `EXIT(STRSUBSTNO(Text005,DimNo));`
- **exit** — CASE (DimNo) = 3 → IF (AnalysisView."Dimension 3 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:814` — `EXIT('1,6,' + AnalysisView."Dimension 3 Code");`
- **exit** — CASE (DimNo) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:815` — `EXIT(STRSUBSTNO(Text005,DimNo));`
- **exit** — CASE (DimNo) = 4 → IF (AnalysisView."Dimension 4 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:820` — `EXIT('1,6,' + AnalysisView."Dimension 4 Code");`
- **exit** — CASE (DimNo) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:821` — `EXIT(STRSUBSTNO(Text005,DimNo));`

---

### Report 25.FormLookUpDimFilter

- Depth: 0
- Call path: Report 25.FormLookUpDimFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Dim = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:784` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report25.txt:786` — `DimVal.SETRANGE("Dimension Code",Dim);`
- **exit** — IF (DimValList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:791` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report25.txt:793` — `EXIT(FALSE)`

---

### Report 25.InitAccSched

- Depth: 0
- Call path: Report 25.InitAccSched
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report25.txt:721` — `AccScheduleName.SETRANGE(Name,AccSchedName);`

---

### Report 25.SetAccSchedName

- Depth: 0
- Call path: Report 25.SetAccSchedName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 25.SetColumnLayoutName

- Depth: 0
- Call path: Report 25.SetColumnLayoutName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 25.SetFilters

- Depth: 0
- Call path: Report 25.SetFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 25.ShowLine

- Depth: 0
- Call path: Report 25.ShowLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:767` — `EXIT(FALSE);`
- **exit** — IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:769` — `EXIT(FALSE);`
- **exit** — IF ("Acc. Schedule Line".Bold <> Bold) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:771` — `EXIT(FALSE);`
- **exit** — IF ("Acc. Schedule Line".Italic <> Italic) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:773` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report25.txt:775` — `EXIT(TRUE);`

---

### Report 25.TransferValues

- Depth: 0
- Call path: Report 25.TransferValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 333 | READ | 1 |
| Table 363 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report25.txt:830` — `GLSetup.GET;`
- **record_lookup** — IF (AccScheduleName."Analysis View Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:864` — `AnalysisView.GET(AccScheduleName."Analysis View Name")`

---

### Report 25.UpdateFilters

- Depth: 0
- Call path: Report 25.UpdateFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 25.ValidateAccSchedName

- Depth: 0
- Call path: Report 25.ValidateAccSchedName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report25.txt:892` — `AccScheduleName.GET(AccSchedName);`
- **record_lookup** — IF (AccScheduleName."Analysis View Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report25.txt:896` — `AnalysisView.GET(AccScheduleName."Analysis View Name")`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 25 → Codeunit 1.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1.txt:113` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

---

### Codeunit 8.CalcCell

- Depth: 1
- Call path: Report 25 → Codeunit 8.CalcCell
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

### Codeunit 8.CheckColumnName

- Depth: 1
- Call path: Report 25 → Codeunit 8.CheckColumnName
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

### Codeunit 8.CheckName

- Depth: 1
- Call path: Report 25.ValidateAccSchedName → Codeunit 8.CheckName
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

### Codeunit 8.FindFiscalYear

- Depth: 1
- Call path: Report 25.InitAccSched → Codeunit 8.FindFiscalYear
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

### Codeunit 8.FormatCellAsText

- Depth: 1
- Call path: Report 25 → Codeunit 8.FormatCellAsText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1353` — `EXIT(ValueAsText);`

---

### Codeunit 8.GetDivisionError

- Depth: 1
- Call path: Report 25 → Codeunit 8.GetDivisionError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1358` — `EXIT(DivisionError);`

---

### Codeunit 8.GetPeriodError

- Depth: 1
- Call path: Report 25 → Codeunit 8.GetPeriodError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:1363` — `EXIT(PeriodError);`

---

### Codeunit 8.LookupColumnName

- Depth: 1
- Call path: Report 25 → Codeunit 8.LookupColumnName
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

- Depth: 1
- Call path: Report 25 → Codeunit 8.LookupName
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

### Page 560.GetSelectionFilter

- Depth: 1
- Call path: Report 25.FormLookUpDimFilter → Page 560.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page560.txt:91` — `EXIT(SelectionFilterManagement.GetSelectionFilterForDimensionValue(DimVal));`

---

### Table 1112.LookupCostCenterFilter

- Depth: 1
- Call path: Report 25 → Table 1112.LookupCostCenterFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ChartOfCostCenters.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1112.txt:206` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1112.txt:208` — `EXIT(FALSE)`

---

### Table 1113.LookupCostObjectFilter

- Depth: 1
- Call path: Report 25 → Table 1113.LookupCostObjectFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ChartOfCostObjects.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1113.txt:176` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1113.txt:178` — `EXIT(FALSE)`

---

### Table 840.LookupCashFlowFilter

- Depth: 1
- Call path: Report 25 → Table 840.LookupCashFlowFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CashFlowForecastList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table840.txt:232` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table840.txt:234` — `EXIT(FALSE)`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (DateFilterText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:300` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:305` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:311` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:317` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:326` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:331` — `EXIT(0);`

---

### Codeunit 46.GetSelectionFilterForDimensionValue

- Depth: 2
- Call path: Report 25.FormLookUpDimFilter → Page 560.GetSelectionFilter → Codeunit 46.GetSelectionFilterForDimensionValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:89` — `EXIT(GetSelectionFilter(RecRef,DimVal.FIELDNO(Code)));`

---

### Codeunit 8.CalcCellValue

- Depth: 2
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue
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

### Codeunit 9200.FormatValue

- Depth: 2
- Call path: Report 25 → Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Value <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:584` — `EXIT(FORMAT(Value,0,GetFormatString(RoundingFactor,AddCurrency)));`

---

### Page 1122.GetSelectionFilter

- Depth: 2
- Call path: Report 25 → Table 1112.LookupCostCenterFilter → Page 1122.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page1122.txt:213` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCostCenter(CostCenter));`

---

### Page 1123.GetSelectionFilter

- Depth: 2
- Call path: Report 25 → Table 1113.LookupCostObjectFilter → Page 1123.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page1123.txt:192` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCostObject(CostObject));`

---

### Page 849.GetSelectionFilter

- Depth: 2
- Call path: Report 25 → Table 840.LookupCashFlowFilter → Page 849.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page849.txt:174` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCashFlow(CashFlowForecast));`

---

### Codeunit 41.MakeDateFilter2

- Depth: 3
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:404` — `EXIT(Position);`

---

### Codeunit 41.ReadCharacter

- Depth: 3
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.ReadCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 46.GetSelectionFilter

- Depth: 3
- Call path: Report 25.FormLookUpDimFilter → Page 560.GetSelectionFilter → Codeunit 46.GetSelectionFilterForDimensionValue → Codeunit 46.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:30` — `TempRecRefCount := TempRecRef.COUNT;`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:32` — `TempRecRef.FIND('-');`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:36` — `RecRef.FIND;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:67` — `EXIT(SelectionFilter);`

---

### Codeunit 46.GetSelectionFilterForCashFlow

- Depth: 3
- Call path: Report 25 → Table 840.LookupCashFlowFilter → Page 849.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCashFlow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:177` — `EXIT(GetSelectionFilter(RecRef,CashFlowForecast.FIELDNO("No.")));`

---

### Codeunit 46.GetSelectionFilterForCostCenter

- Depth: 3
- Call path: Report 25 → Table 1112.LookupCostCenterFilter → Page 1122.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCostCenter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:201` — `EXIT(GetSelectionFilter(RecRef,CostCenter.FIELDNO(Code)));`

---

### Codeunit 46.GetSelectionFilterForCostObject

- Depth: 3
- Call path: Report 25 → Table 1113.LookupCostObjectFilter → Page 1123.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCostObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:209` — `EXIT(GetSelectionFilter(RecRef,CostObject.FIELDNO(Code)));`

---

### Codeunit 8.CalcCFAccount

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCFAccount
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

### Codeunit 8.CalcCostType

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCostType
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

### Codeunit 8.CalcGLAcc

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcGLAcc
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

### Codeunit 8.EvaluateExpression

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.EvaluateExpression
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

### Codeunit 8.SetCFAccColumnFilter

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccColumnFilter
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

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccRowFilter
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

### Codeunit 8.SetCostTypeColumnFilters

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCostTypeColumnFilters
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

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCostTypeRowFilters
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

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetGLAccColumnFilters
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

- Depth: 3
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetGLAccRowFilters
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

### Codeunit 9200.GetFormatString

- Depth: 3
- Call path: Report 25 → Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue → Codeunit 9200.GetFormatString
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:618` — `EXIT(STRSUBSTNO(RoundingFormatTxt,AmountDecimal));`

---

### Codeunit 9200.RoundValue

- Depth: 3
- Call path: Report 25 → Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue → Codeunit 9200.RoundValue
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

### Codeunit 41.FindDate

- Depth: 4
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:543` — `EXIT(TRUE);`

---

### Codeunit 41.FindDates

- Depth: 4
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:559` — `EXIT(TRUE);`

---

### Codeunit 41.FindPeriod

- Depth: 4
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — IF (FindYear) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:491` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE)`
- **record_filter** — IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:493` — `AccountingPeriod.SETRANGE("New Fiscal Year");`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:503` — `AccountingPeriod.FINDFIRST`
- **record_filter** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:505` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:507` — `AccountingPeriod.FIND('=<');`
- **record_filter** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:508` — `AccountingPeriod.SETRANGE("New Fiscal Year");`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:513` — `AccountingPeriod.FIND('=<');`
- **exit** — IF (Sign = '') ELSE → IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:517` — `EXIT(TRUE);`
- **record_lookup** — IF (Sign = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:521` — `AccountingPeriod.FIND('=<');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:532` — `EXIT(TRUE);`

---

### Codeunit 41.FindText

- Depth: 4
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Position = Position2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:569` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:571` — `EXIT(TRUE);`

---

### Codeunit 46.AddQuotes

- Depth: 4
- Call path: Report 25.FormLookUpDimFilter → Page 560.GetSelectionFilter → Codeunit 46.GetSelectionFilterForDimensionValue → Codeunit 46.GetSelectionFilter → Codeunit 46.AddQuotes
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:73` — `EXIT('''' + inString + '''');`

---

### Codeunit 8.AccPeriodStartEnd

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccColumnFilter → Codeunit 8.AccPeriodStartEnd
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

### Codeunit 8.CalcColumnDates

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCostTypeColumnFilters → Codeunit 8.CalcColumnDates
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.ConflictAmountType

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCFAccount → Codeunit 8.ConflictAmountType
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

### Codeunit 8.ExchangeAmtAddCurrToLCY

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcGLAcc → Codeunit 8.ExchangeAmtAddCurrToLCY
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

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccColumnFilter → Codeunit 8.FindEndOfFiscalYear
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

### Codeunit 8.GetAnalysisAmount

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcGLAcc → Codeunit 8.GetAnalysisAmount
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

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.EvaluateExpression → Codeunit 8.GetBasePercentLine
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

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCFAccount → Codeunit 8.GetDimTotalingFilter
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

### Codeunit 8.HasCostDimFilter

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCostType → Codeunit 8.HasCostDimFilter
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

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCostType → Codeunit 8.HasDimFilter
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

### Codeunit 8.ShowError

- Depth: 4
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.EvaluateExpression → Codeunit 8.ShowError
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

### Codeunit 9200.ReadNormalDecimalFormat

- Depth: 4
- Call path: Report 25 → Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue → Codeunit 9200.GetFormatString → Codeunit 9200.ReadNormalDecimalFormat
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

### Codeunit 41.ReadNumeral

- Depth: 5
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadNumeral
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Position2 = Position) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:591` — `EXIT(FALSE);`
- **error** — IF ((Numeral < 1) OR (Numeral > 999)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:597` — `ERROR(NumeralOutOfRangeError);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:598` — `EXIT(TRUE);`

---

### Codeunit 41.ReadSymbol

- Depth: 5
- Call path: Report 25 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadSymbol
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Token <> COPYSTR(Text,Position,STRLEN(Token))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:577` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:580` — `EXIT(TRUE);`

---

### Codeunit 8.AccPeriodEndDate

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccColumnFilter → Codeunit 8.AccPeriodStartEnd → Codeunit 8.AccPeriodEndDate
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

### Codeunit 8.AccPeriodStartOrEnd

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccColumnFilter → Codeunit 8.AccPeriodStartEnd → Codeunit 8.AccPeriodStartOrEnd
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.ConvDimTotalingFilter

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcCFAccount → Codeunit 8.GetDimTotalingFilter → Codeunit 8.ConvDimTotalingFilter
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

### Codeunit 8.InitBasePercents

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.EvaluateExpression → Codeunit 8.GetBasePercentLine → Codeunit 8.InitBasePercents
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcGLAcc → Codeunit 8.ExchangeAmtAddCurrToLCY → Table 330.ExchangeAmtLCYToFCY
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

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.CalcGLAcc → Codeunit 8.ExchangeAmtAddCurrToLCY → Table 330.ExchangeRate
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

- Depth: 5
- Call path: Report 25 → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue → Codeunit 8.SetCFAccColumnFilter → Codeunit 8.AccPeriodStartEnd → Table 334.ParsePeriodFormula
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

## 4. Condition-to-data lineage

### Report 25.FormGetCaptionClass

CASE condition: DimNo
- Source: Report25.txt:798
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 1 Code" <> ''
- Source: Report25.txt:801
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (1)
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 2 Code" <> ''
- Source: Report25.txt:807
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (2)
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 3 Code" <> ''
- Source: Report25.txt:813
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (3)
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 4 Code" <> ''
- Source: Report25.txt:819
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (4)
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.FormLookUpDimFilter

IF condition: Dim = ''
- Source: Report25.txt:783
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValList.RUNMODAL = ACTION::LookupOK
- Source: Report25.txt:788
- Table field references:
  - DimValList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim = '') = True
    - Unresolved incoming values: DimValList.RUNMODAL, ACTION
  - Incoming path 2: IF (Dim = '') = False
    - Unresolved incoming values: DimValList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.ShowLine

IF condition: "Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent"
- Source: Report25.txt:766
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No
- Source: Report25.txt:768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = True
  - Incoming path 2: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Acc. Schedule Line".Bold <> Bold
- Source: Report25.txt:770
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = True -> IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) = True
    - Unresolved incoming values: Bold
  - Incoming path 2: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = False -> IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) = True
    - Unresolved incoming values: Bold
  - Incoming path 3: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = True -> IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) = False
    - Unresolved incoming values: Bold
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Acc. Schedule Line".Italic <> Italic
- Source: Report25.txt:772
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = True -> IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) = True -> IF ("Acc. Schedule Line".Bold <> Bold) = True
    - Unresolved incoming values: Italic
  - Incoming path 2: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = False -> IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) = True -> IF ("Acc. Schedule Line".Bold <> Bold) = True
    - Unresolved incoming values: Italic
  - Incoming path 3: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = True -> IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) = False -> IF ("Acc. Schedule Line".Bold <> Bold) = True
    - Unresolved incoming values: Italic
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.TransferValues

IF condition: AccSchedNameHidden <> ''
- Source: Report25.txt:831
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedNameHidden
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutNameHidden <> ''
- Source: Report25.txt:833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True
    - Unresolved incoming values: ColumnLayoutNameHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False
    - Unresolved incoming values: ColumnLayoutNameHidden
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFilterHidden <> ''
- Source: Report25.txt:835
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = True
    - Unresolved incoming values: DateFilterHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False -> IF (ColumnLayoutNameHidden <> '') = True
    - Unresolved incoming values: DateFilterHidden
  - Incoming path 3: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = False
    - Unresolved incoming values: DateFilterHidden
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLBudgetFilterHidden <> ''
- Source: Report25.txt:837
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True
    - Unresolved incoming values: GLBudgetFilterHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True
    - Unresolved incoming values: GLBudgetFilterHidden
  - Incoming path 3: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = False -> IF (DateFilterHidden <> '') = True
    - Unresolved incoming values: GLBudgetFilterHidden
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostBudgetFilterHidden <> ''
- Source: Report25.txt:839
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True
    - Unresolved incoming values: CostBudgetFilterHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True
    - Unresolved incoming values: CostBudgetFilterHidden
  - Incoming path 3: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = False -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True
    - Unresolved incoming values: CostBudgetFilterHidden
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BusinessUnitFilterHidden <> ''
- Source: Report25.txt:841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True
    - Unresolved incoming values: BusinessUnitFilterHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True
    - Unresolved incoming values: BusinessUnitFilterHidden
  - Incoming path 3: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = False -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True
    - Unresolved incoming values: BusinessUnitFilterHidden
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim1FilterHidden <> ''
- Source: Report25.txt:843
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True -> IF (BusinessUnitFilterHidden <> '') = True
    - Unresolved incoming values: Dim1FilterHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False -> IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True -> IF (BusinessUnitFilterHidden <> '') = True
    - Unresolved incoming values: Dim1FilterHidden
  - Incoming path 3: IF (AccSchedNameHidden <> '') = True -> IF (ColumnLayoutNameHidden <> '') = False -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True -> IF (BusinessUnitFilterHidden <> '') = True
    - Unresolved incoming values: Dim1FilterHidden
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim2FilterHidden <> ''
- Source: Report25.txt:845
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True -> IF (BusinessUnitFilterHidden <> '') = True -> IF (Dim1FilterHidden <> '') = True
    - Unresolved incoming values: Dim2FilterHidden
  - Incoming path 2: IF (ColumnLayoutNameHidden <> '') = True -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True -> IF (BusinessUnitFilterHidden <> '') = True -> IF (Dim1FilterHidden <> '') = True
    - Unresolved incoming values: Dim2FilterHidden
  - Incoming path 3: IF (ColumnLayoutNameHidden <> '') = False -> IF (DateFilterHidden <> '') = True -> IF (GLBudgetFilterHidden <> '') = True -> IF (CostBudgetFilterHidden <> '') = True -> IF (BusinessUnitFilterHidden <> '') = True -> IF (Dim1FilterHidden <> '') = True
    - Unresolved incoming values: Dim2FilterHidden
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim3FilterHidden <> ''
- Source: Report25.txt:847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Dim3FilterHidden
  - Incoming path 2: CASE 
    - Unresolved incoming values: Dim3FilterHidden
  - Incoming path 3: CASE 
    - Unresolved incoming values: Dim3FilterHidden
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim4FilterHidden <> ''
- Source: Report25.txt:849
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE 
    - Unresolved incoming values: Dim4FilterHidden
  - Incoming path 2: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE 
    - Unresolved incoming values: Dim4FilterHidden
  - Incoming path 3: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE 
    - Unresolved incoming values: Dim4FilterHidden
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName <> ''
- Source: Report25.txt:852
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE  -> IF (Dim4FilterHidden <> '') = True -> CASE 
    - Unresolved incoming values: AccSchedName
  - Incoming path 2: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE  -> IF (Dim4FilterHidden <> '') = True -> CASE 
    - Unresolved incoming values: AccSchedName
  - Incoming path 3: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE  -> IF (Dim4FilterHidden <> '') = True -> CASE 
    - Unresolved incoming values: AccSchedName
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AccScheduleName.GET(AccSchedName)
- Source: Report25.txt:853
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE  -> IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True
    - Unresolved incoming values: AccSchedName
  - Incoming path 2: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE  -> IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True
    - Unresolved incoming values: AccSchedName
  - Incoming path 3: CASE  -> IF (Dim3FilterHidden <> '') = True -> CASE  -> IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True
    - Unresolved incoming values: AccSchedName
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName = ''
- Source: Report25.txt:855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE 
    - AccSchedName := '' (source line 854)
  - Incoming path 2: IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE 
    - AccSchedName := '' (source line 854)
  - Incoming path 3: IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE 
    - AccSchedName := '' (source line 854)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName.FINDFIRST
- Source: Report25.txt:856
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE  -> IF (AccSchedName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
  - Incoming path 2: CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE  -> IF (AccSchedName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
  - Incoming path 3: CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE  -> IF (AccSchedName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutName <> ''
- Source: Report25.txt:859
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AccSchedName = '') = True -> IF (AccScheduleName.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: ColumnLayoutName
  - Incoming path 2: CASE  -> CASE  -> IF (AccSchedName = '') = True -> IF (AccScheduleName.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: ColumnLayoutName
  - Incoming path 3: CASE  -> CASE  -> IF (AccSchedName = '') = True -> IF (AccScheduleName.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: ColumnLayoutName
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ColumnLayoutName2.GET(ColumnLayoutName)
- Source: Report25.txt:860
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AccSchedName = '') = True -> IF (AccScheduleName.FINDFIRST) = True -> CASE  -> CASE  -> IF (ColumnLayoutName <> '') = True
    - Unresolved incoming values: ColumnLayoutName
  - Incoming path 2: CASE  -> IF (AccSchedName = '') = True -> IF (AccScheduleName.FINDFIRST) = True -> CASE  -> CASE  -> IF (ColumnLayoutName <> '') = True
    - Unresolved incoming values: ColumnLayoutName
  - Incoming path 3: CASE  -> IF (AccSchedName = '') = True -> IF (AccScheduleName.FINDFIRST) = True -> CASE  -> CASE  -> IF (ColumnLayoutName <> '') = True
    - Unresolved incoming values: ColumnLayoutName
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName."Analysis View Name" <> ''
- Source: Report25.txt:863
- Table field references:
  - AccScheduleName.Analysis View Name: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: AccScheduleName."Analysis View Name"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: AccScheduleName."Analysis View Name"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: AccScheduleName."Analysis View Name"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.UpdateFilters

IF condition: UseHiddenFilters
- Source: Report25.txt:873
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseHiddenFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutName = ''
- Source: Report25.txt:884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseHiddenFilters) = True
    - Unresolved incoming values: ColumnLayoutName
  - Incoming path 2: IF (UseHiddenFilters) = False
    - Unresolved incoming values: ColumnLayoutName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName.FINDFIRST
- Source: Report25.txt:885
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseHiddenFilters) = True -> IF (ColumnLayoutName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
  - Incoming path 2: IF (UseHiddenFilters) = False -> IF (ColumnLayoutName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.ValidateAccSchedName

IF condition: AccScheduleName."Default Column Layout" <> ''
- Source: Report25.txt:893
- Table field references:
  - AccScheduleName.Default Column Layout: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccScheduleName."Default Column Layout"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName."Analysis View Name" <> ''
- Source: Report25.txt:895
- Table field references:
  - AccScheduleName.Analysis View Name: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccScheduleName."Default Column Layout" <> '') = True
    - Unresolved incoming values: AccScheduleName."Analysis View Name"
  - Incoming path 2: IF (AccScheduleName."Default Column Layout" <> '') = False
    - Unresolved incoming values: AccScheduleName."Analysis View Name"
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

### Codeunit 8.FindFiscalYear

IF condition: AccountingPeriod.FINDLAST
- Source: Codeunit8.txt:236
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDLAST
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

### Table 1112.LookupCostCenterFilter

IF condition: ChartOfCostCenters.RUNMODAL = ACTION::LookupOK
- Source: Table1112.txt:204
- Table field references:
  - ChartOfCostCenters.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChartOfCostCenters.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1113.LookupCostObjectFilter

IF condition: ChartOfCostObjects.RUNMODAL = ACTION::LookupOK
- Source: Table1113.txt:174
- Table field references:
  - ChartOfCostObjects.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChartOfCostObjects.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 840.LookupCashFlowFilter

IF condition: CashFlowForecastList.RUNMODAL = ACTION::LookupOK
- Source: Table840.txt:230
- Table field references:
  - CashFlowForecastList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CashFlowForecastList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: Codeunit41.txt:299
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 298)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 298
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: Codeunit41.txt:302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 303)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 303)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False
    - Unresolved incoming values: OK
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date1 = Date2
- Source: Codeunit41.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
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

### Codeunit 9200.FormatValue

IF condition: Value <> 0
- Source: Codeunit9200.txt:583
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Value := RoundValue(Value,RoundingFactor) (source line 581)
      - Depends on Value assigned RoundValue(Value,RoundingFactor) at line 581
      - Upstream RoundingFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter2

IF condition: EVALUATE(DateFormula,DateFilterText)
- Source: Codeunit41.txt:342
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DateFormula, DateFilterText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position = 0
- Source: Codeunit41.txt:347
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False
    - Position := STRPOS(DateFilterText,'+') (source line 346)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > 0
- Source: Codeunit41.txt:350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True
    - Position := STRPOS(DateFilterText,'-') (source line 348)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False
    - Position := STRPOS(DateFilterText,'+') (source line 346)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EVALUATE(DateFormula,RemainderOfText)
- Source: Codeunit41.txt:352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True
    - RemainderOfText := DELCHR(COPYSTR(DateFilterText,Position)) (source line 351)
      - Upstream DateFilterText has no tracked assignment on this path
      - Upstream Position has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True
    - RemainderOfText := DELCHR(COPYSTR(DateFilterText,Position)) (source line 351)
      - Upstream DateFilterText has no tracked assignment on this path
      - Upstream Position has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartOfText <> ''
- Source: Codeunit41.txt:363
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True
    - Unresolved incoming values: PartOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True
    - Unresolved incoming values: PartOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True
    - Unresolved incoming values: PartOfText
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PartOfText
- Source: Codeunit41.txt:364
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)
- Source: Codeunit41.txt:387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainderOfText <> ''
- Source: Codeunit41.txt:392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK AND (RemainderOfText <> '')
- Source: Codeunit41.txt:400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('PERIOD',1,STRLEN(PartOfText)),COPYSTR(PeriodText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('YEAR',1,STRLEN(PartOfText)),COPYSTR(YearText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('TODAY',1,STRLEN(PartOfText)),COPYSTR(TodayText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - 95 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 46.GetSelectionFilter

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:31
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TempRecRefCount := TempRecRef.COUNT (source line 30)
      - Upstream TempRecRef.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempRecRef.FIND
- Source: Codeunit46.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True
    - Unresolved incoming values: TempRecRef.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount = 0
- Source: Codeunit46.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False
    - TempRecRefCount := TempRecRefCount - 1 (source line 53)
      - Depends on TempRecRefCount assigned TempRecRefCount - 1 at line 53
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectionFilter <> ''
- Source: Codeunit46.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False
    - Unresolved incoming values: SelectionFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstRecRef = LastRecRef
- Source: Codeunit46.txt:60
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True
    - Unresolved incoming values: FirstRecRef, LastRecRef
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - 9 additional incoming paths omitted.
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

### Codeunit 41.FindDate

IF condition: Position > Length
- Source: Codeunit41.txt:541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindDates

IF condition: Position > Length
- Source: Codeunit41.txt:557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindPeriod

IF condition: FindYear
- Source: Codeunit41.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindYear
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadSymbol('+',DateFilterText,Position,Length)
- Source: Codeunit41.txt:495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True
    - Unresolved incoming values: DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False
    - Unresolved incoming values: DateFilterText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadSymbol('-',DateFilterText,Position,Length)
- Source: Codeunit41.txt:498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False
    - Unresolved incoming values: DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False
    - Unresolved incoming values: DateFilterText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign = ''
- Source: Codeunit41.txt:500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True
    - Sign := '+' (source line 496)
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True
    - Sign := '+' (source line 496)
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True
    - Sign := '-' (source line 499)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadNumeral(Numeral,DateFilterText,Position,Length)
- Source: Codeunit41.txt:501
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindYear
- Source: Codeunit41.txt:502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReadNumeral(Numeral,DateFilterText,Position,Length)
- Source: Codeunit41.txt:516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign = '-'
- Source: Codeunit41.txt:518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT = 0
- Source: Codeunit41.txt:525
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - 39 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > Length
- Source: Codeunit41.txt:530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 3: IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindText

IF condition: Position = Position2
- Source: Codeunit41.txt:568
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Position2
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

### Codeunit 41.ReadNumeral

IF condition: Position2 = Position
- Source: Codeunit41.txt:590
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position2, Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Numeral < 1) OR (Numeral > 999)
- Source: Codeunit41.txt:596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position2 = Position) = True
    - Unresolved incoming values: Numeral
  - Incoming path 2: IF (Position2 = Position) = False
    - Unresolved incoming values: Numeral
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.ReadSymbol

IF condition: Token <> COPYSTR(Text,Position,STRLEN(Token))
- Source: Codeunit41.txt:576
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Token, Text, Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.AccPeriodEndDate

IF condition: AccountingPeriod.FIND('>')
- Source: Codeunit8.txt:314
- Assignment provenance: path_specific; symbolic only, not evaluated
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 85 — Acc. Schedule Line | DELETE | 1 | 0 |
| Table 1112 — Cost Center | DELETEALL | 1 | 0 |
| Table 1113 — Cost Object | DELETEALL | 1 | 0 |
| Table 334 — Column Layout | DELETEALL | 1 | 0 |
| Table 842 — Cash Flow Account Comment | DELETEALL | 1 | 0 |
| Table 847 — Cash Flow Forecast Entry | DELETEALL | 1 | 0 |
| Table 333 — Column Layout Name | INSERT | 1 | 0 |
| Table 334 — Column Layout | INSERT | 1 | 0 |
| Table 84 — Acc. Schedule Name | INSERT | 1 | 0 |
| Table 85 — Acc. Schedule Line | INSERT | 4 | 0 |
| Table 333 — Column Layout Name | MODIFY | 1 | 0 |
| Table 843 — Cash Flow Setup | MODIFY | 1 | 0 |
| Table 1103 — Cost Type | READ | 36 | 0 |
| Table 1104 — Cost Entry | READ | 14 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 6 | 0 |
| Table 1109 — Cost Budget Entry | READ | 7 | 0 |
| Table 1112 — Cost Center | READ | 3 | 0 |
| Table 1113 — Cost Object | READ | 3 | 0 |
| Table 15 — G/L Account | READ | 30 | 0 |
| Table 17 — G/L Entry | READ | 4 | 0 |
| Table 333 — Column Layout Name | READ | 6 | 0 |
| Table 334 — Column Layout | READ | 16 | 0 |
| Table 349 — Dimension Value | READ | 36 | 0 |
| Table 363 — Analysis View | READ | 7 | 1 |
| Table 365 — Analysis View Entry | READ | 3 | 1 |
| Table 376 — G/L Account (Analysis View) | READ | 19 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 32 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 84 — Acc. Schedule Name | READ | 9 | 0 |
| Table 841 — Cash Flow Account | READ | 29 | 0 |
| Table 842 — Cash Flow Account Comment | READ | 2 | 0 |
| Table 843 — Cash Flow Setup | READ | 4 | 0 |
| Table 847 — Cash Flow Forecast Entry | READ | 6 | 0 |
| Table 85 — Acc. Schedule Line | READ | 14 | 0 |
| Table 856 — Cash Flow Report Selection | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 9 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 1103 — Cost Type | RELATION | 2 | 0 |
| Table 1110 — Cost Budget Name | RELATION | 1 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 333 — Column Layout Name | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 84 — Acc. Schedule Name | RELATION | 1 | 0 |
| Table 95 — G/L Budget Name | RELATION | 1 | 0 |
| Table 1112 — Cost Center | SOURCE | 1 | 0 |
| Table 1113 — Cost Object | SOURCE | 1 | 0 |
| Table 334 — Column Layout | SOURCE | 1 | 0 |
| Table 349 — Dimension Value | SOURCE | 1 | 0 |
| Table 84 — Acc. Schedule Name | SOURCE | 1 | 0 |
| Table 840 — Cash Flow Forecast | SOURCE | 1 | 0 |
| Table 85 — Acc. Schedule Line | SOURCE | 3 | 0 |
| Table 843 — Cash Flow Setup | VALIDATE | 1 | 0 |
| Table 1103 — Cost Type | VAR | 9 | 0 |
| Table 1104 — Cost Entry | VAR | 3 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 6 | 0 |
| Table 1109 — Cost Budget Entry | VAR | 3 | 0 |
| Table 1110 — Cost Budget Name | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 7 | 0 |
| Table 1113 — Cost Object | VAR | 7 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 7 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 220 — Business Unit | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 333 — Column Layout Name | VAR | 6 | 0 |
| Table 334 — Column Layout | VAR | 21 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 10 | 0 |
| Table 363 — Analysis View | VAR | 3 | 0 |
| Table 365 — Analysis View Entry | VAR | 3 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 376 — G/L Account (Analysis View) | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 4 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 8 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 6 — Customer Price Group | VAR | 1 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 84 — Acc. Schedule Name | VAR | 5 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 7 | 0 |
| Table 841 — Cash Flow Account | VAR | 8 | 0 |
| Table 842 — Cash Flow Account Comment | VAR | 1 | 0 |
| Table 843 — Cash Flow Setup | VAR | 1 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 4 | 0 |
| Table 85 — Acc. Schedule Line | VAR | 30 | 0 |
| Table 856 — Cash Flow Report Selection | VAR | 1 | 0 |
| Table 94 — Inventory Posting Group | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 96 — G/L Budget Entry | VAR | 1 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 1112 — Cost Center | WRITE | 1 | 0 |
| Table 1113 — Cost Object | WRITE | 1 | 0 |
| Table 333 — Column Layout Name | WRITE | 2 | 0 |
| Table 334 — Column Layout | WRITE | 2 | 0 |
| Table 84 — Acc. Schedule Name | WRITE | 1 | 0 |
| Table 842 — Cash Flow Account Comment | WRITE | 1 | 0 |
| Table 843 — Cash Flow Setup | WRITE | 1 | 0 |
| Table 847 — Cash Flow Forecast Entry | WRITE | 1 | 0 |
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
| Codeunit 8.FormatCellAsText | MODIFIED_STANDARD | Codeunit 9200.FormatValue | STANDARD_UNCHANGED |
| Report 25.FormLookUpDimFilter | MODIFIED_STANDARD | Page 560.GetSelectionFilter | STANDARD_UNCHANGED |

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

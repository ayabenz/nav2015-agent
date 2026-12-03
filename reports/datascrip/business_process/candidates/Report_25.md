# NAV Business Process: Report 25

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 25`
- Maximum call depth: `2`
- Procedures discovered: `31`
- CALL edges: `29`
- Procedures with condition analysis: `31`
- Table metadata loaded: `51`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 31 |
| Call edges | 29 |
| Tables referenced | 54 |
| Unresolved call targets | 0 |
| Table usage READ | 296 |
| Table usage REF | 6 |
| Table usage RELATION | 9 |
| Table usage SOURCE | 9 |
| Table usage VAR | 182 |
| Table usage WRITE | 14 |
| Source effect exit | 46 |
| Source effect record_filter | 6 |
| Source effect record_lookup | 7 |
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
  - Evidence: `AllObjects.txt:313034` — `EXIT('1,6,' + AnalysisView."Dimension 1 Code");`
- **exit** — CASE (DimNo) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313035` — `EXIT(STRSUBSTNO(Text005,DimNo));`
- **exit** — CASE (DimNo) = 2 → IF (AnalysisView."Dimension 2 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313040` — `EXIT('1,6,' + AnalysisView."Dimension 2 Code");`
- **exit** — CASE (DimNo) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313041` — `EXIT(STRSUBSTNO(Text005,DimNo));`
- **exit** — CASE (DimNo) = 3 → IF (AnalysisView."Dimension 3 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313046` — `EXIT('1,6,' + AnalysisView."Dimension 3 Code");`
- **exit** — CASE (DimNo) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313047` — `EXIT(STRSUBSTNO(Text005,DimNo));`
- **exit** — CASE (DimNo) = 4 → IF (AnalysisView."Dimension 4 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313052` — `EXIT('1,6,' + AnalysisView."Dimension 4 Code");`
- **exit** — CASE (DimNo) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313053` — `EXIT(STRSUBSTNO(Text005,DimNo));`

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
  - Evidence: `AllObjects.txt:313016` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313018` — `DimVal.SETRANGE("Dimension Code",Dim);`
- **exit** — IF (DimValList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313023` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313025` — `EXIT(FALSE)`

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
  - Evidence: `AllObjects.txt:312953` — `AccScheduleName.SETRANGE(Name,AccSchedName);`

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
  - Evidence: `AllObjects.txt:312999` — `EXIT(FALSE);`
- **exit** — IF ("Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313001` — `EXIT(FALSE);`
- **exit** — IF ("Acc. Schedule Line".Bold <> Bold) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313003` — `EXIT(FALSE);`
- **exit** — IF ("Acc. Schedule Line".Italic <> Italic) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313005` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313007` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:313062` — `GLSetup.GET;`
- **record_lookup** — IF (AccScheduleName."Analysis View Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313096` — `AnalysisView.GET(AccScheduleName."Analysis View Name")`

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
  - Evidence: `AllObjects.txt:313124` — `AccScheduleName.GET(AccSchedName);`
- **record_lookup** — IF (AccScheduleName."Analysis View Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:313128` — `AnalysisView.GET(AccScheduleName."Analysis View Name")`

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
  - Evidence: `AllObjects.txt:2743879` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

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
  - Evidence: `AllObjects.txt:2745212` — `ColumnLayoutName.GET(CurrentColumnName);`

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
  - Evidence: `AllObjects.txt:2745161` — `AccSchedName.GET(CurrentSchedName);`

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

### Codeunit 8.FormatCellAsText

- Depth: 1
- Call path: Report 25 → Codeunit 8.FormatCellAsText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746421` — `EXIT(ValueAsText);`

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
  - Evidence: `AllObjects.txt:2746426` — `EXIT(DivisionError);`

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
  - Evidence: `AllObjects.txt:2746431` — `EXIT(PeriodError);`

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
  - Evidence: `AllObjects.txt:2745243` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745246` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2745178` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745181` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3151058` — `EXIT(SelectionFilterManagement.GetSelectionFilterForDimensionValue(DimVal));`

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
  - Evidence: `AllObjects.txt:106499` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:106501` — `EXIT(FALSE)`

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
  - Evidence: `AllObjects.txt:106684` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:106686` — `EXIT(FALSE)`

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
  - Evidence: `AllObjects.txt:92895` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:92897` — `EXIT(FALSE)`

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
  - Evidence: `AllObjects.txt:2761351` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761356` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761362` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761368` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761377` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761382` — `EXIT(0);`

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
  - Evidence: `AllObjects.txt:2762345` — `EXIT(GetSelectionFilter(RecRef,DimVal.FIELDNO(Code)));`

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
  - Evidence: `AllObjects.txt:2745628` — `AccSchedCellValue.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2745630` — `EXIT(Result);`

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
  - Evidence: `AllObjects.txt:2972789` — `EXIT(FORMAT(Value,0,GetFormatString(RoundingFactor,AddCurrency)));`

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
  - Evidence: `AllObjects.txt:3195744` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCostCenter(CostCenter));`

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
  - Evidence: `AllObjects.txt:3195943` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCostObject(CostObject));`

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
  - Evidence: `AllObjects.txt:3172015` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCashFlow(CashFlowForecast));`

---

## 4. Condition-to-data lineage

### Report 25.FormGetCaptionClass

CASE condition: DimNo
- Source: AllObjects.txt:313030
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 1 Code" <> ''
- Source: AllObjects.txt:313033
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (1)
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 2 Code" <> ''
- Source: AllObjects.txt:313039
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (2)
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 3 Code" <> ''
- Source: AllObjects.txt:313045
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (3)
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 4 Code" <> ''
- Source: AllObjects.txt:313051
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimNo IN (4)
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.FormLookUpDimFilter

IF condition: Dim = ''
- Source: AllObjects.txt:313015
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValList.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:313020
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
- Source: AllObjects.txt:312998
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Acc. Schedule Line".Show = "Acc. Schedule Line".Show::No
- Source: AllObjects.txt:313000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = True
  - Incoming path 2: IF ("Acc. Schedule Line"."Totaling Type" = "Acc. Schedule Line"."Totaling Type"::"Set Base For Percent") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Acc. Schedule Line".Bold <> Bold
- Source: AllObjects.txt:313002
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
- Source: AllObjects.txt:313004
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
- Source: AllObjects.txt:313063
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccSchedNameHidden
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutNameHidden <> ''
- Source: AllObjects.txt:313065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedNameHidden <> '') = True
    - Unresolved incoming values: ColumnLayoutNameHidden
  - Incoming path 2: IF (AccSchedNameHidden <> '') = False
    - Unresolved incoming values: ColumnLayoutNameHidden
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFilterHidden <> ''
- Source: AllObjects.txt:313067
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
- Source: AllObjects.txt:313069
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
- Source: AllObjects.txt:313071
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
- Source: AllObjects.txt:313073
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
- Source: AllObjects.txt:313075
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
- Source: AllObjects.txt:313077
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
- Source: AllObjects.txt:313079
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
- Source: AllObjects.txt:313081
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
- Source: AllObjects.txt:313084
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
- Source: AllObjects.txt:313085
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
- Source: AllObjects.txt:313087
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE 
    - AccSchedName := '' (source line 313086)
  - Incoming path 2: IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE 
    - AccSchedName := '' (source line 313086)
  - Incoming path 3: IF (Dim4FilterHidden <> '') = True -> CASE  -> IF (AccSchedName <> '') = True -> IF (NOT AccScheduleName.GET(AccSchedName)) = True -> CASE  -> CASE 
    - AccSchedName := '' (source line 313086)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName.FINDFIRST
- Source: AllObjects.txt:313088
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
- Source: AllObjects.txt:313091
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
- Source: AllObjects.txt:313092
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
- Source: AllObjects.txt:313095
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
- Source: AllObjects.txt:313105
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseHiddenFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnLayoutName = ''
- Source: AllObjects.txt:313116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseHiddenFilters) = True
    - Unresolved incoming values: ColumnLayoutName
  - Incoming path 2: IF (UseHiddenFilters) = False
    - Unresolved incoming values: ColumnLayoutName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName.FINDFIRST
- Source: AllObjects.txt:313117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseHiddenFilters) = True -> IF (ColumnLayoutName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
  - Incoming path 2: IF (UseHiddenFilters) = False -> IF (ColumnLayoutName = '') = True
    - Unresolved incoming values: AccScheduleName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 25.ValidateAccSchedName

IF condition: AccScheduleName."Default Column Layout" <> ''
- Source: AllObjects.txt:313125
- Table field references:
  - AccScheduleName.Default Column Layout: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccScheduleName."Default Column Layout"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccScheduleName."Analysis View Name" <> ''
- Source: AllObjects.txt:313127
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

### Codeunit 8.FindFiscalYear

IF condition: AccountingPeriod.FINDLAST
- Source: AllObjects.txt:2745304
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDLAST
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

### Table 1112.LookupCostCenterFilter

IF condition: ChartOfCostCenters.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:106497
- Table field references:
  - ChartOfCostCenters.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChartOfCostCenters.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1113.LookupCostObjectFilter

IF condition: ChartOfCostObjects.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:106682
- Table field references:
  - ChartOfCostObjects.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChartOfCostObjects.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 840.LookupCashFlowFilter

IF condition: CashFlowForecastList.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:92893
- Table field references:
  - CashFlowForecastList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CashFlowForecastList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: AllObjects.txt:2761350
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 2761349)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 2761349
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: AllObjects.txt:2761353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761357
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
- Source: AllObjects.txt:2761358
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
- Source: AllObjects.txt:2761367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761369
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
- Source: AllObjects.txt:2761376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761378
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

### Codeunit 9200.FormatValue

IF condition: Value <> 0
- Source: AllObjects.txt:2972788
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Value := RoundValue(Value,RoundingFactor) (source line 2972786)
      - Depends on Value assigned RoundValue(Value,RoundingFactor) at line 2972786
      - Upstream RoundingFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1103 — Cost Type | READ | 36 | 0 |
| Table 1104 — Cost Entry | READ | 14 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 5 | 0 |
| Table 1109 — Cost Budget Entry | READ | 7 | 0 |
| Table 1112 — Cost Center | READ | 3 | 0 |
| Table 1113 — Cost Object | READ | 3 | 0 |
| Table 15 — G/L Account | READ | 30 | 0 |
| Table 17 — G/L Entry | READ | 4 | 0 |
| Table 333 — Column Layout Name | READ | 5 | 0 |
| Table 334 — Column Layout | READ | 16 | 0 |
| Table 349 — Dimension Value | READ | 30 | 0 |
| Table 363 — Analysis View | READ | 6 | 1 |
| Table 365 — Analysis View Entry | READ | 3 | 1 |
| Table 376 — G/L Account (Analysis View) | READ | 19 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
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
| Table 98 — General Ledger Setup | READ | 8 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 1103 — Cost Type | RELATION | 2 | 0 |
| Table 1110 — Cost Budget Name | RELATION | 1 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 333 — Column Layout Name | RELATION | 1 | 0 |
| Table 84 — Acc. Schedule Name | RELATION | 1 | 0 |
| Table 95 — G/L Budget Name | RELATION | 1 | 0 |
| Table 1112 — Cost Center | SOURCE | 1 | 0 |
| Table 1113 — Cost Object | SOURCE | 1 | 0 |
| Table 334 — Column Layout | SOURCE | 1 | 0 |
| Table 349 — Dimension Value | SOURCE | 1 | 0 |
| Table 84 — Acc. Schedule Name | SOURCE | 1 | 0 |
| Table 840 — Cash Flow Forecast | SOURCE | 1 | 0 |
| Table 85 — Acc. Schedule Line | SOURCE | 3 | 0 |
| Table 1103 — Cost Type | VAR | 9 | 0 |
| Table 1104 — Cost Entry | VAR | 3 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 5 | 0 |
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
| Table 333 — Column Layout Name | VAR | 5 | 0 |
| Table 334 — Column Layout | VAR | 21 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 9 | 0 |
| Table 363 — Analysis View | VAR | 2 | 0 |
| Table 365 — Analysis View Entry | VAR | 3 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 376 — G/L Account (Analysis View) | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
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
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 1112 — Cost Center | WRITE | 1 | 0 |
| Table 1113 — Cost Object | WRITE | 1 | 0 |
| Table 333 — Column Layout Name | WRITE | 1 | 0 |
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
| Codeunit 8.FormatCellAsText | MODIFIED_STANDARD | Codeunit 9200.FormatValue | STANDARD_UNCHANGED |
| Report 25.FormLookUpDimFilter | MODIFIED_STANDARD | Page 560.GetSelectionFilter | STANDARD_UNCHANGED |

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

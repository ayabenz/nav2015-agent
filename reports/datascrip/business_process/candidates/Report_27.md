# NAV Business Process: Report 27

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 27`
- Maximum call depth: `2`
- Procedures discovered: `32`
- CALL edges: `36`
- Procedures with condition analysis: `32`
- Table metadata loaded: `35`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 32 |
| Call edges | 36 |
| Tables referenced | 39 |
| Unresolved call targets | 0 |
| Table usage READ | 346 |
| Table usage REF | 6 |
| Table usage RELATION | 24 |
| Table usage SOURCE | 2 |
| Table usage VAR | 165 |
| Table usage WRITE | 30 |
| Source effect error | 2 |
| Source effect exit | 20 |
| Source effect record_filter | 45 |
| Source effect record_lookup | 12 |
| Source effect record_write | 16 |

## 3. Procedure call paths

### Report 27.CalcColumns

- Depth: 0
- Call path: Report 27.CalcColumns
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319657` — `EXIT(NonZero);`

---

### Report 27.CalcLine

- Depth: 0
- Call path: Report 27.CalcLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319554` — `EXIT(HasValue OR CalcColumns(Level));`

---

### Report 27.CreateExcelbook

- Depth: 0
- Call path: Report 27.CreateExcelbook
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:320015` — `ERROR('');`

---

### Report 27.FillTempCFAccount

- Depth: 0
- Call path: Report 27.FillTempCFAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 840 | READ | 2 |
| Table 841 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319853` — `TempSelectedDim.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319854` — `TempSelectedDim.SETRANGE("Dimension Code",TempCFAccount.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319855` — `TempSelectedDim.SETFILTER("Dimension Value Filter",'<>%1','');`
- **record_filter** — IF (TempSelectedDim.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319857` — `CFAccount.SETFILTER("No.",TempSelectedDim."Dimension Value Filter");`
- **record_write** — IF (CFAccount.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319863` — `TempCFAccount.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319869` — `TempCashFlowForecast.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319870` — `TempSelectedDim.SETFILTER("Dimension Code",TempCashFlowForecast.TABLECAPTION);`
- **record_filter** — IF (TempSelectedDim.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319872` — `TempCashFlowForecast.SETFILTER("No.",TempSelectedDim."Dimension Value Filter");`
- **record_write** — IF (CashFlowForecast.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319877` — `TempCashFlowForecast.INSERT;`

---

### Report 27.FillTempGLAccount

- Depth: 0
- Call path: Report 27.FillTempGLAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 3 |
| Table 220 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319821` — `TempSelectedDim.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319822` — `TempSelectedDim.SETRANGE("Dimension Code",TempGLAcc.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319823` — `TempSelectedDim.SETFILTER("Dimension Value Filter",'<>%1','');`
- **record_filter** — IF (TempSelectedDim.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319825` — `GLAcc.SETFILTER("No.",TempSelectedDim."Dimension Value Filter");`
- **record_write** — IF (GLAcc.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319831` — `TempGLAcc.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319837` — `TempBusUnit.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319838` — `TempSelectedDim.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319839` — `TempSelectedDim.SETFILTER("Dimension Code",TempBusUnit.TABLECAPTION);`
- **record_filter** — IF (TempSelectedDim.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319841` — `TempBusUnit.SETFILTER(Code,TempSelectedDim."Dimension Value Filter");`
- **record_write** — IF (BusUnit.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319846` — `TempBusUnit.INSERT;`

---

### Report 27.GetAccountSource

- Depth: 0
- Call path: Report 27.GetAccountSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (CalledGetAccountSource) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319806` — `EXIT;`

---

### Report 27.InitAccSchedLine

- Depth: 0
- Call path: Report 27.InitAccSchedLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 27.Iteration

- Depth: 0
- Call path: Report 27.Iteration
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Source-level effects by branch**

- **record_filter** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319693` — `TempGLAcc.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319695` — `TempGLAcc.SETCURRENTKEY("No.");`
- **record_filter** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319697` — `TempGLAcc.SETFILTER("No.",IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319699` — `SearchResult := TempGLAcc.FINDSET`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319713` — `TempBusUnit.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319715` — `TempBusUnit.SETCURRENTKEY(Code);`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319717` — `TempBusUnit.SETFILTER(Code,IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319719` — `SearchResult := TempBusUnit.FINDSET`
- **record_filter** — CASE (IterationDimCode) = TempCFAccount.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319735` — `TempCFAccount.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempCFAccount.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319736` — `TempCFAccount.SETFILTER("No.",IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempCFAccount.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319738` — `SearchResult := TempCFAccount.FINDSET`
- **record_filter** — CASE (IterationDimCode) = TempCashFlowForecast.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319752` — `TempCashFlowForecast.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempCashFlowForecast.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319753` — `TempCashFlowForecast.SETFILTER("No.",IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempCashFlowForecast.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319755` — `SearchResult := TempCashFlowForecast.FINDSET`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319770` — `TempDimVal.RESET;`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319772` — `TempDimVal.SETCURRENTKEY("Dimension Code",Code);`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319774` — `TempDimVal.SETRANGE("Dimension Code",IterationDimCode);`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319775` — `TempDimVal.SETFILTER(Code,IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) ELSE → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319777` — `SearchResult := TempDimVal.FINDSET`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319798` — `EXIT(SearchResult);`

---

### Report 27.MakeExcelDataHeader

- Depth: 0
- Call path: Report 27.MakeExcelDataHeader
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 27.MakeExcelInfo

- Depth: 0
- Call path: Report 27.MakeExcelInfo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 27.SetAccSchedLineFilter

- Depth: 0
- Call path: Report 27.SetAccSchedLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 85 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — CASE (AnalysisViewDimCode) = TempBusUnit.TABLECAPTION → IF (SetFilter) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319899` — `AccSchedLine.SETFILTER("Business Unit Filter",AnalysisViewFilter)`
- **record_filter** — CASE (AnalysisViewDimCode) = TempBusUnit.TABLECAPTION → IF (SetFilter) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319901` — `AccSchedLine.SETRANGE("Business Unit Filter");`
- **record_filter** — CASE (AnalysisViewDimCode) = TempCashFlowForecast.TABLECAPTION → IF (SetFilter) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319912` — `AccSchedLine.SETFILTER("Cash Flow Forecast Filter",AnalysisViewFilter)`
- **record_filter** — CASE (AnalysisViewDimCode) = TempCashFlowForecast.TABLECAPTION → IF (SetFilter) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319914` — `AccSchedLine.SETRANGE("Cash Flow Forecast Filter");`

---

### Report 27.TestCalcLine

- Depth: 0
- Call path: Report 27.TestCalcLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319619` — `EXIT(HasValue);`

---

### Report 27.UpdateColumnDim

- Depth: 0
- Call path: Report 27.UpdateColumnDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319668` — `SelectedDim.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319669` — `SelectedDim.SETRANGE("Object Type",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319670` — `SelectedDim.SETRANGE("Object ID",REPORT::"Dimensions - Total");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319671` — `SelectedDim.SETRANGE("Analysis View Code",AnalysisViewCode);`
- **record_write** — IF (SelectedDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:319679` — `TempDimSelectionBuf.INSERT;`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 27 → Codeunit 1.MakeDateFilter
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
- Call path: Report 27.CalcColumns → Codeunit 8.CalcCell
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
- Call path: Report 27 → Codeunit 8.CheckColumnName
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

### Codeunit 8.CopyColumnsToTemp

- Depth: 1
- Call path: Report 27 → Codeunit 8.CopyColumnsToTemp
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

### Codeunit 8.FormatCellAsText

- Depth: 1
- Call path: Report 27.CalcColumns → Codeunit 8.FormatCellAsText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2746421` — `EXIT(ValueAsText);`

---

### Codeunit 8.LookupColumnName

- Depth: 1
- Call path: Report 27 → Codeunit 8.LookupColumnName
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

### Codeunit 8.SetAccSchedName

- Depth: 1
- Call path: Report 27 → Codeunit 8.SetAccSchedName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 363.CopyAnalysisViewFilters

- Depth: 1
- Call path: Report 27.UpdateColumnDim → Table 363.CopyAnalysisViewFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | READ | 2 |
| Table 369 | WRITE | 4 |

**Source-level effects by branch**

- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Account Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) THEN → IF (SelectedDim."Dimension Value Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75007` — `SelectedDim.MODIFY;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Account Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75017` — `SelectedDim.INSERT;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Business Unit Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) THEN → IF (SelectedDim."Dimension Value Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75026` — `SelectedDim.MODIFY;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Business Unit Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75036` — `SelectedDim.INSERT;`

---

### Table 368.CompareDimText

- Depth: 1
- Call path: Report 27 → Table 368.CompareDimText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75586-75587` — `SelectedDim.SETCURRENTKEY(
        "User ID","Object Type","Object ID","Analysis View Code",Level,"Dimension Code");`
- **error** — IF (SelectedDimTextFromDb <> SelectedDimText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75594-75597` — `ERROR(
          Text000 +
          Text002,
          DimTextFieldName);`

---

### Table 368.SetDimSelectionLevelCFAcc

- Depth: 1
- Call path: Report 27 → Table 368.SetDimSelectionLevelCFAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 368.SetDimSelectionLevelGLAcc

- Depth: 1
- Call path: Report 27 → Table 368.SetDimSelectionLevelGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 369.GetSelectedDim

- Depth: 1
- Call path: Report 27 → Table 369.GetSelectedDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75781` — `TempSelectedDim.INSERT;`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Report 27 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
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

### Codeunit 8.CalcCellValue

- Depth: 2
- Call path: Report 27.CalcColumns → Codeunit 8.CalcCell → Codeunit 8.CalcCellValue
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

### Codeunit 8.FindFiscalYear

- Depth: 2
- Call path: Report 27.CalcColumns → Codeunit 8.CalcCell → Codeunit 8.FindFiscalYear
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

### Codeunit 9200.FormatValue

- Depth: 2
- Call path: Report 27.CalcColumns → Codeunit 8.FormatCellAsText → Codeunit 9200.FormatValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Value <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2972789` — `EXIT(FORMAT(Value,0,GetFormatString(RoundingFactor,AddCurrency)));`

---

### Table 368.AddDimCodeToText

- Depth: 2
- Call path: Report 27 → Table 368.CompareDimText → Table 368.AddDimCodeToText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 368.SetDefaultRangeOnSelectedDimTable

- Depth: 2
- Call path: Report 27 → Table 368.CompareDimText → Table 368.SetDefaultRangeOnSelectedDimTable
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75715` — `SelectedDim.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75716` — `SelectedDim.SETRANGE("Object Type",ObjectType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75717` — `SelectedDim.SETRANGE("Object ID",ObjectID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75718` — `SelectedDim.SETRANGE("Analysis View Code",AnalysisViewCode);`

---

### Table 368.SetDimSelectionLevel

- Depth: 2
- Call path: Report 27 → Table 368.SetDimSelectionLevelCFAcc → Table 368.SetDimSelectionLevel
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 348 | READ | 4 |
| Table 363 | READ | 1 |
| Table 369 | READ | 5 |

**Source-level effects by branch**

- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 1 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75662-75665` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 2 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75668-75671` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 3 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75674-75677` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 4 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75680-75683` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:75685-75688` — `DimSelectionLevel.InsertDimSelBuf(
          SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,AccTableCaption),
          AccTableCaption,AccTableCaption,
          SelectedDim."Dimension Value Filter",SelectedDim.Level);`

---

## 4. Condition-to-data lineage

### Report 27.CalcColumns

IF condition: AccountSource = AccountSource::"G/L Account"
- Source: AllObjects.txt:319628
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLAccFilterSet
- Source: AllObjects.txt:319629
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccountSource = AccountSource::"G/L Account") = True
    - Unresolved incoming values: GLAccFilterSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountSource = AccountSource::"Cash Flow Account"
- Source: AllObjects.txt:319632
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccountSource = AccountSource::"G/L Account") = False
    - Unresolved incoming values: AccountSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CFAccFilterSet
- Source: AllObjects.txt:319633
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccountSource = AccountSource::"G/L Account") = False -> IF (AccountSource = AccountSource::"Cash Flow Account") = True
    - Unresolved incoming values: CFAccFilterSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:319638
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccountSource = AccountSource::"G/L Account") = True -> IF (NOT GLAccFilterSet) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (AccountSource = AccountSource::"G/L Account") = True -> IF (NOT GLAccFilterSet) = False
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (AccountSource = AccountSource::"G/L Account") = False -> IF (AccountSource = AccountSource::"Cash Flow Account") = True -> IF (NOT CFAccFilterSet) = True
    - Unresolved incoming values: FINDSET
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Level > 0
- Source: AllObjects.txt:319650
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccountSource = AccountSource::"G/L Account") = True -> IF (NOT GLAccFilterSet) = True -> IF (FINDSET) = True
    - Unresolved incoming values: Level
  - Incoming path 2: IF (AccountSource = AccountSource::"G/L Account") = True -> IF (NOT GLAccFilterSet) = False -> IF (FINDSET) = True
    - Unresolved incoming values: Level
  - Incoming path 3: IF (AccountSource = AccountSource::"G/L Account") = False -> IF (AccountSource = AccountSource::"Cash Flow Account") = True -> IF (NOT CFAccFilterSet) = True -> IF (FINDSET) = True
    - Unresolved incoming values: Level
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.CalcLine

IF condition: Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelFilter[Level],            Totaling,Indentation,PostingType)
- Source: AllObjects.txt:319476
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindFirstDim, Level, DimCode, DimValCode, DimValName, LevelFilter, Totaling, Indentation (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Level = 4
- Source: AllObjects.txt:319480
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True
    - Unresolved incoming values: Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PrintEmptyLines) AND (NOT LowestLevel)
- Source: AllObjects.txt:319485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True
    - LowestLevel := TRUE (source line 319481)
    - Unresolved incoming values: PrintEmptyLines
  - Incoming path 2: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = False
    - LowestLevel := DimCode[Level + 1] = '' (source line 319483)
      - Upstream DimCode has no tracked assignment on this path
      - Upstream Level has no tracked assignment on this path
    - Unresolved incoming values: PrintEmptyLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LowestLevel
- Source: AllObjects.txt:319496
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True
    - Unresolved incoming values: LowestLevel
  - Incoming path 2: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = False -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True
    - Unresolved incoming values: LowestLevel
  - Incoming path 3: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = False
    - Unresolved incoming values: LowestLevel
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")
- Source: AllObjects.txt:319520
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True -> IF (LowestLevel) = True
    - Unresolved incoming values: PrintEmptyLines, LowestLevel, PostingType
  - Incoming path 2: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = False -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True -> IF (LowestLevel) = True
    - Unresolved incoming values: PrintEmptyLines, LowestLevel, PostingType
  - Incoming path 3: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = False -> IF (LowestLevel) = True
    - Unresolved incoming values: PrintEmptyLines, LowestLevel, PostingType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: More
- Source: AllObjects.txt:319533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True -> IF (LowestLevel) = True -> IF ((NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")) = True
    - Unresolved incoming values: More
  - Incoming path 2: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = False -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True -> IF (LowestLevel) = True -> IF ((NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")) = True
    - Unresolved incoming values: More
  - Incoming path 3: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = False -> IF (LowestLevel) = True -> IF ((NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")) = True
    - Unresolved incoming values: More
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"End-Total")
- Source: AllObjects.txt:319543
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True -> IF (LowestLevel) = True -> IF ((NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")) = True -> IF (More) = True
    - Unresolved incoming values: PrintEmptyLines, LowestLevel, PostingType
  - Incoming path 2: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = False -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = True -> IF (LowestLevel) = True -> IF ((NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")) = True -> IF (More) = True
    - Unresolved incoming values: PrintEmptyLines, LowestLevel, PostingType
  - Incoming path 3: IF (Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelF…) = True -> IF (Level = 4) = True -> IF ((NOT PrintEmptyLines) AND (NOT LowestLevel)) = False -> IF (LowestLevel) = True -> IF ((NOT PrintEmptyLines) AND LowestLevel AND (PostingType = PostingType::"Begin-Total")) = True -> IF (More) = True
    - Unresolved incoming values: PrintEmptyLines, LowestLevel, PostingType
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.FillTempCFAccount

IF condition: TempSelectedDim.FINDFIRST
- Source: AllObjects.txt:319856
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CFAccount.FINDSET
- Source: AllObjects.txt:319858
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: CFAccount.FINDSET
  - Incoming path 2: IF (TempSelectedDim.FINDFIRST) = False
    - Unresolved incoming values: CFAccount.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSelectedDim.FINDFIRST
- Source: AllObjects.txt:319871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSelectedDim.FINDFIRST) = True -> IF (CFAccount.FINDSET) = True
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
  - Incoming path 2: IF (TempSelectedDim.FINDFIRST) = False -> IF (CFAccount.FINDSET) = True
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
  - Incoming path 3: IF (TempSelectedDim.FINDFIRST) = True -> IF (CFAccount.FINDSET) = False
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowForecast.FINDSET
- Source: AllObjects.txt:319873
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSelectedDim.FINDFIRST) = True -> IF (CFAccount.FINDSET) = True -> IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: CashFlowForecast.FINDSET
  - Incoming path 2: IF (TempSelectedDim.FINDFIRST) = False -> IF (CFAccount.FINDSET) = True -> IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: CashFlowForecast.FINDSET
  - Incoming path 3: IF (TempSelectedDim.FINDFIRST) = True -> IF (CFAccount.FINDSET) = False -> IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: CashFlowForecast.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.FillTempGLAccount

IF condition: TempSelectedDim.FINDFIRST
- Source: AllObjects.txt:319824
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.FINDSET
- Source: AllObjects.txt:319826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: GLAcc.FINDSET
  - Incoming path 2: IF (TempSelectedDim.FINDFIRST) = False
    - Unresolved incoming values: GLAcc.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSelectedDim.FINDFIRST
- Source: AllObjects.txt:319840
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSelectedDim.FINDFIRST) = True -> IF (GLAcc.FINDSET) = True
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
  - Incoming path 2: IF (TempSelectedDim.FINDFIRST) = False -> IF (GLAcc.FINDSET) = True
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
  - Incoming path 3: IF (TempSelectedDim.FINDFIRST) = True -> IF (GLAcc.FINDSET) = False
    - Unresolved incoming values: TempSelectedDim.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BusUnit.FINDSET
- Source: AllObjects.txt:319842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSelectedDim.FINDFIRST) = True -> IF (GLAcc.FINDSET) = True -> IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: BusUnit.FINDSET
  - Incoming path 2: IF (TempSelectedDim.FINDFIRST) = False -> IF (GLAcc.FINDSET) = True -> IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: BusUnit.FINDSET
  - Incoming path 3: IF (TempSelectedDim.FINDFIRST) = True -> IF (GLAcc.FINDSET) = False -> IF (TempSelectedDim.FINDFIRST) = True
    - Unresolved incoming values: BusUnit.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.GetAccountSource

IF condition: CalledGetAccountSource
- Source: AllObjects.txt:319805
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledGetAccountSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView.GET(AnalysisViewCode)
- Source: AllObjects.txt:319808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledGetAccountSource) = True
    - Unresolved incoming values: AnalysisViewCode
  - Incoming path 2: IF (CalledGetAccountSource) = False
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountSource = AccountSource::"Cash Flow Account"
- Source: AllObjects.txt:319812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledGetAccountSource) = True -> IF (AnalysisView.GET(AnalysisViewCode)) = True
    - AccountSource := AnalysisView."Account Source" (source line 319809)
      - Upstream AnalysisView."Account Source" has no tracked assignment on this path
  - Incoming path 2: IF (CalledGetAccountSource) = False -> IF (AnalysisView.GET(AnalysisViewCode)) = True
    - AccountSource := AnalysisView."Account Source" (source line 319809)
      - Upstream AnalysisView."Account Source" has no tracked assignment on this path
  - Incoming path 3: IF (CalledGetAccountSource) = True -> IF (AnalysisView.GET(AnalysisViewCode)) = False
    - Unresolved incoming values: AccountSource
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountSource = AccountSource::"G/L Account"
- Source: AllObjects.txt:319815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledGetAccountSource) = True -> IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (AccountSource = AccountSource::"Cash Flow Account") = False
    - AccountSource := AnalysisView."Account Source" (source line 319809)
      - Upstream AnalysisView."Account Source" has no tracked assignment on this path
  - Incoming path 2: IF (CalledGetAccountSource) = False -> IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (AccountSource = AccountSource::"Cash Flow Account") = False
    - AccountSource := AnalysisView."Account Source" (source line 319809)
      - Upstream AnalysisView."Account Source" has no tracked assignment on this path
  - Incoming path 3: IF (CalledGetAccountSource) = True -> IF (AnalysisView.GET(AnalysisViewCode)) = False -> IF (AccountSource = AccountSource::"Cash Flow Account") = False
    - Unresolved incoming values: AccountSource
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.InitAccSchedLine

CASE condition: AccountSource
- Source: AllObjects.txt:319942
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLBudgetName <> ''
- Source: AllObjects.txt:319946
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AccountSource IN (AccountSource::"G/L Account")
    - Unresolved incoming values: GLBudgetName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowForecastNo <> ''
- Source: AllObjects.txt:319952
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AccountSource IN (AccountSource::"Cash Flow Account")
    - Unresolved incoming values: CashFlowForecastNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.Iteration

CASE condition: IterationDimCode
- Source: AllObjects.txt:319690
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:319698
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLAcc.GET(IterationDimValCode)
- Source: AllObjects.txt:319701
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:319703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = True
    - SearchResult := TempGLAcc.FINDSET (source line 319699)
      - Upstream TempGLAcc.FINDSET has no tracked assignment on this path
  - Incoming path 2: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = True
    - SearchResult := (TempGLAcc.NEXT <> 0) (source line 319702)
      - Upstream TempGLAcc.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:319718
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempBusUnit.GET(IterationDimValCode)
- Source: AllObjects.txt:319721
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:319723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = True
    - SearchResult := TempBusUnit.FINDSET (source line 319719)
      - Upstream TempBusUnit.FINDSET has no tracked assignment on this path
  - Incoming path 2: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempBusUnit.GET(IterationDimValCode)) = True
    - SearchResult := (TempBusUnit.NEXT <> 0) (source line 319722)
      - Upstream TempBusUnit.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempBusUnit.GET(IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempBusUnit.Code <> ''
- Source: AllObjects.txt:319725
- Table field references:
  - TempBusUnit -> Table 220 (Business Unit).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = True -> IF (SearchResult) = True
    - Unresolved incoming values: TempBusUnit.Code
  - Incoming path 2: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempBusUnit.GET(IterationDimValCode)) = True -> IF (SearchResult) = True
    - Unresolved incoming values: TempBusUnit.Code
  - Incoming path 3: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempBusUnit.GET(IterationDimValCode)) = False -> IF (SearchResult) = True
    - Unresolved incoming values: TempBusUnit.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:319737
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCFAccount.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCFAccount.GET(IterationDimValCode)
- Source: AllObjects.txt:319740
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCFAccount.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:319742
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCFAccount.TABLECAPTION) -> IF (FindFirst) = True
    - SearchResult := TempCFAccount.FINDSET (source line 319738)
      - Upstream TempCFAccount.FINDSET has no tracked assignment on this path
  - Incoming path 2: CASE IterationDimCode IN (TempCFAccount.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempCFAccount.GET(IterationDimValCode)) = True
    - SearchResult := (TempCFAccount.NEXT <> 0) (source line 319741)
      - Upstream TempCFAccount.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempCFAccount.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempCFAccount.GET(IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:319754
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCashFlowForecast.GET(IterationDimValCode)
- Source: AllObjects.txt:319757
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:319759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = True
    - SearchResult := TempCashFlowForecast.FINDSET (source line 319755)
      - Upstream TempCashFlowForecast.FINDSET has no tracked assignment on this path
  - Incoming path 2: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempCashFlowForecast.GET(IterationDimValCode)) = True
    - SearchResult := (TempCashFlowForecast.NEXT <> 0) (source line 319758)
      - Upstream TempCashFlowForecast.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempCashFlowForecast.GET(IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCashFlowForecast."No." <> ''
- Source: AllObjects.txt:319761
- Table field references:
  - TempCashFlowForecast -> Table 840 (Cash Flow Forecast).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = True -> IF (SearchResult) = True
    - Unresolved incoming values: TempCashFlowForecast."No."
  - Incoming path 2: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempCashFlowForecast.GET(IterationDimValCode)) = True -> IF (SearchResult) = True
    - Unresolved incoming values: TempCashFlowForecast."No."
  - Incoming path 3: CASE IterationDimCode IN (TempCashFlowForecast.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempCashFlowForecast.GET(IterationDimValCode)) = False -> IF (SearchResult) = True
    - Unresolved incoming values: TempCashFlowForecast."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:319776
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimVal.GET(IterationDimCode,IterationDimValCode)
- Source: AllObjects.txt:319779
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimCode, IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:319781
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched -> IF (FindFirst) = True
    - SearchResult := TempDimVal.FINDSET (source line 319777)
      - Upstream TempDimVal.FINDSET has no tracked assignment on this path
  - Incoming path 2: CASE IterationDimCode unmatched -> IF (FindFirst) = False -> IF (TempDimVal.GET(IterationDimCode,IterationDimValCode)) = True
    - SearchResult := (TempDimVal.NEXT <> 0) (source line 319780)
      - Upstream TempDimVal.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode unmatched -> IF (FindFirst) = False -> IF (TempDimVal.GET(IterationDimCode,IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SearchResult
- Source: AllObjects.txt:319790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = True -> IF (SearchResult) = True
    - SearchResult := TempGLAcc.FINDSET (source line 319699)
      - Upstream TempGLAcc.FINDSET has no tracked assignment on this path
  - Incoming path 2: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = True -> IF (SearchResult) = True
    - SearchResult := (TempGLAcc.NEXT <> 0) (source line 319702)
      - Upstream TempGLAcc.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = False -> IF (SearchResult) = True
    - Unresolved incoming values: SearchResult
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.MakeExcelInfo

IF condition: ("Analysis View".Code = 'SALES-MAS')AND(DimCode[1]='SLSPERSON')
- Source: AllObjects.txt:319961
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimFilterText <> ''
- Source: AllObjects.txt:319990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Analysis View".Code = 'SALES-MAS')AND(DimCode[1]='SLSPERSON')) = True
    - Unresolved incoming values: DimFilterText
  - Incoming path 2: IF (("Analysis View".Code = 'SALES-MAS')AND(DimCode[1]='SLSPERSON')) = False
    - Unresolved incoming values: DimFilterText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.SetAccSchedLineFilter

IF condition: Totaling <> ''
- Source: AllObjects.txt:319884
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Totaling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter AND (AnalysisViewFilter = '')
- Source: AllObjects.txt:319886
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = True
    - AnalysisViewFilter := Totaling (source line 319885)
      - Upstream Totaling has no tracked assignment on this path
    - Unresolved incoming values: SetFilter
  - Incoming path 2: IF (Totaling <> '') = False
    - Unresolved incoming values: SetFilter, AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AnalysisViewDimCode
- Source: AllObjects.txt:319888
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319892
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN (TempGLAcc.TABLECAPTION)
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319898
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN (TempBusUnit.TABLECAPTION)
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319905
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN (TempCFAccount.TABLECAPTION)
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319911
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN (TempCashFlowForecast.TABLECAPTION)
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319916
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 1 Code")
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319921
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 2 Code")
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319926
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 3 Code")
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetFilter
- Source: AllObjects.txt:319931
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Totaling <> '') = False -> IF (SetFilter AND (AnalysisViewFilter = '')) = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 4 Code")
    - Unresolved incoming values: SetFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.TestCalcLine

IF condition: Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFilter[Level],              Totaling,ThisIndentation,ThisPostingType)
- Source: AllObjects.txt:319582
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindFirstDim, Level, DimCode, DimValCode, ThisDimValName, LevelFilter, Totaling, ThisIndentation (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Level = 4
- Source: AllObjects.txt:319586
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFi…) = True
    - Unresolved incoming values: Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LowestLevel
- Source: AllObjects.txt:319591
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFi…) = True -> IF (Level = 4) = True
    - LowestLevel := TRUE (source line 319587)
  - Incoming path 2: IF (Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFi…) = True -> IF (Level = 4) = False
    - LowestLevel := DimCode[Level + 1] = '' (source line 319589)
      - Upstream DimCode has no tracked assignment on this path
      - Upstream Level has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: More
- Source: AllObjects.txt:319600
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFi…) = True -> IF (Level = 4) = True -> IF (LowestLevel) = True
    - Unresolved incoming values: More
  - Incoming path 2: IF (Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFi…) = True -> IF (Level = 4) = False -> IF (LowestLevel) = True
    - Unresolved incoming values: More
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasValue
- Source: AllObjects.txt:319608
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Iteration(              FindFirstDim[Level],DimCode[Level],DimValCode[Level],ThisDimValName,LevelFi…) = False
    - HasValue := TestCalcLine(Level + 1,TRUE) (source line 319606)
      - Upstream Level has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 27.UpdateColumnDim

IF condition: SelectedDim.FINDSET
- Source: AllObjects.txt:319672
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SelectedDim.FINDSET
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

### Table 363.CopyAnalysisViewFilters

IF condition: GET(AnalysisViewCode)
- Source: AllObjects.txt:74995
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Filter" <> ''
- Source: AllObjects.txt:74996
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Source" = "Account Source"::"G/L Account"
- Source: AllObjects.txt:74997
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)
- Source: AllObjects.txt:75002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True
    - DimensionCode := GLAcc.TABLECAPTION (source line 74998)
      - Upstream GLAcc.TABLECAPTION has no tracked assignment on this path
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False
    - DimensionCode := CFAcc.TABLECAPTION (source line 75000)
      - Upstream CFAcc.TABLECAPTION has no tracked assignment on this path
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim."Dimension Value Filter" = ''
- Source: AllObjects.txt:75005
- Table field references:
  - SelectedDim -> Table 369 (Selected Dimension).Dimension Value Filter [Field 6, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Business Unit Filter" <> ''
- Source: AllObjects.txt:75020
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True
  - Incoming path 3: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = False
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)
- Source: AllObjects.txt:75021
- Table field references:
  - BusUnit.TABLECAPTION: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True -> IF ("Business Unit Filter" <> '') = True
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode, BusUnit.TABLECAPTION
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True -> IF ("Business Unit Filter" <> '') = True
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode, BusUnit.TABLECAPTION
  - Incoming path 3: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = False -> IF ("Business Unit Filter" <> '') = True
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode, BusUnit.TABLECAPTION
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim."Dimension Value Filter" = ''
- Source: AllObjects.txt:75024
- Table field references:
  - SelectedDim -> Table 369 (Selected Dimension).Dimension Value Filter [Field 6, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True -> IF ("Business Unit Filter" <> '') = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) = True
    - SelectedDim."Dimension Value Filter" := "Account Filter" (source line 75006)
  - Incoming path 2: IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True -> IF ("Business Unit Filter" <> '') = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) = True
    - SelectedDim."Dimension Value Filter" := "Account Filter" (source line 75006)
  - Incoming path 3: IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = False -> IF ("Business Unit Filter" <> '') = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.CompareDimText

IF condition: SelectedDim.FIND('-')
- Source: AllObjects.txt:75589
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDimTextFromDb <> SelectedDimText
- Source: AllObjects.txt:75593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SelectedDim.FIND('-')) = True
    - Unresolved incoming values: SelectedDimTextFromDb, SelectedDimText
  - Incoming path 2: IF (SelectedDim.FIND('-')) = False
    - Unresolved incoming values: SelectedDimTextFromDb, SelectedDimText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 369.GetSelectedDim

IF condition: FIND('-')
- Source: AllObjects.txt:75778
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Codeunit 8.FindFiscalYear

IF condition: AccountingPeriod.FINDLAST
- Source: AllObjects.txt:2745304
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.FormatValue

IF condition: Value <> 0
- Source: AllObjects.txt:2972788
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Value := RoundValue(Value,RoundingFactor) (source line 2972786)
      - Depends on Value assigned RoundValue(Value,RoundingFactor) at line 2972786
      - Upstream RoundingFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.AddDimCodeToText

IF condition: Text = ''
- Source: AllObjects.txt:75602
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (STRLEN(Text) + STRLEN(DimCode)) <= (MAXSTRLEN(Text) - 4)
- Source: AllObjects.txt:75605
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Text = '') = False
    - Unresolved incoming values: Text, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: COPYSTR(Text,STRLEN(Text) - 2,3) <> '...'
- Source: AllObjects.txt:75608
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Text = '') = False -> IF ((STRLEN(Text) + STRLEN(DimCode)) <= (MAXSTRLEN(Text) - 4)) = False
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.SetDimSelectionLevel

IF condition: AnalysisView.GET(AnalysisViewCode)
- Source: AllObjects.txt:75660
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 1 Code")
- Source: AllObjects.txt:75661
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 2 Code")
- Source: AllObjects.txt:75667
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = False
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 3 Code")
- Source: AllObjects.txt:75673
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
  - Incoming path 2: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = False -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
  - Incoming path 3: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = False
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 4 Code")
- Source: AllObjects.txt:75679
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 3 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
  - Incoming path 2: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = False -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 3 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
  - Incoming path 3: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = False -> IF (Dim.GET(AnalysisView."Dimension 3 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSelectionLevel.RUNMODAL = ACTION::OK
- Source: AllObjects.txt:75691
- Table field references:
  - DimSelectionLevel.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 3 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 4 Code")) = True
    - Unresolved incoming values: DimSelectionLevel.RUNMODAL, ACTION
  - Incoming path 2: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = False -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 3 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 4 Code")) = True
    - Unresolved incoming values: DimSelectionLevel.RUNMODAL, ACTION
  - Incoming path 3: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 2 Code")) = False -> IF (Dim.GET(AnalysisView."Dimension 3 Code")) = True -> IF (Dim.GET(AnalysisView."Dimension 4 Code")) = True
    - Unresolved incoming values: DimSelectionLevel.RUNMODAL, ACTION
  - 14 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1103 — Cost Type | READ | 32 | 0 |
| Table 1104 — Cost Entry | READ | 8 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 1 | 0 |
| Table 1109 — Cost Budget Entry | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 39 | 0 |
| Table 17 — G/L Entry | READ | 2 | 0 |
| Table 220 — Business Unit | READ | 4 | 0 |
| Table 333 — Column Layout Name | READ | 4 | 0 |
| Table 334 — Column Layout | READ | 16 | 0 |
| Table 348 — Dimension | READ | 8 | 0 |
| Table 349 — Dimension Value | READ | 32 | 0 |
| Table 363 — Analysis View | READ | 5 | 1 |
| Table 364 — Analysis View Filter | READ | 1 | 0 |
| Table 365 — Analysis View Entry | READ | 18 | 1 |
| Table 366 — Analysis View Budget Entry | READ | 13 | 0 |
| Table 368 — Dimension Selection Buffer | READ | 4 | 0 |
| Table 369 — Selected Dimension | READ | 24 | 0 |
| Table 376 — G/L Account (Analysis View) | READ | 19 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 32 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 84 — Acc. Schedule Name | READ | 9 | 0 |
| Table 840 — Cash Flow Forecast | READ | 2 | 0 |
| Table 841 — Cash Flow Account | READ | 38 | 0 |
| Table 847 — Cash Flow Forecast Entry | READ | 1 | 0 |
| Table 85 — Acc. Schedule Line | READ | 18 | 0 |
| Table 96 — G/L Budget Entry | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 6 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 3 | 0 |
| Table 333 — Column Layout Name | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 6 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 363 — Analysis View | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 1 |
| Table 840 — Cash Flow Forecast | RELATION | 2 | 0 |
| Table 841 — Cash Flow Account | RELATION | 2 | 0 |
| Table 95 — G/L Budget Name | RELATION | 1 | 0 |
| Table 363 — Analysis View | SOURCE | 1 | 0 |
| Table 85 — Acc. Schedule Line | SOURCE | 1 | 0 |
| Table 1103 — Cost Type | VAR | 6 | 0 |
| Table 1104 — Cost Entry | VAR | 1 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 1 | 0 |
| Table 1109 — Cost Budget Entry | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 10 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 220 — Business Unit | VAR | 3 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 333 — Column Layout Name | VAR | 4 | 0 |
| Table 334 — Column Layout | VAR | 21 | 0 |
| Table 348 — Dimension | VAR | 4 | 0 |
| Table 349 — Dimension Value | VAR | 4 | 0 |
| Table 363 — Analysis View | VAR | 5 | 0 |
| Table 364 — Analysis View Filter | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 8 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 6 | 0 |
| Table 368 — Dimension Selection Buffer | VAR | 2 | 0 |
| Table 369 — Selected Dimension | VAR | 12 | 0 |
| Table 376 — G/L Account (Analysis View) | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 8 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 84 — Acc. Schedule Name | VAR | 6 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 10 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 2 | 0 |
| Table 85 — Acc. Schedule Line | VAR | 31 | 0 |
| Table 96 — G/L Budget Entry | VAR | 2 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 333 — Column Layout Name | WRITE | 1 | 0 |
| Table 334 — Column Layout | WRITE | 2 | 0 |
| Table 364 — Analysis View Filter | WRITE | 1 | 0 |
| Table 365 — Analysis View Entry | WRITE | 7 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 6 | 0 |
| Table 369 — Selected Dimension | WRITE | 7 | 0 |
| Table 84 — Acc. Schedule Name | WRITE | 1 | 0 |
| Table 85 — Acc. Schedule Line | WRITE | 5 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 8.FormatCellAsText | MODIFIED_STANDARD | Codeunit 9200.FormatValue | STANDARD_UNCHANGED |
| Report 27.CalcColumns | CHANGED | Codeunit 8.CalcCell | MODIFIED_STANDARD |
| Report 27.CalcColumns | CHANGED | Codeunit 8.FormatCellAsText | MODIFIED_STANDARD |
| Report 27.CalcLine | CHANGED | Report 27.SetAccSchedLineFilter | MODIFIED_STANDARD |
| Report 27.TestCalcLine | CHANGED | Report 27.SetAccSchedLineFilter | MODIFIED_STANDARD |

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

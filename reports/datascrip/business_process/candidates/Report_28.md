# NAV Business Process: Report 28

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 28`
- Maximum call depth: `2`
- Procedures discovered: `20`
- CALL edges: `21`
- Procedures with condition analysis: `20`
- Table metadata loaded: `27`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 20 |
| Call edges | 21 |
| Tables referenced | 30 |
| Unresolved call targets | 0 |
| Table usage READ | 194 |
| Table usage REF | 9 |
| Table usage RELATION | 21 |
| Table usage SOURCE | 2 |
| Table usage VAR | 89 |
| Table usage WRITE | 33 |
| Source effect error | 1 |
| Source effect exit | 26 |
| Source effect record_filter | 32 |
| Source effect record_lookup | 13 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Report 28.CalcLine

- Depth: 0
- Call path: Report 28.CalcLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Iteration(
           FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelFilter[Level])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:655` — `HasEntries := AnalysisViewEntry.FIND('-');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:658` — `EXIT(HasEntries);`

---

### Report 28.CalcTotalAmounts

- Depth: 0
- Call path: Report 28.CalcTotalAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 28.Iteration

- Depth: 0
- Call path: Report 28.Iteration
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Source-level effects by branch**

- **record_filter** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:733` — `TempGLAcc.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:734` — `TempGLAcc.SETFILTER("No.",IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:736` — `SearchResult := TempGLAcc.FIND('-')`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:747` — `TempBusUnit.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:748` — `TempBusUnit.SETFILTER(Code,IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:750` — `SearchResult := TempBusUnit.FIND('-')`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:763` — `TempDimVal.RESET;`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:764` — `TempDimVal.SETRANGE("Dimension Code",IterationDimCode);`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:765` — `TempDimVal.SETFILTER(Code,IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) ELSE → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:767` — `SearchResult := TempDimVal.FIND('-')`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:782` — `EXIT(SearchResult);`

---

### Report 28.PrintDetail

- Depth: 0
- Call path: Report 28.PrintDetail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:667` — `TempGLEntry.RESET;`
- **record_write** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:668` — `TempGLEntry.DELETEALL;`
- **record_filter** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:674` — `TempGLEntry.SETCURRENTKEY("G/L Account No.","Posting Date");`
- **record_filter** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:675` — `TempGLEntry.SETFILTER("Posting Date",DateFilter);`
- **exit** — IF (FindFirstGLEntry[Level]) THEN → IF (NOT TempGLEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:677` — `EXIT(FALSE);`
- **exit** — IF (FindFirstGLEntry[Level]) ELSE → IF (TempGLEntry.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:680` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:683` — `EXIT(TRUE);`

---

### Report 28.SetAnaViewEntryFilter

- Depth: 0
- Call path: Report 28.SetAnaViewEntryFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 12 |

**Source-level effects by branch**

- **record_filter** — CASE (AnalysisViewDimCode) = TempGLAcc.TABLECAPTION → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:792` — `AnalysisViewEntry.SETRANGE("Account No.")`
- **record_filter** — CASE (AnalysisViewDimCode) = TempGLAcc.TABLECAPTION → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:794` — `AnalysisViewEntry.SETFILTER("Account No.",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = TempBusUnit.TABLECAPTION → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:797` — `AnalysisViewEntry.SETRANGE("Business Unit Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = TempBusUnit.TABLECAPTION → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:799` — `AnalysisViewEntry.SETFILTER("Business Unit Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 1 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:802` — `AnalysisViewEntry.SETRANGE("Dimension 1 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 1 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:804` — `AnalysisViewEntry.SETFILTER("Dimension 1 Value Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 2 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:807` — `AnalysisViewEntry.SETRANGE("Dimension 2 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 2 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:809` — `AnalysisViewEntry.SETFILTER("Dimension 2 Value Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 3 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:812` — `AnalysisViewEntry.SETRANGE("Dimension 3 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 3 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:814` — `AnalysisViewEntry.SETFILTER("Dimension 3 Value Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 4 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:817` — `AnalysisViewEntry.SETRANGE("Dimension 4 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 4 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:819` — `AnalysisViewEntry.SETFILTER("Dimension 4 Value Code",AnalysisViewFilter);`

---

### Report 28.UpdateColumnDim

- Depth: 0
- Call path: Report 28.UpdateColumnDim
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
  - Evidence: `AllObjects.txt:708` — `SelectedDim.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:709` — `SelectedDim.SETRANGE("Object Type",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:710` — `SelectedDim.SETRANGE("Object ID",REPORT::"Dimensions - Detail");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:711` — `SelectedDim.SETRANGE("Analysis View Code",AnalysisViewCode);`
- **record_write** — IF (SelectedDim.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:719` — `TempDimSelectionBuf.INSERT;`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 28 → Codeunit 1.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:113` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

---

### Codeunit 413.GetGLEntries

- Depth: 1
- Call path: Report 28.PrintDetail → Codeunit 413.GetGLEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |
| Table 363 | READ | 1 |
| Table 364 | READ | 2 |
| Table 98 | READ | 1 |
| Table 17 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:31` — `AnalysisView.GET(AnalysisViewEntry."Analysis View Code");`
- **record_write** — IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) THEN → IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36` — `TempGLEntry.INSERT;`
- **exit** — IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:41` — `GLSetup.GET;`

---

### Table 363.CopyAnalysisViewFilters

- Depth: 1
- Call path: Report 28.UpdateColumnDim → Table 363.CopyAnalysisViewFilters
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
  - Evidence: `AllObjects.txt:535` — `SelectedDim.MODIFY;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Account Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:545` — `SelectedDim.INSERT;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Business Unit Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) THEN → IF (SelectedDim."Dimension Value Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:554` — `SelectedDim.MODIFY;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Business Unit Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:564` — `SelectedDim.INSERT;`

---

### Table 368.CompareDimText

- Depth: 1
- Call path: Report 28 → Table 368.CompareDimText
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
  - Evidence: `AllObjects.txt:124-125` — `SelectedDim.SETCURRENTKEY(
        "User ID","Object Type","Object ID","Analysis View Code",Level,"Dimension Code");`
- **error** — IF (SelectedDimTextFromDb <> SelectedDimText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:132-135` — `ERROR(
          Text000 +
          Text002,
          DimTextFieldName);`

---

### Table 368.SetDimSelectionLevelGLAcc

- Depth: 1
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 369.GetSelectedDim

- Depth: 1
- Call path: Report 28 → Table 369.GetSelectedDim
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
  - Evidence: `AllObjects.txt:56` — `TempSelectedDim.INSERT;`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (DateFilterText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:300` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:305` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:311` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:317` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:326` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:331` — `EXIT(0);`

---

### Codeunit 410.DimSetIDInFilter

- Depth: 2
- Call path: Report 28.PrintDetail → Codeunit 413.GetGLEntries → Codeunit 410.DimSetIDInFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 364 | READ | 4 |
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:628` — `TempDimEntryBuffer.DELETEALL;`
- **record_filter** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:630` — `AnalysisViewFilter.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_lookup** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:631` — `FiltersExist := NOT AnalysisViewFilter.ISEMPTY;`
- **exit** — IF (NOT FiltersExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:634` — `EXIT(TRUE);`
- **exit** — IF (TempDimEntryBuffer.GET(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:637` — `EXIT(TempDimEntryBuffer."Dimension Entry No." <> 0);`
- **record_lookup** — IF (AnalysisViewFilter.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:641-644` — `REPEAT
          IF DimSetEntry.GET(DimSetID,AnalysisViewFilter."Dimension Code") THEN
            InFilters :=
              InFilters AND IsValueIncludedInFilter(DimSetEntry."Dimension Value Code",AnalysisViewFilter."Dimension Value Filter")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:654` — `TempDimEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:655` — `EXIT(InFilters);`

---

### Codeunit 413.CalculateEndDate

- Depth: 2
- Call path: Report 28.PrintDetail → Codeunit 413.GetGLEntries → Codeunit 413.CalculateEndDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

**Source-level effects by branch**

- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Week (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:176` — `EXIT(CALCDATE('<+6D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Month (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178` — `EXIT(CALCDATE('<+1M-1D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Quarter (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:180` — `EXIT(CALCDATE('<+3M-1D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Year (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:182` — `EXIT(CALCDATE('<+1Y-1D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Period → IF (AccountingPeriod.NEXT <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:187` — `EXIT(CALCDATE('<-1D>',AccountingPeriod."Starting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Period (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:189` — `EXIT(12319999D);`

---

### Codeunit 413.DimEntryOK

- Depth: 2
- Call path: Report 28.PrintDetail → Codeunit 413.GetGLEntries → Codeunit 413.DimEntryOK
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Dim = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:161` — `EXIT(TRUE);`
- **exit** — IF (DimSetEntry.GET(DimSetID,Dim)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:164` — `EXIT(DimSetEntry."Dimension Value Code" = DimValue);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:166` — `EXIT(DimValue = '');`

---

### Codeunit 413.GetGlobalDimValue

- Depth: 2
- Call path: Report 28.PrintDetail → Codeunit 413.GetGLEntries → Codeunit 413.GetGlobalDimValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:220` — `EXIT(IsGlobalDim);`

---

### Table 368.AddDimCodeToText

- Depth: 2
- Call path: Report 28 → Table 368.CompareDimText → Table 368.AddDimCodeToText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 368.SetDefaultRangeOnSelectedDimTable

- Depth: 2
- Call path: Report 28 → Table 368.CompareDimText → Table 368.SetDefaultRangeOnSelectedDimTable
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
  - Evidence: `AllObjects.txt:253` — `SelectedDim.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:254` — `SelectedDim.SETRANGE("Object Type",ObjectType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:255` — `SelectedDim.SETRANGE("Object ID",ObjectID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:256` — `SelectedDim.SETRANGE("Analysis View Code",AnalysisViewCode);`

---

### Table 368.SetDimSelectionLevel

- Depth: 2
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel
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
  - Evidence: `AllObjects.txt:200-203` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 2 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:206-209` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 3 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:212-215` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 4 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218-221` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:223-226` — `DimSelectionLevel.InsertDimSelBuf(
          SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,AccTableCaption),
          AccTableCaption,AccTableCaption,
          SelectedDim."Dimension Value Filter",SelectedDim.Level);`

---

## 4. Condition-to-data lineage

### Report 28.CalcLine

IF condition: Level < 4
- Source: AllObjects.txt:648
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelFilter[Level])
- Source: AllObjects.txt:651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level < 4) = True
    - Unresolved incoming values: FindFirstDim, Level, DimCode, DimValCode, DimValName, LevelFilter
  - Incoming path 2: IF (Level < 4) = False
    - Unresolved incoming values: FindFirstDim, Level, DimCode, DimValCode, DimValName, LevelFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 28.Iteration

CASE condition: IterationDimCode
- Source: AllObjects.txt:730
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:735
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLAcc.GET(IterationDimValCode)
- Source: AllObjects.txt:738
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:740
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = True
    - SearchResult := TempGLAcc.FIND('-') (source line 736)
  - Incoming path 2: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = True
    - SearchResult := (TempGLAcc.NEXT <> 0) (source line 739)
      - Upstream TempGLAcc.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: AllObjects.txt:749
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempBusUnit.GET(IterationDimValCode)
- Source: AllObjects.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:754
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = True
    - SearchResult := TempBusUnit.FIND('-') (source line 750)
  - Incoming path 2: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempBusUnit.GET(IterationDimValCode)) = True
    - SearchResult := (TempBusUnit.NEXT <> 0) (source line 753)
      - Upstream TempBusUnit.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempBusUnit.GET(IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempBusUnit.Code <> ''
- Source: AllObjects.txt:756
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
- Source: AllObjects.txt:766
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimVal.GET(IterationDimCode,IterationDimValCode)
- Source: AllObjects.txt:769
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimCode, IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: AllObjects.txt:771
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched -> IF (FindFirst) = True
    - SearchResult := TempDimVal.FIND('-') (source line 767)
  - Incoming path 2: CASE IterationDimCode unmatched -> IF (FindFirst) = False -> IF (TempDimVal.GET(IterationDimCode,IterationDimValCode)) = True
    - SearchResult := (TempDimVal.NEXT <> 0) (source line 770)
      - Upstream TempDimVal.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode unmatched -> IF (FindFirst) = False -> IF (TempDimVal.GET(IterationDimCode,IterationDimValCode)) = False
    - Unresolved incoming values: SearchResult
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SearchResult
- Source: AllObjects.txt:777
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = True -> IF (SearchResult) = True
    - SearchResult := TempGLAcc.FIND('-') (source line 736)
  - Incoming path 2: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = True -> IF (SearchResult) = True
    - SearchResult := (TempGLAcc.NEXT <> 0) (source line 739)
      - Upstream TempGLAcc.NEXT has no tracked assignment on this path
  - Incoming path 3: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False -> IF (TempGLAcc.GET(IterationDimValCode)) = False -> IF (SearchResult) = True
    - Unresolved incoming values: SearchResult
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 28.PrintDetail

IF condition: FindFirstGLEntry[Level]
- Source: AllObjects.txt:665
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindFirstGLEntry, Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewEntry.FIND('-')
- Source: AllObjects.txt:669
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempGLEntry.FIND('-')
- Source: AllObjects.txt:676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = True
  - Incoming path 2: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLEntry.NEXT = 0
- Source: AllObjects.txt:679
- Table field references:
  - TempGLEntry.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = False
    - Unresolved incoming values: TempGLEntry.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Level > 1
- Source: AllObjects.txt:681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = True -> IF (NOT TempGLEntry.FIND('-')) = True
    - Unresolved incoming values: Level
  - Incoming path 2: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = False -> IF (NOT TempGLEntry.FIND('-')) = True
    - Unresolved incoming values: Level
  - Incoming path 3: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = True -> IF (NOT TempGLEntry.FIND('-')) = False
    - Unresolved incoming values: Level
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 28.SetAnaViewEntryFilter

IF condition: AnalysisViewFilter = ''
- Source: AllObjects.txt:787
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AnalysisViewDimCode
- Source: AllObjects.txt:789
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: AllObjects.txt:791
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN (TempGLAcc.TABLECAPTION)
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: AllObjects.txt:796
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN (TempBusUnit.TABLECAPTION)
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: AllObjects.txt:801
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 1 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: AllObjects.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 2 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: AllObjects.txt:811
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 3 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: AllObjects.txt:816
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 4 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 28.UpdateColumnDim

IF condition: SelectedDim.FIND('-')
- Source: AllObjects.txt:712
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.GetGLEntries

IF condition: AnalysisView."Date Compression" = AnalysisView."Date Compression"::None
- Source: AllObjects.txt:33
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.GET(AnalysisViewEntry."Entry No.")
- Source: AllObjects.txt:34
- Table field references:
  - AnalysisViewEntry -> Table 365 (Analysis View Entry).Entry No. [Field 9, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: AnalysisViewEntry."Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              NOT ("Date Compression" IN ["Date Compression"::None,"Date Compression"::Day])
- Source: AllObjects.txt:50
- Table field references:
  - AnalysisViewEntry -> Table 365 (Analysis View Entry).Posting Date [Field 8, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True
    - Unresolved incoming values: AnalysisViewEntry."Posting Date"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False
    - Unresolved incoming values: AnalysisViewEntry."Posting Date"
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False
    - Unresolved incoming values: AnalysisViewEntry."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)
- Source: AllObjects.txt:61
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 1 Code [Field 79, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code", AnalysisViewEntry, GlobalDimValue
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code", AnalysisViewEntry, GlobalDimValue
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code", AnalysisViewEntry, GlobalDimValue
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisViewEntry."Analysis View Code",GLSetup."Global Dimension 1 Code")
- Source: AllObjects.txt:64
- Table field references:
  - AnalysisViewEntry -> Table 365 (Analysis View Entry).Analysis View Code [Field 1, Code10]
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 1 Code [Field 79, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = False
    - Unresolved incoming values: AnalysisViewEntry."Analysis View Code", GLSetup."Global Dimension 1 Code"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = False
    - Unresolved incoming values: AnalysisViewEntry."Analysis View Code", GLSetup."Global Dimension 1 Code"
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = False
    - Unresolved incoming values: AnalysisViewEntry."Analysis View Code", GLSetup."Global Dimension 1 Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)
- Source: AllObjects.txt:68
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 2 Code [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code", AnalysisViewEntry, GlobalDimValue
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code", AnalysisViewEntry, GlobalDimValue
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code", AnalysisViewEntry, GlobalDimValue
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisViewEntry."Analysis View Code",GLSetup."Global Dimension 2 Code")
- Source: AllObjects.txt:71
- Table field references:
  - AnalysisViewEntry -> Table 365 (Analysis View Entry).Analysis View Code [Field 1, Code10]
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 2 Code [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = False
    - Unresolved incoming values: AnalysisViewEntry."Analysis View Code", GLSetup."Global Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = False
    - Unresolved incoming values: AnalysisViewEntry."Analysis View Code", GLSetup."Global Dimension 2 Code"
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = False
    - Unresolved incoming values: AnalysisViewEntry."Analysis View Code", GLSetup."Global Dimension 2 Code"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:75
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLEntry.INSERT
- Source: AllObjects.txt:84
- Table field references:
  - TempGLEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: TempGLEntry.INSERT
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: TempGLEntry.INSERT
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: TempGLEntry.INSERT
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 363.CopyAnalysisViewFilters

IF condition: GET(AnalysisViewCode)
- Source: AllObjects.txt:523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Filter" <> ''
- Source: AllObjects.txt:524
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Source" = "Account Source"::"G/L Account"
- Source: AllObjects.txt:525
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)
- Source: AllObjects.txt:530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True
    - DimensionCode := GLAcc.TABLECAPTION (source line 526)
      - Upstream GLAcc.TABLECAPTION has no tracked assignment on this path
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False
    - DimensionCode := CFAcc.TABLECAPTION (source line 528)
      - Upstream CFAcc.TABLECAPTION has no tracked assignment on this path
    - Unresolved incoming values: USERID, ObjectType, ObjectID, AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim."Dimension Value Filter" = ''
- Source: AllObjects.txt:533
- Table field references:
  - SelectedDim -> Table 369 (Selected Dimension).Dimension Value Filter [Field 6, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Business Unit Filter" <> ''
- Source: AllObjects.txt:548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True
  - Incoming path 3: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = False
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)
- Source: AllObjects.txt:549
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
- Source: AllObjects.txt:552
- Table field references:
  - SelectedDim -> Table 369 (Selected Dimension).Dimension Value Filter [Field 6, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True -> IF ("Business Unit Filter" <> '') = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) = True
    - SelectedDim."Dimension Value Filter" := "Account Filter" (source line 534)
  - Incoming path 2: IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True -> IF ("Business Unit Filter" <> '') = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) = True
    - SelectedDim."Dimension Value Filter" := "Account Filter" (source line 534)
  - Incoming path 3: IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = False -> IF ("Business Unit Filter" <> '') = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.CompareDimText

IF condition: SelectedDim.FIND('-')
- Source: AllObjects.txt:127
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDimTextFromDb <> SelectedDimText
- Source: AllObjects.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SelectedDim.FIND('-')) = True
    - Unresolved incoming values: SelectedDimTextFromDb, SelectedDimText
  - Incoming path 2: IF (SelectedDim.FIND('-')) = False
    - Unresolved incoming values: SelectedDimTextFromDb, SelectedDimText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 369.GetSelectedDim

IF condition: FIND('-')
- Source: AllObjects.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: AllObjects.txt:299
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 298)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 298
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: AllObjects.txt:302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:304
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
- Source: AllObjects.txt:306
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
- Source: AllObjects.txt:307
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
- Source: AllObjects.txt:316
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
- Source: AllObjects.txt:318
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
- Source: AllObjects.txt:325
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
- Source: AllObjects.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.DimSetIDInFilter

IF condition: NOT FilterIsInitialized
- Source: AllObjects.txt:627
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilterIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FiltersExist
- Source: AllObjects.txt:633
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True
    - FiltersExist := NOT AnalysisViewFilter.ISEMPTY (source line 631)
      - Upstream AnalysisViewFilter.ISEMPTY has no tracked assignment on this path
  - Incoming path 2: IF (NOT FilterIsInitialized) = False
    - Unresolved incoming values: FiltersExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimEntryBuffer.GET(DimSetID)
- Source: AllObjects.txt:636
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True
    - Unresolved incoming values: DimSetID
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True
    - Unresolved incoming values: DimSetID
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False
    - Unresolved incoming values: DimSetID
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.FINDSET
- Source: AllObjects.txt:640
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True
    - Unresolved incoming values: AnalysisViewFilter.FINDSET
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True
    - Unresolved incoming values: AnalysisViewFilter.FINDSET
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False -> IF (TempDimEntryBuffer.GET(DimSetID)) = True
    - Unresolved incoming values: AnalysisViewFilter.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InFilters
- Source: AllObjects.txt:650
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.CalculateEndDate

CASE condition: DateCompression
- Source: AllObjects.txt:174
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT <> 0
- Source: AllObjects.txt:186
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DateCompression IN (AnalysisView2."Date Compression"::Period)
    - Unresolved incoming values: AccountingPeriod.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.DimEntryOK

IF condition: Dim = ''
- Source: AllObjects.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,Dim)
- Source: AllObjects.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim = '') = True
    - Unresolved incoming values: DimSetID, Dim
  - Incoming path 2: IF (Dim = '') = False
    - Unresolved incoming values: DimSetID, Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.GetGlobalDimValue

CASE condition: GlobalDim
- Source: AllObjects.txt:198
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.AddDimCodeToText

IF condition: Text = ''
- Source: AllObjects.txt:140
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (STRLEN(Text) + STRLEN(DimCode)) <= (MAXSTRLEN(Text) - 4)
- Source: AllObjects.txt:143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Text = '') = False
    - Unresolved incoming values: Text, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: COPYSTR(Text,STRLEN(Text) - 2,3) <> '...'
- Source: AllObjects.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Text = '') = False -> IF ((STRLEN(Text) + STRLEN(DimCode)) <= (MAXSTRLEN(Text) - 4)) = False
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.SetDimSelectionLevel

IF condition: AnalysisView.GET(AnalysisViewCode)
- Source: AllObjects.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 1 Code")
- Source: AllObjects.txt:199
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 2 Code")
- Source: AllObjects.txt:205
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = False
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 3 Code")
- Source: AllObjects.txt:211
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
- Source: AllObjects.txt:217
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
- Source: AllObjects.txt:229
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
| Table 15 — G/L Account | READ | 10 | 0 |
| Table 17 — G/L Entry | READ | 4 | 1 |
| Table 220 — Business Unit | READ | 5 | 0 |
| Table 348 — Dimension | READ | 8 | 0 |
| Table 349 — Dimension Value | READ | 6 | 0 |
| Table 363 — Analysis View | READ | 14 | 0 |
| Table 364 — Analysis View Filter | READ | 11 | 0 |
| Table 365 — Analysis View Entry | READ | 35 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 16 | 0 |
| Table 368 — Dimension Selection Buffer | READ | 4 | 0 |
| Table 369 — Selected Dimension | READ | 24 | 0 |
| Table 480 — Dimension Set Entry | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 19 | 0 |
| Table 50058 — Eliminated Setup Analys. View | READ | 4 | 1 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 841 — Cash Flow Account | READ | 6 | 0 |
| Table 847 — Cash Flow Forecast Entry | READ | 8 | 0 |
| Table 96 — G/L Budget Entry | READ | 6 | 0 |
| Table 98 — General Ledger Setup | READ | 5 | 0 |
| Table 365 — Analysis View Entry | REF | 2 | 0 |
| Table 366 — Analysis View Budget Entry | REF | 1 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 3 | 0 |
| Table 348 — Dimension | RELATION | 6 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 363 — Analysis View | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 1 |
| Table 840 — Cash Flow Forecast | RELATION | 1 | 0 |
| Table 841 — Cash Flow Account | RELATION | 2 | 0 |
| Table 363 — Analysis View | SOURCE | 2 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 17 — G/L Entry | VAR | 6 | 0 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 220 — Business Unit | VAR | 3 | 0 |
| Table 348 — Dimension | VAR | 4 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 363 — Analysis View | VAR | 11 | 0 |
| Table 364 — Analysis View Filter | VAR | 4 | 0 |
| Table 365 — Analysis View Entry | VAR | 11 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 6 | 0 |
| Table 368 — Dimension Selection Buffer | VAR | 2 | 0 |
| Table 369 — Selected Dimension | VAR | 12 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 4 | 0 |
| Table 50058 — Eliminated Setup Analys. View | VAR | 1 | 1 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 3 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 4 | 0 |
| Table 96 — G/L Budget Entry | VAR | 2 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 17 — G/L Entry | WRITE | 2 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 364 — Analysis View Filter | WRITE | 1 | 0 |
| Table 365 — Analysis View Entry | WRITE | 10 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 9 | 0 |
| Table 369 — Selected Dimension | WRITE | 7 | 0 |
| Table 847 — Cash Flow Forecast Entry | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 413.GetGLEntries | STANDARD_UNCHANGED | Codeunit 410.DimSetIDInFilter | MODIFIED_STANDARD |
| Report 28.PrintDetail | MODIFIED_STANDARD | Codeunit 413.GetGLEntries | STANDARD_UNCHANGED |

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

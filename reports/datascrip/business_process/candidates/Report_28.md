# NAV Business Process: Report 28

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 28`
- Maximum call depth: `5`
- Procedures discovered: `35`
- CALL edges: `46`
- Procedures with condition analysis: `35`
- Table metadata loaded: `43`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 35 |
| Call edges | 46 |
| Tables referenced | 40 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage DELETEALL | 19 |
| Table usage INSERT | 14 |
| Table usage MODIFY | 17 |
| Table usage MODIFYALL | 2 |
| Table usage READ | 227 |
| Table usage REF | 13 |
| Table usage RELATION | 22 |
| Table usage SOURCE | 3 |
| Table usage VAR | 113 |
| Table usage WRITE | 54 |
| Source effect error | 2 |
| Source effect exit | 40 |
| Source effect record_filter | 39 |
| Source effect record_lookup | 17 |
| Source effect record_write | 14 |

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
  - Evidence: `Report28.txt:655` — `HasEntries := AnalysisViewEntry.FIND('-');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report28.txt:658` — `EXIT(HasEntries);`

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
  - Evidence: `Report28.txt:733` — `TempGLAcc.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:734` — `TempGLAcc.SETFILTER("No.",IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempGLAcc.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:736` — `SearchResult := TempGLAcc.FIND('-')`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:747` — `TempBusUnit.RESET;`
- **record_filter** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:748` — `TempBusUnit.SETFILTER(Code,IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) = TempBusUnit.TABLECAPTION → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:750` — `SearchResult := TempBusUnit.FIND('-')`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:763` — `TempDimVal.RESET;`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:764` — `TempDimVal.SETRANGE("Dimension Code",IterationDimCode);`
- **record_filter** — CASE (IterationDimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:765` — `TempDimVal.SETFILTER(Code,IterationFilter);`
- **record_lookup** — CASE (IterationDimCode) ELSE → IF (FindFirst) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:767` — `SearchResult := TempDimVal.FIND('-')`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report28.txt:782` — `EXIT(SearchResult);`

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
  - Evidence: `Report28.txt:667` — `TempGLEntry.RESET;`
- **record_write** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:668` — `TempGLEntry.DELETEALL;`
- **record_filter** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:674` — `TempGLEntry.SETCURRENTKEY("G/L Account No.","Posting Date");`
- **record_filter** — IF (FindFirstGLEntry[Level]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:675` — `TempGLEntry.SETFILTER("Posting Date",DateFilter);`
- **exit** — IF (FindFirstGLEntry[Level]) THEN → IF (NOT TempGLEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:677` — `EXIT(FALSE);`
- **exit** — IF (FindFirstGLEntry[Level]) ELSE → IF (TempGLEntry.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:680` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report28.txt:683` — `EXIT(TRUE);`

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
  - Evidence: `Report28.txt:792` — `AnalysisViewEntry.SETRANGE("Account No.")`
- **record_filter** — CASE (AnalysisViewDimCode) = TempGLAcc.TABLECAPTION → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:794` — `AnalysisViewEntry.SETFILTER("Account No.",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = TempBusUnit.TABLECAPTION → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:797` — `AnalysisViewEntry.SETRANGE("Business Unit Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = TempBusUnit.TABLECAPTION → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:799` — `AnalysisViewEntry.SETFILTER("Business Unit Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 1 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:802` — `AnalysisViewEntry.SETRANGE("Dimension 1 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 1 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:804` — `AnalysisViewEntry.SETFILTER("Dimension 1 Value Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 2 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:807` — `AnalysisViewEntry.SETRANGE("Dimension 2 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 2 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:809` — `AnalysisViewEntry.SETFILTER("Dimension 2 Value Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 3 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:812` — `AnalysisViewEntry.SETRANGE("Dimension 3 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 3 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:814` — `AnalysisViewEntry.SETFILTER("Dimension 3 Value Code",AnalysisViewFilter);`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 4 Code" → IF (AnalysisViewFilter = '*') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:817` — `AnalysisViewEntry.SETRANGE("Dimension 4 Value Code")`
- **record_filter** — CASE (AnalysisViewDimCode) = "Analysis View"."Dimension 4 Code" → IF (AnalysisViewFilter = '*') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:819` — `AnalysisViewEntry.SETFILTER("Dimension 4 Value Code",AnalysisViewFilter);`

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
  - Evidence: `Report28.txt:708` — `SelectedDim.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report28.txt:709` — `SelectedDim.SETRANGE("Object Type",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report28.txt:710` — `SelectedDim.SETRANGE("Object ID",REPORT::"Dimensions - Detail");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report28.txt:711` — `SelectedDim.SETRANGE("Analysis View Code",AnalysisViewCode);`
- **record_write** — IF (SelectedDim.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report28.txt:719` — `TempDimSelectionBuf.INSERT;`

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
  - Evidence: `Codeunit1.txt:113` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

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
| Table 17 | INSERT | 2 |
| Table 17 | READ | 1 |
| Table 363 | READ | 1 |
| Table 364 | READ | 2 |
| Table 98 | READ | 1 |
| Table 17 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:31` — `AnalysisView.GET(AnalysisViewEntry."Analysis View Code");`
- **record_write** — IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) THEN → IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:36` — `TempGLEntry.INSERT;`
- **exit** — IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:38` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:41` — `GLSetup.GET;`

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
| Table 369 | INSERT | 2 |
| Table 369 | MODIFY | 2 |
| Table 369 | READ | 2 |
| Table 369 | WRITE | 4 |

**Source-level effects by branch**

- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Account Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) THEN → IF (SelectedDim."Dimension Value Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table363.txt:535` — `SelectedDim.MODIFY;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Account Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table363.txt:545` — `SelectedDim.INSERT;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Business Unit Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) THEN → IF (SelectedDim."Dimension Value Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table363.txt:554` — `SelectedDim.MODIFY;`
- **record_write** — IF (GET(AnalysisViewCode)) THEN → IF ("Business Unit Filter" <> '') THEN → IF (SelectedDim.GET(
               USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table363.txt:564` — `SelectedDim.INSERT;`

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
  - Evidence: `Table368.txt:124-125` — `SelectedDim.SETCURRENTKEY(
        "User ID","Object Type","Object ID","Analysis View Code",Level,"Dimension Code");`
- **error** — IF (SelectedDimTextFromDb <> SelectedDimText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table368.txt:132-135` — `ERROR(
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
| Table 369 | INSERT | 1 |
| Table 369 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table369.txt:56` — `TempSelectedDim.INSERT;`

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
  - Evidence: `Codeunit410.txt:628` — `TempDimEntryBuffer.DELETEALL;`
- **record_filter** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:630` — `AnalysisViewFilter.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_lookup** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:631` — `FiltersExist := NOT AnalysisViewFilter.ISEMPTY;`
- **exit** — IF (NOT FiltersExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:634` — `EXIT(TRUE);`
- **exit** — IF (TempDimEntryBuffer.GET(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:637` — `EXIT(TempDimEntryBuffer."Dimension Entry No." <> 0);`
- **record_lookup** — IF (AnalysisViewFilter.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:641-644` — `REPEAT
          IF DimSetEntry.GET(DimSetID,AnalysisViewFilter."Dimension Code") THEN
            InFilters :=
              InFilters AND IsValueIncludedInFilter(DimSetEntry."Dimension Value Code",AnalysisViewFilter."Dimension Value Filter")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:654` — `TempDimEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:655` — `EXIT(InFilters);`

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
  - Evidence: `Codeunit413.txt:176` — `EXIT(CALCDATE('<+6D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Month (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:178` — `EXIT(CALCDATE('<+1M-1D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Quarter (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:180` — `EXIT(CALCDATE('<+3M-1D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Year (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:182` — `EXIT(CALCDATE('<+1Y-1D>',AnalysisViewEntry."Posting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Period → IF (AccountingPeriod.NEXT <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:187` — `EXIT(CALCDATE('<-1D>',AccountingPeriod."Starting Date"));`
- **exit** — CASE (DateCompression) = AnalysisView2."Date Compression"::Period (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:189` — `EXIT(12319999D);`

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
  - Evidence: `Codeunit413.txt:161` — `EXIT(TRUE);`
- **exit** — IF (DimSetEntry.GET(DimSetID,Dim)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:164` — `EXIT(DimSetEntry."Dimension Value Code" = DimValue);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit413.txt:166` — `EXIT(DimValue = '');`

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
  - Evidence: `Codeunit413.txt:220` — `EXIT(IsGlobalDim);`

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
  - Evidence: `Table368.txt:253` — `SelectedDim.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:254` — `SelectedDim.SETRANGE("Object Type",ObjectType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:255` — `SelectedDim.SETRANGE("Object ID",ObjectID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:256` — `SelectedDim.SETRANGE("Analysis View Code",AnalysisViewCode);`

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
  - Evidence: `Table368.txt:200-203` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 2 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table368.txt:206-209` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 3 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table368.txt:212-215` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN → IF (Dim.GET(AnalysisView."Dimension 4 Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table368.txt:218-221` — `DimSelectionLevel.InsertDimSelBuf(
            SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,Dim.Code),
            Dim.Code,Dim.GetMLName(GLOBALLANGUAGE),
            SelectedDim."Dimension Value Filter",SelectedDim.Level);`
- **record_lookup** — IF (AnalysisView.GET(AnalysisViewCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table368.txt:223-226` — `DimSelectionLevel.InsertDimSelBuf(
          SelectedDim.GET(USERID,ObjectType,ObjectID,AnalysisViewCode,AccTableCaption),
          AccTableCaption,AccTableCaption,
          SelectedDim."Dimension Value Filter",SelectedDim.Level);`

---

### Codeunit 41.MakeDateFilter2

- Depth: 3
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2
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
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.ReadCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 410.IsValueIncludedInFilter

- Depth: 3
- Call path: Report 28.PrintDetail → Codeunit 413.GetGLEntries → Codeunit 410.DimSetIDInFilter → Codeunit 410.IsValueIncludedInFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:619` — `EXIT(FINDFIRST);`

---

### Page 564.GetDimSelBuf

- Depth: 3
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel → Page 564.GetDimSelBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 368 | DELETEALL | 1 |
| Table 368 | INSERT | 1 |
| Table 368 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page564.txt:65` — `TheDimSelectionBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page564.txt:69` — `TheDimSelectionBuf.INSERT;`

---

### Page 564.InsertDimSelBuf

- Depth: 3
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel → Page 564.InsertDimSelBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 348 | READ | 1 |
| Table 15 | REF | 1 |
| Table 220 | REF | 1 |
| Table 840 | REF | 1 |
| Table 841 | REF | 1 |

---

### Table 348.GetMLName

- Depth: 3
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel → Table 348.GetMLName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table348.txt:397` — `EXIT(DimTrans.Name);`

---

### Table 368.SetDimSelection

- Depth: 3
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel → Table 368.SetDimSelection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | DELETEALL | 1 |
| Table 369 | INSERT | 1 |
| Table 368 | READ | 4 |
| Table 369 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:155` — `SelectedDim.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:157` — `DimSelectionBuf.SETCURRENTKEY(Level,Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:158` — `DimSelectionBuf.SETRANGE(Selected,TRUE);`
- **record_write** — IF (DimSelectionBuf.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table368.txt:169` — `SelectedDim.INSERT;`

---

### Codeunit 41.FindDate

- Depth: 4
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDate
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
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDates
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
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod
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
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindText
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

### Table 348.GetDimTrans

- Depth: 4
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel → Table 348.GetMLName → Table 348.GetDimTrans
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 388 | READ | 1 |

---

### Table 368.GetDimSelectionText

- Depth: 4
- Call path: Report 28 → Table 368.SetDimSelectionLevelGLAcc → Table 368.SetDimSelectionLevel → Table 368.SetDimSelection → Table 368.GetDimSelectionText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 369 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:241` — `SelectedDim.SETCURRENTKEY("User ID","Object Type","Object ID","Analysis View Code",Level,"Dimension Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table368.txt:248` — `EXIT(SelectedDimText);`

---

### Codeunit 41.ReadNumeral

- Depth: 5
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadNumeral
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
- Call path: Report 28 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadSymbol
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

## 4. Condition-to-data lineage

### Report 28.CalcLine

IF condition: Level < 4
- Source: Report28.txt:648
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Iteration(            FindFirstDim[Level],DimCode[Level],DimValCode[Level],DimValName[Level],LevelFilter[Level])
- Source: Report28.txt:651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level < 4) = True
    - Unresolved incoming values: FindFirstDim, Level, DimCode, DimValCode, DimValName, LevelFilter
  - Incoming path 2: IF (Level < 4) = False
    - Unresolved incoming values: FindFirstDim, Level, DimCode, DimValCode, DimValName, LevelFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 28.Iteration

CASE condition: IterationDimCode
- Source: Report28.txt:730
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindFirst
- Source: Report28.txt:735
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLAcc.GET(IterationDimValCode)
- Source: Report28.txt:738
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempGLAcc.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: Report28.txt:740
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
- Source: Report28.txt:749
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION)
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempBusUnit.GET(IterationDimValCode)
- Source: Report28.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode IN (TempBusUnit.TABLECAPTION) -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: Report28.txt:754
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
- Source: Report28.txt:756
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
- Source: Report28.txt:766
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched
    - Unresolved incoming values: FindFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimVal.GET(IterationDimCode,IterationDimValCode)
- Source: Report28.txt:769
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE IterationDimCode unmatched -> IF (FindFirst) = False
    - Unresolved incoming values: IterationDimCode, IterationDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchResult
- Source: Report28.txt:771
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
- Source: Report28.txt:777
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
- Source: Report28.txt:665
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindFirstGLEntry, Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewEntry.FIND('-')
- Source: Report28.txt:669
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempGLEntry.FIND('-')
- Source: Report28.txt:676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = True
  - Incoming path 2: IF (FindFirstGLEntry[Level]) = True -> IF (AnalysisViewEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLEntry.NEXT = 0
- Source: Report28.txt:679
- Table field references:
  - TempGLEntry.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FindFirstGLEntry[Level]) = False
    - Unresolved incoming values: TempGLEntry.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Level > 1
- Source: Report28.txt:681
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
- Source: Report28.txt:787
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AnalysisViewDimCode
- Source: Report28.txt:789
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: Report28.txt:791
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN (TempGLAcc.TABLECAPTION)
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: Report28.txt:796
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN (TempBusUnit.TABLECAPTION)
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: Report28.txt:801
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 1 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: Report28.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 2 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: Report28.txt:811
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 3 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter = '*'
- Source: Report28.txt:816
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter = '') = False -> CASE AnalysisViewDimCode IN ("Analysis View"."Dimension 4 Code")
    - Unresolved incoming values: AnalysisViewFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 28.UpdateColumnDim

IF condition: SelectedDim.FIND('-')
- Source: Report28.txt:712
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.GetGLEntries

IF condition: AnalysisView."Date Compression" = AnalysisView."Date Compression"::None
- Source: Codeunit413.txt:33
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.GET(AnalysisViewEntry."Entry No.")
- Source: Codeunit413.txt:34
- Table field references:
  - AnalysisViewEntry -> Table 365 (Analysis View Entry).Entry No. [Field 9, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: AnalysisViewEntry."Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              NOT ("Date Compression" IN ["Date Compression"::None,"Date Compression"::Day])
- Source: Codeunit413.txt:50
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
- Source: Codeunit413.txt:61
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
- Source: Codeunit413.txt:64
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
- Source: Codeunit413.txt:68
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
- Source: Codeunit413.txt:71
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
- Source: Codeunit413.txt:75
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = True -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (GLEntry.GET(AnalysisViewEntry."Entry No.")) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF ((AnalysisViewEntry."Posting Date" = NORMALDATE(AnalysisViewEntry."Posting Date")) AND              …) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 1 Code",AnalysisViewEntry,GlobalDimValue)) = True -> IF (GetGlobalDimValue(GLSetup."Global Dimension 2 Code",AnalysisViewEntry,GlobalDimValue)) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLEntry.INSERT
- Source: Codeunit413.txt:84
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
- Source: Table363.txt:523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Filter" <> ''
- Source: Table363.txt:524
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Source" = "Account Source"::"G/L Account"
- Source: Table363.txt:525
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)
- Source: Table363.txt:530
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
- Source: Table363.txt:533
- Table field references:
  - SelectedDim -> Table 369 (Selected Dimension).Dimension Value Filter [Field 6, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True
    - Unresolved incoming values: SelectedDim."Dimension Value Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Business Unit Filter" <> ''
- Source: Table363.txt:548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True
  - Incoming path 2: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = False -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = True
  - Incoming path 3: IF (GET(AnalysisViewCode)) = True -> IF ("Account Filter" <> '') = True -> IF ("Account Source" = "Account Source"::"G/L Account") = True -> IF (SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,DimensionCode)) = True -> IF (SelectedDim."Dimension Value Filter" = '') = False
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDim.GET(                USERID,ObjectType,ObjectID,AnalysisViewCode,BusUnit.TABLECAPTION)
- Source: Table363.txt:549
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
- Source: Table363.txt:552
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
- Source: Table368.txt:127
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectedDimTextFromDb <> SelectedDimText
- Source: Table368.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SelectedDim.FIND('-')) = True
    - Unresolved incoming values: SelectedDimTextFromDb, SelectedDimText
  - Incoming path 2: IF (SelectedDim.FIND('-')) = False
    - Unresolved incoming values: SelectedDimTextFromDb, SelectedDimText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 369.GetSelectedDim

IF condition: FIND('-')
- Source: Table369.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Codeunit 410.DimSetIDInFilter

IF condition: NOT FilterIsInitialized
- Source: Codeunit410.txt:627
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilterIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FiltersExist
- Source: Codeunit410.txt:633
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True
    - FiltersExist := NOT AnalysisViewFilter.ISEMPTY (source line 631)
      - Upstream AnalysisViewFilter.ISEMPTY has no tracked assignment on this path
  - Incoming path 2: IF (NOT FilterIsInitialized) = False
    - Unresolved incoming values: FiltersExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimEntryBuffer.GET(DimSetID)
- Source: Codeunit410.txt:636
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
- Source: Codeunit410.txt:640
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
- Source: Codeunit410.txt:650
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
- Source: Codeunit413.txt:174
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT <> 0
- Source: Codeunit413.txt:186
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DateCompression IN (AnalysisView2."Date Compression"::Period)
    - Unresolved incoming values: AccountingPeriod.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.DimEntryOK

IF condition: Dim = ''
- Source: Codeunit413.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,Dim)
- Source: Codeunit413.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim = '') = True
    - Unresolved incoming values: DimSetID, Dim
  - Incoming path 2: IF (Dim = '') = False
    - Unresolved incoming values: DimSetID, Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 413.GetGlobalDimValue

CASE condition: GlobalDim
- Source: Codeunit413.txt:198
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.AddDimCodeToText

IF condition: Text = ''
- Source: Table368.txt:140
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (STRLEN(Text) + STRLEN(DimCode)) <= (MAXSTRLEN(Text) - 4)
- Source: Table368.txt:143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Text = '') = False
    - Unresolved incoming values: Text, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: COPYSTR(Text,STRLEN(Text) - 2,3) <> '...'
- Source: Table368.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Text = '') = False -> IF ((STRLEN(Text) + STRLEN(DimCode)) <= (MAXSTRLEN(Text) - 4)) = False
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.SetDimSelectionLevel

IF condition: AnalysisView.GET(AnalysisViewCode)
- Source: Table368.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 1 Code")
- Source: Table368.txt:199
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 2 Code")
- Source: Table368.txt:205
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView.GET(AnalysisViewCode)) = True -> IF (Dim.GET(AnalysisView."Dimension 1 Code")) = False
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(AnalysisView."Dimension 3 Code")
- Source: Table368.txt:211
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
- Source: Table368.txt:217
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
- Source: Table368.txt:229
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

### Page 564.GetDimSelBuf

IF condition: FIND('-')
- Source: Page564.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 564.InsertDimSelBuf

IF condition: NewDescription = ''
- Source: Page564.txt:81
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewDescription
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(NewCode)
- Source: Page564.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewDescription = '') = True
    - Unresolved incoming values: NewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewSelected
- Source: Page564.txt:89
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewDescription = '') = True -> IF (Dim.GET(NewCode)) = True
    - Unresolved incoming values: NewSelected
  - Incoming path 2: IF (NewDescription = '') = True -> IF (Dim.GET(NewCode)) = False
    - Unresolved incoming values: NewSelected
  - Incoming path 3: IF (NewDescription = '') = False
    - Unresolved incoming values: NewSelected
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Code
- Source: Page564.txt:93
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 368.SetDimSelection

IF condition: DimSelectionBuf.FIND('-')
- Source: Table368.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Table 348.GetDimTrans

IF condition: (DimTrans.Code <> Code) OR (DimTrans."Language ID" <> LanguageID)
- Source: Table348.txt:480
- Table field references:
  - DimTrans -> Table 388 (Dimension Translation).Code [Field 1, Code20]
  - DimTrans -> Table 388 (Dimension Translation).Language ID [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimTrans.Code, Code, DimTrans."Language ID", LanguageID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimTrans.GET(Code,LanguageID)
- Source: Table348.txt:481
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimTrans.Code <> Code) OR (DimTrans."Language ID" <> LanguageID)) = True
    - Unresolved incoming values: Code, LanguageID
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 365 — Analysis View Entry | DELETE | 1 | 0 |
| Table 366 — Analysis View Budget Entry | DELETE | 1 | 0 |
| Table 349 — Dimension Value | DELETEALL | 1 | 0 |
| Table 350 — Dimension Combination | DELETEALL | 2 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 364 — Analysis View Filter | DELETEALL | 1 | 0 |
| Table 365 — Analysis View Entry | DELETEALL | 5 | 0 |
| Table 366 — Analysis View Budget Entry | DELETEALL | 4 | 0 |
| Table 368 — Dimension Selection Buffer | DELETEALL | 1 | 0 |
| Table 369 — Selected Dimension | DELETEALL | 2 | 0 |
| Table 388 — Dimension Translation | DELETEALL | 1 | 0 |
| Table 7159 — Analysis Selected Dimension | DELETEALL | 1 | 0 |
| Table 17 — G/L Entry | INSERT | 2 | 0 |
| Table 365 — Analysis View Entry | INSERT | 2 | 0 |
| Table 366 — Analysis View Budget Entry | INSERT | 2 | 0 |
| Table 368 — Dimension Selection Buffer | INSERT | 1 | 0 |
| Table 369 — Selected Dimension | INSERT | 4 | 0 |
| Table 388 — Dimension Translation | INSERT | 1 | 0 |
| Table 847 — Cash Flow Forecast Entry | INSERT | 2 | 0 |
| Table 363 — Analysis View | MODIFY | 2 | 0 |
| Table 365 — Analysis View Entry | MODIFY | 2 | 0 |
| Table 366 — Analysis View Budget Entry | MODIFY | 2 | 0 |
| Table 369 — Selected Dimension | MODIFY | 2 | 0 |
| Table 388 — Dimension Translation | MODIFY | 3 | 0 |
| Table 98 — General Ledger Setup | MODIFY | 6 | 0 |
| Table 349 — Dimension Value | MODIFYALL | 2 | 0 |
| Table 15 — G/L Account | READ | 10 | 0 |
| Table 17 — G/L Entry | READ | 4 | 1 |
| Table 220 — Business Unit | READ | 5 | 0 |
| Table 348 — Dimension | READ | 9 | 0 |
| Table 349 — Dimension Value | READ | 13 | 0 |
| Table 350 — Dimension Combination | READ | 2 | 0 |
| Table 352 — Default Dimension | READ | 1 | 0 |
| Table 363 — Analysis View | READ | 17 | 0 |
| Table 364 — Analysis View Filter | READ | 11 | 0 |
| Table 365 — Analysis View Entry | READ | 35 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 16 | 0 |
| Table 368 — Dimension Selection Buffer | READ | 4 | 0 |
| Table 369 — Selected Dimension | READ | 25 | 0 |
| Table 388 — Dimension Translation | READ | 4 | 0 |
| Table 480 — Dimension Set Entry | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 19 | 0 |
| Table 50058 — Eliminated Setup Analys. View | READ | 4 | 1 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7132 — Item Budget Name | READ | 4 | 0 |
| Table 7152 — Item Analysis View | READ | 4 | 0 |
| Table 7159 — Analysis Selected Dimension | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 841 — Cash Flow Account | READ | 6 | 0 |
| Table 847 — Cash Flow Forecast Entry | READ | 8 | 0 |
| Table 95 — G/L Budget Name | READ | 3 | 0 |
| Table 96 — G/L Budget Entry | READ | 6 | 0 |
| Table 98 — General Ledger Setup | READ | 7 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 220 — Business Unit | REF | 1 | 0 |
| Table 365 — Analysis View Entry | REF | 2 | 0 |
| Table 366 — Analysis View Budget Entry | REF | 1 | 0 |
| Table 840 — Cash Flow Forecast | REF | 1 | 0 |
| Table 841 — Cash Flow Account | REF | 1 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 3 | 0 |
| Table 348 — Dimension | RELATION | 6 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 363 — Analysis View | RELATION | 2 | 0 |
| Table 411 — IC Dimension | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 1 |
| Table 840 — Cash Flow Forecast | RELATION | 1 | 0 |
| Table 841 — Cash Flow Account | RELATION | 2 | 0 |
| Table 363 — Analysis View | SOURCE | 2 | 0 |
| Table 368 — Dimension Selection Buffer | SOURCE | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 17 — G/L Entry | VAR | 6 | 0 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 220 — Business Unit | VAR | 5 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 5 | 0 |
| Table 349 — Dimension Value | VAR | 3 | 0 |
| Table 350 — Dimension Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 363 — Analysis View | VAR | 12 | 0 |
| Table 364 — Analysis View Filter | VAR | 4 | 0 |
| Table 365 — Analysis View Entry | VAR | 11 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 6 | 0 |
| Table 368 — Dimension Selection Buffer | VAR | 4 | 0 |
| Table 369 — Selected Dimension | VAR | 13 | 0 |
| Table 388 — Dimension Translation | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 4 | 0 |
| Table 50058 — Eliminated Setup Analys. View | VAR | 1 | 1 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7132 — Item Budget Name | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 1 | 0 |
| Table 7159 — Analysis Selected Dimension | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 4 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 4 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 96 — G/L Budget Entry | VAR | 2 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 17 — G/L Entry | WRITE | 2 | 0 |
| Table 349 — Dimension Value | WRITE | 3 | 0 |
| Table 350 — Dimension Combination | WRITE | 2 | 0 |
| Table 352 — Default Dimension | WRITE | 1 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 364 — Analysis View Filter | WRITE | 1 | 0 |
| Table 365 — Analysis View Entry | WRITE | 10 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 9 | 0 |
| Table 368 — Dimension Selection Buffer | WRITE | 2 | 0 |
| Table 369 — Selected Dimension | WRITE | 8 | 0 |
| Table 388 — Dimension Translation | WRITE | 5 | 0 |
| Table 7159 — Analysis Selected Dimension | WRITE | 1 | 0 |
| Table 847 — Cash Flow Forecast Entry | WRITE | 2 | 0 |
| Table 98 — General Ledger Setup | WRITE | 6 | 0 |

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

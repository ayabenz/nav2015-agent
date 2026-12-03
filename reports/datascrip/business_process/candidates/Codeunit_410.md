# NAV Business Process: Codeunit 410

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 410`
- Maximum call depth: `2`
- Procedures discovered: `23`
- CALL edges: `39`
- Procedures with condition analysis: `23`
- Table metadata loaded: `13`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 23 |
| Call edges | 39 |
| Tables referenced | 11 |
| Unresolved call targets | 0 |
| Table usage READ | 43 |
| Table usage REF | 3 |
| Table usage SOURCE | 1 |
| Table usage VAR | 17 |
| Table usage WRITE | 8 |
| Source effect commit | 3 |
| Source effect exit | 15 |
| Source effect record_filter | 33 |
| Source effect record_lookup | 7 |
| Source effect record_validation | 1 |
| Source effect record_write | 17 |

## 3. Procedure call paths

### Codeunit 410.CalculatePeriodStart

- Depth: 0
- Call path: Codeunit 410.CalculatePeriodStart
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (PostingDate = CLOSINGDATE(PostingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801250` — `EXIT(PostingDate);`
- **record_filter** — CASE (DateCompression) = AnalysisView."Date Compression"::Period → IF (PostingDate <> PrevPostingDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801265` — `AccountingPeriod.SETRANGE("Starting Date",0D,PostingDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801274` — `EXIT(PostingDate);`

---

### Codeunit 410.DimSetIDInFilter

- Depth: 0
- Call path: Codeunit 410.DimSetIDInFilter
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
  - Evidence: `AllObjects.txt:2801441` — `TempDimEntryBuffer.DELETEALL;`
- **record_filter** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801443` — `AnalysisViewFilter.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_lookup** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801444` — `FiltersExist := NOT AnalysisViewFilter.ISEMPTY;`
- **exit** — IF (NOT FiltersExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801447` — `EXIT(TRUE);`
- **exit** — IF (TempDimEntryBuffer.GET(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801450` — `EXIT(TempDimEntryBuffer."Dimension Entry No." <> 0);`
- **record_lookup** — IF (AnalysisViewFilter.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801454-2801457` — `REPEAT
          IF DimSetEntry.GET(DimSetID,AnalysisViewFilter."Dimension Code") THEN
            InFilters :=
              InFilters AND IsValueIncludedInFilter(DimSetEntry."Dimension Value Code",AnalysisViewFilter."Dimension Value Filter")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801467` — `TempDimEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801468` — `EXIT(InFilters);`

---

### Codeunit 410.FlushAnalysisViewBudgetEntry

- Depth: 0
- Call path: Codeunit 410.FlushAnalysisViewBudgetEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 366 | READ | 1 |
| Table 366 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT AnalysisViewBudgetEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801335` — `AnalysisViewBudgetEntry.FIND;`
- **record_write** — IF (NOT AnalysisViewBudgetEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801338` — `AnalysisViewBudgetEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801341` — `TempAnalysisViewBudgetEntry.DELETEALL;`

---

### Codeunit 410.FlushAnalysisViewEntry

- Depth: 0
- Call path: Codeunit 410.FlushAnalysisViewEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 1 |
| Table 365 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT AnalysisViewEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801286` — `AnalysisViewEntry.FIND;`
- **record_write** — IF (NOT AnalysisViewEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801317` — `AnalysisViewEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801320` — `TempAnalysisViewEntry.DELETEALL;`

---

### Codeunit 410.GetDimVal

- Depth: 0
- Call path: Codeunit 410.GetDimVal
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (TempDimSetEntry.GET(DimSetID,DimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801350` — `EXIT(TempDimSetEntry."Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801358` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801359` — `EXIT(TempDimSetEntry."Dimension Value Code");`

---

### Codeunit 410.InitLastEntryNo

- Depth: 0
- Call path: Codeunit 410.InitLastEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800886` — `GLEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800887` — `GLBudgetEntry.RESET;`
- **exit** — IF (LastEntryNoIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800889` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800891` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800896` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800902` — `COMMIT;`

---

### Codeunit 410.InitWindow

- Depth: 0
- Call path: Codeunit 410.InitWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 410.isEliminatedCust

- Depth: 0
- Call path: Codeunit 410.isEliminatedCust
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50058 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801572` — `lRec_SetupEliminated.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801573` — `lRec_SetupEliminated.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801574` — `lRec_SetupEliminated.SETRANGE("Eliminated Type",lRec_SetupEliminated."Eliminated Type"::Customer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801575` — `lRec_SetupEliminated.SETRANGE("Eliminated No.",pVar_SourceNo);`
- **exit** — IF (NOT lRec_SetupEliminated.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801577` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801579` — `EXIT(FALSE);`

---

### Codeunit 410.IsValueIncludedInFilter

- Depth: 0
- Call path: Codeunit 410.IsValueIncludedInFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801432` — `EXIT(FINDFIRST);`

---

### Codeunit 410.SetLastBudgetEntryNo

- Depth: 0
- Call path: Codeunit 410.SetLastBudgetEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 4 |
| Table 363 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801413` — `AnalysisView.SETRANGE("Last Budget Entry No.",NewLastBudgetEntryNo + 1,2147483647);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801414` — `AnalysisView.SETRANGE("Include Budgets",TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801419` — `AnalysisView2.MODIFY;`

---

### Codeunit 410.Update

- Depth: 0
- Call path: Codeunit 410.Update
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800933` — `NewAnalysisView.FIND;`

---

### Codeunit 410.UpdateAll

- Depth: 0
- Call path: Codeunit 410.UpdateAll
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800910` — `AnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800912` — `AnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (AnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800915` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800920` — `AnalysisView2.SETFILTER("Last Entry No.",'<%1',LastGLEntryNo);`

---

### Codeunit 410.UpdateAnalysisViewBudgetEntry

- Depth: 0
- Call path: Codeunit 410.UpdateAnalysisViewBudgetEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempAnalysisViewBudgetEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801235` — `TempAnalysisViewBudgetEntry.MODIFY;`
- **record_write** — IF (TempAnalysisViewBudgetEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801238` — `TempAnalysisViewBudgetEntry.INSERT;`

---

### Codeunit 410.UpdateAnalysisViewEntry

- Depth: 0
- Call path: Codeunit 410.UpdateAnalysisViewEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempAnalysisViewEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801198` — `TempAnalysisViewEntry.MODIFY;`
- **record_write** — IF (TempAnalysisViewEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801206` — `TempAnalysisViewEntry.INSERT;`

---

### Codeunit 410.UpdateAnalysisViewEntryGL

- Depth: 0
- Call path: Codeunit 410.UpdateAnalysisViewEntryGL
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempAnalysisViewEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801526` — `TempAnalysisViewEntry.MODIFY;`
- **record_write** — IF (TempAnalysisViewEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801558` — `TempAnalysisViewEntry.INSERT;`

---

### Codeunit 410.UpdateBudgetEntries

- Depth: 0
- Call path: Codeunit 410.UpdateBudgetEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 366 | READ | 2 |
| Table 96 | READ | 4 |
| Table 366 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801139` — `AnalysisViewBudgetEntry.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801140` — `AnalysisViewBudgetEntry.SETFILTER("Entry No.",'>%1',DeleteFromEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801141` — `AnalysisViewBudgetEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801142` — `AnalysisViewBudgetEntry.RESET;`
- **record_filter** — IF (AnalysisView."Account Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801145` — `GLBudgetEntry.SETFILTER("G/L Account No.",AnalysisView."Account Filter");`
- **record_filter** — IF (AnalysisView."Business Unit Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801147` — `GLBudgetEntry.SETFILTER("Business Unit Code",AnalysisView."Business Unit Filter");`
- **exit** — IF (NOT GLBudgetEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801149` — `EXIT;`

---

### Codeunit 410.UpdateEntries

- Depth: 0
- Call path: Codeunit 410.UpdateEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801001` — `GLSetup.GET;`

---

### Codeunit 410.UpdateEntriesForCFAccount

- Depth: 0
- Call path: Codeunit 410.UpdateEntriesForCFAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 364 | READ | 2 |
| Table 365 | READ | 1 |
| Table 847 | READ | 6 |
| Table 365 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801095` — `AnalysisViewEntry.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801096` — `AnalysisViewEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801097` — `AnalysisViewEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801099` — `CFForecastEntry.SETFILTER("Cash Flow Account No.",'<>%1','');`
- **record_filter** — IF (AnalysisView."Account Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801102` — `CFForecastEntry.SETFILTER("Cash Flow Account No.",AnalysisView."Account Filter");`
- **record_filter** — IF (GLSetup."Global Dimension 1 Code" <> '') THEN → IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) THEN → IF (AnalysisViewFilter."Dimension Value Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801107` — `CFForecastEntry.SETFILTER("Global Dimension 1 Code",AnalysisViewFilter."Dimension Value Filter");`
- **record_filter** — IF (GLSetup."Global Dimension 2 Code" <> '') THEN → IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) THEN → IF (AnalysisViewFilter."Dimension Value Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801111` — `CFForecastEntry.SETFILTER("Global Dimension 2 Code",AnalysisViewFilter."Dimension Value Filter");`
- **exit** — IF (NOT CFForecastEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801114` — `EXIT;`

---

### Codeunit 410.UpdateEntriesForGLAccount

- Depth: 0
- Call path: Codeunit 410.UpdateEntriesForGLAccount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801018` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801021` — `AnalysisViewGLQry.SETRANGE(AnalysisViewCode,AnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801022` — `AnalysisViewGLQry.SETRANGE(EntryNo,AnalysisView."Last Entry No." + 1,LastGLEntryNo);`
- **record_filter** — IF (AnalysisView."Account Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801024` — `AnalysisViewGLQry.SETFILTER(GLAccNo,'>%1','')`
- **record_filter** — IF (AnalysisView."Account Filter" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801026` — `AnalysisViewGLQry.SETFILTER(GLAccNo,AnalysisView."Account Filter");`
- **record_filter** — IF (AnalysisView."Business Unit Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801028` — `AnalysisViewGLQry.SETFILTER(BusinessUnitCode,AnalysisView."Business Unit Filter");`
- **record_filter** — IF ((AnalysisView."Starting Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801031` — `GLEntry.SETFILTER("Posting Date",'%1..',AnalysisView."Starting Date");`

---

### Codeunit 410.UpdateEntriesForGLAccountDetailed

- Depth: 0
- Call path: Codeunit 410.UpdateEntriesForGLAccountDetailed
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 410.UpdateOne

- Depth: 0
- Call path: Codeunit 410.UpdateOne
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 96 | READ | 1 |
| Table 365 | REF | 2 |
| Table 366 | REF | 1 |
| Table 363 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800942` — `AnalysisView.TESTFIELD(Blocked,FALSE);`
- **record_filter** — IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800968` — `CFForecastEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800982` — `GLBudgetEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800983` — `GLBudgetEntry.SETRANGE("Entry No.",AnalysisView."Last Budget Entry No." + 1,LastBudgetEntryNo);`
- **record_write** — IF (Updated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800992` — `AnalysisView.MODIFY;`

---

### Codeunit 410.UpdateWindowCounter

- Depth: 0
- Call path: Codeunit 410.UpdateWindowCounter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 410.UpdateWindowHeader

- Depth: 0
- Call path: Codeunit 410.UpdateWindowHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2801398` — `Object.GET(Object.Type::Table,'',TableID);`

---

## 4. Condition-to-data lineage

### Codeunit 410.CalculatePeriodStart

IF condition: PostingDate = CLOSINGDATE(PostingDate)
- Source: AllObjects.txt:2801249
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DateCompression
- Source: AllObjects.txt:2801252
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate <> PrevPostingDate
- Source: AllObjects.txt:2801263
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = CLOSINGDATE(PostingDate)) = False -> CASE DateCompression IN (AnalysisView."Date Compression"::Period)
    - Unresolved incoming values: PostingDate, PrevPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.FINDLAST
- Source: AllObjects.txt:2801266
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = CLOSINGDATE(PostingDate)) = False -> CASE DateCompression IN (AnalysisView."Date Compression"::Period) -> IF (PostingDate <> PrevPostingDate) = True
    - Unresolved incoming values: AccountingPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.DimSetIDInFilter

IF condition: NOT FilterIsInitialized
- Source: AllObjects.txt:2801440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilterIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FiltersExist
- Source: AllObjects.txt:2801446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True
    - FiltersExist := NOT AnalysisViewFilter.ISEMPTY (source line 2801444)
      - Upstream AnalysisViewFilter.ISEMPTY has no tracked assignment on this path
  - Incoming path 2: IF (NOT FilterIsInitialized) = False
    - Unresolved incoming values: FiltersExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimEntryBuffer.GET(DimSetID)
- Source: AllObjects.txt:2801449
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
- Source: AllObjects.txt:2801453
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
- Source: AllObjects.txt:2801463
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.FlushAnalysisViewBudgetEntry

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowProgressWindow
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewBudgetEntry.FINDSET
- Source: AllObjects.txt:2801330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FINDSET
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AnalysisViewBudgetEntry.INSERT
- Source: AllObjects.txt:2801334
- Table field references:
  - AnalysisViewBudgetEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewBudgetEntry.FINDSET) = True
    - Unresolved incoming values: AnalysisViewBudgetEntry.INSERT
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempAnalysisViewBudgetEntry.FINDSET) = True
    - Unresolved incoming values: AnalysisViewBudgetEntry.INSERT
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewBudgetEntry.FINDSET) = False
    - Unresolved incoming values: AnalysisViewBudgetEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewBudgetEntry.FINDSET) = True -> IF (NOT AnalysisViewBudgetEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempAnalysisViewBudgetEntry.FINDSET) = True -> IF (NOT AnalysisViewBudgetEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewBudgetEntry.FINDSET) = False -> IF (NOT AnalysisViewBudgetEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.FlushAnalysisViewEntry

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801279
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowProgressWindow
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewEntry.FINDSET
- Source: AllObjects.txt:2801281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: TempAnalysisViewEntry.FINDSET
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: TempAnalysisViewEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AnalysisViewEntry.INSERT
- Source: AllObjects.txt:2801285
- Table field references:
  - AnalysisViewEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewEntry.FINDSET) = True
    - Unresolved incoming values: AnalysisViewEntry.INSERT
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempAnalysisViewEntry.FINDSET) = True
    - Unresolved incoming values: AnalysisViewEntry.INSERT
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewEntry.FINDSET) = False
    - Unresolved incoming values: AnalysisViewEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801322
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewEntry.FINDSET) = True -> IF (NOT AnalysisViewEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempAnalysisViewEntry.FINDSET) = True -> IF (NOT AnalysisViewEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempAnalysisViewEntry.FINDSET) = False -> IF (NOT AnalysisViewEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.GetDimVal

IF condition: TempDimSetEntry.GET(DimSetID,DimCode)
- Source: AllObjects.txt:2801349
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,DimCode)
- Source: AllObjects.txt:2801351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDimSetEntry.GET(DimSetID,DimCode)) = True
    - Unresolved incoming values: DimSetID, DimCode
  - Incoming path 2: IF (TempDimSetEntry.GET(DimSetID,DimCode)) = False
    - Unresolved incoming values: DimSetID, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.InitLastEntryNo

IF condition: LastEntryNoIsInitialized
- Source: AllObjects.txt:2800888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastEntryNoIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: AllObjects.txt:2800894
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: AllObjects.txt:2800900
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = False
    - Unresolved incoming values: FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.isEliminatedCust

IF condition: NOT lRec_SetupEliminated.ISEMPTY
- Source: AllObjects.txt:2801576
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_SetupEliminated.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.SetLastBudgetEntryNo

IF condition: AnalysisView.FINDSET(TRUE,TRUE)
- Source: AllObjects.txt:2801415
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateAll

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2800911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.ISEMPTY
- Source: AllObjects.txt:2800914
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: AnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2800919
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False
    - Unresolved incoming values: DirectlyFromPosting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.FINDSET
- Source: AllObjects.txt:2800923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateAnalysisViewBudgetEntry

IF condition: GLBudgetEntry.Date < AnalysisView."Starting Date"
- Source: AllObjects.txt:2801219
- Table field references:
  - GLBudgetEntry -> Table 96 (G/L Budget Entry).Date [Field 4, Date]
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLBudgetEntry.Date, AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date"
- Source: AllObjects.txt:2801224
- Table field references:
  - TempAnalysisViewBudgetEntry -> Table 366 (Analysis View Budget Entry).Posting Date [Field 9, Date]
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False
    - TempAnalysisViewBudgetEntry."Posting Date" := CalculatePeriodStart(GLBudgetEntry.Date,AnalysisView."Date Compression") (source line 2801222)
      - Upstream GLBudgetEntry.Date has no tracked assignment on this path
      - Upstream AnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewBudgetEntry.FIND
- Source: AllObjects.txt:2801233
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = True
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FIND
  - Incoming path 2: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = True
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FIND
  - Incoming path 3: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = False
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfEntries >= 10000
- Source: AllObjects.txt:2801241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = True -> IF (TempAnalysisViewBudgetEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = True -> IF (TempAnalysisViewBudgetEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateAnalysisViewEntry

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: AllObjects.txt:2801168
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate, AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: AllObjects.txt:2801170
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: AllObjects.txt:2801174
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = False
    - PostingDate := CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") (source line 2801173)
      - Depends on PostingDate assigned CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") at line 2801173
      - Upstream AnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: AllObjects.txt:2801176
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True
    - Unresolved incoming values: AnalysisView."Date Compression"
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = False
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewEntry.FIND
- Source: AllObjects.txt:2801191
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: TempAnalysisViewEntry.FIND
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False
    - Unresolved incoming values: TempAnalysisViewEntry.FIND
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: TempAnalysisViewEntry.FIND
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfEntries >= 10000
- Source: AllObjects.txt:2801209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False -> IF (TempAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateAnalysisViewEntryGL

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: AllObjects.txt:2801475
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate, AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: AllObjects.txt:2801477
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: AllObjects.txt:2801481
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = False
    - PostingDate := CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") (source line 2801480)
      - Depends on PostingDate assigned CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") at line 2801480
      - Upstream AnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: AllObjects.txt:2801483
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True
    - Unresolved incoming values: AnalysisView."Date Compression"
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = False
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewEntry.FIND
- Source: AllObjects.txt:2801501
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: TempAnalysisViewEntry.FIND
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False
    - Unresolved incoming values: TempAnalysisViewEntry.FIND
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: TempAnalysisViewEntry.FIND
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsEliminated
- Source: AllObjects.txt:2801510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - IsEliminated := isEliminatedCust(SourceNo) (source line 2801487)
      - Upstream SourceNo has no tracked assignment on this path
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False -> IF (TempAnalysisViewEntry.FIND) = True
    - IsEliminated := isEliminatedCust(SourceNo) (source line 2801487)
      - Upstream SourceNo has no tracked assignment on this path
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - IsEliminated := isEliminatedCust(SourceNo) (source line 2801487)
      - Upstream SourceNo has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SubGroupType
- Source: AllObjects.txt:2801535
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsEliminated
- Source: AllObjects.txt:2801542
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = False -> CASE SubGroupType IN ('1')
    - Unresolved incoming values: IsEliminated
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = False -> CASE SubGroupType IN ('2')
    - Unresolved incoming values: IsEliminated
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = False -> CASE SubGroupType IN ('3')
    - Unresolved incoming values: IsEliminated
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfEntries >= 10000
- Source: AllObjects.txt:2801561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True -> IF (IsEliminated) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False -> IF (TempAnalysisViewEntry.FIND) = True -> IF (IsEliminated) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True -> IF (IsEliminated) = True
    - Unresolved incoming values: NoOfEntries
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateBudgetEntries

IF condition: AnalysisView."Account Filter" <> ''
- Source: AllObjects.txt:2801144
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Business Unit Filter" <> ''
- Source: AllObjects.txt:2801146
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Business Unit Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLBudgetEntry.FINDSET(TRUE)
- Source: AllObjects.txt:2801148
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF (NOT GLBudgetEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF (NOT GLBudgetEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False -> IF (NOT GLBudgetEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: ShowProgressWindow
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF (NOT GLBudgetEntry.FINDSET(TRUE)) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF (NOT GLBudgetEntry.FINDSET(TRUE)) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False -> IF (NOT GLBudgetEntry.FINDSET(TRUE)) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateEntries

IF condition: AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account"
- Source: AllObjects.txt:2801003
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Source [Field 3, Option]
- Option member: Account Source::G/L Account - resolved; allowed values: G/L Account, Cash Flow Accoun
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Source"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateEntriesForCFAccount

IF condition: AnalysisView."Account Filter" <> ''
- Source: AllObjects.txt:2801101
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Global Dimension 1 Code" <> ''
- Source: AllObjects.txt:2801104
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 1 Code [Field 79, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")
- Source: AllObjects.txt:2801105
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 1 Code [Field 79, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True
    - Unresolved incoming values: AnalysisView.Code, GLSetup."Global Dimension 1 Code"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (GLSetup."Global Dimension 1 Code" <> '') = True
    - Unresolved incoming values: AnalysisView.Code, GLSetup."Global Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter."Dimension Value Filter" <> ''
- Source: AllObjects.txt:2801106
- Table field references:
  - AnalysisViewFilter -> Table 364 (Analysis View Filter).Dimension Value Filter [Field 3, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Global Dimension 2 Code" <> ''
- Source: AllObjects.txt:2801108
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 2 Code [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code"
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")
- Source: AllObjects.txt:2801109
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 2 Code [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True
    - Unresolved incoming values: AnalysisView.Code, GLSetup."Global Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True
    - Unresolved incoming values: AnalysisView.Code, GLSetup."Global Dimension 2 Code"
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False -> IF (GLSetup."Global Dimension 2 Code" <> '') = True
    - Unresolved incoming values: AnalysisView.Code, GLSetup."Global Dimension 2 Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter."Dimension Value Filter" <> ''
- Source: AllObjects.txt:2801110
- Table field references:
  - AnalysisViewFilter -> Table 364 (Analysis View Filter).Dimension Value Filter [Field 3, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CFForecastEntry.FIND('-')
- Source: AllObjects.txt:2801113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
  - Incoming path 2: IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
  - Incoming path 3: IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801130
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (NOT CFForecastEntry.FIND('-')) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (NOT CFForecastEntry.FIND('-')) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (NOT CFForecastEntry.FIND('-')) = True
    - Unresolved incoming values: ShowProgressWindow
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801133
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (NOT CFForecastEntry.FIND('-')) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (NOT CFForecastEntry.FIND('-')) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (NOT CFForecastEntry.FIND('-')) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateEntriesForGLAccount

IF condition: AnalysisView."Date Compression" = AnalysisView."Date Compression"::None
- Source: AllObjects.txt:2801016
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Account Filter" = ''
- Source: AllObjects.txt:2801023
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: AnalysisView."Account Filter"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Business Unit Filter" <> ''
- Source: AllObjects.txt:2801027
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Business Unit Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (AnalysisView."Account Filter" = '') = True
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF (AnalysisView."Account Filter" = '') = True
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (AnalysisView."Account Filter" = '') = False
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AnalysisView."Starting Date" <> 0D)
- Source: AllObjects.txt:2801030
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (AnalysisView."Account Filter" = '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Starting Date"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF (AnalysisView."Account Filter" = '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Starting Date"
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (AnalysisView."Account Filter" = '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Starting Date"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801055
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (AnalysisView."Account Filter" = '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF ((AnalysisView."Starting Date" <> 0D)) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False -> IF (AnalysisView."Account Filter" = '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF ((AnalysisView."Starting Date" <> 0D)) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True -> IF (AnalysisView."Account Filter" = '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF ((AnalysisView."Starting Date" <> 0D)) = True
    - Unresolved incoming values: ShowProgressWindow
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateEntriesForGLAccountDetailed

IF condition: AnalysisView."Account Filter" <> ''
- Source: AllObjects.txt:2801068
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Business Unit Filter" <> ''
- Source: AllObjects.txt:2801070
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Business Unit Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2801073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2801087
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False -> IF (FINDSET) = True
    - Unresolved incoming values: ShowProgressWindow
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateOne

CASE condition: TRUE
- Source: AllObjects.txt:2800945
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2800954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP'))
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP'))
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP'))
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account"
- Source: AllObjects.txt:2800957
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Source [Field 3, Option]
- Option member: Account Source::G/L Account - resolved; allowed values: G/L Account, Cash Flow Accoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: AnalysisView."Account Source"
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: AnalysisView."Account Source"
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: AnalysisView."Account Source"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Which IN [Which::"Ledger Entries",Which::Both]
- Source: AllObjects.txt:2800958
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastGLEntryNo > AnalysisView."Last Entry No."
- Source: AllObjects.txt:2800959
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Last Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2800960
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2800970
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = False
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = False
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = False
    - ShowProgressWindow := ShowWindow (source line 2800953)
      - Upstream ShowWindow has no tracked assignment on this path
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets"
- Source: AllObjects.txt:2800976
- Table field references:
  - NewAnalysisView -> Table 363 (Analysis View).Include Budgets [Field 17, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastBudgetEntryNo > AnalysisView."Last Budget Entry No."
- Source: AllObjects.txt:2800979
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Last Budget Entry No. [Field 5, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2800980
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True -> IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True -> IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True -> IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Updated
- Source: AllObjects.txt:2800990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Updated := TRUE (source line 2800986)
  - Incoming path 2: CASE  -> CASE 
    - Updated := TRUE (source line 2800986)
  - Incoming path 3: CASE  -> CASE 
    - Updated := TRUE (source line 2800986)
  - 72 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2800995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Updated) = True -> CASE 
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: CASE  -> CASE  -> IF (Updated) = True -> CASE 
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: CASE  -> CASE  -> IF (Updated) = True -> CASE 
    - Unresolved incoming values: ShowProgressWindow
  - 72 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateWindowCounter

IF condition: (WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)
- Source: AllObjects.txt:2801377
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WinTime2 := TIME (source line 2801376)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: WinTime1, EntryNo, WinLastEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinLastEntryNo <> 0
- Source: AllObjects.txt:2801378
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True
    - Unresolved incoming values: WinLastEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinTime2 <> WinTime1
- Source: AllObjects.txt:2801382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True
    - Unresolved incoming values: WinTime2, WinTime1
  - Incoming path 2: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = False
    - WinTime2 := TIME (source line 2801376)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: WinTime1
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinTime2 <> WinTime0
- Source: AllObjects.txt:2801384
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True -> IF (WinTime2 <> WinTime1) = True
    - Unresolved incoming values: WinTime2, WinTime0
  - Incoming path 2: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = False -> IF (WinTime2 <> WinTime1) = True
    - Unresolved incoming values: WinTime2, WinTime0
  - Incoming path 3: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True -> IF (WinTime2 <> WinTime1) = False
    - Unresolved incoming values: WinTime2, WinTime0
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 17 — G/L Entry | READ | 1 | 1 |
| Table 363 — Analysis View | READ | 11 | 0 |
| Table 364 — Analysis View Filter | READ | 6 | 0 |
| Table 365 — Analysis View Entry | READ | 2 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 3 | 0 |
| Table 480 — Dimension Set Entry | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50058 — Eliminated Setup Analys. View | READ | 4 | 1 |
| Table 847 — Cash Flow Forecast Entry | READ | 6 | 0 |
| Table 96 — G/L Budget Entry | READ | 5 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 365 — Analysis View Entry | REF | 2 | 0 |
| Table 366 — Analysis View Budget Entry | REF | 1 | 0 |
| Table 363 — Analysis View | SOURCE | 1 | 0 |
| Table 17 — G/L Entry | VAR | 2 | 0 |
| Table 363 — Analysis View | VAR | 6 | 0 |
| Table 364 — Analysis View Filter | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50058 — Eliminated Setup Analys. View | VAR | 1 | 1 |
| Table 847 — Cash Flow Forecast Entry | VAR | 1 | 0 |
| Table 96 — G/L Budget Entry | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 3 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 3 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 410.Update | MODIFIED_STANDARD | Codeunit 410.UpdateOne | CHANGED |
| Codeunit 410.UpdateAll | MODIFIED_STANDARD | Codeunit 410.UpdateOne | CHANGED |
| Codeunit 410.UpdateAnalysisViewEntry | MODIFIED_STANDARD | Codeunit 410.FlushAnalysisViewEntry | CHANGED |
| Codeunit 410.UpdateAnalysisViewEntryGL | ADDED | Codeunit 410.CalculatePeriodStart | MODIFIED_STANDARD |
| Codeunit 410.UpdateAnalysisViewEntryGL | ADDED | Codeunit 410.FlushAnalysisViewEntry | CHANGED |
| Codeunit 410.UpdateEntries | MODIFIED_STANDARD | Codeunit 410.FlushAnalysisViewEntry | CHANGED |
| Codeunit 410.UpdateEntries | MODIFIED_STANDARD | Codeunit 410.UpdateEntriesForGLAccount | CHANGED |
| Codeunit 410.UpdateEntriesForGLAccount | CHANGED | Codeunit 410.DimSetIDInFilter | MODIFIED_STANDARD |
| Codeunit 410.UpdateEntriesForGLAccount | CHANGED | Codeunit 410.UpdateAnalysisViewEntryGL | ADDED |
| Codeunit 410.UpdateEntriesForGLAccount | CHANGED | Codeunit 410.UpdateWindowCounter | MODIFIED_STANDARD |
| Codeunit 410.UpdateEntriesForGLAccountDetailed | CHANGED | Codeunit 410.DimSetIDInFilter | MODIFIED_STANDARD |
| Codeunit 410.UpdateEntriesForGLAccountDetailed | CHANGED | Codeunit 410.GetDimVal | MODIFIED_STANDARD |
| Codeunit 410.UpdateEntriesForGLAccountDetailed | CHANGED | Codeunit 410.UpdateAnalysisViewEntryGL | ADDED |
| Codeunit 410.UpdateEntriesForGLAccountDetailed | CHANGED | Codeunit 410.UpdateWindowCounter | MODIFIED_STANDARD |
| Codeunit 410.UpdateOne | CHANGED | Codeunit 410.InitWindow | MODIFIED_STANDARD |
| Codeunit 410.UpdateOne | CHANGED | Codeunit 410.UpdateBudgetEntries | MODIFIED_STANDARD |
| Codeunit 410.UpdateOne | CHANGED | Codeunit 410.UpdateEntries | MODIFIED_STANDARD |
| Codeunit 410.UpdateOne | CHANGED | Codeunit 410.UpdateWindowHeader | MODIFIED_STANDARD |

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

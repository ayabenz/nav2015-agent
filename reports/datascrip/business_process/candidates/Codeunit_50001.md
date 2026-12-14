# NAV Business Process: Codeunit 50001

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50001`
- Maximum call depth: `5`
- Procedures discovered: `23`
- CALL edges: `32`
- Procedures with condition analysis: `23`
- Table metadata loaded: `14`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 23 |
| Call edges | 32 |
| Tables referenced | 12 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 3 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 7 |
| Table usage READ | 51 |
| Table usage VAR | 20 |
| Table usage WRITE | 12 |
| Source effect commit | 3 |
| Source effect exit | 15 |
| Source effect record_filter | 33 |
| Source effect record_lookup | 6 |
| Source effect record_validation | 1 |
| Source effect record_write | 19 |

## 3. Procedure call paths

### Codeunit 50001.CalculatePeriodStart

- Depth: 0
- Call path: Codeunit 50001.CalculatePeriodStart
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (PostingDate = CLOSINGDATE(PostingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:485` — `EXIT(PostingDate);`
- **record_filter** — CASE (DateCompression) = AnalysisView."Date Compression"::Period → IF (PostingDate <> PrevPostingDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:500` — `AccountingPeriod.SETRANGE("Starting Date",0D,PostingDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:509` — `EXIT(PostingDate);`

---

### Codeunit 50001.DimSetIDInFilter

- Depth: 0
- Call path: Codeunit 50001.DimSetIDInFilter
- Object origin: CUSTOM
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
  - Evidence: `Codeunit50001.txt:678` — `TempDimEntryBuffer.DELETEALL;`
- **record_filter** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:680` — `AnalysisViewFilter.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_lookup** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:681` — `FiltersExist := NOT AnalysisViewFilter.ISEMPTY;`
- **exit** — IF (NOT FiltersExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:684` — `EXIT(TRUE);`
- **exit** — IF (TempDimEntryBuffer.GET(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:687` — `EXIT(TempDimEntryBuffer."Dimension Entry No." <> 0);`
- **record_lookup** — IF (AnalysisViewFilter.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:691-694` — `REPEAT
          IF DimSetEntry.GET(DimSetID,AnalysisViewFilter."Dimension Code") THEN
            InFilters :=
              InFilters AND IsValueIncludedInFilter(DimSetEntry."Dimension Value Code",AnalysisViewFilter."Dimension Value Filter")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:704` — `TempDimEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:705` — `EXIT(InFilters);`

---

### Codeunit 50001.FlushAnalysisViewBudgetEntry

- Depth: 0
- Call path: Codeunit 50001.FlushAnalysisViewBudgetEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 366 | INSERT | 1 |
| Table 366 | MODIFY | 1 |
| Table 366 | READ | 1 |
| Table 366 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT AnalysisViewBudgetEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:570` — `AnalysisViewBudgetEntry.FIND;`
- **record_write** — IF (NOT AnalysisViewBudgetEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:573` — `AnalysisViewBudgetEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:576` — `TempAnalysisViewBudgetEntry.DELETEALL;`

---

### Codeunit 50001.FlushAnalysisViewEntry

- Depth: 0
- Call path: Codeunit 50001.FlushAnalysisViewEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | INSERT | 1 |
| Table 365 | MODIFY | 1 |
| Table 365 | READ | 1 |
| Table 365 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT AnalysisViewEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:521` — `AnalysisViewEntry.FIND;`
- **record_write** — IF (NOT AnalysisViewEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:552` — `AnalysisViewEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:555` — `TempAnalysisViewEntry.DELETEALL;`

---

### Codeunit 50001.GetDimVal

- Depth: 0
- Call path: Codeunit 50001.GetDimVal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (TempDimSetEntry.GET(DimSetID,DimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:585` — `EXIT(TempDimSetEntry."Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:593` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:594` — `EXIT(TempDimSetEntry."Dimension Value Code");`

---

### Codeunit 50001.InitLastEntryNo

- Depth: 0
- Call path: Codeunit 50001.InitLastEntryNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:114` — `GLEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:115` — `GLBudgetEntry.RESET;`
- **exit** — IF (LastEntryNoIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:117` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:119` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:124` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:130` — `COMMIT;`

---

### Codeunit 50001.InitWindow

- Depth: 0
- Call path: Codeunit 50001.InitWindow
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50001.isEliminatedCust

- Depth: 0
- Call path: Codeunit 50001.isEliminatedCust
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50058 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:809` — `lRec_SetupEliminated.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:810` — `lRec_SetupEliminated.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:811` — `lRec_SetupEliminated.SETRANGE("Eliminated Type",lRec_SetupEliminated."Eliminated Type"::Customer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:812` — `lRec_SetupEliminated.SETRANGE("Eliminated No.",pVar_SourceNo);`
- **exit** — IF (NOT lRec_SetupEliminated.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:814` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:816` — `EXIT(FALSE);`

---

### Codeunit 50001.IsValueIncludedInFilter

- Depth: 0
- Call path: Codeunit 50001.IsValueIncludedInFilter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:669` — `EXIT(FINDFIRST);`

---

### Codeunit 50001.SetLastBudgetEntryNo

- Depth: 0
- Call path: Codeunit 50001.SetLastBudgetEntryNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | MODIFY | 1 |
| Table 363 | READ | 4 |
| Table 363 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:650` — `AnalysisView.SETRANGE("Last Budget Entry No.",NewLastBudgetEntryNo + 1,2147483647);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:651` — `AnalysisView.SETRANGE("Include Budgets",TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:656` — `AnalysisView2.MODIFY;`

---

### Codeunit 50001.Update

- Depth: 0
- Call path: Codeunit 50001.Update
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:161` — `NewAnalysisView.FIND;`

---

### Codeunit 50001.UpdateAll

- Depth: 0
- Call path: Codeunit 50001.UpdateAll
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:138` — `AnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:140` — `AnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (AnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:143` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:148` — `AnalysisView2.SETFILTER("Last Entry No.",'<%1',LastGLEntryNo);`

---

### Codeunit 50001.UpdateAnalysisViewBudgetEntry

- Depth: 0
- Call path: Codeunit 50001.UpdateAnalysisViewBudgetEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempAnalysisViewBudgetEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:470` — `TempAnalysisViewBudgetEntry.MODIFY;`
- **record_write** — IF (TempAnalysisViewBudgetEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:473` — `TempAnalysisViewBudgetEntry.INSERT;`

---

### Codeunit 50001.UpdateAnalysisViewEntry

- Depth: 0
- Call path: Codeunit 50001.UpdateAnalysisViewEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempAnalysisViewEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:433` — `TempAnalysisViewEntry.MODIFY;`
- **record_write** — IF (TempAnalysisViewEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:441` — `TempAnalysisViewEntry.INSERT;`

---

### Codeunit 50001.UpdateAnalysisViewEntryGL

- Depth: 0
- Call path: Codeunit 50001.UpdateAnalysisViewEntryGL
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempAnalysisViewEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:763` — `TempAnalysisViewEntry.MODIFY;`
- **record_write** — IF (TempAnalysisViewEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:795` — `TempAnalysisViewEntry.INSERT;`

---

### Codeunit 50001.UpdateBudgetEntries

- Depth: 0
- Call path: Codeunit 50001.UpdateBudgetEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 366 | DELETEALL | 1 |
| Table 366 | READ | 2 |
| Table 96 | READ | 4 |
| Table 366 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:374` — `AnalysisViewBudgetEntry.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:375` — `AnalysisViewBudgetEntry.SETFILTER("Entry No.",'>%1',DeleteFromEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:376` — `AnalysisViewBudgetEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:377` — `AnalysisViewBudgetEntry.RESET;`
- **record_filter** — IF (AnalysisView."Account Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:380` — `GLBudgetEntry.SETFILTER("G/L Account No.",AnalysisView."Account Filter");`
- **record_filter** — IF (AnalysisView."Business Unit Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:382` — `GLBudgetEntry.SETFILTER("Business Unit Code",AnalysisView."Business Unit Filter");`
- **exit** — IF (NOT GLBudgetEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:384` — `EXIT;`

---

### Codeunit 50001.UpdateEntries

- Depth: 0
- Call path: Codeunit 50001.UpdateEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:236` — `GLSetup.GET;`

---

### Codeunit 50001.UpdateEntriesForCFAccount

- Depth: 0
- Call path: Codeunit 50001.UpdateEntriesForCFAccount
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | DELETEALL | 1 |
| Table 364 | READ | 2 |
| Table 365 | READ | 1 |
| Table 847 | READ | 6 |
| Table 365 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:330` — `AnalysisViewEntry.SETRANGE("Analysis View Code",AnalysisView.Code);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:331` — `AnalysisViewEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:332` — `AnalysisViewEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:334` — `CFForecastEntry.SETFILTER("Cash Flow Account No.",'<>%1','');`
- **record_filter** — IF (AnalysisView."Account Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:337` — `CFForecastEntry.SETFILTER("Cash Flow Account No.",AnalysisView."Account Filter");`
- **record_filter** — IF (GLSetup."Global Dimension 1 Code" <> '') THEN → IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) THEN → IF (AnalysisViewFilter."Dimension Value Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:342` — `CFForecastEntry.SETFILTER("Global Dimension 1 Code",AnalysisViewFilter."Dimension Value Filter");`
- **record_filter** — IF (GLSetup."Global Dimension 2 Code" <> '') THEN → IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) THEN → IF (AnalysisViewFilter."Dimension Value Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:346` — `CFForecastEntry.SETFILTER("Global Dimension 2 Code",AnalysisViewFilter."Dimension Value Filter");`
- **exit** — IF (NOT CFForecastEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:349` — `EXIT;`

---

### Codeunit 50001.UpdateEntriesForGLAccount

- Depth: 0
- Call path: Codeunit 50001.UpdateEntriesForGLAccount
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:253` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:256` — `AnalysisViewGLQry.SETRANGE(AnalysisViewCode,AnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:257` — `AnalysisViewGLQry.SETRANGE(EntryNo,AnalysisView."Last Entry No." + 1,LastGLEntryNo);`
- **record_filter** — IF (AnalysisView."Account Filter" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:259` — `AnalysisViewGLQry.SETFILTER(GLAccNo,'>%1','')`
- **record_filter** — IF (AnalysisView."Account Filter" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:261` — `AnalysisViewGLQry.SETFILTER(GLAccNo,AnalysisView."Account Filter");`
- **record_filter** — IF (AnalysisView."Business Unit Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:263` — `AnalysisViewGLQry.SETFILTER(BusinessUnitCode,AnalysisView."Business Unit Filter");`
- **record_filter** — IF ((AnalysisView."Starting Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:266` — `GLEntry.SETFILTER("Posting Date",'%1..',AnalysisView."Starting Date");`

---

### Codeunit 50001.UpdateEntriesForGLAccountDetailed

- Depth: 0
- Call path: Codeunit 50001.UpdateEntriesForGLAccountDetailed
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50001.UpdateOne

- Depth: 0
- Call path: Codeunit 50001.UpdateOne
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | MODIFY | 3 |
| Table 96 | READ | 1 |
| Table 363 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:170` — `AnalysisView.TESTFIELD(Blocked,FALSE);`
- **record_write** — IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") THEN → IF (Which IN [Which::"Ledger Entries",Which::Both]) THEN → IF (LastGLEntryNo > AnalysisView."Last Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:195` — `AnalysisView.MODIFY;`
- **record_filter** — IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:199` — `CFForecastEntry.RESET;`
- **record_write** — IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:206` — `AnalysisView.MODIFY;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:215` — `GLBudgetEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:216` — `GLBudgetEntry.SETRANGE("Entry No.",AnalysisView."Last Budget Entry No." + 1,LastBudgetEntryNo);`
- **record_write** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50001.txt:221` — `AnalysisView.MODIFY;`

---

### Codeunit 50001.UpdateWindowCounter

- Depth: 0
- Call path: Codeunit 50001.UpdateWindowCounter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50001.UpdateWindowHeader

- Depth: 0
- Call path: Codeunit 50001.UpdateWindowHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 50001.CalculatePeriodStart

IF condition: PostingDate = CLOSINGDATE(PostingDate)
- Source: Codeunit50001.txt:484
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DateCompression
- Source: Codeunit50001.txt:487
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate <> PrevPostingDate
- Source: Codeunit50001.txt:498
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = CLOSINGDATE(PostingDate)) = False -> CASE DateCompression IN (AnalysisView."Date Compression"::Period)
    - Unresolved incoming values: PostingDate, PrevPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.FINDLAST
- Source: Codeunit50001.txt:501
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = CLOSINGDATE(PostingDate)) = False -> CASE DateCompression IN (AnalysisView."Date Compression"::Period) -> IF (PostingDate <> PrevPostingDate) = True
    - Unresolved incoming values: AccountingPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.DimSetIDInFilter

IF condition: NOT FilterIsInitialized
- Source: Codeunit50001.txt:677
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilterIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FiltersExist
- Source: Codeunit50001.txt:683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True
    - FiltersExist := NOT AnalysisViewFilter.ISEMPTY (source line 681)
      - Upstream AnalysisViewFilter.ISEMPTY has no tracked assignment on this path
  - Incoming path 2: IF (NOT FilterIsInitialized) = False
    - Unresolved incoming values: FiltersExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimEntryBuffer.GET(DimSetID)
- Source: Codeunit50001.txt:686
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
- Source: Codeunit50001.txt:690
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
- Source: Codeunit50001.txt:700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (AnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.FlushAnalysisViewBudgetEntry

IF condition: TempAnalysisViewBudgetEntry.FINDSET
- Source: Codeunit50001.txt:565
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AnalysisViewBudgetEntry.INSERT
- Source: Codeunit50001.txt:569
- Table field references:
  - AnalysisViewBudgetEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempAnalysisViewBudgetEntry.FINDSET) = True
    - Unresolved incoming values: AnalysisViewBudgetEntry.INSERT
  - Incoming path 2: IF (TempAnalysisViewBudgetEntry.FINDSET) = False
    - Unresolved incoming values: AnalysisViewBudgetEntry.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.FlushAnalysisViewEntry

IF condition: TempAnalysisViewEntry.FINDSET
- Source: Codeunit50001.txt:516
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempAnalysisViewEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AnalysisViewEntry.INSERT
- Source: Codeunit50001.txt:520
- Table field references:
  - AnalysisViewEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempAnalysisViewEntry.FINDSET) = True
    - Unresolved incoming values: AnalysisViewEntry.INSERT
  - Incoming path 2: IF (TempAnalysisViewEntry.FINDSET) = False
    - Unresolved incoming values: AnalysisViewEntry.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.GetDimVal

IF condition: TempDimSetEntry.GET(DimSetID,DimCode)
- Source: Codeunit50001.txt:584
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,DimCode)
- Source: Codeunit50001.txt:586
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDimSetEntry.GET(DimSetID,DimCode)) = True
    - Unresolved incoming values: DimSetID, DimCode
  - Incoming path 2: IF (TempDimSetEntry.GET(DimSetID,DimCode)) = False
    - Unresolved incoming values: DimSetID, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.InitLastEntryNo

IF condition: LastEntryNoIsInitialized
- Source: Codeunit50001.txt:116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastEntryNoIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit50001.txt:122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit50001.txt:128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = False
    - Unresolved incoming values: FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.isEliminatedCust

IF condition: NOT lRec_SetupEliminated.ISEMPTY
- Source: Codeunit50001.txt:813
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_SetupEliminated.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.SetLastBudgetEntryNo

IF condition: AnalysisView.FINDSET(TRUE,TRUE)
- Source: Codeunit50001.txt:652
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateAll

IF condition: DirectlyFromPosting
- Source: Codeunit50001.txt:139
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.ISEMPTY
- Source: Codeunit50001.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: AnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: Codeunit50001.txt:147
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
- Source: Codeunit50001.txt:151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateAnalysisViewBudgetEntry

IF condition: GLBudgetEntry.Date < AnalysisView."Starting Date"
- Source: Codeunit50001.txt:454
- Table field references:
  - GLBudgetEntry -> Table 96 (G/L Budget Entry).Date [Field 4, Date]
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLBudgetEntry.Date, AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date"
- Source: Codeunit50001.txt:459
- Table field references:
  - TempAnalysisViewBudgetEntry -> Table 366 (Analysis View Budget Entry).Posting Date [Field 9, Date]
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False
    - TempAnalysisViewBudgetEntry."Posting Date" := CalculatePeriodStart(GLBudgetEntry.Date,AnalysisView."Date Compression") (source line 457)
      - Upstream GLBudgetEntry.Date has no tracked assignment on this path
      - Upstream AnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAnalysisViewBudgetEntry.FIND
- Source: Codeunit50001.txt:468
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = True
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FIND
  - Incoming path 2: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = True
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FIND
  - Incoming path 3: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = False
    - Unresolved incoming values: TempAnalysisViewBudgetEntry.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfEntries >= 10000
- Source: Codeunit50001.txt:476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = True -> IF (TempAnalysisViewBudgetEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = True -> IF (TempAnalysisViewBudgetEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (GLBudgetEntry.Date < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry."Posting Date" < AnalysisView."Starting Date") = False -> IF (TempAnalysisViewBudgetEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateAnalysisViewEntry

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: Codeunit50001.txt:403
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate, AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: Codeunit50001.txt:405
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: Codeunit50001.txt:409
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = False
    - PostingDate := CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") (source line 408)
      - Depends on PostingDate assigned CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") at line 408
      - Upstream AnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: Codeunit50001.txt:411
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
- Source: Codeunit50001.txt:426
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
- Source: Codeunit50001.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False -> IF (TempAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateAnalysisViewEntryGL

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: Codeunit50001.txt:712
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate, AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: Codeunit50001.txt:714
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate < AnalysisView."Starting Date"
- Source: Codeunit50001.txt:718
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = False
    - PostingDate := CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") (source line 717)
      - Depends on PostingDate assigned CalculatePeriodStart(PostingDate,AnalysisView."Date Compression") at line 717
      - Upstream AnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: AnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None
- Source: Codeunit50001.txt:720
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
- Source: Codeunit50001.txt:738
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
- Source: Codeunit50001.txt:747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - IsEliminated := isEliminatedCust(SourceNo) (source line 724)
      - Upstream SourceNo has no tracked assignment on this path
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False -> IF (TempAnalysisViewEntry.FIND) = True
    - IsEliminated := isEliminatedCust(SourceNo) (source line 724)
      - Upstream SourceNo has no tracked assignment on this path
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True
    - IsEliminated := isEliminatedCust(SourceNo) (source line 724)
      - Upstream SourceNo has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SubGroupType
- Source: Codeunit50001.txt:772
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsEliminated
- Source: Codeunit50001.txt:779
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
- Source: Codeunit50001.txt:798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True -> IF (IsEliminated) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = False -> IF (TempAnalysisViewEntry.FIND) = True -> IF (IsEliminated) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (PostingDate < AnalysisView."Starting Date") = False -> IF (PostingDate < AnalysisView."Starting Date") = True -> IF (AnalysisView."Date Compression" <> AnalysisView."Date Compression"::None) = True -> IF (TempAnalysisViewEntry.FIND) = True -> IF (IsEliminated) = True
    - Unresolved incoming values: NoOfEntries
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateBudgetEntries

IF condition: AnalysisView."Account Filter" <> ''
- Source: Codeunit50001.txt:379
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Business Unit Filter" <> ''
- Source: Codeunit50001.txt:381
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Business Unit Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLBudgetEntry.FINDSET(TRUE)
- Source: Codeunit50001.txt:383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateEntries

IF condition: AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account"
- Source: Codeunit50001.txt:238
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Source [Field 3, Option]
- Option member: Account Source::G/L Account - resolved; allowed values: G/L Account, Cash Flow Accoun
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Source"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateEntriesForCFAccount

IF condition: AnalysisView."Account Filter" <> ''
- Source: Codeunit50001.txt:336
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Global Dimension 1 Code" <> ''
- Source: Codeunit50001.txt:339
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 1 Code [Field 79, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")
- Source: Codeunit50001.txt:340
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
- Source: Codeunit50001.txt:341
- Table field references:
  - AnalysisViewFilter -> Table 364 (Analysis View Filter).Dimension Value Filter [Field 3, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True
    - Unresolved incoming values: AnalysisViewFilter."Dimension Value Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Global Dimension 2 Code" <> ''
- Source: Codeunit50001.txt:343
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
- Source: Codeunit50001.txt:344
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
- Source: Codeunit50001.txt:345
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
- Source: Codeunit50001.txt:348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
  - Incoming path 2: IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
  - Incoming path 3: IF (GLSetup."Global Dimension 1 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 1 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = False -> IF (GLSetup."Global Dimension 2 Code" <> '') = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,GLSetup."Global Dimension 2 Code")) = True -> IF (AnalysisViewFilter."Dimension Value Filter" <> '') = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateEntriesForGLAccount

IF condition: AnalysisView."Date Compression" = AnalysisView."Date Compression"::None
- Source: Codeunit50001.txt:251
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Account Filter" = ''
- Source: Codeunit50001.txt:258
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: AnalysisView."Account Filter"
  - Incoming path 2: IF (AnalysisView."Date Compression" = AnalysisView."Date Compression"::None) = False
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Business Unit Filter" <> ''
- Source: Codeunit50001.txt:262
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
- Source: Codeunit50001.txt:265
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

### Codeunit 50001.UpdateEntriesForGLAccountDetailed

IF condition: AnalysisView."Account Filter" <> ''
- Source: Codeunit50001.txt:303
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Account Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Business Unit Filter" <> ''
- Source: Codeunit50001.txt:305
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Business Unit Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False
    - Unresolved incoming values: AnalysisView."Business Unit Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit50001.txt:308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (AnalysisView."Account Filter" <> '') = False -> IF (AnalysisView."Business Unit Filter" <> '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (AnalysisView."Account Filter" <> '') = True -> IF (AnalysisView."Business Unit Filter" <> '') = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateOne

CASE condition: TRUE
- Source: Codeunit50001.txt:173
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account"
- Source: Codeunit50001.txt:186
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Source [Field 3, Option]
- Option member: Account Source::G/L Account - resolved; allowed values: G/L Account, Cash Flow Accoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP'))
    - Unresolved incoming values: AnalysisView."Account Source"
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP'))
    - Unresolved incoming values: AnalysisView."Account Source"
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP'))
    - Unresolved incoming values: AnalysisView."Account Source"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Which IN [Which::"Ledger Entries",Which::Both]
- Source: Codeunit50001.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastGLEntryNo > AnalysisView."Last Entry No."
- Source: Codeunit50001.txt:188
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Last Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets"
- Source: Codeunit50001.txt:209
- Table field references:
  - NewAnalysisView -> Table 363 (Analysis View).Include Budgets [Field 17, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastBudgetEntryNo > AnalysisView."Last Budget Entry No."
- Source: Codeunit50001.txt:212
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Last Budget Entry No. [Field 5, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50001.UpdateWindowCounter

IF condition: (WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)
- Source: Codeunit50001.txt:613
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WinTime2 := TIME (source line 612)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: WinTime1, EntryNo, WinLastEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinLastEntryNo <> 0
- Source: Codeunit50001.txt:614
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True
    - Unresolved incoming values: WinLastEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinTime2 <> WinTime1
- Source: Codeunit50001.txt:618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True
    - Unresolved incoming values: WinTime2, WinTime1
  - Incoming path 2: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = False
    - WinTime2 := TIME (source line 612)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: WinTime1
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinTime2 <> WinTime0
- Source: Codeunit50001.txt:620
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
| Table 352 — Default Dimension | DELETEALL | 1 | 1 |
| Table 365 — Analysis View Entry | DELETEALL | 1 | 1 |
| Table 366 — Analysis View Budget Entry | DELETEALL | 1 | 1 |
| Table 365 — Analysis View Entry | INSERT | 1 | 1 |
| Table 366 — Analysis View Budget Entry | INSERT | 1 | 1 |
| Table 363 — Analysis View | MODIFY | 4 | 1 |
| Table 365 — Analysis View Entry | MODIFY | 1 | 1 |
| Table 366 — Analysis View Budget Entry | MODIFY | 1 | 1 |
| Table 98 — General Ledger Setup | MODIFY | 1 | 1 |
| Table 17 — G/L Entry | READ | 1 | 1 |
| Table 352 — Default Dimension | READ | 3 | 1 |
| Table 363 — Analysis View | READ | 14 | 1 |
| Table 364 — Analysis View Filter | READ | 6 | 1 |
| Table 365 — Analysis View Entry | READ | 2 | 1 |
| Table 366 — Analysis View Budget Entry | READ | 3 | 1 |
| Table 480 — Dimension Set Entry | READ | 2 | 1 |
| Table 50 — Accounting Period | READ | 2 | 1 |
| Table 50058 — Eliminated Setup Analys. View | READ | 4 | 1 |
| Table 847 — Cash Flow Forecast Entry | READ | 6 | 1 |
| Table 96 — G/L Budget Entry | READ | 5 | 1 |
| Table 98 — General Ledger Setup | READ | 3 | 1 |
| Table 17 — G/L Entry | VAR | 2 | 1 |
| Table 352 — Default Dimension | VAR | 1 | 1 |
| Table 363 — Analysis View | VAR | 7 | 1 |
| Table 364 — Analysis View Filter | VAR | 1 | 1 |
| Table 365 — Analysis View Entry | VAR | 1 | 1 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 1 |
| Table 480 — Dimension Set Entry | VAR | 1 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 1 |
| Table 50058 — Eliminated Setup Analys. View | VAR | 1 | 1 |
| Table 847 — Cash Flow Forecast Entry | VAR | 1 | 1 |
| Table 96 — G/L Budget Entry | VAR | 1 | 1 |
| Table 98 — General Ledger Setup | VAR | 2 | 1 |
| Table 352 — Default Dimension | WRITE | 1 | 1 |
| Table 363 — Analysis View | WRITE | 4 | 1 |
| Table 365 — Analysis View Entry | WRITE | 3 | 1 |
| Table 366 — Analysis View Budget Entry | WRITE | 3 | 1 |
| Table 98 — General Ledger Setup | WRITE | 1 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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

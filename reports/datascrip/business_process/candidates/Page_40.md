# NAV Business Process: Page 40

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 40`
- Maximum call depth: `2`
- Procedures discovered: `46`
- CALL edges: `48`
- Procedures with condition analysis: `46`
- Table metadata loaded: `94`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 46 |
| Call edges | 48 |
| Tables referenced | 93 |
| Unresolved call targets | 0 |
| Table usage READ | 932 |
| Table usage REF | 168 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 2 |
| Table usage VAR | 546 |
| Table usage WRITE | 37 |
| Source effect commit | 3 |
| Source effect error | 2 |
| Source effect exit | 27 |
| Source effect message | 1 |
| Source effect object_run | 3 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 72 |
| Source effect record_lookup | 6 |
| Source effect record_validation | 6 |
| Source effect record_write | 13 |

## 3. Procedure call paths

### Page 40.CurrentJnlBatchNameOnAfterVali

- Depth: 0
- Call path: Page 40.CurrentJnlBatchNameOnAfterVali
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 40.GetSaldoItemTracking

- Depth: 0
- Call path: Page 40.GetSaldoItemTracking
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 5 |
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061862` — `tES.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061863` — `tES.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061866` — `tILE.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061867` — `tILE.SETRANGE("Item No.", ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061868` — `tILE.SETRANGE("Location Code", LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061869` — `tILE.SETRANGE(Open, TRUE);`
- **record_filter** — IF (tILE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061871-3061872` — `REPEAT
        tES.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061873` — `tES.SETRANGE("Lot No.", tILE."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061874` — `tES.SETRANGE("Expiration Date", tILE."Expiration Date");`
- **record_write** — IF (tES.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061878` — `tES.MODIFY;`
- **record_write** — IF (tES.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061888` — `tES.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061892` — `tES.RESET;`
- **record_filter** — IF (tES.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061894-3061895` — `REPEAT
        tRE.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061896` — `tRE.SETRANGE(Positive, FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061897` — `tRE.SETRANGE("Item No.", ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061898` — `tRE.SETRANGE("Location Code", LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061899` — `tRE.SETRANGE("Lot No.", tES."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061900` — `tRE.SETRANGE("Expiration Date", tES."Expiration Date");`
- **record_write** — IF (tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061907` — `tES.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061911` — `tES.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061912` — `tES.SETFILTER("Total Quantity", '<=0');`
- **record_write** — IF (tES.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061914` — `tES.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061916` — `tES.RESET;`

---

### Page 40.InsertItemTrackingLine

- Depth: 0
- Call path: Page 40.InsertItemTrackingLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 25

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 13 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061714` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061715` — `tempRE.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061716` — `tempRE.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061720` — `tempRE.RESET;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061728` — `tRE.RESET;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061729` — `tRE.SETRANGE("Source Type", 83);`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061730` — `tRE.SETRANGE("Source Subtype", tRE."Source Subtype"::"3");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061731` — `tRE.SETRANGE("Source ID", "Journal Template Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061732` — `tRE.SETRANGE("Source Batch Name", "Journal Batch Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061733` — `tRE.SETRANGE("Source Ref. No.", "Line No.");`
- **record_validation** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061758` — `tempRE.VALIDATE("Quantity (Base)", -tQtyDigunakan);`
- **record_write** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061780` — `tempRE.INSERT;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061788` — `tRE.RESET;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061789` — `tRE.SETRANGE("Source Type", 83);`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061790` — `tRE.SETRANGE("Source Subtype", tRE."Source Subtype"::"2");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061791` — `tRE.SETRANGE("Source ID", "Journal Template Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061792` — `tRE.SETRANGE("Source Batch Name", "Journal Batch Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061793` — `tRE.SETRANGE("Source Ref. No.", "Line No.");`
- **record_validation** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061805` — `tempRE.VALIDATE("Quantity (Base)", "Quantity (Base)");`
- **record_write** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061827` — `tempRE.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061832` — `tempRE.RESET;`
- **exit** — IF (NOT tempRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061833` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061838` — `tRE.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061847` — `tRE.INSERT;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3061850` — `MESSAGE('Completed');`

---

### Codeunit 228.PrintItemJnlLine

- Depth: 1
- Call path: Page 40 → Codeunit 228.PrintItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 82 | READ | 1 |
| Table 83 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784263` — `ItemJnlLine.SETRANGE("Journal Template Name",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784264` — `ItemJnlLine.SETRANGE("Journal Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784265` — `ItemJnlTemplate.GET(ItemJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784266` — `ItemJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784267` — `REPORT.RUN(ItemJnlTemplate."Test Report ID",TRUE,FALSE,ItemJnlLine);`

---

### Codeunit 240.CheckName

- Depth: 1
- Call path: Page 40 → Codeunit 240.CheckName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 233 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785910` — `ItemJnlBatch.GET(ItemJnlLine.GETRANGEMAX("Journal Template Name"),CurrentJnlBatchName);`

---

### Codeunit 240.GetItem

- Depth: 1
- Call path: Page 40 → Codeunit 240.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Codeunit 240.LookupName

- Depth: 1
- Call path: Page 40 → Codeunit 240.LookupName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 233 | READ | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785925` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785929` — `ItemJnlBatch.SETRANGE("Journal Template Name",ItemJnlBatch."Journal Template Name");`

---

### Codeunit 240.OpenJnl

- Depth: 1
- Call path: Page 40 → Codeunit 240.OpenJnl
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785825` — `ItemJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 240.SetName

- Depth: 1
- Call path: Page 40.CurrentJnlBatchNameOnAfterVali → Codeunit 240.SetName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785916` — `ItemJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 240.TemplateSelection

- Depth: 1
- Call path: Page 40 → Codeunit 240.TemplateSelection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 82 | READ | 5 |
| Table 83 | READ | 1 |
| Table 82 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785759` — `ItemJnlTemplate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785760` — `ItemJnlTemplate.SETRANGE("Page ID",PageID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785761` — `ItemJnlTemplate.SETRANGE(Recurring,RecurringJnl);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785762` — `ItemJnlTemplate.SETRANGE(Type,PageTemplate);`
- **record_validation** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785769` — `ItemJnlTemplate.VALIDATE(Type,PageTemplate);`
- **record_validation** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785770` — `ItemJnlTemplate.VALIDATE("Page ID");`
- **record_write** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785783` — `ItemJnlTemplate.INSERT;`
- **commit** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785784` — `COMMIT;`
- **record_lookup** — CASE (ItemJnlTemplate.COUNT) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785787` — `ItemJnlTemplate.FINDFIRST;`
- **object_run** — CASE (ItemJnlTemplate.COUNT) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785789` — `JnlSelected := PAGE.RUNMODAL(0,ItemJnlTemplate) = ACTION::LookupOK;`
- **record_filter** — IF (JnlSelected) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785793` — `ItemJnlLine.SETRANGE("Journal Template Name",ItemJnlTemplate.Name);`
- **object_run** — IF (JnlSelected) THEN → IF (OpenFromBatch) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785797` — `PAGE.RUN(ItemJnlTemplate."Page ID",ItemJnlLine);`

---

### Codeunit 353.ByBOM

- Depth: 1
- Call path: Page 40 → Codeunit 353.ByBOM
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791099` — `EXIT(AvailabilityType::BOM);`

---

### Codeunit 353.ByEvent

- Depth: 1
- Call path: Page 40 → Codeunit 353.ByEvent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791079` — `EXIT(AvailabilityType::"Event");`

---

### Codeunit 353.ByLocation

- Depth: 1
- Call path: Page 40 → Codeunit 353.ByLocation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791084` — `EXIT(AvailabilityType::Location);`

---

### Codeunit 353.ByPeriod

- Depth: 1
- Call path: Page 40 → Codeunit 353.ByPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791094` — `EXIT(AvailabilityType::Date);`

---

### Codeunit 353.ByVariant

- Depth: 1
- Call path: Page 40 → Codeunit 353.ByVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791089` — `EXIT(AvailabilityType::Variant);`

---

### Codeunit 353.ShowItemAvailFromItemJnlLine

- Depth: 1
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790832` — `Item.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790833` — `Item.GET("Item No.");`

---

### Codeunit 5804.CalculateAverageCost

- Depth: 1
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AverageQty <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894302` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894304` — `EXIT(TRUE);`

---

### Codeunit 7302.CheckItemJnlLineLocation

- Depth: 1
- Call path: Page 40 → Codeunit 7302.CheckItemJnlLineLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT Location."Directed Put-away and Pick") THEN → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947036-2947038` — `ERROR(Text011,
                  LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
                  WhseItemJnl.CAPTION);`
- **error** — IF ("Entry Type" = "Entry Type"::Transfer) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947056-2947058` — `ERROR(Text012,
              LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
              TransferOrder.CAPTION);`

---

### Codeunit 99000835.DeleteLine

- Depth: 1
- Call path: Page 40 → Codeunit 99000835.DeleteLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006990` — `EXIT;`

---

### Codeunit 99000835.DeleteLineConfirm

- Depth: 1
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006975-3006977` — `WITH ItemJnlLine DO BEGIN
        IF NOT ReservEntryExist(ItemJnlLine) THEN
          EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006984` — `EXIT(DeleteItemTracking);`

---

### Report 7315.SetItemJnlLine

- Depth: 1
- Call path: Page 40 → Report 7315.SetItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 751.GetStdItemJournal

- Depth: 1
- Call path: Page 40 → Report 751.GetStdItemJournal
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1014582` — `EXIT(StdJournalCreated);`

---

### Report 751.Initialise

- Depth: 1
- Call path: Page 40 → Report 751.Initialise
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 752.CreateItemJnlFromStdJnl

- Depth: 1
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 753 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89821` — `StdItemJnlLine.SETRANGE("Journal Template Name",StdItemJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89822` — `StdItemJnlLine.SETRANGE("Standard Journal Code",StdItemJnl.Code);`

---

### Codeunit 240.CheckTemplateName

- Depth: 2
- Call path: Page 40 → Codeunit 240.OpenJnl → Codeunit 240.CheckTemplateName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 233 | READ | 3 |
| Table 233 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785891` — `ItemJnlBatch.SETRANGE("Journal Template Name",CurrentJnlTemplateName);`
- **record_write** — IF (NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT ItemJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785899` — `ItemJnlBatch.INSERT(TRUE);`
- **commit** — IF (NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT ItemJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785900` — `COMMIT;`

---

### Codeunit 353.FilterItem

- Depth: 2
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.FilterItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791071` — `Item.SETRANGE("No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791072` — `Item.SETRANGE("Date Filter",0D,Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791073` — `Item.SETRANGE("Variant Filter",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791074` — `Item.SETRANGE("Location Filter",LocationCode);`

---

### Codeunit 353.ShowItemAvailByBOMLevel

- Depth: 2
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByBOMLevel
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791035` — `Item.SETRANGE("Date Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791038` — `EXIT(ShowBOMLevelAbleToMake(FieldCaption,OldDate,NewDate));`

---

### Codeunit 353.ShowItemAvailByDate

- Depth: 2
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791002` — `Item.SETRANGE("Date Filter");`
- **exit** — IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791011` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailByEvent

- Depth: 2
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) THEN → IF ((NewDate <> 0D) AND (NewDate <> OldDate)) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790977` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailByLoc

- Depth: 2
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByLoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790985` — `Item.SETRANGE("Location Filter");`
- **exit** — IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) THEN → IF (OldLocationCode <> NewLocationCode) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790994` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailVariant

- Depth: 2
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791019` — `Item.SETRANGE("Variant Filter");`
- **exit** — IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) THEN → IF (OldVariant <> NewVariant) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791028` — `EXIT(TRUE);`

---

### Codeunit 5804.CalculateCostAmt

- Depth: 2
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894338` — `EXIT("Cost Amount (Actual)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894341` — `EXIT("Cost Amount (Expected)");`

---

### Codeunit 5804.CalculateCostAmtACY

- Depth: 2
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmtACY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894353` — `EXIT("Cost Amount (Actual) (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894356` — `EXIT("Cost Amount (Expected) (ACY)");`

---

### Codeunit 5804.CalculateQuantity

- Depth: 2
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894326` — `EXIT("Item Ledger Entry Quantity");`

---

### Codeunit 5804.ExcludeOpenOutbndCosts

- Depth: 2
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.ExcludeOpenOutbndCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894365-2894366` — `WITH OpenValueEntry DO BEGIN
        OpenItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894367` — `OpenItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894368` — `OpenItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894369` — `OpenItemLedgEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894370` — `OpenItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894371` — `OpenItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`

---

### Codeunit 5804.GetGLSetup

- Depth: 2
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.GetGLSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894417` — `GLSetup.GET;`

---

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Page 40 → Codeunit 7302.CheckItemJnlLineLocation → Codeunit 7302.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947444` — `Location.GET(LocationCode);`

---

### Codeunit 99000835.ReservEntryExist

- Depth: 2
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000835.ReservEntryExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006754` — `ReservEntry.SETRANGE("Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006755` — `ReservEntry.SETRANGE("Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006757` — `EXIT(NOT ReservEntry.ISEMPTY);`

---

### Codeunit 99000845.DeleteItemTrackingConfirm

- Depth: 2
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000845.DeleteItemTrackingConfirm
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT ItemTrackingExist(CalcReservEntry2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013560` — `EXIT(TRUE);`
- **exit** — IF (CONFIRM(Text011,FALSE,CalcReservEntry2."Item No.",CalcReservEntry2.TextCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013563` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013565` — `EXIT(FALSE);`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 2
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 246 | REF | 2 |
| Table 99000829 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012048` — `CalcReservEntry4.RESET;`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012052` — `CalcReservEntry4.SETRANGE("Reservation Status",CalcReservEntry4."Reservation Status"::Reservation);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012054` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012057` — `CalcReservEntry4.SETFILTER("Reservation Status",'<>%1',CalcReservEntry4."Reservation Status"::Reservation);`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012058` — `CalcReservEntry4.SETFILTER("Item Tracking",'<>%1',CalcReservEntry4."Item Tracking"::None);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012060` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`

---

### Codeunit 99000845.SetItemJnlLine

- Depth: 2
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3010408` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetItemTrackingHandling

- Depth: 2
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemTrackingHandling
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 752.CopyItemJnlFromStdJnl

- Depth: 2
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89852` — `ItemJnlLine.TESTFIELD("Qty. per Unit of Measure");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89856` — `ItemJnlLine.INSERT(TRUE);`

---

### Table 752.Initialize

- Depth: 2
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89806` — `ItemJnlLine.SETRANGE("Journal Template Name",StdItemJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89807` — `ItemJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89809` — `LastItemJnlLine.SETRANGE("Journal Template Name",StdItemJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89810` — `LastItemJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`

---

### Table 752.OpenWindow

- Depth: 2
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.OpenWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 752.UpdateWindow

- Depth: 2
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.UpdateWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 40.GetSaldoItemTracking

IF condition: tILE.FINDFIRST
- Source: AllObjects.txt:3061870
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tILE.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tES.FINDFIRST
- Source: AllObjects.txt:3061875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tILE.FINDFIRST) = True
    - Unresolved incoming values: tES.FINDFIRST
  - Incoming path 2: IF (tILE.FINDFIRST) = False
    - Unresolved incoming values: tES.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tES.FINDFIRST
- Source: AllObjects.txt:3061893
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = True
    - Unresolved incoming values: tES.FINDFIRST
  - Incoming path 2: IF (tILE.FINDFIRST) = False -> IF (tES.FINDFIRST) = True
    - Unresolved incoming values: tES.FINDFIRST
  - Incoming path 3: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = False
    - Unresolved incoming values: tES.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tRE.FINDFIRST
- Source: AllObjects.txt:3061901
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tES.FINDFIRST) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - Incoming path 2: IF (tILE.FINDFIRST) = False -> IF (tES.FINDFIRST) = True -> IF (tES.FINDFIRST) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - Incoming path 3: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = False -> IF (tES.FINDFIRST) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tES.FIND('-')
- Source: AllObjects.txt:3061913
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tRE.FINDFIRST) = True
  - Incoming path 2: IF (tILE.FINDFIRST) = False -> IF (tES.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tRE.FINDFIRST) = True
  - Incoming path 3: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = False -> IF (tES.FINDFIRST) = True -> IF (tRE.FINDFIRST) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 40.InsertItemTrackingLine

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:3061714
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)
- Source: AllObjects.txt:3061727
- Table field references:
  - Rec -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - Rec -> Table 83 (Item Journal Line).Line No. [Field 2, Integer]
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT tRE.FINDFIRST
- Source: AllObjects.txt:3061736
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tESum.FINDFIRST
- Source: AllObjects.txt:3061741
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tESum.FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tESum.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tSisaQty > tESum."Total Quantity")
- Source: AllObjects.txt:3061744
- Table field references:
  - tESum -> Table 338 (Entry Summary).Total Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True
    - tSisaQty := "Quantity (Base)" (source line 3061740)
    - Unresolved incoming values: tESum."Total Quantity"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True
    - tSisaQty := "Quantity (Base)" (source line 3061740)
    - Unresolved incoming values: tESum."Total Quantity"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = False
    - tSisaQty := "Quantity (Base)" (source line 3061740)
    - Unresolved incoming values: tESum."Total Quantity"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)
- Source: AllObjects.txt:3061786
- Table field references:
  - Rec -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - Rec -> Table 83 (Item Journal Line).Line No. [Field 2, Integer]
- Option member: Entry Type::Positive Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = False -> IF ((tSisaQty > tESum."Total Quantity")) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT tRE.FINDFIRST
- Source: AllObjects.txt:3061797
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = False -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT tempRE.FINDFIRST
- Source: AllObjects.txt:3061833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tempRE.FINDFIRST
  - Incoming path 2: IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tempRE.FINDFIRST
  - Incoming path 3: IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = False -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tempRE.FINDFIRST
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tRE.FINDLAST
- Source: AllObjects.txt:3061839
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (NOT tempRE.FINDFIRST) = True
    - Unresolved incoming values: tRE.FINDLAST
  - Incoming path 2: IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (NOT tempRE.FINDFIRST) = True
    - Unresolved incoming values: tRE.FINDLAST
  - Incoming path 3: IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = False -> IF ((tSisaQty > tESum."Total Quantity")) = True -> IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (NOT tempRE.FINDFIRST) = True
    - Unresolved incoming values: tRE.FINDLAST
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.GetItem

IF condition: ItemNo <> OldItemNo
- Source: AllObjects.txt:2785967
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, OldItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: AllObjects.txt:2785969
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> OldItemNo) = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(ItemNo)
- Source: AllObjects.txt:2785970
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> OldItemNo) = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.LookupName

IF condition: PAGE.RUNMODAL(0,ItemJnlBatch) = ACTION::LookupOK
- Source: AllObjects.txt:2785931
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlBatch, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.SetName

IF condition: ItemJnlLine.FIND('-')
- Source: AllObjects.txt:2785918
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.TemplateSelection

CASE condition: ItemJnlTemplate.COUNT
- Source: AllObjects.txt:2785764
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecurringJnl
- Source: AllObjects.txt:2785771
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ItemJnlTemplate.COUNT IN (0)
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlTemplate.Type = ItemJnlTemplate.Type::Item
- Source: AllObjects.txt:2785775
- Table field references:
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False
    - Unresolved incoming values: ItemJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JnlSelected
- Source: AllObjects.txt:2785791
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True
    - Unresolved incoming values: JnlSelected
  - Incoming path 2: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Item) = True
    - Unresolved incoming values: JnlSelected
  - Incoming path 3: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Item) = False
    - Unresolved incoming values: JnlSelected
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OpenFromBatch
- Source: AllObjects.txt:2785795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - Incoming path 2: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Item) = True -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - Incoming path 3: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Item) = False -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailFromItemJnlLine

CASE condition: AvailabilityType
- Source: AllObjects.txt:2790836
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByDate(Item,FIELDCAPTION("Posting Date"),"Posting Date",NewDate)
- Source: AllObjects.txt:2790838
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::Date)
    - Unresolved incoming values: Item, NewDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailVariant(Item,FIELDCAPTION("Variant Code"),"Variant Code",NewVariantCode)
- Source: AllObjects.txt:2790841
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::Variant)
    - Unresolved incoming values: Item, NewVariantCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByLoc(Item,FIELDCAPTION("Location Code"),"Location Code",NewLocationCode)
- Source: AllObjects.txt:2790844
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::Location)
    - Unresolved incoming values: Item, NewLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByEvent(Item,FIELDCAPTION("Posting Date"),"Posting Date",NewDate,FALSE)
- Source: AllObjects.txt:2790847
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::"Event")
    - Unresolved incoming values: Item, NewDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByBOMLevel(Item,FIELDCAPTION("Posting Date"),"Posting Date",NewDate)
- Source: AllObjects.txt:2790850
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::BOM)
    - Unresolved incoming values: Item, NewDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateAverageCost

IF condition: CalledFromAdjustment
- Source: AllObjects.txt:2894284
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <> 0
- Source: AllObjects.txt:2894288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 2894286)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 2894286
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 2894286)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 2894286
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: AllObjects.txt:2894290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 2894289)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 2894289
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 2894289)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 2894289
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)
- Source: AllObjects.txt:2894295
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 2894293)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 2894293
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 2894293)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 2894293
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 2894293)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 2894293
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <= 0
- Source: AllObjects.txt:2894301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckItemJnlLineLocation

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2947033
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2947035
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2947042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Location Code") OR               ("New Location Code" <> xItemJnlLine."New Location Code"))
- Source: AllObjects.txt:2947043
- Table field references:
  - xItemJnlLine -> Table 83 (Item Journal Line).Location Code [Field 9, Code10]
  - xItemJnlLine -> Table 83 (Item Journal Line).New Location Code [Field 50, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: xItemJnlLine."Location Code", xItemJnlLine."New Location Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: xItemJnlLine."Location Code", xItemJnlLine."New Location Code"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: xItemJnlLine."Location Code", xItemJnlLine."New Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2947049
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2947055
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2947051)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2947051)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2947051)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000835.DeleteLine

IF condition: Blocked
- Source: AllObjects.txt:3006989
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteItemTracking
- Source: AllObjects.txt:3006994
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True
    - Unresolved incoming values: DeleteItemTracking
  - Incoming path 2: IF (Blocked) = False
    - Unresolved incoming values: DeleteItemTracking
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000835.DeleteLineConfirm

IF condition: ReservMgt.DeleteItemTrackingConfirm
- Source: AllObjects.txt:3006980
- Table field references:
  - ReservMgt.DeleteItemTrackingConfirm: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservMgt.DeleteItemTrackingConfirm
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 751.GetStdItemJournal

IF condition: StdJournalCreated
- Source: AllObjects.txt:1014579
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdJournalCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 752.CreateItemJnlFromStdJnl

IF condition: StdItemJnlLine.FIND('-')
- Source: AllObjects.txt:89824
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.CheckTemplateName

IF condition: NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)
- Source: AllObjects.txt:2785892
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentJnlTemplateName, CurrentJnlBatchName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlBatch.FINDFIRST
- Source: AllObjects.txt:2785893
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) = True
    - Unresolved incoming values: ItemJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByDate

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2791003
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2791007
- Table field references:
  - ItemAvailByPeriods.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDate <> NewDate
- Source: AllObjects.txt:2791009
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: AllObjects.txt:2791010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByEvent

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2790965
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeForecast
- Source: AllObjects.txt:2790968
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: IncludeForecast
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: IncludeForecast
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForecastName <> ''
- Source: AllObjects.txt:2790970
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByEvent.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2790973
- Table field references:
  - ItemAvailByEvent.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True
    - Unresolved incoming values: ItemAvailByEvent.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True
    - Unresolved incoming values: ItemAvailByEvent.RUNMODAL, ACTION
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False
    - Unresolved incoming values: ItemAvailByEvent.RUNMODAL, ACTION
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewDate <> 0D) AND (NewDate <> OldDate)
- Source: AllObjects.txt:2790975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: AllObjects.txt:2790976
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByLoc

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2790986
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByLoc.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2790990
- Table field references:
  - ItemAvailByLoc.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLocationCode <> NewLocationCode
- Source: AllObjects.txt:2790992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)
- Source: AllObjects.txt:2790993
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailVariant

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2791020
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByVariant.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2791024
- Table field references:
  - ItemAvailByVariant.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVariant <> NewVariant
- Source: AllObjects.txt:2791026
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)
- Source: AllObjects.txt:2791027
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmt

IF condition: Actual
- Source: AllObjects.txt:2894336
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmtACY

IF condition: Actual
- Source: AllObjects.txt:2894351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.ExcludeOpenOutbndCosts

IF condition: OpenItemLedgEntry.FIND('-')
- Source: AllObjects.txt:2894373
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2894376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OpenItemLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (OpenItemLedgEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.GetGLSetup

IF condition: NOT GLSetupRead
- Source: AllObjects.txt:2894416
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2947440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2947443
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteItemTrackingConfirm

IF condition: NOT ItemTrackingExist(CalcReservEntry2)
- Source: AllObjects.txt:3013559
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text011,FALSE,CalcReservEntry2."Item No.",CalcReservEntry2.TextCaption)
- Source: AllObjects.txt:3013562
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - CalcReservEntry2.TextCaption: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemTrackingExist(CalcReservEntry2)) = True
    - Unresolved incoming values: Text011, CalcReservEntry2."Item No.", CalcReservEntry2.TextCaption
  - Incoming path 2: IF (NOT ItemTrackingExist(CalcReservEntry2)) = False
    - Unresolved incoming values: Text011, CalcReservEntry2."Item No.", CalcReservEntry2.TextCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Order Type" = ForReqLine."Ref. Order Type"::Transfer))
- Source: AllObjects.txt:3012034
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Option member: Ref. Order Type::Transfer - resolved; allowed values: [, Purchase, Prod. Order, Transfer, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Ref. Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: AllObjects.txt:3012043
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR            (CalcReservEntry."Source Type" = DATABASE::"Planning Component")
- Source: AllObjects.txt:3012044
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Planning Line Origin [Field 99000915, Option]
- Option member: Planning Line Origin:: - unverified; allowed values: [, Action Message, Planning, Order Planning]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)
- Source: AllObjects.txt:3012049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4.FINDFIRST
- Source: AllObjects.txt:3012050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: AllObjects.txt:3012053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: AllObjects.txt:3012059
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 3: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Planning Component"
- Source: AllObjects.txt:3012063
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 752.CopyItemJnlFromStdJnl

IF condition: LastItemJnlLine."Line No." <> 0
- Source: AllObjects.txt:89836
- Table field references:
  - LastItemJnlLine -> Table 83 (Item Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastItemJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Item No." <> '') AND (ItemJnlLine."Unit Amount" = 0)
- Source: AllObjects.txt:89843
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Unit Amount [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastItemJnlLine."Line No." <> 0) = True
    - Unresolved incoming values: ItemJnlLine."Item No.", ItemJnlLine."Unit Amount"
  - Incoming path 2: IF (LastItemJnlLine."Line No." <> 0) = False
    - Unresolved incoming values: ItemJnlLine."Item No.", ItemJnlLine."Unit Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Output) AND          (ItemJnlLine."Value Entry Type" <> ItemJnlLine."Value Entry Type"::Revaluation)
- Source: AllObjects.txt:89846
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Value Entry Type [Field 5800, Option]
- Option member: Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Value Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastItemJnlLine."Line No." <> 0) = True -> IF ((ItemJnlLine."Item No." <> '') AND (ItemJnlLine."Unit Amount" = 0)) = True
    - Unresolved incoming values: ItemJnlLine."Entry Type", ItemJnlLine."Value Entry Type"
  - Incoming path 2: IF (LastItemJnlLine."Line No." <> 0) = False -> IF ((ItemJnlLine."Item No." <> '') AND (ItemJnlLine."Unit Amount" = 0)) = True
    - Unresolved incoming values: ItemJnlLine."Entry Type", ItemJnlLine."Value Entry Type"
  - Incoming path 3: IF (LastItemJnlLine."Line No." <> 0) = True -> IF ((ItemJnlLine."Item No." <> '') AND (ItemJnlLine."Unit Amount" = 0)) = False
    - Unresolved incoming values: ItemJnlLine."Entry Type", ItemJnlLine."Value Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 752.Initialize

IF condition: LastItemJnlLine.FINDLAST
- Source: AllObjects.txt:89812
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastItemJnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 752.UpdateWindow

IF condition: CURRENTDATETIME - WindowUpdateDateTime >= 300
- Source: AllObjects.txt:89871
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CURRENTDATETIME, WindowUpdateDateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 22 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 10 | 1 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 3 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 13 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 46 | 1 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 33 | 1 |
| Table 337 — Reservation Entry | READ | 215 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 10 | 0 |
| Table 37 — Sales Line | READ | 33 | 0 |
| Table 38 — Purchase Header | READ | 9 | 0 |
| Table 39 — Purchase Line | READ | 29 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 23 | 0 |
| Table 5407 — Prod. Order Component | READ | 26 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 29 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 27 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 24 | 0 |
| Table 6502 — Item Tracking Code | READ | 3 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 41 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 7312 — Warehouse Entry | READ | 34 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 11 | 0 |
| Table 752 — Standard Item Journal | READ | 5 | 0 |
| Table 753 — Standard Item Journal Line | READ | 11 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 21 | 0 |
| Table 83 — Item Journal Line | READ | 45 | 0 |
| Table 900 — Assembly Header | READ | 23 | 0 |
| Table 901 — Assembly Line | READ | 27 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 2 | 0 |
| Table 99000758 — Machine Center | READ | 2 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 14 | 0 |
| Table 99000849 — Action Message Entry | READ | 18 | 0 |
| Table 1003 — Job Planning Line | REF | 8 | 0 |
| Table 210 — Job Journal Line | REF | 3 | 0 |
| Table 246 — Requisition Line | REF | 10 | 0 |
| Table 32 — Item Ledger Entry | REF | 13 | 0 |
| Table 37 — Sales Line | REF | 19 | 0 |
| Table 39 — Purchase Line | REF | 17 | 0 |
| Table 5406 — Prod. Order Line | REF | 15 | 0 |
| Table 5407 — Prod. Order Component | REF | 14 | 0 |
| Table 5741 — Transfer Line | REF | 12 | 0 |
| Table 5902 — Service Line | REF | 10 | 0 |
| Table 83 — Item Journal Line | REF | 17 | 0 |
| Table 900 — Assembly Header | REF | 10 | 0 |
| Table 901 — Assembly Line | REF | 11 | 0 |
| Table 99000829 — Planning Component | REF | 9 | 0 |
| Table 82 — Item Journal Template | RELATION | 1 | 0 |
| Table 27 — Item | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 7 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 9 | 1 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 11 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 9 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 58 | 1 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 13 | 1 |
| Table 336 — Tracking Specification | VAR | 11 | 0 |
| Table 337 — Reservation Entry | VAR | 83 | 1 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 36 — Sales Header | VAR | 8 | 0 |
| Table 37 — Sales Line | VAR | 17 | 0 |
| Table 38 — Purchase Header | VAR | 7 | 0 |
| Table 39 — Purchase Line | VAR | 10 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 10 | 0 |
| Table 5407 — Prod. Order Component | VAR | 11 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 3 | 0 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 9 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 12 | 0 |
| Table 5802 — Value Entry | VAR | 7 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 4 | 0 |
| Table 5902 — Service Line | VAR | 9 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 8 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 10 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 752 — Standard Item Journal | VAR | 8 | 0 |
| Table 753 — Standard Item Journal Line | VAR | 5 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 82 — Item Journal Template | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 55 | 0 |
| Table 900 — Assembly Header | VAR | 12 | 0 |
| Table 901 — Assembly Line | VAR | 10 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 7 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 3 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | WRITE | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 13 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 752 — Standard Item Journal | WRITE | 2 | 0 |
| Table 753 — Standard Item Journal Line | WRITE | 4 | 0 |
| Table 82 — Item Journal Template | WRITE | 1 | 0 |
| Table 83 — Item Journal Line | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 10 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 40.CurrentJnlBatchNameOnAfterVali | MODIFIED_STANDARD | Codeunit 240.SetName | STANDARD_UNCHANGED |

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

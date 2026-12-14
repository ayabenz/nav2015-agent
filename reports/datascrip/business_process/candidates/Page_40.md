# NAV Business Process: Page 40

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 40`
- Maximum call depth: `5`
- Procedures discovered: `156`
- CALL edges: `208`
- Procedures with condition analysis: `156`
- Table metadata loaded: `169`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 156 |
| Call edges | 208 |
| Tables referenced | 166 |
| Unresolved call targets | 0 |
| Table usage DELETE | 31 |
| Table usage DELETEALL | 21 |
| Table usage INSERT | 38 |
| Table usage MODIFY | 45 |
| Table usage MODIFYALL | 2 |
| Table usage READ | 1817 |
| Table usage REF | 352 |
| Table usage RELATION | 131 |
| Table usage RENAME | 1 |
| Table usage SOURCE | 7 |
| Table usage VALIDATE | 37 |
| Table usage VAR | 1120 |
| Table usage WRITE | 138 |
| Source effect commit | 3 |
| Source effect error | 11 |
| Source effect exit | 183 |
| Source effect message | 2 |
| Source effect object_run | 3 |
| Source effect record_calculation | 7 |
| Source effect record_filter | 189 |
| Source effect record_lookup | 48 |
| Source effect record_validation | 32 |
| Source effect record_write | 42 |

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
  - Evidence: `Page40.txt:772` — `tES.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:773` — `tES.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:776` — `tILE.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:777` — `tILE.SETRANGE("Item No.", ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:778` — `tILE.SETRANGE("Location Code", LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:779` — `tILE.SETRANGE(Open, TRUE);`
- **record_filter** — IF (tILE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:781-782` — `REPEAT
        tES.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:783` — `tES.SETRANGE("Lot No.", tILE."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:784` — `tES.SETRANGE("Expiration Date", tILE."Expiration Date");`
- **record_write** — IF (tES.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:788` — `tES.MODIFY;`
- **record_write** — IF (tES.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:798` — `tES.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:802` — `tES.RESET;`
- **record_filter** — IF (tES.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:804-805` — `REPEAT
        tRE.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:806` — `tRE.SETRANGE(Positive, FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:807` — `tRE.SETRANGE("Item No.", ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:808` — `tRE.SETRANGE("Location Code", LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:809` — `tRE.SETRANGE("Lot No.", tES."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:810` — `tRE.SETRANGE("Expiration Date", tES."Expiration Date");`
- **record_write** — IF (tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:817` — `tES.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:821` — `tES.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:822` — `tES.SETFILTER("Total Quantity", '<=0');`
- **record_write** — IF (tES.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:824` — `tES.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:826` — `tES.RESET;`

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
| Table 337 | INSERT | 1 |
| Table 337 | READ | 13 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:624` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:625` — `tempRE.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:626` — `tempRE.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:630` — `tempRE.RESET;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:638` — `tRE.RESET;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:639` — `tRE.SETRANGE("Source Type", 83);`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:640` — `tRE.SETRANGE("Source Subtype", tRE."Source Subtype"::"3");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:641` — `tRE.SETRANGE("Source ID", "Journal Template Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:642` — `tRE.SETRANGE("Source Batch Name", "Journal Batch Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:643` — `tRE.SETRANGE("Source Ref. No.", "Line No.");`
- **record_validation** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:668` — `tempRE.VALIDATE("Quantity (Base)", -tQtyDigunakan);`
- **record_write** — IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:690` — `tempRE.INSERT;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:698` — `tRE.RESET;`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:699` — `tRE.SETRANGE("Source Type", 83);`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:700` — `tRE.SETRANGE("Source Subtype", tRE."Source Subtype"::"2");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:701` — `tRE.SETRANGE("Source ID", "Journal Template Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:702` — `tRE.SETRANGE("Source Batch Name", "Journal Batch Name");`
- **record_filter** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:703` — `tRE.SETRANGE("Source Ref. No.", "Line No.");`
- **record_validation** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:715` — `tempRE.VALIDATE("Quantity (Base)", "Quantity (Base)");`
- **record_write** — IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)) THEN → IF (NOT tRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:737` — `tempRE.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:742` — `tempRE.RESET;`
- **exit** — IF (NOT tempRE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page40.txt:743` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:748` — `tRE.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:757` — `tRE.INSERT;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page40.txt:760` — `MESSAGE('Completed');`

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
  - Evidence: `Codeunit228.txt:123` — `ItemJnlLine.SETRANGE("Journal Template Name",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:124` — `ItemJnlLine.SETRANGE("Journal Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:125` — `ItemJnlTemplate.GET(ItemJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:126` — `ItemJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:127` — `REPORT.RUN(ItemJnlTemplate."Test Report ID",TRUE,FALSE,ItemJnlLine);`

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
  - Evidence: `Codeunit240.txt:191` — `ItemJnlBatch.GET(ItemJnlLine.GETRANGEMAX("Journal Template Name"),CurrentJnlBatchName);`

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
  - Evidence: `Codeunit240.txt:206` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:210` — `ItemJnlBatch.SETRANGE("Journal Template Name",ItemJnlBatch."Journal Template Name");`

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
  - Evidence: `Codeunit240.txt:106` — `ItemJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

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
  - Evidence: `Codeunit240.txt:197` — `ItemJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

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
| Table 82 | INSERT | 1 |
| Table 82 | READ | 5 |
| Table 83 | READ | 1 |
| Table 82 | VALIDATE | 2 |
| Table 82 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:40` — `ItemJnlTemplate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:41` — `ItemJnlTemplate.SETRANGE("Page ID",PageID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:42` — `ItemJnlTemplate.SETRANGE(Recurring,RecurringJnl);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:43` — `ItemJnlTemplate.SETRANGE(Type,PageTemplate);`
- **record_validation** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:50` — `ItemJnlTemplate.VALIDATE(Type,PageTemplate);`
- **record_validation** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:51` — `ItemJnlTemplate.VALIDATE("Page ID");`
- **record_write** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:64` — `ItemJnlTemplate.INSERT;`
- **commit** — CASE (ItemJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:65` — `COMMIT;`
- **record_lookup** — CASE (ItemJnlTemplate.COUNT) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:68` — `ItemJnlTemplate.FINDFIRST;`
- **object_run** — CASE (ItemJnlTemplate.COUNT) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:70` — `JnlSelected := PAGE.RUNMODAL(0,ItemJnlTemplate) = ACTION::LookupOK;`
- **record_filter** — IF (JnlSelected) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:74` — `ItemJnlLine.SETRANGE("Journal Template Name",ItemJnlTemplate.Name);`
- **object_run** — IF (JnlSelected) THEN → IF (OpenFromBatch) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:78` — `PAGE.RUN(ItemJnlTemplate."Page ID",ItemJnlLine);`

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
  - Evidence: `Codeunit353.txt:815` — `EXIT(AvailabilityType::BOM);`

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
  - Evidence: `Codeunit353.txt:795` — `EXIT(AvailabilityType::"Event");`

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
  - Evidence: `Codeunit353.txt:800` — `EXIT(AvailabilityType::Location);`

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
  - Evidence: `Codeunit353.txt:810` — `EXIT(AvailabilityType::Date);`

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
  - Evidence: `Codeunit353.txt:805` — `EXIT(AvailabilityType::Variant);`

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
  - Evidence: `Codeunit353.txt:548` — `Item.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:549` — `Item.GET("Item No.");`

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
  - Evidence: `Codeunit5804.txt:242` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:244` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit7302.txt:620-622` — `ERROR(Text011,
                  LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
                  WhseItemJnl.CAPTION);`
- **error** — IF ("Entry Type" = "Entry Type"::Transfer) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:640-642` — `ERROR(Text012,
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
  - Evidence: `Codeunit99000835.txt:372` — `EXIT;`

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
  - Evidence: `Codeunit99000835.txt:357-359` — `WITH ItemJnlLine DO BEGIN
        IF NOT ReservEntryExist(ItemJnlLine) THEN
          EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:366` — `EXIT(DeleteItemTracking);`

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
  - Evidence: `Report751.txt:170` — `EXIT(StdJournalCreated);`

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
  - Evidence: `Table752.txt:79` — `StdItemJnlLine.SETRANGE("Journal Template Name",StdItemJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table752.txt:80` — `StdItemJnlLine.SETRANGE("Standard Journal Code",StdItemJnl.Code);`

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
| Table 233 | INSERT | 1 |
| Table 233 | READ | 3 |
| Table 233 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:172` — `ItemJnlBatch.SETRANGE("Journal Template Name",CurrentJnlTemplateName);`
- **record_write** — IF (NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT ItemJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:180` — `ItemJnlBatch.INSERT(TRUE);`
- **commit** — IF (NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT ItemJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit240.txt:181` — `COMMIT;`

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
  - Evidence: `Codeunit353.txt:787` — `Item.SETRANGE("No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:788` — `Item.SETRANGE("Date Filter",0D,Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:789` — `Item.SETRANGE("Variant Filter",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:790` — `Item.SETRANGE("Location Filter",LocationCode);`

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
  - Evidence: `Codeunit353.txt:751` — `Item.SETRANGE("Date Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:754` — `EXIT(ShowBOMLevelAbleToMake(FieldCaption,OldDate,NewDate));`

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
  - Evidence: `Codeunit353.txt:718` — `Item.SETRANGE("Date Filter");`
- **exit** — IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:727` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit353.txt:693` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit353.txt:701` — `Item.SETRANGE("Location Filter");`
- **exit** — IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) THEN → IF (OldLocationCode <> NewLocationCode) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:710` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit353.txt:735` — `Item.SETRANGE("Variant Filter");`
- **exit** — IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) THEN → IF (OldVariant <> NewVariant) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:744` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5804.txt:278` — `EXIT("Cost Amount (Actual)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:281` — `EXIT("Cost Amount (Expected)");`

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
  - Evidence: `Codeunit5804.txt:293` — `EXIT("Cost Amount (Actual) (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:296` — `EXIT("Cost Amount (Expected) (ACY)");`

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
  - Evidence: `Codeunit5804.txt:266` — `EXIT("Item Ledger Entry Quantity");`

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
  - Evidence: `Codeunit5804.txt:305-306` — `WITH OpenValueEntry DO BEGIN
        OpenItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:307` — `OpenItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:308` — `OpenItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:309` — `OpenItemLedgEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:310` — `OpenItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:311` — `OpenItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`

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
  - Evidence: `Codeunit5804.txt:357` — `GLSetup.GET;`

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
  - Evidence: `Codeunit7302.txt:1028` — `Location.GET(LocationCode);`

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
  - Evidence: `Codeunit99000835.txt:136` — `ReservEntry.SETRANGE("Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:137` — `ReservEntry.SETRANGE("Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:139` — `EXIT(NOT ReservEntry.ISEMPTY);`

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
  - Evidence: `Codeunit99000845.txt:3382` — `EXIT(TRUE);`
- **exit** — IF (CONFIRM(Text011,FALSE,CalcReservEntry2."Item No.",CalcReservEntry2.TextCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3385` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3387` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit99000845.txt:1870` — `CalcReservEntry4.RESET;`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1874` — `CalcReservEntry4.SETRANGE("Reservation Status",CalcReservEntry4."Reservation Status"::Reservation);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1876` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1879` — `CalcReservEntry4.SETFILTER("Reservation Status",'<>%1',CalcReservEntry4."Reservation Status"::Reservation);`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1880` — `CalcReservEntry4.SETFILTER("Item Tracking",'<>%1',CalcReservEntry4."Item Tracking"::None);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1882` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:230` — `TempTrackingSpecification.DELETEALL;`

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
| Table 83 | INSERT | 1 |
| Table 83 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table752.txt:110` — `ItemJnlLine.TESTFIELD("Qty. per Unit of Measure");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table752.txt:114` — `ItemJnlLine.INSERT(TRUE);`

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
  - Evidence: `Table752.txt:64` — `ItemJnlLine.SETRANGE("Journal Template Name",StdItemJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table752.txt:65` — `ItemJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table752.txt:67` — `LastItemJnlLine.SETRANGE("Journal Template Name",StdItemJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table752.txt:68` — `LastItemJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`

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

### Codeunit 353.ShowBOMLevelAbleToMake

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByBOMLevel → Codeunit 353.ShowBOMLevelAbleToMake
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:781` — `EXIT(TRUE);`

---

### Codeunit 5804.SetFilters

- Depth: 3
- Call path: Page 40 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt → Codeunit 5804.SetFilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000778.DerivePlanningFilter

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000778.DerivePlanningFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 99000829 | READ | 1 |
| Table 246 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),
               FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:875` — `EXIT(FALSE);`
- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) ELSE → IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),
                 FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:899` — `EXIT(FALSE);`

---

### Codeunit 99000830.SignFactor

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000830.SignFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:474` — `EXIT(-1);`

---

### Codeunit 99000831.InitFilterAndSortingLookupFor

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000835.ReservEntryExist → Codeunit 99000831.InitFilterAndSortingLookupFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:448` — `FilterReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:449-452` — `FilterReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — IF (SetFilters) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:454` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation);`

---

### Codeunit 99000835.FilterReservFor

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000835.ReservEntryExist → Codeunit 99000835.FilterReservFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:103` — `FilterReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:104` — `FilterReservEntry.SETRANGE("Source Subtype",ItemJnlLine."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:105` — `FilterReservEntry.SETRANGE("Source ID",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:106` — `FilterReservEntry.SETRANGE("Source Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:107` — `FilterReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:108` — `FilterReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:110` — `FilterReservEntry.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:111` — `FilterReservEntry.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`

---

### Codeunit 99000845.AutoTrack

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2591` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2593` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2597` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2601` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2606` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2614` — `EXIT;`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.CallCalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 99000845.DeleteReservEntries2

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 1 |
| Table 99000849 | DELETE | 1 |
| Table 337 | INSERT | 1 |
| Table 337 | MODIFY | 4 |
| Table 246 | READ | 1 |
| Table 337 | READ | 15 |
| Table 99000849 | READ | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 337 | VALIDATE | 4 |
| Table 337 | WRITE | 6 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1913` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1915` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1921` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1938` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1939` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1948` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1949` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1960` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1964-1965` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1969-1971` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1975` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1976` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1993` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1997` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1998` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2004-2008` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2015` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2016` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2043` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2045` — `CalcReservEntry4.MODIFY;`

---

### Codeunit 99000845.GetItemSetup

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.GetItemSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3044` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3046` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3051` — `MfgSetup.GET;`

---

### Codeunit 99000845.ItemTrackingExist

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000845.DeleteItemTrackingConfirm → Codeunit 99000845.ItemTrackingExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3395` — `ReservEntry2.SETFILTER("Item Tracking",'> %1',ReservEntry2."Item Tracking"::None);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3396` — `EXIT(NOT ReservEntry2.ISEMPTY);`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SetPointerFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2499-2502` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2503` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2504` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2505` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2506` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2507` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2508` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

---

### Codeunit 99000845.SourceQuantity

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Page 157.GetLastDate

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByDate → Page 157.GetLastDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page157.txt:148` — `EXIT(LastDate);`

---

### Page 492.GetLastLocation

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByLoc → Page 492.GetLastLocation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page492.txt:202` — `EXIT(LastLocation);`

---

### Page 5414.GetLastVariant

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailVariant → Page 5414.GetLastVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5414.txt:202` — `EXIT(LastVariant);`

---

### Page 5530.GetSelectedDate

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent → Page 5530.GetSelectedDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5530.txt:505` — `EXIT(SelectedDate);`

---

### Page 5530.SetForecastName

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetForecastName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5530.SetIncludePlan

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetIncludePlan
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5530.SetItem

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5871.InitDate

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByBOMLevel → Page 5871.InitDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5871.InitItem

- Depth: 3
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByBOMLevel → Page 5871.InitItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 233.SetupNewBatch

- Depth: 3
- Call path: Page 40 → Codeunit 240.OpenJnl → Codeunit 240.CheckTemplateName → Table 233.SetupNewBatch
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 82 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table233.txt:105` — `ItemJnlTemplate.GET("Journal Template Name");`

---

### Table 337.TextCaption

- Depth: 3
- Call path: Page 40 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000845.DeleteItemTrackingConfirm → Table 337.TextCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE ("Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:181` — `EXIT(ItemLedgEntry.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:183` — `EXIT(SalesLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:185` — `EXIT(ReqLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:187` — `EXIT(PurchLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Item Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:189` — `EXIT(ItemJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:191` — `EXIT(JobJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:193` — `EXIT(ProdOrderLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:195` — `EXIT(ProdOrderComp.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:197` — `EXIT(AssemblyHeader.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:199` — `EXIT(AssemblyLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:201` — `EXIT(TransLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:203` — `EXIT(ServLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:205` — `EXIT(Text001);`

---

### Table 83.RecalculateUnitAmount

- Depth: 3
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 83.SetUpNewLine

- Depth: 3
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 233 | READ | 1 |
| Table 82 | READ | 1 |
| Table 83 | READ | 3 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1807` — `MfgSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1808` — `ItemJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1809` — `ItemJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1810` — `ItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1811` — `ItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`

---

### Codeunit 396.GetNextNo

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.TryGetNextNo

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 5402.GetQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:24` — `Item.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:26` — `EXIT(1);`
- **record_lookup** — IF ((Item."No." <> ItemUnitOfMeasure."Item No.") OR
         (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:30` — `ItemUnitOfMeasure.GET(Item."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:31` — `ItemUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:32` — `EXIT(ItemUnitOfMeasure."Qty. per Unit of Measure");`

---

### Codeunit 5700.GetLocation

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 5700.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AccLocation <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:168` — `EXIT(AccLocation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:170` — `EXIT(UserLocation);`

---

### Codeunit 5700.GetPurchasesFilter

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 5700.GetPurchasesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:44` — `EXIT(GetPurchasesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 7010.FindItemJnlLinePrice

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 7010.FindItemJnlLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:86` — `Item.GET("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:87` — `PriceInSKU := SKU.GET("Location Code","Item No.","Variant Code");`

---

### Codeunit 99000830.GetLastEntry

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000830.GetLastEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.CloseReservEntry

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 3 |
| Table 337 | MODIFY | 2 |
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 337 | VALIDATE | 1 |
| Table 337 | WRITE | 5 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:156` — `ReservEntry.DELETE;`
- **exit** — IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:158` — `EXIT;`
- **record_lookup** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:164` — `ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:171` — `ReservEntry2.DELETE`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:182` — `ReservEntry2.MODIFY;`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:187` — `ReservEntry2.DELETE(TRUE);`
- **record_validation** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:189` — `ReservEntry2.VALIDATE("Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:190` — `ReservEntry2.MODIFY;`

---

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CalcDownToQtySyncingToAssembly
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Source Type" = DATABASE::"Sales Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3886` — `SynchronizingSalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — IF (ReservEntry."Source Type" = DATABASE::"Sales Line") THEN → IF ((Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) AND
           (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly) AND
           (SynchronizingSalesLine."Quantity (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3892` — `EXIT(ReservEntry."Quantity (Base)" * CreateReservEntry.SignFactor(ReservEntry));`

---

### Codeunit 99000845.CalcReservedQtyOnPick

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 5 |
| Table 5767 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3700` — `Item.SETRANGE("Location Filter","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3701` — `Item.SETRANGE("Variant Filter","Variant Code");`
- **record_filter** — IF ("Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3703` — `Item.SETRANGE("Lot No. Filter","Lot No.");`
- **record_filter** — IF ("Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3705` — `Item.SETRANGE("Serial No. Filter","Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3706-3707` — `Item.CALCFIELDS(
          Inventory,"Reserved Qty. on Inventory");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3709-3711` — `WhseActivLine.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code","Action Type","Variant Code",
          "Unit of Measure Code","Breakbulk No.","Activity Type","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3713` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3715` — `WhseActivLine.SETFILTER("Bin Code",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3716` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3717-3718` — `WhseActivLine.SETFILTER(
          "Action Type",'%1|%2',WhseActivLine."Action Type"::" ",WhseActivLine."Action Type"::Take);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3719` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3720` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3721-3722` — `WhseActivLine.SETFILTER(
          "Activity Type",'%1|%2',WhseActivLine."Activity Type"::Pick,WhseActivLine."Activity Type"::"Invt. Pick");`
- **record_filter** — IF ("Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3724` — `WhseActivLine.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF ("Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3726` — `WhseActivLine.SETRANGE("Serial No.","Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3727` — `WhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`

---

### Codeunit 99000845.CheckQuantityIsCompletelyReleased

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (QtyToRelease = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3939` — `EXIT;`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN → IF (DeleteAll) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3943` — `ERROR(Text010,ReservEntry."Item No.",ReservEntry.TextCaption);`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN → IF (NOT ProdJnlLineEntry(ReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3945` — `ERROR(Text008,ReservEntry."Item No.",ReservEntry.TextCaption);`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::Match) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3949` — `ERROR(Text009,CurrentSerialNo,CurrentLotNo,ABS(QtyToRelease));`

---

### Codeunit 99000845.GetSourceRecordValue

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2790-2793` — `WITH ReservEntry DO
        CASE "Source Type" OF
          DATABASE::"Item Ledger Entry":
            EXIT(GetSourceItemLedgEntryValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2794-2795` — `DATABASE::"Sales Line":
            EXIT(GetSourceSalesLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2796-2797` — `DATABASE::"Requisition Line":
            EXIT(GetSourceReqLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2798-2799` — `DATABASE::"Purchase Line":
            EXIT(GetSourcePurchLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2800-2801` — `DATABASE::"Item Journal Line":
            EXIT(GetSourceItemJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2802-2803` — `DATABASE::"Job Journal Line":
            EXIT(GetSourceJobJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2804-2805` — `DATABASE::"Prod. Order Line":
            EXIT(GetSourceProdOrderLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2806-2807` — `DATABASE::"Prod. Order Component":
            EXIT(GetSourceProdOrderCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2808-2809` — `DATABASE::"Assembly Header":
            EXIT(GetSourceAsmHeaderValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2810-2811` — `DATABASE::"Assembly Line":
            EXIT(GetSourceAsmLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2812-2813` — `DATABASE::"Planning Component":
            EXIT(GetSourcePlanningCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2814-2815` — `DATABASE::"Transfer Line":
            EXIT(GetSourceTransLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2816-2817` — `DATABASE::"Service Line":
            EXIT(GetSourceServLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2818-2819` — `DATABASE::"Job Planning Line":
            EXIT(GetSourceJobPlanningLineValue(ReservEntry,SetAsCurrent,ReturnOption));`

---

### Codeunit 99000845.IssueActionMessage

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 33

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000849 | DELETEALL | 1 |
| Table 99000849 | INSERT | 2 |
| Table 337 | READ | 22 |
| Table 99000849 | READ | 9 |
| Table 32 | REF | 1 |
| Table 39 | REF | 3 |
| Table 5406 | REF | 3 |
| Table 5741 | REF | 1 |
| Table 900 | REF | 1 |
| Table 99000849 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3093` — `SurplusEntry.TESTFIELD("Quantity (Base)");`
- **record_validation** — IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3095` — `SurplusEntry.FIELDERROR("Reservation Status");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3096` — `SurplusEntry.CALCFIELDS("Action Message Adjustment");`
- **exit** — IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3098` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3100` — `ActionMessageEntry.RESET;`
- **exit** — IF (SurplusEntry."Quantity (Base)" > 0) THEN → IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3112` — `EXIT;`
- **exit** — IF (SurplusEntry."Quantity (Base)" > 0) THEN → IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3115` — `EXIT;`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3127` — `ReservEntry.SETRANGE("Reservation Status");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3131-3133` — `ReservEntry.SETCURRENTKEY(
                  "Item No.","Variant Code","Location Code","Reservation Status",
                  "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3134` — `ReservEntry.SETRANGE("Item No.",SurplusEntry."Item No.");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3135` — `ReservEntry.SETRANGE("Variant Code",SurplusEntry."Variant Code");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3136` — `ReservEntry.SETRANGE("Location Code",SurplusEntry."Location Code");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3137` — `ReservEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter(SurplusEntry."Shipment Date"));`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE → IF (FieldFilterNeeded(SurplusEntry,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3139` — `ReservEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE → IF (FieldFilterNeeded(SurplusEntry,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3141` — `ReservEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3142` — `ReservEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3144` — `ReservEntry.SETRANGE(Binding,ReservEntry.Binding::" ");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3145` — `ReservEntry.SETRANGE("Planning Flexibility",ReservEntry."Planning Flexibility"::Unlimited);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3146` — `ReservEntry.SETFILTER("Source Type",'=%1|=%2',DATABASE::"Purchase Line",DATABASE::"Prod. Order Line");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3152-3153` — `ReservEntry3.SETRANGE(
                "Reservation Status",ReservEntry3."Reservation Status"::Reservation,ReservEntry3."Reservation Status"::Tracking);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3154` — `ReservEntry3.SETRANGE(Binding,ReservEntry3.Binding::"Order-to-Order");`
- **record_lookup** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" → IF (ReservEntry3.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3156` — `ReservEntry3.GET(ReservEntry3."Entry No.",NOT ReservEntry3.Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3213-3214` — `ReservEntry2.SETRANGE(
        "Reservation Status",ReservEntry2."Reservation Status"::Reservation,ReservEntry2."Reservation Status"::Tracking);`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3228-3229` — `ActionMessageEntry2.SETCURRENTKEY(
                "Source Type","Source Subtype","Source ID","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3230` — `ActionMessageEntry2.SETRANGE("Source Type",ActionMessageEntry."Source Type");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3231` — `ActionMessageEntry2.SETRANGE("Source Subtype",ActionMessageEntry."Source Subtype");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3232` — `ActionMessageEntry2.SETRANGE("Source ID",ActionMessageEntry."Source ID");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3233` — `ActionMessageEntry2.SETRANGE("Source Batch Name",ActionMessageEntry."Source Batch Name");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3234` — `ActionMessageEntry2.SETRANGE("Source Prod. Order Line",ActionMessageEntry."Source Prod. Order Line");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3235` — `ActionMessageEntry2.SETRANGE("Source Ref. No.",ActionMessageEntry."Source Ref. No.");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3236` — `ActionMessageEntry2.SETRANGE(Quantity,0);`
- **record_write** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3237` — `ActionMessageEntry2.DELETEALL;`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3238` — `ActionMessageEntry2.RESET;`

---

### Codeunit 99000845.MakeConnection

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.MatchSurplus

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MatchSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 1 |
| Table 337 | MODIFY | 1 |
| Table 337 | READ | 13 |
| Table 337 | VALIDATE | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2641` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2644-2646` — `SurplusEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2647` — `SurplusEntry.SETRANGE("Item No.",ReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2648` — `SurplusEntry.SETRANGE("Variant Code",ReservEntry."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2649` — `SurplusEntry.SETRANGE("Location Code",ReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2650` — `SurplusEntry.SETRANGE("Reservation Status",SurplusEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2655` — `SurplusEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2656` — `SurplusEntry.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2661` — `SurplusEntry.SETFILTER("Shipment Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2662` — `SurplusEntry.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2665` — `SurplusEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2667` — `SurplusEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2677` — `SurplusEntry.DELETE;`
- **record_validation** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2681` — `SurplusEntry.VALIDATE("Quantity (Base)",SurplusEntry."Quantity (Base)" + QtyToTrack);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2682` — `SurplusEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2690` — `EXIT(QtyToTrack);`

---

### Codeunit 99000845.ModifyActionMessage

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.ModifyActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000849 | DELETE | 1 |
| Table 99000849 | DELETEALL | 1 |
| Table 99000849 | MODIFY | 1 |
| Table 99000849 | READ | 4 |
| Table 99000849 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3257` — `ActionMessageEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3258` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3259` — `ActionMessageEntry.SETRANGE("Reservation Entry",RelatedToEntryNo);`
- **record_write** — IF (Delete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3262` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (Delete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3263` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3265` — `ActionMessageEntry.SETRANGE("New Date",0D);`
- **record_write** — IF (ActionMessageEntry.FINDFIRST) THEN → IF (ActionMessageEntry.Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3270` — `ActionMessageEntry.DELETE`
- **record_write** — IF (ActionMessageEntry.FINDFIRST) THEN → IF (ActionMessageEntry.Quantity = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3272` — `ActionMessageEntry.MODIFY;`

---

### Codeunit 99000845.QuantityTracked

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.QuantityTracked
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (ReservEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2560` — `ReservEntry2.CALCSUMS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2563` — `EXIT(QtyTracked);`

---

### Codeunit 99000845.QuantityTracked2

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.QuantityTracked2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2573` — `ReservEntry2.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2574` — `ReservEntry2.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2575-2576` — `ReservEntry2.SETRANGE("Reservation Status",
        ReservEntry2."Reservation Status"::Tracking,ReservEntry2."Reservation Status"::Prospect);`
- **record_calculation** — IF (NOT ReservEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2578` — `ReservEntry2.CALCSUMS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2581` — `EXIT(QtyTracked);`

---

### Codeunit 99000845.SaveItemTrackingAsSurplus

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |
| Table 337 | VALIDATE | 3 |

**Source-level effects by branch**

- **exit** — IF (QtyToSaveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3774` — `EXIT;`
- **exit** — IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3777` — `EXIT;`
- **exit** — IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3780` — `EXIT;`
- **record_validation** — IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3783` — `ReservEntry.FIELDERROR("Quantity (Base)");`
- **record_validation** — IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3788` — `ReservEntry.FIELDERROR("Quantity (Base)");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3793` — `ReservEntry.VALIDATE("Quantity (Base)",NewQtyBase);`
- **record_validation** — IF (SignFactor * QtyToHandleThisLine < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3796` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",ReservEntry."Qty. to Handle (Base)" + QtyToHandleThisLine);`
- **record_validation** — IF (SignFactor * QtyToInvoiceThisLine < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3801` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",ReservEntry."Qty. to Invoice (Base)" + QtyToInvoiceThisLine);`

---

### Codeunit 99000845.SaveTrackingSpecification

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveTrackingSpecification
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **exit** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2747` — `EXIT;`
- **exit** — IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2749` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2750` — `TempTrackingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2751` — `TempTrackingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_validation** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2753-2754` — `TempTrackingSpecification.VALIDATE("Quantity (Base)",
          TempTrackingSpecification."Quantity (Base)" + QtyReleased);`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2755` — `TempTrackingSpecification.MODIFY;`
- **record_validation** — IF (TempTrackingSpecification.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2758` — `TempTrackingSpecification.VALIDATE("Quantity (Base)",QtyReleased);`
- **record_write** — IF (TempTrackingSpecification.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2759` — `TempTrackingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2761` — `TempTrackingSpecification.RESET;`

---

### Codeunit 99000845.UpdateDating

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.UpdateDating
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 246 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3319` — `EXIT;`
- **exit** — IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3322` — `EXIT;`
- **exit** — IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") THEN → IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3326` — `EXIT;`
- **exit** — IF (NOT FilterReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3332` — `EXIT;`
- **exit** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE → IF (FilterReservEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3339` — `EXIT;`
- **record_filter** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3340-3341` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation,
          FilterReservEntry."Reservation Status"::Tracking);`
- **exit** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE → IF (NOT FilterReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3343` — `EXIT;`
- **record_lookup** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3344-3346` — `REPEAT
          IF ReservEntry2.GET(FilterReservEntry."Entry No.",NOT FilterReservEntry.Positive) THEN
            ReservEngineMgt.ModifyActionMessageDating(ReservEntry2);`

---

### Codeunit 99000855.AtSKU

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5530.UpdateItemRequestFields

- Depth: 4
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetItem → Page 5530.UpdateItemRequestFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5871.GetSelectedDate

- Depth: 4
- Call path: Page 40 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByBOMLevel → Codeunit 353.ShowBOMLevelAbleToMake → Page 5871.GetSelectedDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5871.txt:413` — `EXIT(DemandDate);`

---

### Table 337.Lock

- Depth: 4
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Table 337.Lock
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table337.txt:259` — `Rec2.SETCURRENTKEY("Item No.");`
- **record_filter** — IF ("Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:261` — `Rec2.SETRANGE("Item No.","Item No.");`

---

### Table 83.GetItem

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Table 83.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> "Item No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table83.txt:1802` — `Item.GET("Item No.");`

---

### Table 83.GetUnitAmount

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Table 83.GetUnitAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
         ("Item Charge No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table83.txt:1868` — `EXIT;`

---

### Table 83.ReadGLSetup

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Table 83.ReadGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table83.txt:2096` — `GLSetup.GET;`

---

### Table 83.UpdateAmount

- Depth: 4
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Table 83.UpdateAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo1

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo2

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:330` — `EXIT(TryNo);`

---

### Codeunit 396.GetNextNo3

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 5700.GetPurchasesFilter2

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 5700.GetPurchasesFilter → Codeunit 5700.GetPurchasesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotPurchUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:69` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:77` — `EXIT(PurchUserRespCenter);`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

---

### Codeunit 5700.GetServiceFilter

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.SetUpNewLine → Codeunit 5700.GetLocation → Codeunit 5700.GetServiceFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:49` — `EXIT(GetServiceFilter2(USERID));`

---

### Codeunit 7000.FindItemJnlLinePrice

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Table 83.GetUnitAmount → Codeunit 7000.FindItemJnlLinePrice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7000.txt:97` — `Item.GET("Item No.");`

---

### Codeunit 7010.CalcBestDirectUnitCost

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 7010.FindItemJnlLinePrice → Codeunit 7010.CalcBestDirectUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.FindPurchPrice

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 7010.FindItemJnlLinePrice → Codeunit 7010.FindPurchPrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7012 | DELETEALL | 1 |
| Table 7012 | INSERT | 1 |
| Table 7012 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:286` — `ToPurchPrice.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:287` — `ToPurchPrice.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:292` — `ToPurchPrice.INSERT;`

---

### Codeunit 7010.SetCurrency

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 7010.FindItemJnlLinePrice → Codeunit 7010.SetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:330` — `Currency.GET(CurrencyCode2);`
- **record_validation** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:331` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_lookup** — IF (PricesInCurrency) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:335` — `GLSetup.GET;`

---

### Codeunit 7010.SetUoM

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 7010.FindItemJnlLinePrice → Codeunit 7010.SetUoM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.SetVAT

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Codeunit 7010.FindItemJnlLinePrice → Codeunit 7010.SetVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcQtyOnOutboundBins

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick → Codeunit 7312.CalcQtyOnOutboundBins
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7314.CalcReservQtyOnPicksShips

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick → Codeunit 7314.CalcReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:75-76` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:77` — `ReservEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:78` — `ReservEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:79` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:80` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:81` — `ReservEntry.SETRANGE(Positive,FALSE);`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:87` — `TempReservEntryBuffer.MODIFY`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:89` — `TempReservEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:101` — `EXIT(ResPickShipQty);`

---

### Codeunit 99000830.CreateEntry

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.CreateEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | INSERT | 2 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:39` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:40` — `TempTrkgSpec2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:41` — `TempTrkgSpec1.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:42` — `TempTrkgSpec2.DELETEALL;`
- **exit** — IF (Status < Status::Surplus) THEN → IF (InsertReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:48` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:50` — `InsertReservEntry.TESTFIELD("Source Type");`
- **record_validation** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:72` — `InsertReservEntry2.TESTFIELD("Source Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:124` — `ReservEntry.INSERT;`
- **record_write** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:128` — `ReservEntry2.INSERT;`

---

### Codeunit 99000830.CreateRemainingReservEntry

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus → Codeunit 99000830.CreateRemainingReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |

---

### Codeunit 99000830.CreateReservEntryFor

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.CreateReservEntryFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:162` — `InsertReservEntry.TESTFIELD("Qty. per Unit of Measure");`

---

### Codeunit 99000830.CreateReservEntryFrom

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.CreateReservEntryFrom
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:177` — `InsertReservEntry2.TESTFIELD("Qty. per Unit of Measure");`

---

### Codeunit 99000830.SetApplyFromEntryNo

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetApplyFromEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetApplyToEntryNo

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetApplyToEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetBinding

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetBinding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetPlanningFlexibility

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetPlanningFlexibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetQtyToHandleAndInvoice

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus → Codeunit 99000830.SetQtyToHandleAndInvoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.GetItem

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:884` — `Item.GET(ItemNo);`

---

### Codeunit 99000831.ModifyActionMessage

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.ModifyActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.ModifyActionMessageDating

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.UpdateDating → Codeunit 99000831.ModifyActionMessageDating
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000849 | DELETEALL | 1 |
| Table 99000849 | INSERT | 1 |
| Table 337 | READ | 1 |
| Table 99000765 | READ | 1 |
| Table 99000849 | READ | 9 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 99000849 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",
                                            DATABASE::"Purchase Line"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:495` — `EXIT;`
- **exit** — IF (NOT ReservEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:498` — `EXIT;`
- **exit** — IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:502` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:504-505` — `ActionMessageEntry.SETCURRENTKEY(
        "Source Type","Source Subtype","Source ID","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:506` — `ActionMessageEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:507` — `ActionMessageEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:508` — `ActionMessageEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:509` — `ActionMessageEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:510` — `ActionMessageEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:511` — `ActionMessageEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:512` — `ActionMessageEntry.SETRANGE(Quantity,0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:516-517` — `ReservEntry2.SETRANGE(
        "Reservation Status",ReservEntry2."Reservation Status"::Reservation,ReservEntry2."Reservation Status"::Tracking);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:520` — `ManufacturingSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:527` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (FirstDate = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:530` — `EXIT;`
- **exit** — IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:534` — `EXIT;`
- **exit** — IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:537` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:539` — `ActionMessageEntry.RESET;`

---

### Codeunit 99000831.TransferLineWithItemTracking

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.TransferLineWithItemTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1299-1300` — `EXIT((ReservEntry."Source Type" = DATABASE::"Transfer Line") AND
        ((ReservEntry."Serial No." <> '') OR (ReservEntry."Lot No." <> '')));`

---

### Codeunit 99000845.CalcQtyOnInvtMovement

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick → Codeunit 99000845.CalcQtyOnInvtMovement
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3864` — `WarehouseActivityLine.SETRANGE("Activity Type",WarehouseActivityLine."Activity Type"::"Invt. Movement");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3872` — `EXIT(OutstandingQty);`

---

### Codeunit 99000845.FieldFilterNeeded

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.FieldFilterNeeded
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2155` — `EXIT(FieldFilterNeeded2(ReservEntry,Positive,Field));`

---

### Codeunit 99000845.FieldFilterNeeded2

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MatchSurplus → Codeunit 99000845.FieldFilterNeeded2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **exit** — CASE (Field) = 0 → IF (NOT ItemTrackingCode."Lot Specific Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2171` — `EXIT(FALSE);`
- **exit** — CASE (Field) = 1 → IF (NOT ItemTrackingCode."SN Specific Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2177` — `EXIT(FALSE);`
- **error** — CASE (Field) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2181` — `ERROR(Text004);`
- **record_filter** — IF (FieldValue <> '') THEN → IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2188` — `ReservEntry2.SETRANGE("Lot No.",FieldValue)`
- **record_filter** — IF (FieldValue <> '') THEN → IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2190` — `ReservEntry2.SETFILTER("Lot No.",'%1|%2',FieldValue,'');`
- **exit** — IF (FieldValue <> '') ELSE → IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2194` — `EXIT(FALSE)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2198` — `EXIT(TRUE);`

---

### Codeunit 99000845.FindDate

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3284` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3310` — `EXIT(LastDate);`

---

### Codeunit 99000845.GetAvailabilityFilter

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.GetAvailabilityFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2208` — `EXIT(GetAvailabilityFilter2(AvailabilityDate,Positive));`

---

### Codeunit 99000845.GetAvailabilityFilter2

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.MatchSurplus → Codeunit 99000845.GetAvailabilityFilter2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2216` — `ReservEntry2.SETFILTER("Expected Receipt Date",'..%1',AvailabilityDate)`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2218` — `ReservEntry2.SETFILTER("Expected Receipt Date",'>=%1',AvailabilityDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2220` — `EXIT(ReservEntry2.GETFILTER("Expected Receipt Date"));`

---

### Codeunit 99000845.GetFieldFilter

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.GetFieldFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2203` — `EXIT(FieldFilter);`

---

### Codeunit 99000845.GetSourceAsmHeaderValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmHeaderValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2951` — `AssemblyHeader.GET(ReservEntry."Source Subtype",ReservEntry."Source ID");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2956` — `EXIT(AssemblyHeader."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2958` — `EXIT(AssemblyHeader."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceAsmLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2966` — `AssemblyLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2971` — `EXIT(AssemblyLine."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2973` — `EXIT(AssemblyLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceItemJnlLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemJnlLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2887` — `ItemJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2892` — `EXIT(ItemJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2894` — `EXIT(ItemJnlLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceItemLedgEntryValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemLedgEntryValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2827` — `ItemLedgEntry.GET(ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2832` — `EXIT(ItemLedgEntry."Remaining Quantity");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2834` — `EXIT(ItemLedgEntry.Quantity);`

---

### Codeunit 99000845.GetSourceJobJnlLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobJnlLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2902` — `JobJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2907` — `EXIT(JobJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2909` — `EXIT(JobJnlLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceJobPlanningLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobPlanningLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3028` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3029` — `JobPlanningLine.SETRANGE("Job Contract Entry No.",ReservEntry."Source Ref. No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3030` — `JobPlanningLine.FINDFIRST;`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3035` — `EXIT(JobPlanningLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3037` — `EXIT(JobPlanningLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourcePlanningCompValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePlanningCompValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000829 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2981-2983` — `PlanningComponent.GET(
        ReservEntry."Source ID",ReservEntry."Source Batch Name",
        ReservEntry."Source Prod. Order Line",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2988` — `EXIT(PlanningComponent."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2990` — `EXIT(PlanningComponent."Expected Quantity (Base)");`

---

### Codeunit 99000845.GetSourceProdOrderCompValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderCompValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2932-2936` — `ProdOrderComp.GET(
        ReservEntry."Source Subtype",
        ReservEntry."Source ID",
        ReservEntry."Source Prod. Order Line",
        ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2941` — `EXIT(ProdOrderComp."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2943` — `EXIT(ProdOrderComp."Expected Qty. (Base)");`

---

### Codeunit 99000845.GetSourceProdOrderLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2917` — `ProdOrderLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Prod. Order Line");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2922` — `EXIT(ProdOrderLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2924` — `EXIT(ProdOrderLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourcePurchLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePurchLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2872` — `PurchLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2877` — `EXIT(PurchLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2879` — `EXIT(PurchLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceReqLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceReqLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2857` — `ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2862` — `EXIT(ReqLine."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2864` — `EXIT(ReqLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceSalesLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceSalesLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2842` — `SalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2847` — `EXIT(SalesLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2849` — `EXIT(SalesLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceServLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceServLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3013` — `ServLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3018` — `EXIT(ServLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3020` — `EXIT(ServLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceTransLineValue

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceTransLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2998` — `TransLine.GET(ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3003` — `EXIT(TransLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3005` — `EXIT(TransLine."Quantity (Base)");`

---

### Codeunit 99000845.ProdJnlLineEntry

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased → Codeunit 99000845.ProdJnlLineEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3877-3878` — `WITH ReservationEntry DO
        EXIT(("Source Type" = DATABASE::"Item Journal Line") AND ("Source Subtype" = 6));`

---

### Codeunit 99000855.AdjustInvalidSettings

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.AdjustInvalidSettings
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000855.GetItem

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000855.txt:85` — `Item.GET(ItemNo);`

---

### Codeunit 99000855.GetMfgSetUp

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.GetMfgSetUp
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotMfgSetUp) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000855.txt:91` — `HasGotMfgSetUp := MfgSetup.GET;`

---

### Table 83.RetrieveCosts

- Depth: 5
- Call path: Page 40 → Table 752.CreateItemJnlFromStdJnl → Table 752.CopyItemJnlFromStdJnl → Table 83.RecalculateUnitAmount → Table 83.GetUnitAmount → Table 83.RetrieveCosts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
         ("Item Charge No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table83.txt:2108` — `EXIT;`

---

### Table 99000849.TransferFromReservEntry

- Depth: 5
- Call path: Page 40 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Table 99000849.TransferFromReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 40.GetSaldoItemTracking

IF condition: tILE.FINDFIRST
- Source: Page40.txt:780
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tILE.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tES.FINDFIRST
- Source: Page40.txt:785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tILE.FINDFIRST) = True
    - Unresolved incoming values: tES.FINDFIRST
  - Incoming path 2: IF (tILE.FINDFIRST) = False
    - Unresolved incoming values: tES.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tES.FINDFIRST
- Source: Page40.txt:803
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
- Source: Page40.txt:811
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
- Source: Page40.txt:823
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tRE.FINDFIRST) = True
  - Incoming path 2: IF (tILE.FINDFIRST) = False -> IF (tES.FINDFIRST) = True -> IF (tES.FINDFIRST) = True -> IF (tRE.FINDFIRST) = True
  - Incoming path 3: IF (tILE.FINDFIRST) = True -> IF (tES.FINDFIRST) = False -> IF (tES.FINDFIRST) = True -> IF (tRE.FINDFIRST) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 40.InsertItemTrackingLine

IF condition: NOT FINDFIRST
- Source: Page40.txt:624
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)
- Source: Page40.txt:637
- Table field references:
  - Rec -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - Rec -> Table 83 (Item Journal Line).Line No. [Field 2, Integer]
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT tRE.FINDFIRST
- Source: Page40.txt:646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True
    - Unresolved incoming values: tRE.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tESum.FINDFIRST
- Source: Page40.txt:651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tESum.FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True
    - Unresolved incoming values: tESum.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tSisaQty > tESum."Total Quantity")
- Source: Page40.txt:654
- Table field references:
  - tESum -> Table 338 (Entry Summary).Total Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True
    - tSisaQty := "Quantity (Base)" (source line 650)
    - Unresolved incoming values: tESum."Total Quantity"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = True
    - tSisaQty := "Quantity (Base)" (source line 650)
    - Unresolved incoming values: tESum."Total Quantity"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (("Entry Type" = "Entry Type"::"Negative Adjmt.") AND ("Line No." <> 0)) = True -> IF (NOT tRE.FINDFIRST) = True -> IF (tESum.FINDFIRST) = False
    - tSisaQty := "Quantity (Base)" (source line 650)
    - Unresolved incoming values: tESum."Total Quantity"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::"Positive Adjmt.") AND ("Line No." <> 0)
- Source: Page40.txt:696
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
- Source: Page40.txt:707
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
- Source: Page40.txt:743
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
- Source: Page40.txt:749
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
- Source: Codeunit240.txt:248
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, OldItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Codeunit240.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> OldItemNo) = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(ItemNo)
- Source: Codeunit240.txt:251
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> OldItemNo) = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.LookupName

IF condition: PAGE.RUNMODAL(0,ItemJnlBatch) = ACTION::LookupOK
- Source: Codeunit240.txt:212
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlBatch, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.SetName

IF condition: ItemJnlLine.FIND('-')
- Source: Codeunit240.txt:199
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.TemplateSelection

CASE condition: ItemJnlTemplate.COUNT
- Source: Codeunit240.txt:45
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecurringJnl
- Source: Codeunit240.txt:52
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ItemJnlTemplate.COUNT IN (0)
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlTemplate.Type = ItemJnlTemplate.Type::Item
- Source: Codeunit240.txt:56
- Table field references:
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ItemJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False
    - Unresolved incoming values: ItemJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JnlSelected
- Source: Codeunit240.txt:72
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
- Source: Codeunit240.txt:76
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
- Source: Codeunit353.txt:552
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByDate(Item,FIELDCAPTION("Posting Date"),"Posting Date",NewDate)
- Source: Codeunit353.txt:554
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::Date)
    - Unresolved incoming values: Item, NewDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailVariant(Item,FIELDCAPTION("Variant Code"),"Variant Code",NewVariantCode)
- Source: Codeunit353.txt:557
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::Variant)
    - Unresolved incoming values: Item, NewVariantCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByLoc(Item,FIELDCAPTION("Location Code"),"Location Code",NewLocationCode)
- Source: Codeunit353.txt:560
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::Location)
    - Unresolved incoming values: Item, NewLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByEvent(Item,FIELDCAPTION("Posting Date"),"Posting Date",NewDate,FALSE)
- Source: Codeunit353.txt:563
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::"Event")
    - Unresolved incoming values: Item, NewDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowItemAvailByBOMLevel(Item,FIELDCAPTION("Posting Date"),"Posting Date",NewDate)
- Source: Codeunit353.txt:566
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE AvailabilityType IN (AvailabilityType::BOM)
    - Unresolved incoming values: Item, NewDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateAverageCost

IF condition: CalledFromAdjustment
- Source: Codeunit5804.txt:224
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <> 0
- Source: Codeunit5804.txt:228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: Codeunit5804.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)
- Source: Codeunit5804.txt:235
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <= 0
- Source: Codeunit5804.txt:241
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
- Source: Codeunit7302.txt:617
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:619
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit7302.txt:626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Location Code") OR               ("New Location Code" <> xItemJnlLine."New Location Code"))
- Source: Codeunit7302.txt:627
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
- Source: Codeunit7302.txt:633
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
- Source: Codeunit7302.txt:639
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 635)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 635)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 635)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000835.DeleteLine

IF condition: Blocked
- Source: Codeunit99000835.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteItemTracking
- Source: Codeunit99000835.txt:376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True
    - Unresolved incoming values: DeleteItemTracking
  - Incoming path 2: IF (Blocked) = False
    - Unresolved incoming values: DeleteItemTracking
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000835.DeleteLineConfirm

IF condition: ReservMgt.DeleteItemTrackingConfirm
- Source: Codeunit99000835.txt:362
- Table field references:
  - ReservMgt.DeleteItemTrackingConfirm: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservMgt.DeleteItemTrackingConfirm
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 751.GetStdItemJournal

IF condition: StdJournalCreated
- Source: Report751.txt:167
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdJournalCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 752.CreateItemJnlFromStdJnl

IF condition: StdItemJnlLine.FIND('-')
- Source: Table752.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 240.CheckTemplateName

IF condition: NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)
- Source: Codeunit240.txt:173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentJnlTemplateName, CurrentJnlBatchName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlBatch.FINDFIRST
- Source: Codeunit240.txt:174
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) = True
    - Unresolved incoming values: ItemJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByDate

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:719
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:723
- Table field references:
  - ItemAvailByPeriods.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDate <> NewDate
- Source: Codeunit353.txt:725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: Codeunit353.txt:726
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByEvent

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:681
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeForecast
- Source: Codeunit353.txt:684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: IncludeForecast
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: IncludeForecast
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForecastName <> ''
- Source: Codeunit353.txt:686
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByEvent.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:689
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
- Source: Codeunit353.txt:691
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: Codeunit353.txt:692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByLoc

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:702
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByLoc.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:706
- Table field references:
  - ItemAvailByLoc.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLocationCode <> NewLocationCode
- Source: Codeunit353.txt:708
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)
- Source: Codeunit353.txt:709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailVariant

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:736
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByVariant.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:740
- Table field references:
  - ItemAvailByVariant.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVariant <> NewVariant
- Source: Codeunit353.txt:742
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)
- Source: Codeunit353.txt:743
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmt

IF condition: Actual
- Source: Codeunit5804.txt:276
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmtACY

IF condition: Actual
- Source: Codeunit5804.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.ExcludeOpenOutbndCosts

IF condition: OpenItemLedgEntry.FIND('-')
- Source: Codeunit5804.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5804.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OpenItemLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (OpenItemLedgEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit5804.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit7302.txt:1024
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit7302.txt:1027
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteItemTrackingConfirm

IF condition: NOT ItemTrackingExist(CalcReservEntry2)
- Source: Codeunit99000845.txt:3381
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text011,FALSE,CalcReservEntry2."Item No.",CalcReservEntry2.TextCaption)
- Source: Codeunit99000845.txt:3384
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
- Source: Codeunit99000845.txt:1856
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Option member: Ref. Order Type::Transfer - resolved; allowed values: [, Purchase, Prod. Order, Transfer, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Ref. Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000845.txt:1865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR            (CalcReservEntry."Source Type" = DATABASE::"Planning Component")
- Source: Codeunit99000845.txt:1866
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
- Source: Codeunit99000845.txt:1871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4.FINDFIRST
- Source: Codeunit99000845.txt:1872
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1881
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
- Source: Codeunit99000845.txt:1885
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
- Source: Table752.txt:94
- Table field references:
  - LastItemJnlLine -> Table 83 (Item Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastItemJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Item No." <> '') AND (ItemJnlLine."Unit Amount" = 0)
- Source: Table752.txt:101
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
- Source: Table752.txt:104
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
- Source: Table752.txt:70
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastItemJnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 752.UpdateWindow

IF condition: CURRENTDATETIME - WindowUpdateDateTime >= 300
- Source: Table752.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CURRENTDATETIME, WindowUpdateDateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowBOMLevelAbleToMake

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:775
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:777
- Table field references:
  - ItemAvailByBOMLevel.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByBOMLevel.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByBOMLevel.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDate <> NewDate
- Source: Codeunit353.txt:779
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: Codeunit353.txt:780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000778.DerivePlanningFilter

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:868
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),                FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")
- Source: Codeunit99000778.txt:872
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Worksheet Line No. [Field 3, Integer]
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Line No. [Field 5, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterPlanningComponent."Worksheet Line No.", FilterPlanningComponent."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterPlanningComponent."Ref. Order Type"
- Source: Codeunit99000778.txt:883
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Ref. Order Type [Field 46, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:894
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")
- Source: Codeunit99000778.txt:896
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Line No. [Field 3, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterReqLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReqLine."Action Message" > FilterReqLine."Action Message"::New
- Source: Codeunit99000778.txt:900
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Action Message [Field 99000916, Option]
- Option member: Action Message::New - resolved; allowed values: [, New, Change Qty., Reschedule, Resched. & Chg. Qty., Cancel]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = True
    - Unresolved incoming values: FilterReqLine."Action Message"
  - Incoming path 2: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = False
    - Unresolved incoming values: FilterReqLine."Action Message"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterReqLine."Ref. Order Type"
- Source: Codeunit99000778.txt:904
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SignFactor

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: Codeunit99000830.txt:432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: Codeunit99000830.txt:442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: Codeunit99000830.txt:445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: Codeunit99000830.txt:464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: Codeunit99000830.txt:469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.InitFilterAndSortingLookupFor

IF condition: SetFilters
- Source: Codeunit99000831.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: Codeunit99000845.txt:2592
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: Codeunit99000845.txt:2596
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ForSalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: Codeunit99000845.txt:2599
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CalcReservEntry."Source Subtype" IN [1,5])
- Source: Codeunit99000845.txt:2600
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: Codeunit99000845.txt:2603
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Subtype" = 0
- Source: Codeunit99000845.txt:2605
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: Codeunit99000845.txt:2620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: Codeunit99000845.txt:2621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2625
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CallCalcReservedQtyOnPick

IF condition: Positive AND          (CalcReservEntry."Location Code" <> '') AND          Location.GET(CalcReservEntry."Location Code") AND          (Location."Bin Mandatory" OR Location."Require Pick")
- Source: Codeunit99000845.txt:3681
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, CalcReservEntry."Location Code", Location."Bin Mandatory", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries2

IF condition: ReservEntry.ISEMPTY
- Source: Codeunit99000845.txt:1914
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: Codeunit99000845.txt:1928
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: Codeunit99000845.txt:1929
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit99000845.txt:1933
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemTrackingHandling
- Source: Codeunit99000845.txt:1935
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: Codeunit99000845.txt:1943
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: Codeunit99000845.txt:1945
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 1944)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: Codeunit99000845.txt:1956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: Codeunit99000845.txt:1959
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: Codeunit99000845.txt:1966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 1924
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit99000845.txt:1967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:1985
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DeleteAll AND                      ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))
- Source: Codeunit99000845.txt:1989
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 3: CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")
- Source: Codeunit99000845.txt:2009
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 3: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:2010
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None
- Source: Codeunit99000845.txt:2019
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4."Quantity (Base)" > 0
- Source: Codeunit99000845.txt:2020
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRelease <> 0
- Source: Codeunit99000845.txt:2029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2032
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2038
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QuantityIsValidated
- Source: Codeunit99000845.txt:2042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 2: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 3: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.FINDFIRST
- Source: Codeunit99000845.txt:2051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking2
- Source: Codeunit99000845.txt:2057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 2: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 3: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RunThroughActionMsg
- Source: Codeunit99000845.txt:2060
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 2: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 3: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.GET(ActionMessageEntry."Reservation Entry",FALSE)
- Source: Codeunit99000845.txt:2063
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Reservation Entry [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: Codeunit99000845.txt:3043
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit99000845.txt:3045
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.TextCaption

CASE condition: "Source Type"
- Source: Table337.txt:179
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.RecalculateUnitAmount

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')
- Source: Table83.txt:2345
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Table83.txt:2362
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Phys. Inventory"
- Source: Table83.txt:2377
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = False -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt."]
- Source: Table83.txt:2381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase)
  - Incoming path 2: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> CASE "Entry Type" IN ("Entry Type"::Sale)
  - Incoming path 3: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.")
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: Table83.txt:2382
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase) -> IF ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt."]) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> CASE "Entry Type" IN ("Entry Type"::Sale) -> IF ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt."]) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt."]) = True
    - Unresolved incoming values: Item."Costing Method"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.SetUpNewLine

IF condition: ItemJnlLine.FINDFIRST
- Source: Table83.txt:1812
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Output])
- Source: Table83.txt:1815
- Table field references:
  - ItemJnlTemplate.Type IN: unresolved (field_not_found)
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
- Option member: Type::Consumption - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Option member: Type::Output - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlTemplate.Type IN, ItemJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MfgSetup."Doc. No. Is Prod. Order No."
- Source: Table83.txt:1818
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Doc. No. Is Prod. Order No. [Field 9, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: MfgSetup."Doc. No. Is Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlBatch."No. Series" <> ''
- Source: Table83.txt:1825
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Output]) AND            NOT MfgSetup."Doc. No. Is Prod. Order No."
- Source: Table83.txt:1829
- Table field references:
  - ItemJnlTemplate.Type IN: unresolved (field_not_found)
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Doc. No. Is Prod. Order No. [Field 9, Boolean]
- Option member: Type::Consumption - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Option member: Type::Output - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = True
    - Unresolved incoming values: ItemJnlTemplate.Type IN, ItemJnlTemplate.Type, MfgSetup."Doc. No. Is Prod. Order No."
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = False
    - Unresolved incoming values: ItemJnlTemplate.Type IN, ItemJnlTemplate.Type, MfgSetup."Doc. No. Is Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlBatch."No. Series" <> ''
- Source: Table83.txt:1833
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = False -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation
- Source: Table83.txt:1843
- Table field references:
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
- Option member: Type::Revaluation - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True
    - Unresolved incoming values: ItemJnlTemplate.Type
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = False
    - Unresolved incoming values: ItemJnlTemplate.Type
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = False
    - Unresolved incoming values: ItemJnlTemplate.Type
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Table83.txt:1848
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code")
- Source: Table83.txt:1857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase)
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Sale)
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Output)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table83.txt:1858
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase) -> IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Sale) -> IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Output) -> IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Item."Base Unit of Measure",'']
- Source: Codeunit5402.txt:25
- Table field references:
  - Item -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Item."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> ItemUnitOfMeasure."Item No.") OR          (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)
- Source: Codeunit5402.txt:27
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = True
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
  - Incoming path 2: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = False
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetLocation

CASE condition: DocType
- Source: Codeunit5700.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter <> ''
- Source: Codeunit5700.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 156)
      - Upstream GetSalesFilter has no tracked assignment on this path
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 158)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 160)
      - Upstream GetServiceFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.GET(RespCenterCode)
- Source: Codeunit5700.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetSalesFilter at line 156
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetPurchasesFilter at line 158
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetServiceFilter at line 160
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Location Code" <> ''
- Source: Codeunit5700.txt:165
- Table field references:
  - RespCenter -> Table 5714 (Responsibility Center).Location Code [Field 14, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccLocation <> ''
- Source: Codeunit5700.txt:167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindItemJnlLinePrice

IF condition: FoundPurchPrice OR            NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                 ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))
- Source: Codeunit7010.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.CloseReservEntry

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect
- Source: Codeunit99000831.txt:157
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Prospect - unverified; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000831.txt:162
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLineWithItemTracking(ReservEntry2)) AND            (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) …
- Source: Codeunit99000831.txt:165
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
  - ReservEntry2 -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservEntry2 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - ReservEntry2 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: Item."Order Tracking Policy", ReservEntry2, ReservEntry.Binding, ReservEntry2.Positive, ReservEntry2."Source Type", DATABASE, ReservEntry2."Serial No.", ReservEntry2."Lot No."
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: Item."Order Tracking Policy", ReservEntry2, ReservEntry.Binding, ReservEntry2.Positive, ReservEntry2."Source Type", DATABASE, ReservEntry2."Serial No.", ReservEntry2."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.Positive
- Source: Codeunit99000831.txt:175
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False
    - Unresolved incoming values: ReservEntry2.Positive
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False
    - Unresolved incoming values: ReservEntry2.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" = 0
- Source: Codeunit99000831.txt:186
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 183)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 183)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 183)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:192
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False -> IF (ReservEntry2."Quantity (Base)" = 0) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000831.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False -> IF (ReservEntry2."Quantity (Base)" = 0) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: DeleteAll
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReTrack
- Source: Codeunit99000831.txt:203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = True
    - Unresolved incoming values: ReTrack
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = True
    - Unresolved incoming values: ReTrack
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = True
    - Unresolved incoming values: ReTrack
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

IF condition: ReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: Codeunit99000845.txt:3885
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) AND            (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND            (Item."Replenishment System" = Item."Replenishment System"::Assembly)…
- Source: Codeunit99000845.txt:3887
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - Item -> Table 27 (Item).Assembly Policy [Field 910, Option]
  - Item -> Table 27 (Item).Replenishment System [Field 5419, Option]
  - SynchronizingSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Option member: Assembly Policy::Assemble-to-Order - resolved; allowed values: Assemble-to-Stock, Assemble-to-Order
- Option member: Replenishment System::Assembly - resolved; allowed values: Purchase, Prod. Order, , Assembly
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: Item."Order Tracking Policy", Item."Assembly Policy", Item."Replenishment System", SynchronizingSalesLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcReservedQtyOnPick

IF condition: "Lot No." <> ''
- Source: Codeunit99000845.txt:3702
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit99000845.txt:3704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True
  - Incoming path 2: IF ("Lot No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit99000845.txt:3714
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False
    - Unresolved incoming values: Location."Bin Mandatory"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Lot No." <> ''
- Source: Codeunit99000845.txt:3723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False -> IF (Location."Bin Mandatory") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit99000845.txt:3725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: Codeunit99000845.txt:3729
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CheckQuantityIsCompletelyReleased

IF condition: QtyToRelease = 0
- Source: Codeunit99000845.txt:3938
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToRelease
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:3941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: IF (QtyToRelease = 0) = False
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000845.txt:3942
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ProdJnlLineEntry(ReservEntry)
- Source: Codeunit99000845.txt:3944
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: ReservEntry
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: ReservEntry
  - Incoming path 3: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = False
    - Unresolved incoming values: ReservEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::Match
- Source: Codeunit99000845.txt:3948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True -> IF (NOT ProdJnlLineEntry(ReservEntry)) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True -> IF (NOT ProdJnlLineEntry(ReservEntry)) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = False -> IF (NOT ProdJnlLineEntry(ReservEntry)) = True
    - Unresolved incoming values: ItemTrackingHandling
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.IssueActionMessage

IF condition: SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus
- Source: Codeunit99000845.txt:3094
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SurplusEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0
- Source: Codeunit99000845.txt:3097
- Table field references:
  - SurplusEntry.Quantity (Base) Action Message Adjustment: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", SurplusEntry."Action Message Adjustment"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", SurplusEntry."Action Message Adjustment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.FINDLAST
- Source: Codeunit99000845.txt:3102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Quantity (Base)" > 0
- Source: Codeunit99000845.txt:3110
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)"
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None
- Source: Codeunit99000845.txt:3111
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Planning Flexibility [Field 34, Option]
- Option member: Planning Flexibility::None - resolved; allowed values: Unlimited, None
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True
    - Unresolved incoming values: SurplusEntry."Planning Flexibility"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True
    - Unresolved incoming values: SurplusEntry."Planning Flexibility"
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True
    - Unresolved incoming values: SurplusEntry."Planning Flexibility"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])
- Source: Codeunit99000845.txt:3113
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: SurplusEntry."Source Type", DATABASE
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: SurplusEntry."Source Type", DATABASE
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: SurplusEntry."Source Type", DATABASE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SurplusEntry.Binding
- Source: Codeunit99000845.txt:3122
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseGlobalSettings
- Source: Codeunit99000845.txt:3125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ")
    - Unresolved incoming values: UseGlobalSettings
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded(SurplusEntry,0)
- Source: Codeunit99000845.txt:3138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False
    - Unresolved incoming values: SurplusEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded(SurplusEntry,1)
- Source: Codeunit99000845.txt:3140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True
    - Unresolved incoming values: SurplusEntry
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False
    - Unresolved incoming values: SurplusEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry3.FINDFIRST
- Source: Codeunit99000845.txt:3155
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::"Order-to-Order")
    - Unresolved incoming values: ReservEntry3.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FreeBinding
- Source: Codeunit99000845.txt:3169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True
    - Unresolved incoming values: FreeBinding
  - Incoming path 2: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True
    - Unresolved incoming values: FreeBinding
  - Incoming path 3: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True
    - Unresolved incoming values: FreeBinding
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('+')
- Source: Codeunit99000845.txt:3170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllDeletedEntry."Entry No." > 0
- Source: Codeunit99000845.txt:3171
- Table field references:
  - AllDeletedEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True
    - Unresolved incoming values: AllDeletedEntry."Entry No."
  - Incoming path 2: CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True
    - Unresolved incoming values: AllDeletedEntry."Entry No."
  - Incoming path 3: CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True
    - Unresolved incoming values: AllDeletedEntry."Entry No."
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit99000845.txt:3180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True -> IF (AllDeletedEntry."Entry No." > 0) = True
    - Unresolved incoming values: Found
  - Incoming path 2: IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True -> IF (AllDeletedEntry."Entry No." > 0) = True
    - Unresolved incoming values: Found
  - Incoming path 3: IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True -> IF (AllDeletedEntry."Entry No." > 0) = True
    - Unresolved incoming values: Found
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Codeunit99000845.txt:3187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3184)
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3184)
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3184)
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SKU."Replenishment System"
- Source: Codeunit99000845.txt:3196
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Replenishment System [Field 5419, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000845.txt:3216
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDFIRST
- Source: Codeunit99000845.txt:3217
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry2.FINDFIRST
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry2.FINDFIRST
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry2.FINDFIRST
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstDate <> 0D
- Source: Codeunit99000845.txt:3219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3218)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - Incoming path 2: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3218)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - Incoming path 3: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3218)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FORMAT(MfgSetup."Default Dampener Period") = '') OR                ((ReservEntry2.Binding = ReservEntry2.Binding::"Order-to-Order") AND                 (ReservEntry2."Reservation Status" = ReservEntry2."Reservation Status"::Reservation))
- Source: Codeunit99000845.txt:3220
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Default Dampener Period [Field 40, DateFormula]
  - ReservEntry2 -> Table 337 (Reservation Entry).Binding [Field 32, Option]
  - ReservEntry2 -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True -> IF (FirstDate <> 0D) = True
    - Unresolved incoming values: MfgSetup."Default Dampener Period", ReservEntry2.Binding, ReservEntry2."Reservation Status"
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True -> IF (FirstDate <> 0D) = True
    - Unresolved incoming values: MfgSetup."Default Dampener Period", ReservEntry2.Binding, ReservEntry2."Reservation Status"
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True -> IF (FirstDate <> 0D) = True
    - Unresolved incoming values: MfgSetup."Default Dampener Period", ReservEntry2.Binding, ReservEntry2."Reservation Status"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date"
- Source: Codeunit99000845.txt:3227
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Expected Receipt Date [Field 22, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry2."Expected Receipt Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry2."Expected Receipt Date"
  - Incoming path 3: CASE 
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry2."Expected Receipt Date"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.MakeConnection

IF condition: Quantity < 0
- Source: Codeunit99000845.txt:2697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry."Planning Flexibility" <> FromReservEntry."Planning Flexibility"::Unlimited
- Source: Codeunit99000845.txt:2704
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Planning Flexibility [Field 34, Option]
- Option member: Planning Flexibility::Unlimited - resolved; allowed values: Unlimited, None
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity < 0) = True
    - Unresolved incoming values: FromReservEntry."Planning Flexibility"
  - Incoming path 2: IF (Quantity < 0) = False
    - Unresolved incoming values: FromReservEntry."Planning Flexibility"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.MatchSurplus

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2640
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToTrack
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,0)
- Source: Codeunit99000845.txt:2664
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,1)
- Source: Codeunit99000845.txt:2666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.FIND(Search)
- Source: Codeunit99000845.txt:2668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '-' (source line 2659)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)
- Source: Codeunit99000845.txt:2671
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.ModifyActionMessage

IF condition: Delete
- Source: Codeunit99000845.txt:3261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Delete
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.FINDFIRST
- Source: Codeunit99000845.txt:3267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Delete) = True
    - Unresolved incoming values: ActionMessageEntry.FINDFIRST
  - Incoming path 2: IF (Delete) = False
    - Unresolved incoming values: ActionMessageEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.Quantity = 0
- Source: Codeunit99000845.txt:3269
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Delete) = True -> IF (ActionMessageEntry.FINDFIRST) = True
    - Unresolved incoming values: ActionMessageEntry.Quantity
  - Incoming path 2: IF (Delete) = False -> IF (ActionMessageEntry.FINDFIRST) = True
    - Unresolved incoming values: ActionMessageEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.QuantityTracked

IF condition: ReservEntry2.FINDFIRST
- Source: Codeunit99000845.txt:2558
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.QuantityTracked2

IF condition: NOT ReservEntry2.ISEMPTY
- Source: Codeunit99000845.txt:2577
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SaveItemTrackingAsSurplus

IF condition: QtyToSaveBase = 0
- Source: Codeunit99000845.txt:3773
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None
- Source: Codeunit99000845.txt:3776
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item Tracking [Field 6510, Option]
- Option member: Item Tracking::None - resolved; allowed values: None, Lot No., Lot and Serial No., Serial No.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True
    - Unresolved incoming values: ReservEntry."Item Tracking"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False
    - Unresolved incoming values: ReservEntry."Item Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000845.txt:3779
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToSaveBase * ReservEntry."Quantity (Base)" < 0
- Source: Codeunit99000845.txt:3782
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)"
- Source: Codeunit99000845.txt:3787
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3785)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3785)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3785)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToHandleThisLine < 0
- Source: Codeunit99000845.txt:3795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True
    - Unresolved incoming values: SignFactor, QtyToHandleThisLine
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True
    - Unresolved incoming values: SignFactor, QtyToHandleThisLine
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True
    - Unresolved incoming values: SignFactor, QtyToHandleThisLine
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToInvoiceThisLine < 0
- Source: Codeunit99000845.txt:3800
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True
    - Unresolved incoming values: SignFactor, QtyToInvoiceThisLine
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True
    - Unresolved incoming values: SignFactor, QtyToInvoiceThisLine
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True
    - Unresolved incoming values: SignFactor, QtyToInvoiceThisLine
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.Positive
- Source: Codeunit99000845.txt:3809
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True -> IF (SignFactor * QtyToInvoiceThisLine < 0) = True
    - Unresolved incoming values: SurplusEntry.Positive
  - Incoming path 2: IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True -> IF (SignFactor * QtyToInvoiceThisLine < 0) = True
    - Unresolved incoming values: SurplusEntry.Positive
  - Incoming path 3: IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True -> IF (SignFactor * QtyToInvoiceThisLine < 0) = True
    - Unresolved incoming values: SurplusEntry.Positive
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SaveTrackingSpecification

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2746
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')
- Source: Codeunit99000845.txt:2748
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: ReservEntry."Serial No.", ReservEntry."Lot No."
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False
    - Unresolved incoming values: ReservEntry."Serial No.", ReservEntry."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit99000845.txt:2752
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False -> IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 3: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) = False
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.UpdateDating

IF condition: CalcReservEntry2."Source Type" = DATABASE::"Planning Component"
- Source: Codeunit99000845.txt:3318
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:3321
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry2."Source Type" = DATABASE::"Requisition Line"
- Source: Codeunit99000845.txt:3324
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" "
- Source: Codeunit99000845.txt:3325
- Table field references:
  - ForReqLine -> Table 246 (Requisition Line).Planning Line Origin [Field 99000915, Option]
- Option member: Planning Line Origin:: - unverified; allowed values: [, Action Message, Planning, Order Planning]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True
    - Unresolved incoming values: ForReqLine."Planning Line Origin"
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True
    - Unresolved incoming values: ForReqLine."Planning Line Origin"
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True
    - Unresolved incoming values: ForReqLine."Planning Line Origin"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReservEntry.FINDFIRST
- Source: Codeunit99000845.txt:3331
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True
    - Unresolved incoming values: FilterReservEntry.FINDFIRST
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True
    - Unresolved incoming values: FilterReservEntry.FINDFIRST
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True
    - Unresolved incoming values: FilterReservEntry.FINDFIRST
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]
- Source: Codeunit99000845.txt:3334
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReservEntry.Positive
- Source: Codeunit99000845.txt:3338
- Table field references:
  - FilterReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False
    - Unresolved incoming values: FilterReservEntry.Positive
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False
    - Unresolved incoming values: FilterReservEntry.Positive
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False
    - Unresolved incoming values: FilterReservEntry.Positive
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReservEntry.FINDSET
- Source: Codeunit99000845.txt:3342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False -> IF (FilterReservEntry.Positive) = True
    - Unresolved incoming values: FilterReservEntry.FINDSET
  - Incoming path 2: IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False -> IF (FilterReservEntry.Positive) = True
    - Unresolved incoming values: FilterReservEntry.FINDSET
  - Incoming path 3: IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False -> IF (FilterReservEntry.Positive) = True
    - Unresolved incoming values: FilterReservEntry.FINDSET
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.AtSKU

IF condition: NOT FINDFIRST
- Source: Codeunit99000855.txt:35
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Components at Location" = ''
- Source: Codeunit99000855.txt:65
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MfgSetup."Components at Location" <> ''
- Source: Codeunit99000855.txt:66
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Components at Location [Field 39, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True
    - Unresolved incoming values: MfgSetup."Components at Location"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True
    - Unresolved incoming values: MfgSetup."Components at Location"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT("Safety Lead Time") = ''
- Source: Codeunit99000855.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(MfgSetup."Default Safety Lead Time") <> ''
- Source: Codeunit99000855.txt:73
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Default Safety Lead Time [Field 42, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = False -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 5530.UpdateItemRequestFields

IF condition: Item.GETFILTER("Location Filter") <> ''
- Source: Page5530.txt:470
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Variant Filter") <> ''
- Source: Page5530.txt:473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("Location Filter") <> '') = True
  - Incoming path 2: IF (Item.GETFILTER("Location Filter") <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.Lock

IF condition: "Item No." <> ''
- Source: Table337.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec2.FINDLAST
- Source: Table337.txt:263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item No." <> '') = True
    - Unresolved incoming values: Rec2.FINDLAST
  - Incoming path 2: IF ("Item No." <> '') = False
    - Unresolved incoming values: Rec2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.GetItem

IF condition: Item."No." <> "Item No."
- Source: Table83.txt:1801
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.GetUnitAmount

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')
- Source: Table83.txt:1865
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Table83.txt:1870
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.ReadGLSetup

IF condition: NOT GLSetupRead
- Source: Table83.txt:2095
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: Codeunit396.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:264
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:272
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: Codeunit396.txt:273
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit396.txt:278
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:291
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetPurchasesFilter2

IF condition: NOT HasGotPurchUserSetup
- Source: Codeunit5700.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotPurchUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Purchase Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:73
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Resp. Ctr. Filter [Field 5701, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Purchase Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7000.FindItemJnlLinePrice

IF condition: FoundSalesPrice OR            NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                 (CalledByFieldNo = FIELDNO("Variant Code")))
- Source: Codeunit7000.txt:103
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FoundSalesPrice, CalledByFieldNo, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.CalcBestDirectUnitCost

IF condition: FoundPurchPrice
- Source: Codeunit7010.txt:209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FoundPurchPrice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit7010.txt:218
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > CalcLineAmount(PurchPrice))
- Source: Codeunit7010.txt:224
- Table field references:
  - BestPurchPrice -> Table 7012 (Purchase Price).Direct Unit Cost [Field 5, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FoundPurchPrice) = False -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B…
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost", BestPurchPrice, PurchPrice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BestPurchPrice."Direct Unit Cost" = 0
- Source: Codeunit7010.txt:234
- Table field references:
  - BestPurchPrice -> Table 7012 (Purchase Price).Direct Unit Cost [Field 5, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') AND ("Currency Code" <> '')) OR                 ((B…
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost"
  - Incoming path 2: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = True
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost"
  - Incoming path 3: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = False
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PriceInSKU
- Source: Codeunit7010.txt:236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') AND ("Currency Code" <> '')) OR                 ((B… -> IF (BestPurchPrice."Direct Unit Cost" = 0) = True
    - PriceInSKU := PriceInSKU AND (SKU."Last Direct Cost" <> 0) (source line 235)
      - Depends on PriceInSKU assigned PriceInSKU AND (SKU."Last Direct Cost" <> 0) at line 235
      - Upstream SKU."Last Direct Cost" has no tracked assignment on this path
  - Incoming path 2: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = True -> IF (BestPurchPrice."Direct Unit Cost" = 0) = True
    - PriceInSKU := PriceInSKU AND (SKU."Last Direct Cost" <> 0) (source line 235)
      - Depends on PriceInSKU assigned PriceInSKU AND (SKU."Last Direct Cost" <> 0) at line 235
      - Upstream SKU."Last Direct Cost" has no tracked assignment on this path
  - Incoming path 3: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = False -> IF (BestPurchPrice."Direct Unit Cost" = 0) = True
    - PriceInSKU := PriceInSKU AND (SKU."Last Direct Cost" <> 0) (source line 235)
      - Depends on PriceInSKU assigned PriceInSKU AND (SKU."Last Direct Cost" <> 0) at line 235
      - Upstream SKU."Last Direct Cost" has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindPurchPrice

IF condition: NOT ShowAll
- Source: Codeunit7010.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit7010.txt:288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowAll) = True
  - Incoming path 2: IF (NOT ShowAll) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.SetCurrency

IF condition: PricesInCurrency
- Source: Codeunit7010.txt:329
- Assignment provenance: path_specific; symbolic only, not evaluated
    - PricesInCurrency := CurrencyCode2 <> '' (source line 328)
      - Upstream CurrencyCode2 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcQtyOnOutboundBins

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:2221
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutBoundFilter <> ''
- Source: Codeunit7312.txt:2228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2227)
      - Upstream Location has no tracked assignment on this path
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2227)
      - Upstream Location has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: Codeunit7312.txt:2236
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False
    - Unresolved incoming values: Location."Require Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:2243
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Qty. Outstanding (Base)" < QtyOnOutboundBins
- Source: Codeunit7312.txt:2253
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Outstanding (Base) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcReservQtyOnPicksShips

IF condition: ReservEntry.FINDSET
- Source: Codeunit7314.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FIND
- Source: Codeunit7314.txt:85
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempReservEntryBuffer.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FINDSET
- Source: Codeunit7314.txt:92
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = True
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
  - Incoming path 2: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = False
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CreateEntry

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:46
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertReservEntry."Quantity (Base)" = 0
- Source: Codeunit99000830.txt:47
- Table field references:
  - InsertReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True
    - Unresolved incoming values: InsertReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)
- Source: Codeunit99000830.txt:64
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
  - ReservEntry -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
  - Incoming path 3: IF (Status < Status::Surplus) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QtyToHandleAndInvoiceIsSet
- Source: Codeunit99000830.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:71
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QtyToHandleAndInvoiceIsSet
- Source: Codeunit99000830.txt:89
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Reservation
- Source: Codeunit99000830.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferredFromEntryNo = 0
- Source: Codeunit99000830.txt:97
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 2: IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Reservation
- Source: Codeunit99000830.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferredFromEntryNo = 0
- Source: Codeunit99000830.txt:111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 2: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 3: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecificationExists
- Source: Codeunit99000830.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 2: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecificationExists) = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CreateRemainingReservEntry

IF condition: OldReservEntry."Reservation Status" < OldReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000830.txt:234
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldReservEntry2.GET(OldReservEntry."Entry No.",NOT OldReservEntry.Positive)
- Source: Codeunit99000830.txt:235
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - OldReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldReservEntry."Reservation Status" < OldReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: OldReservEntry."Entry No.", OldReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000831.txt:883
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyActionMessage

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000831.txt:409
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:410
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order"
- Source: Codeunit99000831.txt:413
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: ReservEntry.Binding
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:414
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyActionMessageDating

IF condition: NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                             DATABASE::"Purchase Line"])
- Source: Codeunit99000831.txt:492
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.Positive
- Source: Codeunit99000831.txt:497
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True
    - Unresolved incoming values: ReservEntry.Positive
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False
    - Unresolved incoming values: ReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:501
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND           (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Reservation))
- Source: Codeunit99000831.txt:521
- Table field references:
  - ManufacturingSetup -> Table 99000765 (Manufacturing Setup).Default Dampener Period [Field 40, DateFormula]
  - ReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ManufacturingSetup."Default Dampener Period", ReservEntry.Binding, ReservEntry."Reservation Status"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ManufacturingSetup."Default Dampener Period", ReservEntry.Binding, ReservEntry."Reservation Status"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ManufacturingSetup."Default Dampener Period", ReservEntry.Binding, ReservEntry."Reservation Status"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstDate = 0D
- Source: Codeunit99000831.txt:529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True
    - Unresolved incoming values: FirstDate
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True
    - Unresolved incoming values: FirstDate
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True
    - Unresolved incoming values: FirstDate
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date"
- Source: Codeunit99000831.txt:533
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Expected Receipt Date [Field 22, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry."Expected Receipt Date"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry."Expected Receipt Date"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry."Expected Receipt Date"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None
- Source: Codeunit99000831.txt:536
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Planning Flexibility [Field 34, Option]
- Option member: Planning Flexibility::None - resolved; allowed values: Unlimited, None
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True
    - Unresolved incoming values: ReservEntry."Planning Flexibility"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True
    - Unresolved incoming values: ReservEntry."Planning Flexibility"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True
    - Unresolved incoming values: ReservEntry."Planning Flexibility"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ActionMessageEntry.FINDLAST
- Source: Codeunit99000831.txt:540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True -> IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 2: IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True -> IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 3: IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True -> IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcQtyOnInvtMovement

IF condition: WarehouseActivityLine.FIND('-')
- Source: Codeunit99000845.txt:3865
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.FieldFilterNeeded2

CASE condition: Field
- Source: Codeunit99000845.txt:2167
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit99000845.txt:2170
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0)
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingCode."SN Specific Tracking"
- Source: Codeunit99000845.txt:2176
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (1)
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldValue <> ''
- Source: Codeunit99000845.txt:2186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = True
    - FieldValue := ReservEntry."Lot No." (source line 2172)
      - Upstream ReservEntry."Lot No." has no tracked assignment on this path
  - Incoming path 2: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = False
    - FieldValue := ReservEntry."Lot No." (source line 2172)
      - Upstream ReservEntry."Lot No." has no tracked assignment on this path
  - Incoming path 3: CASE Field IN (1) -> IF (NOT ItemTrackingCode."SN Specific Tracking") = True
    - FieldValue := ReservEntry."Serial No." (source line 2178)
      - Upstream ReservEntry."Serial No." has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = True -> IF (FieldValue <> '') = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = False -> IF (FieldValue <> '') = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 3: CASE Field IN (1) -> IF (NOT ItemTrackingCode."SN Specific Tracking") = True -> IF (FieldValue <> '') = True
    - Unresolved incoming values: SearchForSupply
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = True -> IF (FieldValue <> '') = False
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = False -> IF (FieldValue <> '') = False
    - Unresolved incoming values: SearchForSupply
  - Incoming path 3: CASE Field IN (1) -> IF (NOT ItemTrackingCode."SN Specific Tracking") = True -> IF (FieldValue <> '') = False
    - Unresolved incoming values: SearchForSupply
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.FindDate

IF condition: NOT ReservEntry2.FINDSET
- Source: Codeunit99000845.txt:3283
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Which
- Source: Codeunit99000845.txt:3286
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRecord
- Source: Codeunit99000845.txt:3293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry2.FINDSET) = False -> CASE Which IN (0)
    - Unresolved incoming values: ReturnRecord
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRecord
- Source: Codeunit99000845.txt:3304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry2.FINDSET) = True -> CASE Which IN (0) -> IF (ReturnRecord) = True
    - Unresolved incoming values: ReturnRecord
  - Incoming path 2: IF (NOT ReservEntry2.FINDSET) = True -> CASE Which IN (0) -> IF (ReturnRecord) = False
    - Unresolved incoming values: ReturnRecord
  - Incoming path 3: IF (NOT ReservEntry2.FINDSET) = True -> CASE Which unmatched
    - Unresolved incoming values: ReturnRecord
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetAvailabilityFilter2

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2215
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmHeaderValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2952
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2954
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2967
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2969
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemJnlLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2890
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemLedgEntryValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2830
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobJnlLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2903
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2905
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobPlanningLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:3031
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3033
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePlanningCompValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2984
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2986
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderCompValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2937
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2939
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2918
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2920
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePurchLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2873
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2875
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceReqLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2858
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2860
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceSalesLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2843
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2845
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceServLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:3014
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3016
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceTransLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2999
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3001
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.AdjustInvalidSettings

IF condition: NOT TimebucketEnabled
- Source: Codeunit99000855.txt:172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TimebucketEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SafetyLeadTimeEnabled
- Source: Codeunit99000855.txt:174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True
    - Unresolved incoming values: SafetyLeadTimeEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False
    - Unresolved incoming values: SafetyLeadTimeEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SafetyStockQtyEnabled
- Source: Codeunit99000855.txt:176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True
    - Unresolved incoming values: SafetyStockQtyEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True
    - Unresolved incoming values: SafetyStockQtyEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False
    - Unresolved incoming values: SafetyStockQtyEnabled
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReorderPointEnabled
- Source: Codeunit99000855.txt:178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReorderQuantityEnabled
- Source: Codeunit99000855.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MaximumInventoryEnabled
- Source: Codeunit99000855.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MinimumOrderQtyEnabled
- Source: Codeunit99000855.txt:184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MaximumOrderQtyEnabled
- Source: Codeunit99000855.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - Incoming path 2: IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - Incoming path 3: IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OrderMultipleEnabled
- Source: Codeunit99000855.txt:188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - Incoming path 2: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - Incoming path 3: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReschedulingPeriodEnabled
- Source: Codeunit99000855.txt:190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - Incoming path 2: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - Incoming path 3: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LotAccumulationPeriodEnabled
- Source: Codeunit99000855.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - Incoming path 2: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - Incoming path 3: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DampenerPeriodEnabled
- Source: Codeunit99000855.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - Incoming path 2: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - Incoming path 3: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DampenerQuantityEnabled
- Source: Codeunit99000855.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - Incoming path 2: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - Incoming path 3: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OverflowLevelEnabled
- Source: Codeunit99000855.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - Incoming path 2: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - Incoming path 3: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000855.txt:84
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.GetMfgSetUp

IF condition: NOT HasGotMfgSetUp
- Source: Codeunit99000855.txt:90
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotMfgSetUp
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.RetrieveCosts

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')
- Source: Table83.txt:2105
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StockkeepingUnit.GET("Location Code","Item No.","Variant Code")
- Source: Table83.txt:2112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True
  - Incoming path 2: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Table83.txt:2117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> IF (StockkeepingUnit.GET("Location Code","Item No.","Variant Code")) = True
  - Incoming path 2: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = False -> IF (StockkeepingUnit.GET("Location Code","Item No.","Variant Code")) = True
  - Incoming path 3: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> IF (StockkeepingUnit.GET("Location Code","Item No.","Variant Code")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" <> Item."Costing Method"::Standard
- Source: Table83.txt:2120
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> IF (StockkeepingUnit.GET("Location Code","Item No.","Variant Code")) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = False -> IF (StockkeepingUnit.GET("Location Code","Item No.","Variant Code")) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR          ("Item Charge No." <> '')) = True -> IF (StockkeepingUnit.GET("Location Code","Item No.","Variant Code")) = False -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Item."Costing Method"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 21 | 1 |
| Table 5767 — Warehouse Activity Line | DELETE | 7 | 0 |
| Table 99000849 — Action Message Entry | DELETE | 3 | 0 |
| Table 338 — Entry Summary | DELETEALL | 1 | 0 |
| Table 5767 — Warehouse Activity Line | DELETEALL | 1 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 1 | 1 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 2 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7030 — Campaign Target Group | DELETEALL | 1 | 0 |
| Table 753 — Standard Item Journal Line | DELETEALL | 3 | 0 |
| Table 83 — Item Journal Line | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 7 | 0 |
| Table 233 — Item Journal Batch | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 14 | 1 |
| Table 338 — Entry Summary | INSERT | 2 | 0 |
| Table 5766 — Warehouse Activity Header | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | INSERT | 4 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 1 | 1 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 2 | 0 |
| Table 7012 — Purchase Price | INSERT | 1 | 0 |
| Table 7014 — Purchase Line Discount | INSERT | 1 | 0 |
| Table 7030 — Campaign Target Group | INSERT | 3 | 0 |
| Table 752 — Standard Item Journal | INSERT | 1 | 0 |
| Table 753 — Standard Item Journal Line | INSERT | 1 | 0 |
| Table 82 — Item Journal Template | INSERT | 1 | 0 |
| Table 83 — Item Journal Line | INSERT | 2 | 1 |
| Table 99000849 — Action Message Entry | INSERT | 3 | 0 |
| Table 27 — Item | MODIFY | 1 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 337 — Reservation Entry | MODIFY | 32 | 1 |
| Table 338 — Entry Summary | MODIFY | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFY | 2 | 1 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 1 | 1 |
| Table 752 — Standard Item Journal | MODIFY | 1 | 0 |
| Table 99000849 — Action Message Entry | MODIFY | 2 | 0 |
| Table 83 — Item Journal Line | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 26 | 0 |
| Table 1012 — Job Resource Price | READ | 28 | 0 |
| Table 1013 — Job Item Price | READ | 20 | 0 |
| Table 1014 — Job G/L Account Price | READ | 14 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 0 |
| Table 14 — Location | READ | 17 | 1 |
| Table 156 — Resource | READ | 4 | 0 |
| Table 167 — Job | READ | 9 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 3 | 0 |
| Table 23 — Vendor | READ | 4 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 15 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 27 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 97 | 1 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 1 |
| Table 313 — Inventory Setup | READ | 2 | 1 |
| Table 32 — Item Ledger Entry | READ | 113 | 1 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 392 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 10 | 0 |
| Table 37 — Sales Line | READ | 35 | 0 |
| Table 38 — Purchase Header | READ | 9 | 0 |
| Table 39 — Purchase Line | READ | 31 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 480 — Dimension Set Entry | READ | 5 | 0 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5050 — Contact | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 18 | 0 |
| Table 5405 — Production Order | READ | 9 | 0 |
| Table 5406 — Prod. Order Line | READ | 35 | 0 |
| Table 5407 — Prod. Order Component | READ | 41 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 5 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 8 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 30 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 152 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 9 | 1 |
| Table 5802 — Value Entry | READ | 9 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 6 | 0 |
| Table 5902 — Service Line | READ | 26 | 0 |
| Table 5905 — Service Cost | READ | 1 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5991 — Service Shipment Line | READ | 5 | 0 |
| Table 6502 — Item Tracking Code | READ | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 14 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 14 | 1 |
| Table 7302 — Bin Content | READ | 65 | 0 |
| Table 7303 — Bin Type | READ | 2 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 9 | 0 |
| Table 7312 — Warehouse Entry | READ | 52 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 2 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 17 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 3 | 0 |
| Table 7354 — Bin | READ | 13 | 0 |
| Table 752 — Standard Item Journal | READ | 5 | 0 |
| Table 753 — Standard Item Journal Line | READ | 11 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 26 | 0 |
| Table 83 — Item Journal Line | READ | 62 | 1 |
| Table 900 — Assembly Header | READ | 26 | 0 |
| Table 901 — Assembly Line | READ | 32 | 0 |
| Table 91 — User Setup | READ | 9 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 5 | 0 |
| Table 98 — General Ledger Setup | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 5 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 5 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 17 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 1003 — Job Planning Line | REF | 14 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 5 | 0 |
| Table 210 — Job Journal Line | REF | 9 | 0 |
| Table 246 — Requisition Line | REF | 22 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 32 — Item Ledger Entry | REF | 36 | 0 |
| Table 37 — Sales Line | REF | 31 | 0 |
| Table 39 — Purchase Line | REF | 29 | 0 |
| Table 5406 — Prod. Order Line | REF | 29 | 0 |
| Table 5407 — Prod. Order Component | REF | 35 | 0 |
| Table 5741 — Transfer Line | REF | 25 | 0 |
| Table 5902 — Service Line | REF | 18 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 29 | 0 |
| Table 900 — Assembly Header | REF | 17 | 0 |
| Table 901 — Assembly Line | REF | 23 | 0 |
| Table 99000754 — Work Center | REF | 5 | 0 |
| Table 99000829 — Planning Component | REF | 18 | 0 |
| Table 14 — Location | RELATION | 16 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 5 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 2 | 0 |
| Table 233 — Item Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 29 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 2 | 0 |
| Table 337 — Reservation Entry | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 4 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 1 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5407 — Prod. Order Component | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 4 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 82 — Item Journal Template | RELATION | 3 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 99000750 — Work Shift | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000761 — Stop | RELATION | 1 | 0 |
| Table 99000762 — Scrap | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 1 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 1 | 0 |
| Table 83 — Item Journal Line | RENAME | 1 | 0 |
| Table 27 — Item | SOURCE | 4 | 0 |
| Table 5531 — Inventory Page Data | SOURCE | 1 | 0 |
| Table 5870 — BOM Buffer | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 27 — Item | VALIDATE | 1 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 337 — Reservation Entry | VALIDATE | 26 | 1 |
| Table 5766 — Warehouse Activity Header | VALIDATE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VALIDATE | 3 | 0 |
| Table 82 — Item Journal Template | VALIDATE | 2 | 0 |
| Table 83 — Item Journal Line | VALIDATE | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 19 | 0 |
| Table 1012 — Job Resource Price | VAR | 7 | 0 |
| Table 1013 — Job Item Price | VAR | 4 | 0 |
| Table 1014 — Job G/L Account Price | VAR | 4 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 14 — Location | VAR | 23 | 1 |
| Table 156 — Resource | VAR | 4 | 0 |
| Table 167 — Job | VAR | 7 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 201 — Resource Price | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 18 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 12 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 16 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 77 | 1 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 1 |
| Table 313 — Inventory Setup | VAR | 2 | 1 |
| Table 32 — Item Ledger Entry | VAR | 30 | 1 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 18 | 0 |
| Table 337 — Reservation Entry | VAR | 193 | 1 |
| Table 338 — Entry Summary | VAR | 15 | 0 |
| Table 339 — Item Application Entry | VAR | 2 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 19 | 0 |
| Table 37 — Sales Line | VAR | 30 | 0 |
| Table 38 — Purchase Header | VAR | 18 | 0 |
| Table 39 — Purchase Line | VAR | 23 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 4 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 6 | 0 |
| Table 5405 — Production Order | VAR | 7 | 0 |
| Table 5406 — Prod. Order Line | VAR | 22 | 0 |
| Table 5407 — Prod. Order Component | VAR | 24 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 7 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 14 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 5 | 0 |
| Table 5741 — Transfer Line | VAR | 11 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 3 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 36 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 10 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5874 — BOM Warning Log | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 14 | 0 |
| Table 5902 — Service Line | VAR | 21 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 11 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 8 | 0 |
| Table 7004 — Sales Line Discount | VAR | 6 | 0 |
| Table 7012 — Purchase Price | VAR | 5 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 4 | 0 |
| Table 7030 — Campaign Target Group | VAR | 2 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 6 | 1 |
| Table 7302 — Bin Content | VAR | 25 | 0 |
| Table 7303 — Bin Type | VAR | 3 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 11 | 0 |
| Table 7312 — Warehouse Entry | VAR | 13 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 11 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 5 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 3 | 0 |
| Table 7354 — Bin | VAR | 5 | 0 |
| Table 752 — Standard Item Journal | VAR | 8 | 0 |
| Table 753 — Standard Item Journal Line | VAR | 7 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 82 — Item Journal Template | VAR | 7 | 0 |
| Table 83 — Item Journal Line | VAR | 69 | 0 |
| Table 900 — Assembly Header | VAR | 20 | 0 |
| Table 901 — Assembly Line | VAR | 20 | 0 |
| Table 91 — User Setup | VAR | 4 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 99000754 — Work Center | VAR | 3 | 0 |
| Table 99000758 — Machine Center | VAR | 3 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 4 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 11 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 9 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | WRITE | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 337 — Reservation Entry | WRITE | 67 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 14 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 2 | 1 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 5 | 0 |
| Table 7002 — Sales Price | WRITE | 2 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 2 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 2 | 0 |
| Table 7030 — Campaign Target Group | WRITE | 4 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 1 | 1 |
| Table 752 — Standard Item Journal | WRITE | 2 | 0 |
| Table 753 — Standard Item Journal Line | WRITE | 4 | 0 |
| Table 82 — Item Journal Template | WRITE | 1 | 0 |
| Table 83 — Item Journal Line | WRITE | 6 | 1 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.CalcReservedQtyOnPick | STANDARD_UNCHANGED | Codeunit 7312.CalcQtyOnOutboundBins | MODIFIED_STANDARD |
| Codeunit 99000845.CheckQuantityIsCompletelyReleased | STANDARD_UNCHANGED | Table 337.TextCaption | MODIFIED_STANDARD |
| Codeunit 99000845.DeleteItemTrackingConfirm | STANDARD_UNCHANGED | Table 337.TextCaption | MODIFIED_STANDARD |
| Codeunit 99000845.DeleteReservEntries2 | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.MatchSurplus | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Page 40.CurrentJnlBatchNameOnAfterVali | MODIFIED_STANDARD | Codeunit 240.SetName | STANDARD_UNCHANGED |
| Table 752.CopyItemJnlFromStdJnl | STANDARD_UNCHANGED | Table 83.RecalculateUnitAmount | MODIFIED_STANDARD |
| Table 752.CopyItemJnlFromStdJnl | STANDARD_UNCHANGED | Table 83.SetUpNewLine | MODIFIED_STANDARD |
| Table 83.GetUnitAmount | MODIFIED_STANDARD | Codeunit 7000.FindItemJnlLinePrice | STANDARD_UNCHANGED |
| Table 83.RecalculateUnitAmount | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 83.SetUpNewLine | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |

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

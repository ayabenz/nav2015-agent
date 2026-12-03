# NAV Business Process: Page 393

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 393`
- Maximum call depth: `2`
- Procedures discovered: `31`
- CALL edges: `33`
- Procedures with condition analysis: `31`
- Table metadata loaded: `92`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 31 |
| Call edges | 33 |
| Tables referenced | 92 |
| Unresolved call targets | 0 |
| Table usage READ | 819 |
| Table usage REF | 166 |
| Table usage SOURCE | 2 |
| Table usage VAR | 498 |
| Table usage WRITE | 28 |
| Source effect commit | 3 |
| Source effect error | 2 |
| Source effect exit | 17 |
| Source effect object_run | 3 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 28 |
| Source effect record_lookup | 5 |
| Source effect record_validation | 3 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Page 393.CurrentJnlBatchNameOnAfterVali

- Depth: 0
- Call path: Page 393.CurrentJnlBatchNameOnAfterVali
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 228.PrintItemJnlLine

- Depth: 1
- Call path: Page 393 → Codeunit 228.PrintItemJnlLine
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
- Call path: Page 393 → Codeunit 240.CheckName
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
- Call path: Page 393 → Codeunit 240.GetItem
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
- Call path: Page 393 → Codeunit 240.LookupName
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
- Call path: Page 393 → Codeunit 240.OpenJnl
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
- Call path: Page 393.CurrentJnlBatchNameOnAfterVali → Codeunit 240.SetName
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
- Call path: Page 393 → Codeunit 240.TemplateSelection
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
- Call path: Page 393 → Codeunit 353.ByBOM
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
- Call path: Page 393 → Codeunit 353.ByEvent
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
- Call path: Page 393 → Codeunit 353.ByLocation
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
- Call path: Page 393 → Codeunit 353.ByPeriod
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
- Call path: Page 393 → Codeunit 353.ByVariant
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine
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

### Codeunit 7302.CheckItemJnlLineLocation

- Depth: 1
- Call path: Page 393 → Codeunit 7302.CheckItemJnlLineLocation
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
- Call path: Page 393 → Codeunit 99000835.DeleteLine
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
- Call path: Page 393 → Codeunit 99000835.DeleteLineConfirm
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

### Report 7391.InitializeItemJournalLine

- Depth: 1
- Call path: Page 393 → Report 7391.InitializeItemJournalLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1792345` — `ItemJournalLine.SETRANGE("Journal Template Name",ItemJournalLine2."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1792346` — `ItemJournalLine.SETRANGE("Journal Batch Name",ItemJournalLine2."Journal Batch Name");`

---

### Codeunit 240.CheckTemplateName

- Depth: 2
- Call path: Page 393 → Codeunit 240.OpenJnl → Codeunit 240.CheckTemplateName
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.FilterItem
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByBOMLevel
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByDate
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByEvent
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailByLoc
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
- Call path: Page 393 → Codeunit 353.ShowItemAvailFromItemJnlLine → Codeunit 353.ShowItemAvailVariant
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

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Page 393 → Codeunit 7302.CheckItemJnlLineLocation → Codeunit 7302.GetLocation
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
- Call path: Page 393 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000835.ReservEntryExist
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
- Call path: Page 393 → Codeunit 99000835.DeleteLineConfirm → Codeunit 99000845.DeleteItemTrackingConfirm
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
- Call path: Page 393 → Codeunit 99000835.DeleteLine → Codeunit 99000845.DeleteReservEntries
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
- Call path: Page 393 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemJnlLine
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
- Call path: Page 393 → Codeunit 99000835.DeleteLine → Codeunit 99000845.SetItemTrackingHandling
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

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

### Report 7391.InitializeItemJournalLine

IF condition: ItemJournalLine.FINDLAST
- Source: AllObjects.txt:1792347
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJournalLine.FINDLAST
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 22 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 6 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 3 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 10 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 36 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 18 | 0 |
| Table 337 — Reservation Entry | READ | 186 | 0 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 10 | 0 |
| Table 37 — Sales Line | READ | 33 | 0 |
| Table 38 — Purchase Header | READ | 9 | 0 |
| Table 39 — Purchase Line | READ | 29 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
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
| Table 5741 — Transfer Line | READ | 31 | 0 |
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
| Table 7302 — Bin Content | READ | 42 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 7312 — Warehouse Entry | READ | 8 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 5 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 4 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7347 — Internal Movement Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 11 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 21 | 0 |
| Table 83 — Item Journal Line | READ | 26 | 0 |
| Table 900 — Assembly Header | READ | 23 | 0 |
| Table 901 — Assembly Line | READ | 27 | 0 |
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
| Table 83 — Item Journal Line | REF | 15 | 0 |
| Table 900 — Assembly Header | REF | 10 | 0 |
| Table 901 — Assembly Line | REF | 11 | 0 |
| Table 99000829 — Planning Component | REF | 9 | 0 |
| Table 7302 — Bin Content | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 7 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 8 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 6 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 9 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 43 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 9 | 0 |
| Table 336 — Tracking Specification | VAR | 11 | 0 |
| Table 337 — Reservation Entry | VAR | 79 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 36 — Sales Header | VAR | 8 | 0 |
| Table 37 — Sales Line | VAR | 17 | 0 |
| Table 38 — Purchase Header | VAR | 7 | 0 |
| Table 39 — Purchase Line | VAR | 10 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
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
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 5 | 0 |
| Table 5741 — Transfer Line | VAR | 10 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 13 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 4 | 0 |
| Table 5902 — Service Line | VAR | 9 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 9 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 10 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 2 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7346 — Internal Movement Header | VAR | 2 | 0 |
| Table 7347 — Internal Movement Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 82 — Item Journal Template | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 50 | 0 |
| Table 900 — Assembly Header | VAR | 12 | 0 |
| Table 901 — Assembly Line | VAR | 10 | 0 |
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
| Table 337 — Reservation Entry | WRITE | 12 | 0 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 82 — Item Journal Template | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 10 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 393.CurrentJnlBatchNameOnAfterVali | MODIFIED_STANDARD | Codeunit 240.SetName | STANDARD_UNCHANGED |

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

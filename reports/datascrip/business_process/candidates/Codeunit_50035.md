# NAV Business Process: Codeunit 50035

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50035`
- Maximum call depth: `2`
- Procedures discovered: `129`
- CALL edges: `175`
- Procedures with condition analysis: `129`
- Table metadata loaded: `105`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 129 |
| Call edges | 175 |
| Tables referenced | 104 |
| Unresolved call targets | 0 |
| Table usage READ | 1509 |
| Table usage REF | 434 |
| Table usage RELATION | 37 |
| Table usage VAR | 736 |
| Table usage WRITE | 148 |
| Source effect commit | 1 |
| Source effect error | 21 |
| Source effect exit | 138 |
| Source effect message | 5 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 249 |
| Source effect record_lookup | 26 |
| Source effect record_validation | 41 |
| Source effect record_write | 88 |

## 3. Procedure call paths

### Codeunit 50035.AddModifyRec

- Depth: 0
- Call path: Codeunit 50035.AddModifyRec
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1850` — `TrackSpec.VALIDATE("Quantity (Base)",SourceQuantityArray[1]);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1851` — `TrackSpec.VALIDATE("Qty. to Handle (Base)",SourceQuantityArray[2]);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1852` — `TrackSpec.VALIDATE("Qty. to Invoice (Base)",SourceQuantityArray[3]);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1853` — `TrackSpec.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1856` — `TempItemTrackLineModify.INSERT;`

---

### Codeunit 50035.AddReservEntriesToTempRecSet

- Depth: 0
- Call path: Codeunit 50035.AddReservEntriesToTempRecSet
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:326` — `TempReservEntry.INSERT;`
- **record_write** — IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:343` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 50035.AddToGlobalRecordSet

- Depth: 0
- Call path: Codeunit 50035.AddToGlobalRecordSet
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:353-355` — `WITH TrackSpec DO BEGIN

      TempTrackingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (TempTrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:357-358` — `REPEAT
          TempTrackingSpecification.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:359` — `TempTrackingSpecification.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:360-361` — `TempTrackingSpecification.CALCSUMS("Quantity (Base)","Qty. to Handle (Base)",
            "Qty. to Invoice (Base)","Quantity Handled (Base)","Quantity Invoiced (Base)");`
- **record_write** — IF ("Buffer Status" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:386` — `xTempItemTrackingLine.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:388` — `TempTrackingSpecification.FIND('+');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:389` — `TempTrackingSpecification.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:390` — `TempTrackingSpecification.SETRANGE("Serial No.");`

---

### Codeunit 50035.AssignLotNo

- Depth: 0
- Call path: Codeunit 50035.AssignLotNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1258` — `Item.TESTFIELD("Lot Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1266` — `TempItemTrackLineInsert.INSERT;`

---

### Codeunit 50035.AssignLotNo2

- Depth: 0
- Call path: Codeunit 50035.AssignLotNo2
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.AssignLotNoDate

- Depth: 0
- Call path: Codeunit 50035.AssignLotNoDate
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1840` — `TempItemTrackLineInsert.INSERT;`

---

### Codeunit 50035.AssignSerialNo

- Depth: 0
- Call path: Codeunit 50035.AssignSerialNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (QtyToCreate MOD 1 <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1193` — `ERROR(Text008);`

---

### Codeunit 50035.AssignSerialNoBatch

- Depth: 0
- Call path: Codeunit 50035.AssignSerialNoBatch
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1211-1213` — `WITH TrackSpec DO BEGIN
      IF QtyToCreate <= 0 THEN
        ERROR(Text009);`
- **error** — IF (QtyToCreate MOD 1 <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1215` — `ERROR(Text008);`
- **record_validation** — IF (CreateLotNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1221` — `Item.TESTFIELD("Lot Nos.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1225` — `Item.TESTFIELD("Serial Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1233` — `TempItemTrackLineInsert.INSERT;`

---

### Codeunit 50035.BinContentItemTrackingInsert

- Depth: 0
- Call path: Codeunit 50035.BinContentItemTrackingInsert
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.CalculateSums

- Depth: 0
- Call path: Codeunit 50035.CalculateSums
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.CheckLine

- Depth: 0
- Call path: Codeunit 50035.CheckLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:487` — `ERROR(Text002,Text003)`
- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:489` — `ERROR(Text002,Text004);`

---

### Codeunit 50035.CollectPostedOutputEntries

- Depth: 0
- Call path: Codeunit 50035.CollectPostedOutputEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5409 | READ | 4 |
| Table 5406 | REF | 2 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1117` — `EXIT;`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1122` — `ProdOrderRoutingLine.SETRANGE(Status,TrackingSpecification."Source Subtype");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1123` — `ProdOrderRoutingLine.SETRANGE("Prod. Order No.",TrackingSpecification."Source ID");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1124` — `ProdOrderRoutingLine.SETRANGE("Routing Reference No.",TrackingSpecification."Source Prod. Order Line");`

---

### Codeunit 50035.CollectPostedTransferEntries

- Depth: 0
- Call path: Codeunit 50035.CollectPostedTransferEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 7 |
| Table 5741 | REF | 1 |
| Table 5745 | REF | 1 |
| Table 5747 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1075` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1077` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1078` — `ItemEntryRelation.SETRANGE("Order No.",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1079` — `ItemEntryRelation.SETRANGE("Order Line No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1084` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Shipment Line");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1088` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Receipt Line");`
- **record_lookup** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1093-1094` — `REPEAT
          ItemLedgerEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1105` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 50035.CreateCustomizedSN

- Depth: 0
- Call path: Codeunit 50035.CreateCustomizedSN
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.CreateCustomizedSNBatch

- Depth: 0
- Call path: Codeunit 50035.CreateCustomizedSNBatch
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.DeleteTrackingLine

- Depth: 0
- Call path: Codeunit 50035.DeleteTrackingLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.EntriesAreIdentical

- Depth: 0
- Call path: Codeunit 50035.EntriesAreIdentical
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:597` — `EXIT(IdenticalArray[1] AND IdenticalArray[2]);`

---

### Codeunit 50035.F6LookupAvailable

- Depth: 0
- Call path: Codeunit 50035.F6LookupAvailable
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.GetItem

- Depth: 0
- Call path: Codeunit 50035.GetItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:451` — `Item.GET(ItemNo);`
- **record_validation** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:452` — `Item.TESTFIELD("Item Tracking Code");`
- **record_lookup** — IF (Item."No." <> ItemNo) THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:454` — `ItemTrackingCode.GET(Item."Item Tracking Code");`

---

### Codeunit 50035.InsertTrackingLine

- Depth: 0
- Call path: Codeunit 50035.InsertTrackingLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.LookupAvailable

- Depth: 0
- Call path: Codeunit 50035.LookupAvailable
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.LotSnAvailable

- Depth: 0
- Call path: Codeunit 50035.LotSnAvailable
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1610` — `EXIT(ItemTrackingDataCollection.LotSNAvailable(TrackingSpecification,LookupMode));`

---

### Codeunit 50035.ModifyFieldsWithinFilter

- Depth: 0
- Call path: Codeunit 50035.ModifyFieldsWithinFilter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:964` — `ReservEntry1.MODIFY;`

---

### Codeunit 50035.ModifyTrackingLine

- Depth: 0
- Call path: Codeunit 50035.ModifyTrackingLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.ModifyTrackingSpecification

- Depth: 0
- Call path: Codeunit 50035.ModifyTrackingSpecification
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.NextEntryNo

- Depth: 0
- Call path: Codeunit 50035.NextEntryNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:610` — `EXIT(LastEntryNo);`

---

### Codeunit 50035.OpenForm

- Depth: 0
- Call path: Codeunit 50035.OpenForm
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.QtySignFactor

- Depth: 0
- Call path: Codeunit 50035.QtySignFactor
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SourceQuantityArray[1] < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1424` — `EXIT(-1)`
- **exit** — IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1426` — `EXIT(1)`

---

### Codeunit 50035.QtyToHandleAndInvoiceChanged

- Depth: 0
- Call path: Codeunit 50035.QtyToHandleAndInvoiceChanged
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:602-604` — `EXIT(
        (ReservEntry1."Qty. to Handle (Base)" <> ReservEntry2."Qty. to Handle (Base)") OR
        (ReservEntry1."Qty. to Invoice (Base)" <> ReservEntry2."Qty. to Invoice (Base)"));`

---

### Codeunit 50035.ReestablishReservations

- Depth: 0
- Call path: Codeunit 50035.ReestablishReservations
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1675` — `TempItemTrackLineReserv.DELETEALL;`

---

### Codeunit 50035.RegisterChange

- Depth: 0
- Call path: Codeunit 50035.RegisterChange
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 27

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 6 |

**Source-level effects by branch**

- **exit** — CASE (ChangeType) = ChangeType::Insert → IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR
               ((OldTrackingSpecification."Lot No." = '') AND
                (OldTrackingSpecification."Serial No." = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:779` — `EXIT(TRUE);`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:780` — `TempReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:781` — `TempReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:788` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:789` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_write** — CASE (ChangeType) = ChangeType::Insert → IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:795` — `TempItemTrackLineReserv.INSERT;`
- **exit** — CASE (ChangeType) = ChangeType::Insert → IF (OldTrackingSpecification."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:799` — `EXIT(TRUE);`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:835` — `ReservEntry1.SETRANGE("Lot No.",ReservEntry1."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:836` — `ReservEntry1.SETRANGE("Serial No.",ReservEntry1."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:837` — `ReservEntry1.SETFILTER("Entry No.",'<>%1',ReservEntry1."Entry No.");`
- **exit** — CASE (ChangeType) = ChangeType::Modify → IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:854` — `EXIT(QtyToHandleAndInvoiceChanged(ReservEntry1,ReservEntry2));`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:859` — `TempReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:860` — `TempReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:868` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:869` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_write** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN → IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:875` — `TempItemTrackLineReserv.INSERT;`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:885` — `TempReservEntry.SETRANGE("Serial No.",OldTrackingSpecification."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:886` — `TempReservEntry.SETRANGE("Lot No.",OldTrackingSpecification."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:898` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:899` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:910` — `ReservEntry1.SETRANGE("Lot No.",ReservEntry1."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:911` — `ReservEntry1.SETRANGE("Serial No.",ReservEntry1."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:913` — `TempReservEntry.SETRANGE("Serial No.",OldTrackingSpecification."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:914` — `TempReservEntry.SETRANGE("Lot No.",OldTrackingSpecification."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:925` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:926` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) ELSE → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:932` — `ReservEntry1.SETRANGE("Reservation Status");`

---

### Codeunit 50035.RegisterItemTrackingLines

- Depth: 0
- Call path: Codeunit 50035.RegisterItemTrackingLines
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 4 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1433-1435` — `WITH TrackSpec DO BEGIN

      SourceSpecification.TESTFIELD("Source Type");`
- **record_filter** — IF (NOT CalledFromSynchWhseItemTrkg) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1437` — `TempSpecification.RESET;`
- **exit** — IF (NOT TempSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1439` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1448` — `tblTotalItemTracking.SETRANGE(tblTotalItemTracking."Item No.", "Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1449` — `tblTotalItemTracking.SETRANGE(tblTotalItemTracking."Source ID", "Source ID");`
- **error** — IF (UpdateUndefinedQty) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1497-1498` — `ERROR(Text014,TotalItemTrackingLine."Quantity (Base)",
          LOWERCASE(TempReservEntry.TextCaption),SourceQuantityArray[1]);`

---

### Codeunit 50035.ReserveItemTrackingLine

- Depth: 0
- Call path: Codeunit 50035.ReserveItemTrackingLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SelectEntries

- Depth: 0
- Call path: Codeunit 50035.SelectEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1627-1632` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1627-1632` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1635` — `TempItemTrackLineInsert.MODIFY;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1638` — `TempItemTrackLineModify.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1644` — `TempItemTrackLineInsert.INSERT;`

---

### Codeunit 50035.SetBlockCommit

- Depth: 0
- Call path: Codeunit 50035.SetBlockCommit
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetCalledFromSynchWhseItemTrkg

- Depth: 0
- Call path: Codeunit 50035.SetCalledFromSynchWhseItemTrkg
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetControls

- Depth: 0
- Call path: Codeunit 50035.SetControls
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetFilters

- Depth: 0
- Call path: Codeunit 50035.SetFilters
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

---

### Codeunit 50035.SetFormRunMode

- Depth: 0
- Call path: Codeunit 50035.SetFormRunMode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetInbound

- Depth: 0
- Call path: Codeunit 50035.SetInbound
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetQtyToHandleAndInvoice

- Depth: 0
- Call path: Codeunit 50035.SetQtyToHandleAndInvoice
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 4 |
| Table 337 | READ | 6 |
| Table 336 | WRITE | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (IsCorrection) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:979` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:992` — `ReservEntry1.SETRANGE("Lot No.",ReservEntry1."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:993` — `ReservEntry1.SETRANGE("Serial No.",ReservEntry1."Serial No.");`
- **record_filter** — IF ((TrackingSpecification."Lot No." <> '') OR
         (TrackingSpecification."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:998` — `TrackingSpecification.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF ((TrackingSpecification."Lot No." <> '') OR
         (TrackingSpecification."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:999` — `TrackingSpecification.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_write** — IF ((TrackingSpecification."Lot No." <> '') OR
         (TrackingSpecification."Serial No." <> '')) THEN → IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1017` — `TrackingSpecification.MODIFY;`
- **record_filter** — IF (TrackingSpecification."Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1028-1031` — `FOR ReservEntry1."Reservation Status" := ReservEntry1."Reservation Status"::Reservation TO
          ReservEntry1."Reservation Status"::Prospect
        DO BEGIN
          ReservEntry1.SETRANGE("Reservation Status",ReservEntry1."Reservation Status");`
- **record_write** — IF (TrackingSpecification."Lot No." <> '') THEN → IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR
                 (ReservEntry1."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) AND NOT ReservEntry1.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1047` — `ReservEntry1.MODIFY;`
- **record_write** — IF (ReservEntry1.FIND('-')) THEN → IF ((ReservEntry1."Qty. to Handle (Base)" <> TotalQtyToHandle) OR
             (ReservEntry1."Qty. to Invoice (Base)" <> TotalQtyToInvoice) AND NOT ReservEntry1.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1064` — `ReservEntry1.MODIFY;`

---

### Codeunit 50035.SetSecondSourceQuantity

- Depth: 0
- Call path: Codeunit 50035.SetSecondSourceQuantity
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | REF | 1 |
| Table 7321 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (SecondSourceQuantityArray[1]) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:310` — `EXIT;`

---

### Codeunit 50035.SetSecondSourceRowID

- Depth: 0
- Call path: Codeunit 50035.SetSecondSourceRowID
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetShipmentView

- Depth: 0
- Call path: Codeunit 50035.SetShipmentView
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetSource

- Depth: 0
- Call path: Codeunit 50035.SetSource
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 26

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |
| Table 337 | READ | 13 |
| Table 210 | REF | 2 |
| Table 246 | REF | 2 |
| Table 32 | REF | 2 |
| Table 37 | REF | 2 |
| Table 39 | REF | 2 |
| Table 5406 | REF | 2 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 4 |
| Table 5902 | REF | 2 |
| Table 83 | REF | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:112` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:113` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:114` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:115` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:117` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:197-199` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:201` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:202` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:203` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:204` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:205` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:206` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ("Whse. Shipment View") THEN → IF ("Whse. Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:212` — `ReservEntry.SETRANGE("Whse. Shipment No.", "Whse. Shipment No.");`
- **record_filter** — IF ("Whse. Shipment View") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:215` — `ReservEntry.SETRANGE("Whse. Shipment No.", '');`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:223` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:225` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:226` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:227` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:236-238` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:240` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:241` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:242` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:243` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:244` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:245` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:250` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 50035.SetWarehouseShipment

- Depth: 0
- Call path: Codeunit 50035.SetWarehouseShipment
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SynchronizeLinkedSources

- Depth: 0
- Call path: Codeunit 50035.SynchronizeLinkedSources
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrentSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1510` — `EXIT(FALSE);`
- **exit** — IF (SecondSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1512` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1515` — `EXIT(TRUE);`

---

### Codeunit 50035.TempItemTrackingDef

- Depth: 0
- Call path: Codeunit 50035.TempItemTrackingDef
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.TempRecIsValid

- Depth: 0
- Call path: Codeunit 50035.TempRecIsValid
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:541` — `TempReservEntry.SETCURRENTKEY("Entry No.",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:542` — `ReservEntry.SETCURRENTKEY("Entry No.",Positive);`
- **exit** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:546-548` — `REPEAT
          IF NOT TempReservEntry.GET(ReservEntry."Entry No.",ReservEntry.Positive) THEN
            EXIT(FALSE);`
- **record_lookup** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:546-548` — `REPEAT
          IF NOT TempReservEntry.GET(ReservEntry."Entry No.",ReservEntry.Positive) THEN
            EXIT(FALSE);`
- **exit** — IF (NOT EntriesAreIdentical(ReservEntry,TempReservEntry,IdenticalArray)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:550` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:554` — `OK := RecordCount = TempReservEntry.COUNT;`

---

### Codeunit 50035.TestTempSpecificationExists

- Depth: 0
- Call path: Codeunit 50035.TestTempSpecificationExists
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **message** — IF (Exists AND CurrentFormIsOpen) THEN → IF ("Serial No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1410-1413` — `MESSAGE(
            Text011,
            TABLECAPTION,FIELDCAPTION("Serial No."),"Serial No.",
            FIELDCAPTION("Lot No."),"Lot No.")`
- **message** — IF (Exists AND CurrentFormIsOpen) THEN → IF ("Serial No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1415-1417` — `MESSAGE(
            Text012,
            TABLECAPTION,FIELDCAPTION("Serial No."),"Serial No.");`

---

### Codeunit 50035.UpdateExpDateColor

- Depth: 0
- Call path: Codeunit 50035.UpdateExpDateColor
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.UpdateExpDateEditable

- Depth: 0
- Call path: Codeunit 50035.UpdateExpDateEditable
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.UpdateOrderTracking

- Depth: 0
- Call path: Codeunit 50035.UpdateOrderTracking
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT ReservEngineMgt.CollectAffectedSurplusEntries(TempReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:947` — `EXIT;`
- **exit** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:949` — `EXIT;`

---

### Codeunit 50035.UpdateUndefinedQty

- Depth: 0
- Call path: Codeunit 50035.UpdateUndefinedQty
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.WriteToDatabase

- Depth: 0
- Call path: Codeunit 50035.WriteToDatabase
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Source-level effects by branch**

- **error** — IF (NOT TempRecIsValid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:625` — `ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:638` — `NoOfLines := TempItemTrackLineInsert.COUNT + TempItemTrackLineModify.COUNT + TempItemTrackLineDelete.COUNT;`
- **record_write** — IF (TempItemTrackLineDelete.FIND('-')) THEN → IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:647` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineDelete.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:649` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — IF (TempItemTrackLineModify.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:674` — `TempItemTrackLineModify.DELETEALL;`
- **error** — IF (TempItemTrackLineInsert.FIND('-')) THEN → IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:685` — `ERROR(Text005);`
- **record_write** — IF (TempItemTrackLineInsert.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:691` — `TempItemTrackLineInsert.DELETEALL;`
- **error** — IF (NOT TempRecIsValid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:699` — `ERROR(Text007);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:711` — `xTempItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:713` — `xTempItemTrackingLine.SETCURRENTKEY("Entry No.");`
- **record_write** — IF (FIND('-')) THEN → IF (RegisterChange(xTempItemTrackingLine,TrackSpec,ChangeType::Modify,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:723` — `xTempItemTrackingLine.MODIFY;`
- **record_write** — IF (FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:729` — `xTempItemTrackingLine.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:739` — `xTempItemTrackingLine.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:741` — `ERROR(Text005);`
- **commit** — IF (NOT BlockCommit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:752` — `COMMIT;`

---

### Codeunit 50035.ZeroLineExists

- Depth: 0
- Call path: Codeunit 50035.ZeroLineExists
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1164-1166` — `WITH TrackSpec DO BEGIN
      IF ("Quantity (Base)" <> 0) OR ("Serial No." <> '') OR ("Lot No." <> '') THEN
        EXIT(FALSE);`

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 50035.AssignLotNo → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 6500.ComposeRowID

- Depth: 1
- Call path: Codeunit 50035.SetSource → Codeunit 6500.ComposeRowID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:560` — `EXIT(STRSUBSTNO('"%1";"%2";"%3";"%4";"%5";"%6"',Type,Subtype,StrArray[1],StrArray[2],ProdOrderLine,RefNo));`

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 1
- Call path: Codeunit 50035.AddToGlobalRecordSet → Codeunit 6500.ExistingExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2369` — `EXIT;`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2376` — `ItemLedgEntry.SETFILTER("Expiration Date",'<>%1',ItemLedgEntry."Expiration Date");`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2377` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **error** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN → IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2379` — `ERROR(Text007,LotNo);`

---

### Codeunit 6500.IsOrderNetworkEntity

- Depth: 1
- Call path: Codeunit 50035.SetSource → Codeunit 6500.IsOrderNetworkEntity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1022` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1024` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1026` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1028` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1030` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1032` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1034` — `EXIT(TRUE);`
- **exit** — CASE (Type) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1036` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1038` — `EXIT(FALSE);`

---

### Codeunit 6500.ItemTrkgIsManagedByWhse

- Depth: 1
- Call path: Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 26

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 8 |
| Table 7321 | READ | 6 |
| Table 7326 | READ | 8 |
| Table 7328 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 3 |
| Table 5407 | REF | 3 |
| Table 5741 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (Type IN [DATABASE::"Sales Line",
                       DATABASE::"Purchase Line",
                       DATABASE::"Transfer Line",
                       DATABASE::"Assembly Header",
                       DATABASE::"Assembly Line",
                       DATABASE::"Prod. Order Line",
                       DATABASE::"Prod. Order Component"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1798` — `EXIT(FALSE);`
- **exit** — IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1801` — `EXIT(FALSE);`
- **exit** — IF (NOT (SNRequired OR LNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1805` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1807-1808` — `WhseShipmentLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1809` — `WhseShipmentLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1810` — `WhseShipmentLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1811` — `WhseShipmentLine.SETRANGE("Source No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1812` — `WhseShipmentLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (NOT WhseShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1814` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1816-1817` — `WhseWkshLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1818` — `WhseWkshLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1819` — `WhseWkshLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1820` — `WhseWkshLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1822` — `WhseWkshLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1823` — `WhseWkshLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1825` — `WhseWkshLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN → IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) THEN → IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1829` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1831-1832` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1833` — `WhseActivLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1834` — `WhseActivLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1835` — `WhseActivLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1837` — `WhseActivLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1838` — `WhseActivLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1840` — `WhseActivLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseActivLine.FINDFIRST) THEN → IF (WhseActivLine."Activity Type" IN [WhseActivLine."Activity Type"::Pick,
                                             WhseActivLine."Activity Type"::"Invt. Put-away",
                                             WhseActivLine."Activity Type"::"Invt. Pick"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1846` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1848` — `EXIT(FALSE);`

---

### Codeunit 6500.SetPointerFilter

- Depth: 1
- Call path: Codeunit 50035.SetQtyToHandleAndInvoice → Codeunit 6500.SetPointerFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SynchronizeItemTracking

- Depth: 1
- Call path: Codeunit 50035.SynchronizeLinkedSources → Codeunit 6500.SynchronizeItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6501.LotSNAvailable

- Depth: 1
- Call path: Codeunit 50035.LotSnAvailable → Codeunit 6501.LotSNAvailable
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:553` — `CurrItemTrackingCode.TESTFIELD(Code);`
- **exit** — CASE (LookupMode) = LookupMode::"Serial No." → IF ((TrackingSpecification."Serial No." = '') OR (NOT CurrItemTrackingCode."SN Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:557` — `EXIT(TRUE);`
- **exit** — CASE (LookupMode) = LookupMode::"Lot No." → IF ((TrackingSpecification."Lot No." = '') OR (NOT CurrItemTrackingCode."Lot Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:560` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:566` — `TempGlobalEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:567` — `TempGlobalEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — CASE (LookupMode) = LookupMode::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:572` — `TempGlobalEntrySummary.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — CASE (LookupMode) = LookupMode::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:573` — `TempGlobalEntrySummary.SETFILTER("Total Available Quantity",'< %1',0);`
- **exit** — CASE (LookupMode) = LookupMode::"Serial No." → IF (CheckJobInPurchLine(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:575` — `EXIT(TempGlobalEntrySummary.FINDFIRST);`
- **exit** — CASE (LookupMode) = LookupMode::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:576` — `EXIT(TempGlobalEntrySummary.ISEMPTY);`
- **record_filter** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:580` — `TempGlobalEntrySummary.SETRANGE("Serial No.",'');`
- **record_filter** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:581` — `TempGlobalEntrySummary.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_calculation** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:582` — `TempGlobalEntrySummary.CALCSUMS("Total Available Quantity");`
- **exit** — CASE (LookupMode) = LookupMode::"Lot No." → IF (CheckJobInPurchLine(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:584` — `EXIT(TempGlobalEntrySummary.FINDFIRST);`
- **exit** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:585` — `EXIT(TempGlobalEntrySummary."Total Available Quantity" >= 0);`

---

### Codeunit 6501.RetrieveLookupData

- Depth: 1
- Call path: Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 7 |
| Table 336 | READ | 2 |
| Table 337 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:285` — `TempGlobalReservEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:286` — `TempGlobalReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:287` — `TempGlobalEntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:288` — `TempGlobalEntrySummary.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:290` — `ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:293-294` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Item Tracking","Reservation Status","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:295` — `ReservEntry.SETRANGE("Item No.",TrackingSpecification."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:296` — `ReservEntry.SETRANGE("Variant Code",TrackingSpecification."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:297` — `ReservEntry.SETRANGE("Location Code",TrackingSpecification."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:298` — `ReservEntry.SETFILTER("Item Tracking",'<>%1',ReservEntry."Item Tracking"::None);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:300` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:301-302` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code","Location Code","Item Tracking",
        "Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:303` — `ItemLedgEntry.SETRANGE("Item No.",TrackingSpecification."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:304` — `ItemLedgEntry.SETRANGE("Variant Code",TrackingSpecification."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:305` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:306` — `ItemLedgEntry.SETRANGE("Location Code",TrackingSpecification."Location Code");`
- **record_filter** — IF (FullDataSet) ELSE → IF (TrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:313-314` — `REPEAT
            ItemLedgEntry.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:315` — `ReservEntry.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:316` — `ItemLedgEntry.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:317` — `ReservEntry.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:323` — `TempGlobalEntrySummary.RESET;`

---

### Codeunit 6501.SetCurrentBinAndItemTrkgCode

- Depth: 1
- Call path: Codeunit 50035.SetSource → Codeunit 6501.SetCurrentBinAndItemTrkgCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6501.UpdateLotSNDataSetWithChange

- Depth: 1
- Call path: Codeunit 50035.AssignLotNo → Codeunit 6501.UpdateLotSNDataSetWithChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((TempItemTrackLineChanged."Serial No." = '') AND (TempItemTrackLineChanged."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:605` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:607` — `TempGlobalChangedEntrySummary.GET(LastEntryNo);`

---

### Codeunit 6502.ReserveItemTrackingLine

- Depth: 1
- Call path: Codeunit 50035.ReserveItemTrackingLine → Codeunit 6502.ReserveItemTrackingLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (QtyToReserveBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:630` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:642-644` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:646` — `ReservEntry.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:647` — `ReservEntry.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:648` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`

---

### Codeunit 6502.ReserveItemTrackingLine2

- Depth: 1
- Call path: Codeunit 50035.ReestablishReservations → Codeunit 6502.ReserveItemTrackingLine2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (QtyToReserveBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:667` — `EXIT;`

---

### Codeunit 99000830.CreateEntry

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

### Codeunit 99000830.CreateReservEntryFor

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateReservEntryFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:162` — `InsertReservEntry.TESTFIELD("Qty. per Unit of Measure");`

---

### Codeunit 99000830.GetLastEntry

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.GetLastEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetApplyFromEntryNo

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.SetApplyFromEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetDates

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.SetDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetNewExpirationDate

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.SetNewExpirationDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetNewSerialLotNo

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.SetNewSerialLotNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SignFactor

- Depth: 1
- Call path: Codeunit 50035.SetSource → Codeunit 99000830.SignFactor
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

### Codeunit 99000831.AddItemTrackingToTempRecSet

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000831.AddItemTrackingToTempRecSet
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:571` — `EXIT(QtyToAdd);`

---

### Codeunit 99000831.CollectAffectedSurplusEntries

- Depth: 1
- Call path: Codeunit 50035.UpdateOrderTracking → Codeunit 99000831.CollectAffectedSurplusEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:802` — `TempSurplusEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:803` — `TempReservEntry.RESET;`
- **exit** — IF (NOT TempSurplusEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:806` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:810` — `TempReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:813` — `TempSurplusEntry.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:815` — `EXIT(TRUE);`

---

### Codeunit 99000831.RetrieveLostReservQty

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000831.RetrieveLostReservQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.UpdateActionMessages

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000831.UpdateActionMessages
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000849 | READ | 3 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:871` — `ActionMessageEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:872` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:873` — `ActionMessageEntry.SETRANGE("Reservation Entry",SurplusEntry."Entry No.");`
- **record_write** — IF (NOT ActionMessageEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:875` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (NOT (SurplusEntry."Reservation Status" = SurplusEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:877` — `EXIT;`

---

### Codeunit 99000831.UpdateOrderTracking

- Depth: 1
- Call path: Codeunit 50035.UpdateOrderTracking → Codeunit 99000831.UpdateOrderTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 337 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:837` — `ReservEntry.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:840` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:845` — `SurplusEntry.TESTFIELD("Entry No.",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:846` — `TempReservEntry.TESTFIELD("Item No.",Item."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:851` — `TempReservEntry.DELETE;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:854` — `ReservEntry.DELETE`
- **record_validation** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:856` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:857` — `ReservEntry.MODIFY;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (NOT TempReservEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:861` — `TempReservEntry.MODIFY;`

---

### Codeunit 99000845.DeleteReservEntries2

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 337 | READ | 15 |
| Table 99000849 | READ | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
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

### Codeunit 99000845.SetItemTrackingHandling

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.SetItemTrackingHandling
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.SetPointerFilter

- Depth: 1
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.SetPointerFilter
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

### Page 6513.GetFields

- Depth: 1
- Call path: Codeunit 50035.AssignSerialNo → Page 6513.GetFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6513.SetFields

- Depth: 1
- Call path: Codeunit 50035.AssignSerialNo → Page 6513.SetFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.TextCaption

- Depth: 1
- Call path: Codeunit 50035.SetSource → Table 337.TextCaption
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

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 50035.AssignLotNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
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

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse → Codeunit 6500.CheckWhseItemTrkgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1859` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1862` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1867` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

---

### Codeunit 6500.GetLotSNDataSet

- Depth: 2
- Call path: Codeunit 50035.AddToGlobalRecordSet → Codeunit 6500.ExistingExpirationDate → Codeunit 6500.GetLotSNDataSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2342` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2343` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2345` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2346` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2347` — `ItemLedgEntry.SETRANGE("Variant Code",Variant);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2349` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo)`
- **record_filter** — IF (LotNo <> '') ELSE → IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2352` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2353` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **exit** — IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2356` — `EXIT(ItemLedgEntry.FINDLAST);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2358` — `ItemLedgEntry.SETRANGE(Open);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2359` — `EXIT(ItemLedgEntry.FINDLAST);`

---

### Codeunit 6500.SynchronizeItemTracking2

- Depth: 2
- Call path: Codeunit 50035.SynchronizeLinkedSources → Codeunit 6500.SynchronizeItemTracking → Codeunit 6500.SynchronizeItemTracking2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |
| Table 5741 | REF | 3 |

**Source-level effects by branch**

- **exit** — IF (ReservEntry2.ISEMPTY) THEN → IF (FromReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1932` — `EXIT;`
- **message** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1935` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1936` — `EXIT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1970` — `TempTrkgSpec1.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1971` — `TempTrkgSpec2.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1972` — `TempTrkgSpec1.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1973` — `TempTrkgSpec2.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1975-1976` — `REPEAT
            TempTrkgSpec2.SETRANGE("Lot No.",TempTrkgSpec1."Lot No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1977` — `TempTrkgSpec2.SETRANGE("Serial No.",TempTrkgSpec1."Serial No.");`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1981-1982` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",
                  (TempTrkgSpec1."Quantity (Base)" * SignFactor1 - TempTrkgSpec2."Quantity (Base)" * SignFactor2));`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1984` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1986` — `TempTrkgSpec2.DELETE;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1989` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)" * SignFactor1);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1991` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1994` — `TempTrkgSpec1.DELETE;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1997` — `TempTrkgSpec2.RESET;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2002` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",-TempTrkgSpec2."Quantity (Base)" * SignFactor2);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2004` — `TempTrkgSpec3.INSERT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2008` — `TempTrkgSpec3.RESET;`
- **message** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2013` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2014` — `EXIT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2018` — `TempTrkgSpec3.MODIFYALL("Location Code",ReservEntry2."Location Code");`

---

### Codeunit 6501.AdjustForDoubleEntries

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.AdjustForDoubleEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 83 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1000` — `TempGlobalAdjustEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1001` — `TempGlobalAdjustEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1003` — `TempGlobalTrackingSpec.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1004` — `TempGlobalTrackingSpec.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1007` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1008` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1009` — `TempGlobalReservEntry.SETRANGE("Reservation Status",TempGlobalReservEntry."Reservation Status"::Prospect);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1010` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1011` — `TempGlobalReservEntry.SETRANGE("Source Subtype",5,6);`
- **exit** — IF (TempGlobalReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1013` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1015` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1016` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1017` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1018` — `TempGlobalReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1025` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1026` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1027` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1028` — `TempGlobalReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1035` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1036` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1037` — `TempGlobalReservEntry.SETRANGE("Reservation Status",TempGlobalReservEntry."Reservation Status"::Prospect);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1038` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1039` — `TempGlobalReservEntry.SETRANGE("Source Subtype",5,6);`

---

### Codeunit 6501.CheckJobInPurchLine

- Depth: 2
- Call path: Codeunit 50035.LotSnAvailable → Codeunit 6501.LotSNAvailable → Codeunit 6501.CheckJobInPurchLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 4 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1213-1215` — `WITH TrackingSpecification DO BEGIN
        IF ("Source Type" = DATABASE::"Purchase Line") AND ("Source Subtype" = "Source Subtype"::"3") THEN BEGIN
          PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1216` — `PurchLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1217` — `PurchLine.SETRANGE("Document No.","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1218` — `PurchLine.SETRANGE("Line No.","Source Ref. No.");`
- **exit** — IF (PurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1220` — `EXIT(PurchLine."Job No." <> '');`

---

### Codeunit 6501.RefreshBinContent

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6501.SetCurrentBinAndItemTrkgCode → Codeunit 6501.RefreshBinContent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:835` — `TempEntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:842` — `TempEntrySummary.MODIFY;`

---

### Codeunit 6501.TransferItemLedgToTempRec

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.TransferItemLedgToTempRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |
| Table 32 | REF | 1 |

---

### Codeunit 6501.TransferReservEntryToTempRec

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.TransferReservEntryToTempRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

---

### Codeunit 6501.UpdateCurrentPendingQty

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.UpdateCurrentPendingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:656` — `TempGlobalChangedEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:657` — `TempGlobalChangedEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`

---

### Codeunit 6501.UpdateLotSNGlobalChangeRec

- Depth: 2
- Call path: Codeunit 50035.AssignLotNo → Codeunit 6501.UpdateLotSNDataSetWithChange → Codeunit 6501.UpdateLotSNGlobalChangeRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:624` — `TempGlobalChangedEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:625` — `TempGlobalChangedEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:627` — `TempGlobalChangedEntrySummary.SETRANGE("Serial No.",TempItemTrackLineChanged."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:628` — `TempGlobalChangedEntrySummary.SETRANGE("Lot No.",TempItemTrackLineChanged."Lot No.");`
- **record_write** — IF (TempGlobalChangedEntrySummary.FINDFIRST) THEN → IF (LineIsDemand) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:633` — `TempGlobalChangedEntrySummary.MODIFY;`
- **record_filter** — IF (TempGlobalChangedEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:636` — `TempGlobalChangedEntrySummary.RESET;`
- **record_write** — IF (TempGlobalChangedEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:646` — `TempGlobalChangedEntrySummary.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:649` — `EXIT(TempGlobalChangedEntrySummary."Entry No.");`

---

### Codeunit 6501.UpdateTempSummaryWithChange

- Depth: 2
- Call path: Codeunit 50035.AssignLotNo → Codeunit 6501.UpdateLotSNDataSetWithChange → Codeunit 6501.UpdateTempSummaryWithChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:676` — `TempGlobalEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:680` — `TempGlobalEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:682` — `TempGlobalEntrySummary.SETRANGE("Serial No.",ChangedEntrySummary."Serial No.");`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:683` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_write** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF (TempGlobalEntrySummary.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:688` — `TempGlobalEntrySummary.MODIFY;`
- **record_write** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF (TempGlobalEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:696` — `TempGlobalEntrySummary.INSERT;`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:700` — `TempGlobalEntrySummary.SETFILTER("Serial No.",'<>%1','');`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:701` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_calculation** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:702` — `TempGlobalEntrySummary.CALCSUMS("Current Pending Quantity","Current Requested Quantity");`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:709` — `TempGlobalEntrySummary.SETRANGE("Serial No.",'');`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:710` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:713` — `TempGlobalEntrySummary.SETRANGE("Table ID",0)`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (ChangedEntrySummary."Serial No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:715` — `TempGlobalEntrySummary.SETFILTER("Table ID",'<>%1',0);`
- **record_write** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (TempGlobalEntrySummary.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:726` — `TempGlobalEntrySummary.MODIFY;`
- **record_write** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (TempGlobalEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:738` — `TempGlobalEntrySummary.INSERT;`

---

### Codeunit 6520.SpecificTracking

- Depth: 2
- Call path: Codeunit 50035.AddToGlobalRecordSet → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR
         ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6520.txt:815` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6520.txt:817` — `EXIT(FALSE);`

---

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Codeunit 99000830.AdjustDateIfItemLedgerEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

---

### Codeunit 99000830.CheckValidity

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Codeunit 99000830.CheckValidity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:483` — `EXIT;`
- **error** — IF (IsError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:511` — `ERROR(Text000);`

---

### Codeunit 99000830.SetupSplitReservEntry

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Codeunit 99000830.SetupSplitReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 2 |

**Source-level effects by branch**

- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:555` — `TempTrkgSpec1.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:560` — `TempTrkgSpec1.INSERT;`
- **exit** — IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:564` — `EXIT;`
- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:575` — `TempTrkgSpec2.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:580` — `TempTrkgSpec2.INSERT;`

---

### Codeunit 99000830.SplitReservEntry

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Codeunit 99000830.SplitReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:723` — `EXIT(FALSE)`
- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:726` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:729` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:730` — `TempTrkgSpec1.RESET;`
- **exit** — IF (NOT TempTrkgSpec1.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:732` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:739` — `ReservEntry.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:742` — `TempTrkgSpec1.DELETE;`
- **record_lookup** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:745` — `TempTrkgSpec2.GET(TempTrkgSpec1."Entry No.");`
- **record_validation** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:751` — `ReservEntry2.VALIDATE("Quantity (Base)",TempTrkgSpec2."Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:756` — `TempTrkgSpec2.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:759` — `EXIT(TRUE);`

---

### Codeunit 99000831.CloseReservEntry

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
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

### Codeunit 99000831.GetItem

- Depth: 2
- Call path: Codeunit 50035.UpdateOrderTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000831.GetItem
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

### Codeunit 99000831.ModifyItemTrkgByReservStatus

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000831.AddItemTrackingToTempRecSet → Codeunit 99000831.ModifyItemTrkgByReservStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 2 |

**Source-level effects by branch**

- **exit** — IF (QtyToAdd = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:580` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:582` — `TempReservEntry.SETRANGE("Reservation Status",ReservStatus);`
- **record_lookup** — IF (TempReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:584-588` — `REPEAT
          IF IsPick THEN BEGIN
            // pick must be tracked against Item ledger entry only
            IF NOT ReservEntry2.GET(TempReservEntry."Entry No.",NOT TempReservEntry.Positive) THEN
              ReservEntry2."Source Type" := DATABASE::"Item Ledger Entry";`

---

### Codeunit 99000845.AutoReserveOneLine

- Depth: 2
- Call path: Codeunit 50035.ReestablishReservations → Codeunit 6502.ReserveItemTrackingLine2 → Codeunit 99000845.AutoReserveOneLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1259` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1262` — `EXIT;`

---

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CalcDownToQtySyncingToAssembly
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

### Codeunit 99000845.CheckQuantityIsCompletelyReleased

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased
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

### Codeunit 99000845.CollectTrackingSpecification

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Codeunit 99000845.CollectTrackingSpecification
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2767` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2768` — `TargetTrackingSpecification.RESET;`
- **exit** — IF (NOT TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2771` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2775` — `TargetTrackingSpecification.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2778` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2780` — `EXIT(TRUE);`

---

### Codeunit 99000845.GetItemSetup

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.GetItemSetup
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

### Codeunit 99000845.IssueActionMessage

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000831.UpdateActionMessages → Codeunit 99000845.IssueActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 33

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.MakeRoomForReservation

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.MatchSurplus

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MatchSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 13 |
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

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.ModifyActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.QuantityTracked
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

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.QuantityTracked2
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

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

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

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveTrackingSpecification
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

### Codeunit 99000845.SetCalcReservEntry

- Depth: 2
- Call path: Codeunit 50035.ReestablishReservations → Codeunit 6502.ReserveItemTrackingLine2 → Codeunit 99000845.SetCalcReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 14.RequirePicking

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse → Table 14.RequirePicking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:496` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:497` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:498` — `EXIT(WhseSetup."Require Pick");`

---

### Table 14.RequirePutaway

- Depth: 2
- Call path: Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse → Table 14.RequirePutaway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:512` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:513` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:514` — `EXIT(WhseSetup."Require Put-away");`

---

### Table 337.ClearApplFromToItemEntry

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Table 337.ClearApplFromToItemEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.Lock

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000845.DeleteReservEntries2 → Table 337.Lock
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

### Table 337.SetPointer

- Depth: 2
- Call path: Codeunit 50035.SynchronizeLinkedSources → Codeunit 6500.SynchronizeItemTracking → Table 337.SetPointer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.UpdateItemTracking

- Depth: 2
- Call path: Codeunit 50035.RegisterChange → Codeunit 99000830.CreateEntry → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 50035.AddReservEntriesToTempRecSet

IF condition: ReservEntry.FINDSET
- Source: Codeunit50035.txt:322
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')
- Source: Codeunit50035.txt:328
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry."Lot No.", ReservEntry."Serial No."
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: ReservEntry."Lot No.", ReservEntry."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SwapSign
- Source: Codeunit50035.txt:332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Color <> 0
- Source: Codeunit50035.txt:334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = True
    - Unresolved incoming values: Color
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = True
    - Unresolved incoming values: Color
  - Incoming path 3: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = False
    - Unresolved incoming values: Color
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AddToGlobalRecordSet

IF condition: TempTrackingSpecification.FIND('-')
- Source: Codeunit50035.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExpDate <> 0D
- Source: Codeunit50035.txt:378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(             "Item No.","Variant Code",             "Lot No.","Serial No.",FALSE,EntriesExist) (source line 374)
      - Upstream EntriesExist has no tracked assignment on this path
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(             "Item No.","Variant Code",             "Lot No.","Serial No.",FALSE,EntriesExist) (source line 374)
      - Upstream EntriesExist has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Buffer Status" = 0
- Source: Codeunit50035.txt:384
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True -> IF (ExpDate <> 0D) = True
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False -> IF (ExpDate <> 0D) = True
  - Incoming path 3: IF (TempTrackingSpecification.FIND('-')) = True -> IF (ExpDate <> 0D) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignLotNo

IF condition: (SourceQuantityArray[1] * UndefinedQtyArray[1] <= 0) OR          (ABS(SourceQuantityArray[1]) < ABS(UndefinedQtyArray[1]))
- Source: Codeunit50035.txt:1249
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, UndefinedQtyArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignLotNoDate

IF condition: (SourceQuantityArray[1] * UndefinedQtyArray[1] <= 0) OR          (ABS(SourceQuantityArray[1]) < ABS(UndefinedQtyArray[1]))
- Source: Codeunit50035.txt:1823
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, UndefinedQtyArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignSerialNo

IF condition: QtyToCreate < 0
- Source: Codeunit50035.txt:1189
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToCreate := UndefinedQtyArray[1] * QtySignFactor (source line 1188)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
      - Upstream QtySignFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToCreate MOD 1 <> 0
- Source: Codeunit50035.txt:1192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToCreate < 0) = True
    - QtyToCreate := 0 (source line 1190)
  - Incoming path 2: IF (QtyToCreate < 0) = False
    - QtyToCreate := UndefinedQtyArray[1] * QtySignFactor (source line 1188)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
      - Upstream QtySignFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EnterQuantityToCreate.RUNMODAL = ACTION::LookupOK
- Source: Codeunit50035.txt:1200
- Table field references:
  - EnterQuantityToCreate.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToCreate < 0) = True -> IF (QtyToCreate MOD 1 <> 0) = True
    - Unresolved incoming values: EnterQuantityToCreate.RUNMODAL, ACTION
  - Incoming path 2: IF (QtyToCreate < 0) = False -> IF (QtyToCreate MOD 1 <> 0) = True
    - Unresolved incoming values: EnterQuantityToCreate.RUNMODAL, ACTION
  - Incoming path 3: IF (QtyToCreate < 0) = True -> IF (QtyToCreate MOD 1 <> 0) = False
    - Unresolved incoming values: EnterQuantityToCreate.RUNMODAL, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignSerialNoBatch

IF condition: QtyToCreate MOD 1 <> 0
- Source: Codeunit50035.txt:1214
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToCreate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateLotNo
- Source: Codeunit50035.txt:1219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToCreate MOD 1 <> 0) = True
    - Unresolved incoming values: CreateLotNo
  - Incoming path 2: IF (QtyToCreate MOD 1 <> 0) = False
    - Unresolved incoming values: CreateLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.BinContentItemTrackingInsert

IF condition: (NOT InsertIsBlocked) AND (NOT ZeroLineExists)
- Source: Codeunit50035.txt:1528
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InsertIsBlocked, ZeroLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestTempSpecificationExists
- Source: Codeunit50035.txt:1529
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT InsertIsBlocked) AND (NOT ZeroLineExists)) = True
    - Unresolved incoming values: TestTempSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CheckLine

IF condition: TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0
- Source: Codeunit50035.txt:485
- Table field references:
  - TrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingLine."Quantity (Base)", SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceQuantityArray[1] < 0
- Source: Codeunit50035.txt:486
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) = True
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CollectPostedOutputEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line"
- Source: Codeunit50035.txt:1116
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecification."Source Subtype" = 3)
- Source: Codeunit50035.txt:1119
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRoutingLine.FIND('+')
- Source: Codeunit50035.txt:1125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CollectPostedTransferEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Transfer Line"
- Source: Codeunit50035.txt:1074
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TrackingSpecification."Source Subtype"
- Source: Codeunit50035.txt:1081
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FIND('-')
- Source: Codeunit50035.txt:1092
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (0)
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (1)
  - Incoming path 3: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" unmatched
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.F6LookupAvailable

IF condition: SNAvailabilityActive
- Source: Codeunit50035.txt:1602
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNAvailabilityActive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotAvailabilityActive
- Source: Codeunit50035.txt:1604
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNAvailabilityActive) = True
    - Unresolved incoming values: LotAvailabilityActive
  - Incoming path 2: IF (SNAvailabilityActive) = False
    - Unresolved incoming values: LotAvailabilityActive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit50035.txt:450
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Codeunit50035.txt:453
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.ModifyFieldsWithinFilter

IF condition: ReservEntry1.FIND('-')
- Source: Codeunit50035.txt:956
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.ModifyTrackingSpecification

IF condition: FIND('-')
- Source: Codeunit50035.txt:1566
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.QtySignFactor

IF condition: SourceQuantityArray[1] < 0
- Source: Codeunit50035.txt:1423
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.ReestablishReservations

IF condition: TempItemTrackLineReserv.FINDSET
- Source: Codeunit50035.txt:1669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemTrackLineReserv.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.RegisterChange

IF condition: CurrentSignFactor < 0
- Source: Codeunit50035.txt:769
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ChangeType
- Source: Codeunit50035.txt:772
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot No." = '') AND                 (OldTrackingSpecification."Serial No." = ''))
- Source: Codeunit50035.txt:775
- Table field references:
  - OldTrackingSpecification.Quantity (Base) Lot No.: unresolved (field_not_found)
  - OldTrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert)
    - Unresolved incoming values: OldTrackingSpecification."Quantity (Base)", OldTrackingSpecification."Lot No.", OldTrackingSpecification."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.RetrieveLostReservQty(LostReservQty)
- Source: Codeunit50035.txt:792
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True
    - Unresolved incoming values: LostReservQty
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False
    - Unresolved incoming values: LostReservQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTrackingSpecification."Quantity (Base)" = 0
- Source: Codeunit50035.txt:798
- Table field references:
  - OldTrackingSpecification -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True
    - OldTrackingSpecification."Quantity (Base)" := CurrentSignFactor *               ReservEngineMgt.AddItemTrackingToTempRecSet(                 TempReservEntry,NewTrackingSpecification,                 CurrentSignFactor * OldTrackingSpecification."Quantity (Base)",QtyToAddAsBlank,       … (source line 782)
      - Upstream CurrentSignFactor has no tracked assignment on this path
      - Upstream TempReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True
    - OldTrackingSpecification."Quantity (Base)" := CurrentSignFactor *               ReservEngineMgt.AddItemTrackingToTempRecSet(                 TempReservEntry,NewTrackingSpecification,                 CurrentSignFactor * OldTrackingSpecification."Quantity (Base)",QtyToAddAsBlank,       … (source line 782)
      - Upstream CurrentSignFactor has no tracked assignment on this path
      - Upstream TempReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = False
    - OldTrackingSpecification."Quantity (Base)" := CurrentSignFactor *               ReservEngineMgt.AddItemTrackingToTempRecSet(                 TempReservEntry,NewTrackingSpecification,                 CurrentSignFactor * OldTrackingSpecification."Quantity (Base)",QtyToAddAsBlank,       … (source line 782)
      - Upstream CurrentSignFactor has no tracked assignment on this path
      - Upstream TempReservEntry has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FormRunMode = FormRunMode::Reclass) OR MoveBinContent
- Source: Codeunit50035.txt:801
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True
    - Unresolved incoming values: FormRunMode, MoveBinContent
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True
    - Unresolved incoming values: FormRunMode, MoveBinContent
  - Incoming path 3: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = False -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True
    - Unresolved incoming values: FormRunMode, MoveBinContent
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit50035.txt:830
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = False -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySharedFields
- Source: Codeunit50035.txt:833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ModifySharedFields
  - Incoming path 2: CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ModifySharedFields
  - Incoming path 3: CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = False -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ModifySharedFields
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor < 0
- Source: Codeunit50035.txt:841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (ModifySharedFields) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 2: IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (ModifySharedFields) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 3: IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = False -> IF (OldTrackingSpecification."Quantity (Base)" = 0) = True -> IF ((FormRunMode = FormRunMode::Reclass) OR MoveBinContent) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (ModifySharedFields) = True
    - Unresolved incoming values: CurrentSignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)
- Source: Codeunit50035.txt:853
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify)
    - Unresolved incoming values: ReservEntry1, ReservEntry2, IdenticalArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")
- Source: Codeunit50035.txt:856
- Table field references:
  - OldTrackingSpecification.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = True
    - Unresolved incoming values: OldTrackingSpecification."Quantity (Base)", NewTrackingSpecification."Quantity (Base)"
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = False
    - Unresolved incoming values: OldTrackingSpecification."Quantity (Base)", NewTrackingSpecification."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.RetrieveLostReservQty(LostReservQty)
- Source: Codeunit50035.txt:872
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = True -> IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) = True
    - Unresolved incoming values: LostReservQty
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = False -> IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) = True
    - Unresolved incoming values: LostReservQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangeType = ChangeType::FullDelete
- Source: Codeunit50035.txt:912
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::FullDelete,ChangeType::PartDelete)
    - Unresolved incoming values: ChangeType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySharedFields
- Source: Codeunit50035.txt:931
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::FullDelete,ChangeType::PartDelete) -> IF (ChangeType = ChangeType::FullDelete) = False
    - Unresolved incoming values: ModifySharedFields
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.RegisterItemTrackingLines

IF condition: NOT CalledFromSynchWhseItemTrkg
- Source: Codeunit50035.txt:1436
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromSynchWhseItemTrkg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSpecification.FIND('-')
- Source: Codeunit50035.txt:1438
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblTotalItemTracking.FIND('-')
- Source: Codeunit50035.txt:1450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit50035.txt:1461
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCorrection
- Source: Codeunit50035.txt:1462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit50035.txt:1485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateUndefinedQty
- Source: Codeunit50035.txt:1494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::Transfer
- Source: Codeunit50035.txt:1501
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SelectEntries

IF condition: MaxQuantity * CurrentSignFactor > 0
- Source: Codeunit50035.txt:1621
- Assignment provenance: path_specific; symbolic only, not evaluated
    - MaxQuantity := UndefinedQtyArray[1] (source line 1620)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit50035.txt:1626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.GET("Entry No.")
- Source: Codeunit50035.txt:1633
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = True
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False -> IF (FINDSET) = True
  - Incoming path 3: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetFilters

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Codeunit50035.txt:468
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetQtyToHandleAndInvoice

IF condition: IsCorrection
- Source: Codeunit50035.txt:978
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsCorrection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)
- Source: Codeunit50035.txt:985
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True
    - TotalQtyToInvoice := TrackingSpecification."Qty. to Invoice (Base)" * CurrentSignFactor (source line 983)
      - Upstream TrackingSpecification."Qty. to Invoice (Base)" has no tracked assignment on this path
      - Upstream CurrentSignFactor has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToHandle
  - Incoming path 2: IF (IsCorrection) = False
    - TotalQtyToInvoice := TrackingSpecification."Qty. to Invoice (Base)" * CurrentSignFactor (source line 983)
      - Upstream TrackingSpecification."Qty. to Invoice (Base)" has no tracked assignment on this path
      - Upstream CurrentSignFactor has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')
- Source: Codeunit50035.txt:994
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - TrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True
    - Unresolved incoming values: TrackingSpecification."Lot No.", TrackingSpecification."Serial No."
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True
    - Unresolved incoming values: TrackingSpecification."Lot No.", TrackingSpecification."Serial No."
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False
    - Unresolved incoming values: TrackingSpecification."Lot No.", TrackingSpecification."Serial No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FIND('-')
- Source: Codeunit50035.txt:1001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)
- Source: Codeunit50035.txt:1006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True
    - Unresolved incoming values: QtyToInvoiceThisLine, TotalQtyToInvoice
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True
    - Unresolved incoming values: QtyToInvoiceThisLine, TotalQtyToInvoice
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True
    - Unresolved incoming values: QtyToInvoiceThisLine, TotalQtyToInvoice
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)
- Source: Codeunit50035.txt:1009
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 1007)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: QtyAlreadyHandledToInvoice
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 1007)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: QtyAlreadyHandledToInvoice
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 1007)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: QtyAlreadyHandledToInvoice
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine
- Source: Codeunit50035.txt:1015
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Qty. to Invoice (Base) [Field 51, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True
    - QtyToInvoiceThisLine := QtyAlreadyHandledToInvoice (source line 1010)
      - Depends on QtyAlreadyHandledToInvoice assigned 0 at line 1011
    - Unresolved incoming values: TrackingSpecification."Qty. to Invoice (Base)"
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True
    - QtyToInvoiceThisLine := QtyAlreadyHandledToInvoice (source line 1010)
      - Depends on QtyAlreadyHandledToInvoice assigned 0 at line 1011
    - Unresolved incoming values: TrackingSpecification."Qty. to Invoice (Base)"
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True
    - QtyToInvoiceThisLine := QtyAlreadyHandledToInvoice (source line 1010)
      - Depends on QtyAlreadyHandledToInvoice assigned 0 at line 1011
    - Unresolved incoming values: TrackingSpecification."Qty. to Invoice (Base)"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Lot No." <> ''
- Source: Codeunit50035.txt:1027
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True
    - Unresolved incoming values: TrackingSpecification."Lot No."
  - Incoming path 2: IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True
    - Unresolved incoming values: TrackingSpecification."Lot No."
  - Incoming path 3: IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True
    - Unresolved incoming values: TrackingSpecification."Lot No."
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry1.FIND('-')
- Source: Codeunit50035.txt:1032
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True -> IF (TrackingSpecification."Lot No." <> '') = True
  - Incoming path 2: IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True -> IF (TrackingSpecification."Lot No." <> '') = True
  - Incoming path 3: IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True -> IF (TrackingSpecification."Lot No." <> '') = True
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)
- Source: Codeunit50035.txt:1037
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyToHandleThisLine, TotalQtyToHandle
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyToHandleThisLine, TotalQtyToHandle
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyToHandleThisLine, TotalQtyToHandle
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)
- Source: Codeunit50035.txt:1039
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE 
    - QtyToInvoiceThisLine := QtyToHandleThisLine (source line 1035)
      - Depends on QtyToHandleThisLine assigned TotalQtyToHandle at line 1038
    - Unresolved incoming values: TotalQtyToInvoice
  - Incoming path 2: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE 
    - QtyToInvoiceThisLine := QtyToHandleThisLine (source line 1035)
      - Depends on QtyToHandleThisLine assigned TotalQtyToHandle at line 1038
    - Unresolved incoming values: TotalQtyToInvoice
  - Incoming path 3: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE 
    - QtyToInvoiceThisLine := QtyToHandleThisLine (source line 1035)
      - Depends on QtyToHandleThisLine assigned TotalQtyToHandle at line 1038
    - Unresolved incoming values: TotalQtyToInvoice
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) AND NOT ReservEntry1.Correction
- Source: Codeunit50035.txt:1042
- Table field references:
  - ReservEntry1.Qty. to Handle (Base) Qty. to Invoice (Base): unresolved (field_not_found)
  - ReservEntry1 -> Table 337 (Reservation Entry).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE 
    - QtyToHandleThisLine := TotalQtyToHandle (source line 1038)
      - Upstream TotalQtyToHandle has no tracked assignment on this path
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 1040)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", ReservEntry1."Qty. to Invoice (Base)", ReservEntry1.Correction
  - Incoming path 2: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE 
    - QtyToHandleThisLine := TotalQtyToHandle (source line 1038)
      - Upstream TotalQtyToHandle has no tracked assignment on this path
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 1040)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", ReservEntry1."Qty. to Invoice (Base)", ReservEntry1.Correction
  - Incoming path 3: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE 
    - QtyToHandleThisLine := TotalQtyToHandle (source line 1038)
      - Upstream TotalQtyToHandle has no tracked assignment on this path
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 1040)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", ReservEntry1."Qty. to Invoice (Base)", ReservEntry1.Correction
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry1.FIND('-')
- Source: Codeunit50035.txt:1058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE 
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry1."Qty. to Handle (Base)" <> TotalQtyToHandle) OR              (ReservEntry1."Qty. to Invoice (Base)" <> TotalQtyToInvoice) AND NOT ReservEntry1.Correction
- Source: Codeunit50035.txt:1059
- Table field references:
  - ReservEntry1.Qty. to Handle (Base) Qty. to Invoice (Base): unresolved (field_not_found)
  - ReservEntry1 -> Table 337 (Reservation Entry).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE  -> IF (ReservEntry1.FIND('-')) = True
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", TotalQtyToHandle, ReservEntry1."Qty. to Invoice (Base)", TotalQtyToInvoice, ReservEntry1.Correction
  - Incoming path 2: IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE  -> IF (ReservEntry1.FIND('-')) = True
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", TotalQtyToHandle, ReservEntry1."Qty. to Invoice (Base)", TotalQtyToInvoice, ReservEntry1.Correction
  - Incoming path 3: IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE  -> IF (ReservEntry1.FIND('-')) = True
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", TotalQtyToHandle, ReservEntry1."Qty. to Invoice (Base)", TotalQtyToInvoice, ReservEntry1.Correction
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetSecondSourceQuantity

CASE condition: SecondSourceQuantityArray[1]
- Source: Codeunit50035.txt:302
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: Codeunit50035.txt:120
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABASE::"Item Journal Line",           DATABASE::"Job Journal Line",           //DATABASE::"BOM Journal Line",           //DATABASE::"Kit BOM Jou…
- Source: Codeunit50035.txt:127
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABASE::"Item Journal Line",           DATABASE::"Job Journal Line",           //DATABASE::"BOM Journal Line",           //DATABASE::"Kit BOM Jou…
- Source: Codeunit50035.txt:141
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Combined Ship/Rcpt"
- Source: Codeunit50035.txt:160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: FormRunMode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         TrackingSpecification."Source Subtype",         TrackingSpecification."Source ID",         TrackingSpecification."Source Prod. Order Line",      …
- Source: Codeunit50035.txt:162
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source ID [Field 12, Code20]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Prod. Order Line [Field 14, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Ref. No. [Field 15, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Location Code [Field 3, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor < 0
- Source: Codeunit50035.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 178)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 178)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 178)
      - Upstream ReservEntry has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment View"
- Source: Codeunit50035.txt:209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment No." <> ''
- Source: Codeunit50035.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 2: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 3: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Codeunit50035.txt:220
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FINDSET
- Source: Codeunit50035.txt:247
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 2: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 3: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Transfer Line"
- Source: Codeunit50035.txt:254
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line"
- Source: Codeunit50035.txt:258
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Subtype" = 3
- Source: Codeunit50035.txt:259
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 3: CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Drop Shipment"
- Source: Codeunit50035.txt:263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 0)
- Source: Codeunit50035.txt:270
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SynchronizeLinkedSources

IF condition: CurrentSourceRowID = ''
- Source: Codeunit50035.txt:1509
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SecondSourceRowID = ''
- Source: Codeunit50035.txt:1511
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSourceRowID = '') = True
    - Unresolved incoming values: SecondSourceRowID
  - Incoming path 2: IF (CurrentSourceRowID = '') = False
    - Unresolved incoming values: SecondSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.TempItemTrackingDef

IF condition: (NOT InsertIsBlocked) AND (NOT ZeroLineExists)
- Source: Codeunit50035.txt:1541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InsertIsBlocked, ZeroLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestTempSpecificationExists
- Source: Codeunit50035.txt:1542
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT InsertIsBlocked) AND (NOT ZeroLineExists)) = True
    - Unresolved incoming values: TestTempSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.TempRecIsValid

IF condition: ReservEntry.FINDSET
- Source: Codeunit50035.txt:545
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EntriesAreIdentical(ReservEntry,TempReservEntry,IdenticalArray)
- Source: Codeunit50035.txt:549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry, TempReservEntry, IdenticalArray
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: ReservEntry, TempReservEntry, IdenticalArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.TestTempSpecificationExists

IF condition: "Serial No." = ''
- Source: Codeunit50035.txt:1402
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Exists AND CurrentFormIsOpen
- Source: Codeunit50035.txt:1408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." = '') = True
    - Unresolved incoming values: Exists, CurrentFormIsOpen
  - Incoming path 2: IF ("Serial No." = '') = False
    - Unresolved incoming values: Exists, CurrentFormIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." = ''
- Source: Codeunit50035.txt:1409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." = '') = True -> IF (Exists AND CurrentFormIsOpen) = True
  - Incoming path 2: IF ("Serial No." = '') = False -> IF (Exists AND CurrentFormIsOpen) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.UpdateOrderTracking

IF condition: NOT ReservEngineMgt.CollectAffectedSurplusEntries(TempReservEntry)
- Source: Codeunit50035.txt:946
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempReservEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Codeunit50035.txt:948
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEngineMgt.CollectAffectedSurplusEntries(TempReservEntry)) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (NOT ReservEngineMgt.CollectAffectedSurplusEntries(TempReservEntry)) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.UpdateUndefinedQty

IF condition: ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")
- Source: Codeunit50035.txt:515
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")
- Source: Codeunit50035.txt:523
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Qty. to Handle (Base) [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Handle (Base)"
  - Incoming path 2: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = False
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SourceQuantityArray[3]) < ABS(TotalItemTrackingLine."Qty. to Invoice (Base)")
- Source: Codeunit50035.txt:528
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Qty. to Invoice (Base) [Field 51, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True -> IF (ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Invoice (Base)"
  - Incoming path 2: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = False -> IF (ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Invoice (Base)"
  - Incoming path 3: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True -> IF (ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")) = False
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Invoice (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.WriteToDatabase

IF condition: NOT TempRecIsValid
- Source: Codeunit50035.txt:624
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempRecIsValid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Codeunit50035.txt:627
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (NOT TempRecIsValid) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineDelete.FIND('-')
- Source: Codeunit50035.txt:639
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")
- Source: Codeunit50035.txt:646
- Table field references:
  - TempItemTrackLineDelete -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.FIND('-')
- Source: Codeunit50035.txt:652
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")
- Source: Codeunit50035.txt:657
- Table field references:
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineModify."Entry No."
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineModify."Entry No."
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineModify."Entry No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (xTempItemTrackingLine."Lot No." <> TempItemTrackLineModify."Lot No.") OR                  (xTempItemTrackingLine."Appl.-from Item Entry" <> T…
- Source: Codeunit50035.txt:658
- Table field references:
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Appl.-from Item Entry [Field 5811, Integer]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry"
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry"
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR                      (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Invoice (Base)")
- Source: Codeunit50035.txt:665
- Table field references:
  - TempItemTrackLineInsert.Quantity (Base) Qty. to Handle (Base) Quantity (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.FIND('-')
- Source: Codeunit50035.txt:677
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
  - Incoming path 2: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
  - Incoming path 3: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")
- Source: Codeunit50035.txt:682
- Table field references:
  - TempItemTrackLineInsert -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - Incoming path 2: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - Incoming path 3: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)
- Source: Codeunit50035.txt:684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - Incoming path 2: IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - Incoming path 3: IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR                (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Invoice (Base)")
- Source: Codeunit50035.txt:686
- Table field references:
  - TempItemTrackLineInsert.Quantity (Base) Qty. to Handle (Base) Quantity (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempRecIsValid
- Source: Codeunit50035.txt:698
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempRecIsValid
  - Incoming path 2: CASE  -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempRecIsValid
  - Incoming path 3: CASE  -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempRecIsValid
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Codeunit50035.txt:701
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTempItemTrackingLine.FIND('-')
- Source: Codeunit50035.txt:714
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit50035.txt:718
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE 
  - Incoming path 2: IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE 
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisterChange(xTempItemTrackingLine,TrackSpec,ChangeType::Modify,FALSE)
- Source: Codeunit50035.txt:719
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, TrackSpec, ChangeType
  - Incoming path 2: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, TrackSpec, ChangeType
  - Incoming path 3: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, TrackSpec, ChangeType
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit50035.txt:735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockCommit
- Source: Codeunit50035.txt:751
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: BlockCommit
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: BlockCommit
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: BlockCommit
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: Codeunit6500.txt:2367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)
- Source: Codeunit6500.txt:2375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsOrderNetworkEntity

CASE condition: Type
- Source: Codeunit6500.txt:1020
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrkgIsManagedByWhse

IF condition: NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",                        DATABASE::"Transfer Line",                        DATABASE::"Assembly Header",                        DATABASE::"Assembly Line",…
- Source: Codeunit6500.txt:1790
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))
- Source: Codeunit6500.txt:1800
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired)
- Source: Codeunit6500.txt:1804
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 1803)
    - LNRequired := FALSE (source line 1803)
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 1803)
    - LNRequired := FALSE (source line 1803)
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False
    - SNRequired := FALSE (source line 1803)
    - LNRequired := FALSE (source line 1803)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShipmentLine.ISEMPTY
- Source: Codeunit6500.txt:1813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: WhseShipmentLine.ISEMPTY
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: WhseShipmentLine.ISEMPTY
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: WhseShipmentLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]
- Source: Codeunit6500.txt:1821
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: Type, DATABASE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshLine.FINDFIRST
- Source: Codeunit6500.txt:1826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")
- Source: Codeunit6500.txt:1827
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Worksheet Template Name [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine."Worksheet Template Name"
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine."Worksheet Template Name"
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine."Worksheet Template Name"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick
- Source: Codeunit6500.txt:1828
- Table field references:
  - WhseWkshTemplate -> Table 7328 (Whse. Worksheet Template).Type [Field 3, Option]
- Option member: Type::Pick - resolved; allowed values: Put-away, Pick, Movemen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - Incoming path 2: IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - Incoming path 3: IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]
- Source: Codeunit6500.txt:1836
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 2: IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 3: IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) = True
    - Unresolved incoming values: Type, DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FINDFIRST
- Source: Codeunit6500.txt:1841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" IN [WhseActivLine."Activity Type"::Pick,                                              WhseActivLine."Activity Type"::"Invt. Put-away",                                              WhseActivLine."Activity Type"…
- Source: Codeunit6500.txt:1842
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (WhseActivLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: CASE  -> IF (WhseActivLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: CASE  -> IF (WhseActivLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.LotSNAvailable

CASE condition: LookupMode
- Source: Codeunit6501.txt:554
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Serial No." = '') OR (NOT CurrItemTrackingCode."SN Specific Tracking")
- Source: Codeunit6501.txt:556
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - CurrItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode IN (LookupMode::"Serial No.")
    - Unresolved incoming values: TrackingSpecification."Serial No.", CurrItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Lot No." = '') OR (NOT CurrItemTrackingCode."Lot Specific Tracking")
- Source: Codeunit6501.txt:559
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - CurrItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode IN (LookupMode::"Lot No.")
    - Unresolved incoming values: TrackingSpecification."Lot No.", CurrItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PartialGlobalDataSetExists OR FullGlobalDataSetExists)
- Source: Codeunit6501.txt:563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode IN (LookupMode::"Serial No.") -> IF ((TrackingSpecification."Serial No." = '') OR (NOT CurrItemTrackingCode."SN Specific Tracking")) = True
    - Unresolved incoming values: PartialGlobalDataSetExists, FullGlobalDataSetExists
  - Incoming path 2: CASE LookupMode IN (LookupMode::"Serial No.") -> IF ((TrackingSpecification."Serial No." = '') OR (NOT CurrItemTrackingCode."SN Specific Tracking")) = False
    - Unresolved incoming values: PartialGlobalDataSetExists, FullGlobalDataSetExists
  - Incoming path 3: CASE LookupMode IN (LookupMode::"Lot No.") -> IF ((TrackingSpecification."Lot No." = '') OR (NOT CurrItemTrackingCode."Lot Specific Tracking")) = True
    - Unresolved incoming values: PartialGlobalDataSetExists, FullGlobalDataSetExists
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: LookupMode
- Source: Codeunit6501.txt:569
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckJobInPurchLine(TrackingSpecification)
- Source: Codeunit6501.txt:574
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode unmatched -> IF (NOT (PartialGlobalDataSetExists OR FullGlobalDataSetExists)) = False -> CASE LookupMode IN (LookupMode::"Serial No.")
    - Unresolved incoming values: TrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckJobInPurchLine(TrackingSpecification)
- Source: Codeunit6501.txt:583
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode unmatched -> IF (NOT (PartialGlobalDataSetExists OR FullGlobalDataSetExists)) = False -> CASE LookupMode IN (LookupMode::"Lot No.")
    - Unresolved incoming values: TrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.RetrieveLookupData

IF condition: ReservEntry.FINDLAST
- Source: Codeunit6501.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FullDataSet
- Source: Codeunit6501.txt:308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDLAST) = True
    - Unresolved incoming values: FullDataSet
  - Incoming path 2: IF (ReservEntry.FINDLAST) = False
    - Unresolved incoming values: FullDataSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FIND('-')
- Source: Codeunit6501.txt:312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDLAST) = True -> IF (FullDataSet) = False
  - Incoming path 2: IF (ReservEntry.FINDLAST) = False -> IF (FullDataSet) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SetCurrentBinAndItemTrkgCode

IF condition: xBinCode <> BinCode
- Source: Codeunit6501.txt:799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - xBinCode := CurrBinCode (source line 795)
      - Depends on CurrBinCode assigned BinCode at line 796
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartialGlobalDataSetExists
- Source: Codeunit6501.txt:800
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xBinCode <> BinCode) = True
    - Unresolved incoming values: PartialGlobalDataSetExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateLotSNDataSetWithChange

IF condition: (TempItemTrackLineChanged."Serial No." = '') AND (TempItemTrackLineChanged."Lot No." = '')
- Source: Codeunit6501.txt:604
- Table field references:
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemTrackLineChanged."Serial No.", TempItemTrackLineChanged."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6502.ReserveItemTrackingLine

IF condition: QtyToReserveBase <= 0
- Source: Codeunit6502.txt:629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToReserveBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Handled (Base)" (source line 627)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Handled (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" < 0
- Source: Codeunit6502.txt:634
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <= 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToReserveBase <= 0) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: Codeunit6502.txt:649
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <= 0) = True -> IF (ReservEntry."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (QtyToReserveBase <= 0) = False -> IF (ReservEntry."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 3: IF (QtyToReserveBase <= 0) = True -> IF (ReservEntry."Quantity (Base)" < 0) = False
    - Unresolved incoming values: ReservEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToReserveBase > UnreservedQty
- Source: Codeunit6502.txt:654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <= 0) = True -> IF (ReservEntry."Quantity (Base)" < 0) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: QtyToReserveBase, UnreservedQty
  - Incoming path 2: IF (QtyToReserveBase <= 0) = False -> IF (ReservEntry."Quantity (Base)" < 0) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: QtyToReserveBase, UnreservedQty
  - Incoming path 3: IF (QtyToReserveBase <= 0) = True -> IF (ReservEntry."Quantity (Base)" < 0) = False -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: QtyToReserveBase, UnreservedQty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6502.ReserveItemTrackingLine2

IF condition: QtyToReserveBase <= 0
- Source: Codeunit6502.txt:666
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" < 0
- Source: Codeunit6502.txt:671
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <= 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToReserveBase <= 0) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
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

### Codeunit 99000831.CollectAffectedSurplusEntries

IF condition: NOT TempSurplusEntry.FINDSET
- Source: Codeunit99000831.txt:805
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSurplusEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.UpdateActionMessages

IF condition: NOT ActionMessageEntry.ISEMPTY
- Source: Codeunit99000831.txt:874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ActionMessageEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SurplusEntry."Reservation Status" = SurplusEntry."Reservation Status"::Surplus)
- Source: Codeunit99000831.txt:876
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ActionMessageEntry.ISEMPTY) = True
    - Unresolved incoming values: SurplusEntry."Reservation Status"
  - Incoming path 2: IF (NOT ActionMessageEntry.ISEMPTY) = False
    - Unresolved incoming values: SurplusEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.UpdateOrderTracking

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Codeunit99000831.txt:831
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)
- Source: Codeunit99000831.txt:847
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - TempReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: TempReservEntry."Entry No.", TempReservEntry.Positive
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: TempReservEntry."Entry No.", TempReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000831.txt:848
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Entry No." <> 0
- Source: Codeunit99000831.txt:852
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Entry No."
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Entry No."
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: SurplusEntry."Entry No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" = 0
- Source: Codeunit99000831.txt:853
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 849)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 849)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempReservEntry.INSERT
- Source: Codeunit99000831.txt:860
- Table field references:
  - TempReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - 9 additional incoming paths omitted.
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

### Table 337.TextCaption

CASE condition: "Source Type"
- Source: Table337.txt:179
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 6500.CheckWhseItemTrkgSetup

IF condition: Item."No." <> ItemNo
- Source: Codeunit6500.txt:1858
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit6500.txt:1860
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Codeunit6500.txt:1861
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired) AND ShowError
- Source: Codeunit6500.txt:1866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetLotSNDataSet

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2348
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2351
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = False
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SynchronizeItemTracking2

IF condition: ReservEntry2.ISEMPTY
- Source: Codeunit6500.txt:1930
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.ISEMPTY
- Source: Codeunit6500.txt:1931
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True
    - Unresolved incoming values: FromReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DialogText <> ''
- Source: Codeunit6500.txt:1933
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(DialogText)
- Source: Codeunit6500.txt:1934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: Codeunit6500.txt:1941
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - FromReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = False
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToRowID <> SecondSourceRowID
- Source: Codeunit6500.txt:1949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 1944)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 1944)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 1944)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: Codeunit6500.txt:1953
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - FromReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)
- Source: Codeunit6500.txt:1958
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" > 0
- Source: Codeunit6500.txt:1963
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry2."Quantity (Base)"
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry2."Quantity (Base)"
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False
    - Unresolved incoming values: ReservEntry2."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1.FINDSET
- Source: Codeunit6500.txt:1974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDFIRST
- Source: Codeunit6500.txt:1978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1
- Source: Codeunit6500.txt:1979
- Table field references:
  - TempTrkgSpec2.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec2."Quantity (Base)", SignFactor2, TempTrkgSpec1."Quantity (Base)", SignFactor1
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec2."Quantity (Base)", SignFactor2, TempTrkgSpec1."Quantity (Base)", SignFactor1
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec2."Quantity (Base)", SignFactor2, TempTrkgSpec1."Quantity (Base)", SignFactor1
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDFIRST
- Source: Codeunit6500.txt:1999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 2: IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 3: IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrkgSpec3.ISEMPTY
- Source: Codeunit6500.txt:2010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec3.ISEMPTY
  - Incoming path 2: IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec3.ISEMPTY
  - Incoming path 3: IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec3.ISEMPTY
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DialogText <> ''
- Source: Codeunit6500.txt:2011
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 3: IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(DialogText)
- Source: Codeunit6500.txt:2012
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line"
- Source: Codeunit6500.txt:2017
- Table field references:
  - TempTrkgSpec3 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3."Source Type", DATABASE
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3."Source Type", DATABASE
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry."Source Type" <> ReservEntry2."Source Type"
- Source: Codeunit6500.txt:2021
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE  -> IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") = False
    - Unresolved incoming values: FromReservEntry."Source Type", ReservEntry2."Source Type"
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE  -> IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") = False
    - Unresolved incoming values: FromReservEntry."Source Type", ReservEntry2."Source Type"
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE  -> IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") = False
    - Unresolved incoming values: FromReservEntry."Source Type", ReservEntry2."Source Type"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.AdjustForDoubleEntries

IF condition: TempGlobalReservEntry.ISEMPTY
- Source: Codeunit6501.txt:1012
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: Codeunit6501.txt:1019
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: Codeunit6501.txt:1029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 3: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = False
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: Codeunit6501.txt:1041
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = True -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False -> IF (TempGlobalReservEntry.FINDSET) = True -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 3: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = False -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.CheckJobInPurchLine

IF condition: PurchLine.FINDFIRST
- Source: Codeunit6501.txt:1219
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.RefreshBinContent

IF condition: TempEntrySummary.FINDSET
- Source: Codeunit6501.txt:836
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.TransferItemLedgToTempRec

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6501.txt:334
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.Positive
- Source: Codeunit6501.txt:350
- Table field references:
  - TempGlobalReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDSET) = True
    - TempGlobalReservEntry.Positive := ItemLedgEntry.Positive (source line 340)
      - Upstream ItemLedgEntry.Positive has no tracked assignment on this path
  - Incoming path 2: IF (ItemLedgEntry.FINDSET) = False
    - TempGlobalReservEntry.Positive := ItemLedgEntry.Positive (source line 340)
      - Upstream ItemLedgEntry.Positive has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.INSERT
- Source: Codeunit6501.txt:357
- Table field references:
  - TempGlobalReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDSET) = True -> IF (TempGlobalReservEntry.Positive) = True
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - Incoming path 2: IF (ItemLedgEntry.FINDSET) = False -> IF (TempGlobalReservEntry.Positive) = True
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - Incoming path 3: IF (ItemLedgEntry.FINDSET) = True -> IF (TempGlobalReservEntry.Positive) = False
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.TransferReservEntryToTempRec

IF condition: ReservEntry.FINDSET
- Source: Codeunit6501.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.INSERT
- Source: Codeunit6501.txt:369
- Table field references:
  - TempGlobalReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateCurrentPendingQty

IF condition: TempGlobalChangedEntrySummary.FINDSET
- Source: Codeunit6501.txt:658
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateLotSNGlobalChangeRec

IF condition: (ChangeType = ChangeType::Delete) OR NOT LineIsDemand
- Source: Codeunit6501.txt:616
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChangeType, LineIsDemand
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor > 0
- Source: Codeunit6501.txt:621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 2: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = False
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalChangedEntrySummary.FINDFIRST
- Source: Codeunit6501.txt:630
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = True
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDFIRST
  - Incoming path 2: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = False -> IF (CurrentSignFactor > 0) = True
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDFIRST
  - Incoming path 3: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = False
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineIsDemand
- Source: Codeunit6501.txt:631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: LineIsDemand
  - Incoming path 2: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: LineIsDemand
  - Incoming path 3: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: LineIsDemand
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalChangedEntrySummary.FINDLAST
- Source: Codeunit6501.txt:637
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDLAST
  - Incoming path 2: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDLAST
  - Incoming path 3: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineChanged."Serial No." <> ''
- Source: Codeunit6501.txt:644
- Table field references:
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = False -> IF (TempGlobalChangedEntrySummary.FINDLAST) = True
    - Unresolved incoming values: TempItemTrackLineChanged."Serial No."
  - Incoming path 2: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = False -> IF (TempGlobalChangedEntrySummary.FINDLAST) = True
    - Unresolved incoming values: TempItemTrackLineChanged."Serial No."
  - Incoming path 3: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalChangedEntrySummary.FINDFIRST) = False -> IF (TempGlobalChangedEntrySummary.FINDLAST) = True
    - Unresolved incoming values: TempItemTrackLineChanged."Serial No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateTempSummaryWithChange

IF condition: TempGlobalEntrySummary.FINDLAST
- Source: Codeunit6501.txt:677
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalEntrySummary.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:681
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalEntrySummary.FINDFIRST
- Source: Codeunit6501.txt:684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot
- Source: Codeunit6501.txt:699
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot
- Source: Codeunit6501.txt:708
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:712
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalEntrySummary.FINDFIRST
- Source: Codeunit6501.txt:717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:718
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 3: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:731
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 3: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6520.SpecificTracking

IF condition: ((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR          ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")
- Source: Codeunit6520.txt:812
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, ItemTrackingCode."SN Specific Tracking", LotNo, ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

IF condition: ReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:532
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" > 0
- Source: Codeunit99000830.txt:533
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CheckValidity

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation
- Source: Codeunit99000830.txt:482
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:485
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsError
- Source: Codeunit99000830.txt:510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 487)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 489)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Prod. Order Line",         DATABASE::"Prod. Order Componen…
    - IsError := (ReservEntry."Source Subtype" = 4) OR             ((ReservEntry."Source Subtype" = 1) AND (ReservEntry.Binding = ReservEntry.Binding::" ")) (source line 492)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
      - Upstream ReservEntry.Binding has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SetupSplitReservEntry

IF condition: TempTrkgSpec1.FINDSET
- Source: Codeunit99000830.txt:547
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: Codeunit99000830.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False
    - NonReleasedQty := ReservEntry."Quantity (Base)" (source line 546)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:556
- Table field references:
  - TempTrkgSpec1 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)
- Source: Codeunit99000830.txt:563
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDSET
- Source: Codeunit99000830.txt:567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: Codeunit99000830.txt:572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:576
- Table field references:
  - TempTrkgSpec2 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SplitReservEntry

IF condition: NOT TrackingSpecificationExists
- Source: Codeunit99000830.txt:721
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FirstSplit
- Source: Codeunit99000830.txt:722
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True
    - Unresolved incoming values: FirstSplit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrkgSpec1.FINDFIRST
- Source: Codeunit99000830.txt:731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001
- Source: Codeunit99000830.txt:740
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000830.txt:744
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001
- Source: Codeunit99000830.txt:752
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.Positive AND SalesSetup."Exact Cost Reversing Mandatory"
- Source: Codeunit99000830.txt:754
- Table field references:
  - ReservEntry2.Positive AND SalesSetup: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - 21 additional incoming paths omitted.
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

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000831.txt:883
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyItemTrkgByReservStatus

IF condition: QtyToAdd = 0
- Source: Codeunit99000831.txt:579
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToAdd
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.FINDSET
- Source: Codeunit99000831.txt:583
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToAdd = 0) = True
    - Unresolved incoming values: TempReservEntry.FINDSET
  - Incoming path 2: IF (QtyToAdd = 0) = False
    - Unresolved incoming values: TempReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000831.txt:589
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToAdd = 0) = True -> IF (TempReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (QtyToAdd = 0) = False -> IF (TempReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (QtyToAdd = 0) = True -> IF (TempReservEntry.FINDSET) = False
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveOneLine

IF condition: RemainingQtyToReserveBase = 0
- Source: Codeunit99000845.txt:1261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RemainingQtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(CalcReservEntry."Item No.")
- Source: Codeunit99000845.txt:1264
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True
    - Unresolved incoming values: CalcReservEntry."Item No."
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:1269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = False
    - Unresolved incoming values: Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::LIFO
- Source: Codeunit99000845.txt:1272
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::LIFO - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = False -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservSummEntryNo
- Source: Codeunit99000845.txt:1286
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 99000845.CollectTrackingSpecification

IF condition: NOT TempTrackingSpecification.FINDSET
- Source: Codeunit99000845.txt:2770
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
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

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.ClearApplFromToItemEntry

IF condition: Positive
- Source: Table337.txt:332
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 22 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 122 — Purch. Inv. Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 8 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 27 — Item | READ | 22 | 1 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 155 | 1 |
| Table 336 — Tracking Specification | READ | 62 | 1 |
| Table 337 — Reservation Entry | READ | 435 | 1 |
| Table 338 — Entry Summary | READ | 3 | 0 |
| Table 339 — Item Application Entry | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 3 | 1 |
| Table 37 — Sales Line | READ | 34 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 33 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 5 | 0 |
| Table 5406 — Prod. Order Line | READ | 21 | 0 |
| Table 5407 — Prod. Order Component | READ | 22 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 5 | 1 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 30 | 0 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 26 | 0 |
| Table 5769 — Warehouse Setup | READ | 6 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 27 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 7 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 72 | 1 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 4 | 1 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 33 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 12 | 0 |
| Table 900 — Assembly Header | READ | 21 | 0 |
| Table 901 — Assembly Line | READ | 21 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 910 — Posted Assembly Header | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000829 — Planning Component | READ | 15 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 1003 — Job Planning Line | REF | 12 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 210 — Job Journal Line | REF | 11 | 1 |
| Table 246 — Requisition Line | REF | 18 | 1 |
| Table 32 — Item Ledger Entry | REF | 40 | 1 |
| Table 336 — Tracking Specification | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 34 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 33 | 1 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 35 | 1 |
| Table 5407 — Prod. Order Component | REF | 38 | 1 |
| Table 5741 — Transfer Line | REF | 33 | 1 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 1 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 1 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 22 | 1 |
| Table 5990 — Service Shipment Header | REF | 2 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 2 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 1 | 1 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 7 | 1 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 22 | 1 |
| Table 900 — Assembly Header | REF | 20 | 0 |
| Table 901 — Assembly Line | REF | 22 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000829 — Planning Component | REF | 15 | 0 |
| Table 14 — Location | RELATION | 12 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 27 — Item | RELATION | 3 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 11 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 6 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 2 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 2 | 0 |
| Table 14 — Location | VAR | 13 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 9 | 0 |
| Table 27 — Item | VAR | 22 | 1 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 2 | 1 |
| Table 32 — Item Ledger Entry | VAR | 50 | 1 |
| Table 336 — Tracking Specification | VAR | 57 | 1 |
| Table 337 — Reservation Entry | VAR | 218 | 1 |
| Table 338 — Entry Summary | VAR | 16 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 3 | 1 |
| Table 37 — Sales Line | VAR | 17 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 14 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 8 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 1 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 9 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 9 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 11 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 10 | 1 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 8 | 1 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 2 | 0 |
| Table 6660 — Return Receipt Header | VAR | 2 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 10 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 13 | 0 |
| Table 900 — Assembly Header | VAR | 10 | 0 |
| Table 901 — Assembly Line | VAR | 8 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 7 | 0 |
| Table 99000849 — Action Message Entry | VAR | 7 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 336 — Tracking Specification | WRITE | 5 | 1 |
| Table 337 — Reservation Entry | WRITE | 83 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | WRITE | 8 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 50035.AddToGlobalRecordSet | CUSTOM | Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD |
| Codeunit 50035.AssignLotNo | CUSTOM | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 50035.AssignLotNo | CUSTOM | Codeunit 6501.UpdateLotSNDataSetWithChange | STANDARD_UNCHANGED |
| Codeunit 50035.AssignLotNoDate | CUSTOM | Codeunit 6501.UpdateLotSNDataSetWithChange | STANDARD_UNCHANGED |
| Codeunit 50035.AssignSerialNo | CUSTOM | Page 6513.GetFields | STANDARD_UNCHANGED |
| Codeunit 50035.AssignSerialNo | CUSTOM | Page 6513.SetFields | STANDARD_UNCHANGED |
| Codeunit 50035.AssignSerialNoBatch | CUSTOM | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 50035.AssignSerialNoBatch | CUSTOM | Codeunit 6501.UpdateLotSNDataSetWithChange | STANDARD_UNCHANGED |
| Codeunit 50035.LotSnAvailable | CUSTOM | Codeunit 6501.LotSNAvailable | STANDARD_UNCHANGED |
| Codeunit 50035.ReestablishReservations | CUSTOM | Codeunit 6502.ReserveItemTrackingLine2 | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.CreateReservEntryFor | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.GetLastEntry | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.SetApplyFromEntryNo | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.SetDates | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.SetNewExpirationDate | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000830.SetNewSerialLotNo | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000831.AddItemTrackingToTempRecSet | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000831.RetrieveLostReservQty | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000831.UpdateActionMessages | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000845.DeleteReservEntries2 | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000845.SetItemTrackingHandling | STANDARD_UNCHANGED |
| Codeunit 50035.RegisterChange | CUSTOM | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 50035.ReserveItemTrackingLine | CUSTOM | Codeunit 6502.ReserveItemTrackingLine | STANDARD_UNCHANGED |
| Codeunit 50035.SetQtyToHandleAndInvoice | CUSTOM | Codeunit 6500.SetPointerFilter | MODIFIED_STANDARD |
| Codeunit 50035.SetQtyToHandleAndInvoice | CUSTOM | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6500.ComposeRowID | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6500.IsOrderNetworkEntity | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6500.ItemTrkgIsManagedByWhse | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6501.RetrieveLookupData | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6501.SetCurrentBinAndItemTrkgCode | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Table 337.TextCaption | MODIFIED_STANDARD |
| Codeunit 50035.SynchronizeLinkedSources | CUSTOM | Codeunit 6500.SynchronizeItemTracking | MODIFIED_STANDARD |
| Codeunit 50035.UpdateOrderTracking | CUSTOM | Codeunit 99000831.CollectAffectedSurplusEntries | STANDARD_UNCHANGED |
| Codeunit 50035.UpdateOrderTracking | CUSTOM | Codeunit 99000831.UpdateOrderTracking | STANDARD_UNCHANGED |
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeItemTracking | MODIFIED_STANDARD | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeItemTracking2 | MODIFIED_STANDARD | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeItemTracking2 | MODIFIED_STANDARD | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.ClearApplFromToItemEntry | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.UpdateItemTracking | MODIFIED_STANDARD |
| Codeunit 99000845.AutoReserveOneLine | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.CheckQuantityIsCompletelyReleased | STANDARD_UNCHANGED | Table 337.TextCaption | MODIFIED_STANDARD |
| Codeunit 99000845.DeleteReservEntries2 | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.MatchSurplus | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |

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

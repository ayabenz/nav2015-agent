# NAV Business Process: Codeunit 50035

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50035`
- Maximum call depth: `2`
- Procedures discovered: `129`
- CALL edges: `175`
- Procedures with condition analysis: `129`
- Table metadata loaded: `88`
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
  - Evidence: `AllObjects.txt:2980116` — `TrackSpec.VALIDATE("Quantity (Base)",SourceQuantityArray[1]);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980117` — `TrackSpec.VALIDATE("Qty. to Handle (Base)",SourceQuantityArray[2]);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980118` — `TrackSpec.VALIDATE("Qty. to Invoice (Base)",SourceQuantityArray[3]);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980119` — `TrackSpec.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980122` — `TempItemTrackLineModify.INSERT;`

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
  - Evidence: `AllObjects.txt:2978592` — `TempReservEntry.INSERT;`
- **record_write** — IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978609` — `TempTrackingSpecification.INSERT;`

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
  - Evidence: `AllObjects.txt:2978619-2978621` — `WITH TrackSpec DO BEGIN

      TempTrackingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (TempTrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978623-2978624` — `REPEAT
          TempTrackingSpecification.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978625` — `TempTrackingSpecification.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978626-2978627` — `TempTrackingSpecification.CALCSUMS("Quantity (Base)","Qty. to Handle (Base)",
            "Qty. to Invoice (Base)","Quantity Handled (Base)","Quantity Invoiced (Base)");`
- **record_write** — IF ("Buffer Status" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978652` — `xTempItemTrackingLine.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978654` — `TempTrackingSpecification.FIND('+');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978655` — `TempTrackingSpecification.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978656` — `TempTrackingSpecification.SETRANGE("Serial No.");`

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
  - Evidence: `AllObjects.txt:2979524` — `Item.TESTFIELD("Lot Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979532` — `TempItemTrackLineInsert.INSERT;`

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
  - Evidence: `AllObjects.txt:2980106` — `TempItemTrackLineInsert.INSERT;`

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
  - Evidence: `AllObjects.txt:2979459` — `ERROR(Text008);`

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
  - Evidence: `AllObjects.txt:2979477-2979479` — `WITH TrackSpec DO BEGIN
      IF QtyToCreate <= 0 THEN
        ERROR(Text009);`
- **error** — IF (QtyToCreate MOD 1 <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979481` — `ERROR(Text008);`
- **record_validation** — IF (CreateLotNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979487` — `Item.TESTFIELD("Lot Nos.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979491` — `Item.TESTFIELD("Serial Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979499` — `TempItemTrackLineInsert.INSERT;`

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
  - Evidence: `AllObjects.txt:2978753` — `ERROR(Text002,Text003)`
- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978755` — `ERROR(Text002,Text004);`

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
  - Evidence: `AllObjects.txt:2979383` — `EXIT;`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979388` — `ProdOrderRoutingLine.SETRANGE(Status,TrackingSpecification."Source Subtype");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979389` — `ProdOrderRoutingLine.SETRANGE("Prod. Order No.",TrackingSpecification."Source ID");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979390` — `ProdOrderRoutingLine.SETRANGE("Routing Reference No.",TrackingSpecification."Source Prod. Order Line");`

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
  - Evidence: `AllObjects.txt:2979341` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979343` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979344` — `ItemEntryRelation.SETRANGE("Order No.",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979345` — `ItemEntryRelation.SETRANGE("Order Line No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979350` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Shipment Line");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979354` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Receipt Line");`
- **record_lookup** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979359-2979360` — `REPEAT
          ItemLedgerEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979371` — `TempTrackingSpecification.INSERT;`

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
  - Evidence: `AllObjects.txt:2978863` — `EXIT(IdenticalArray[1] AND IdenticalArray[2]);`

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
  - Evidence: `AllObjects.txt:2978717` — `Item.GET(ItemNo);`
- **record_validation** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978718` — `Item.TESTFIELD("Item Tracking Code");`
- **record_lookup** — IF (Item."No." <> ItemNo) THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978720` — `ItemTrackingCode.GET(Item."Item Tracking Code");`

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
  - Evidence: `AllObjects.txt:2979876` — `EXIT(ItemTrackingDataCollection.LotSNAvailable(TrackingSpecification,LookupMode));`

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
  - Evidence: `AllObjects.txt:2979230` — `ReservEntry1.MODIFY;`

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
  - Evidence: `AllObjects.txt:2978876` — `EXIT(LastEntryNo);`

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
  - Evidence: `AllObjects.txt:2979690` — `EXIT(-1)`
- **exit** — IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979692` — `EXIT(1)`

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
  - Evidence: `AllObjects.txt:2978868-2978870` — `EXIT(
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
  - Evidence: `AllObjects.txt:2979941` — `TempItemTrackLineReserv.DELETEALL;`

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
  - Evidence: `AllObjects.txt:2979045` — `EXIT(TRUE);`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979046` — `TempReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979047` — `TempReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979054` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979055` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_write** — CASE (ChangeType) = ChangeType::Insert → IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979061` — `TempItemTrackLineReserv.INSERT;`
- **exit** — CASE (ChangeType) = ChangeType::Insert → IF (OldTrackingSpecification."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979065` — `EXIT(TRUE);`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979101` — `ReservEntry1.SETRANGE("Lot No.",ReservEntry1."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979102` — `ReservEntry1.SETRANGE("Serial No.",ReservEntry1."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Insert → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979103` — `ReservEntry1.SETFILTER("Entry No.",'<>%1',ReservEntry1."Entry No.");`
- **exit** — CASE (ChangeType) = ChangeType::Modify → IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979120` — `EXIT(QtyToHandleAndInvoiceChanged(ReservEntry1,ReservEntry2));`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979125` — `TempReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979126` — `TempReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979134` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979135` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_write** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) THEN → IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979141` — `TempItemTrackLineReserv.INSERT;`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979151` — `TempReservEntry.SETRANGE("Serial No.",OldTrackingSpecification."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979152` — `TempReservEntry.SETRANGE("Lot No.",OldTrackingSpecification."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979164` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::Modify → IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979165` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979176` — `ReservEntry1.SETRANGE("Lot No.",ReservEntry1."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979177` — `ReservEntry1.SETRANGE("Serial No.",ReservEntry1."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979179` — `TempReservEntry.SETRANGE("Serial No.",OldTrackingSpecification."Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979180` — `TempReservEntry.SETRANGE("Lot No.",OldTrackingSpecification."Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979191` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979192` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_filter** — CASE (ChangeType) = ChangeType::FullDelete,ChangeType::PartDelete → IF (ChangeType = ChangeType::FullDelete) ELSE → IF (ModifySharedFields) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979198` — `ReservEntry1.SETRANGE("Reservation Status");`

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
  - Evidence: `AllObjects.txt:2979699-2979701` — `WITH TrackSpec DO BEGIN

      SourceSpecification.TESTFIELD("Source Type");`
- **record_filter** — IF (NOT CalledFromSynchWhseItemTrkg) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979703` — `TempSpecification.RESET;`
- **exit** — IF (NOT TempSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979705` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979714` — `tblTotalItemTracking.SETRANGE(tblTotalItemTracking."Item No.", "Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979715` — `tblTotalItemTracking.SETRANGE(tblTotalItemTracking."Source ID", "Source ID");`
- **error** — IF (UpdateUndefinedQty) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979763-2979764` — `ERROR(Text014,TotalItemTrackingLine."Quantity (Base)",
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
  - Evidence: `AllObjects.txt:2979893-2979898` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979893-2979898` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979901` — `TempItemTrackLineInsert.MODIFY;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979904` — `TempItemTrackLineModify.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979910` — `TempItemTrackLineInsert.INSERT;`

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
  - Evidence: `AllObjects.txt:2979245` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979258` — `ReservEntry1.SETRANGE("Lot No.",ReservEntry1."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979259` — `ReservEntry1.SETRANGE("Serial No.",ReservEntry1."Serial No.");`
- **record_filter** — IF ((TrackingSpecification."Lot No." <> '') OR
         (TrackingSpecification."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979264` — `TrackingSpecification.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF ((TrackingSpecification."Lot No." <> '') OR
         (TrackingSpecification."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979265` — `TrackingSpecification.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_write** — IF ((TrackingSpecification."Lot No." <> '') OR
         (TrackingSpecification."Serial No." <> '')) THEN → IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979283` — `TrackingSpecification.MODIFY;`
- **record_filter** — IF (TrackingSpecification."Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979294-2979297` — `FOR ReservEntry1."Reservation Status" := ReservEntry1."Reservation Status"::Reservation TO
          ReservEntry1."Reservation Status"::Prospect
        DO BEGIN
          ReservEntry1.SETRANGE("Reservation Status",ReservEntry1."Reservation Status");`
- **record_write** — IF (TrackingSpecification."Lot No." <> '') THEN → IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR
                 (ReservEntry1."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) AND NOT ReservEntry1.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979313` — `ReservEntry1.MODIFY;`
- **record_write** — IF (ReservEntry1.FIND('-')) THEN → IF ((ReservEntry1."Qty. to Handle (Base)" <> TotalQtyToHandle) OR
             (ReservEntry1."Qty. to Invoice (Base)" <> TotalQtyToInvoice) AND NOT ReservEntry1.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979330` — `ReservEntry1.MODIFY;`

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
  - Evidence: `AllObjects.txt:2978576` — `EXIT;`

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
  - Evidence: `AllObjects.txt:2978378` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978379` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978380` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978381` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978383` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978463-2978465` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978467` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978468` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978469` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978470` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978471` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978472` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ("Whse. Shipment View") THEN → IF ("Whse. Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978478` — `ReservEntry.SETRANGE("Whse. Shipment No.", "Whse. Shipment No.");`
- **record_filter** — IF ("Whse. Shipment View") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978481` — `ReservEntry.SETRANGE("Whse. Shipment No.", '');`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978489` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978491` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978492` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978493` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978502-2978504` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978506` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978507` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978508` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978509` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978510` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978511` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978516` — `TempTrackingSpecification.INSERT;`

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
  - Evidence: `AllObjects.txt:2979776` — `EXIT(FALSE);`
- **exit** — IF (SecondSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979778` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979781` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2978807` — `TempReservEntry.SETCURRENTKEY("Entry No.",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978808` — `ReservEntry.SETCURRENTKEY("Entry No.",Positive);`
- **exit** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978812-2978814` — `REPEAT
          IF NOT TempReservEntry.GET(ReservEntry."Entry No.",ReservEntry.Positive) THEN
            EXIT(FALSE);`
- **record_lookup** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978812-2978814` — `REPEAT
          IF NOT TempReservEntry.GET(ReservEntry."Entry No.",ReservEntry.Positive) THEN
            EXIT(FALSE);`
- **exit** — IF (NOT EntriesAreIdentical(ReservEntry,TempReservEntry,IdenticalArray)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978816` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978820` — `OK := RecordCount = TempReservEntry.COUNT;`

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
  - Evidence: `AllObjects.txt:2979676-2979679` — `MESSAGE(
            Text011,
            TABLECAPTION,FIELDCAPTION("Serial No."),"Serial No.",
            FIELDCAPTION("Lot No."),"Lot No.")`
- **message** — IF (Exists AND CurrentFormIsOpen) THEN → IF ("Serial No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979681-2979683` — `MESSAGE(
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
  - Evidence: `AllObjects.txt:2979213` — `EXIT;`
- **exit** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979215` — `EXIT;`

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
  - Evidence: `AllObjects.txt:2978891` — `ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978904` — `NoOfLines := TempItemTrackLineInsert.COUNT + TempItemTrackLineModify.COUNT + TempItemTrackLineDelete.COUNT;`
- **record_write** — IF (TempItemTrackLineDelete.FIND('-')) THEN → IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978913` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineDelete.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978915` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — IF (TempItemTrackLineModify.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978940` — `TempItemTrackLineModify.DELETEALL;`
- **error** — IF (TempItemTrackLineInsert.FIND('-')) THEN → IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978951` — `ERROR(Text005);`
- **record_write** — IF (TempItemTrackLineInsert.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978957` — `TempItemTrackLineInsert.DELETEALL;`
- **error** — IF (NOT TempRecIsValid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978965` — `ERROR(Text007);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978977` — `xTempItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978979` — `xTempItemTrackingLine.SETCURRENTKEY("Entry No.");`
- **record_write** — IF (FIND('-')) THEN → IF (RegisterChange(xTempItemTrackingLine,TrackSpec,ChangeType::Modify,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978989` — `xTempItemTrackingLine.MODIFY;`
- **record_write** — IF (FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978995` — `xTempItemTrackingLine.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979005` — `xTempItemTrackingLine.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979007` — `ERROR(Text005);`
- **commit** — IF (NOT BlockCommit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2979018` — `COMMIT;`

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
  - Evidence: `AllObjects.txt:2979430-2979432` — `WITH TrackSpec DO BEGIN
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
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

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
  - Evidence: `AllObjects.txt:2923549` — `EXIT(STRSUBSTNO('"%1";"%2";"%3";"%4";"%5";"%6"',Type,Subtype,StrArray[1],StrArray[2],ProdOrderLine,RefNo));`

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
  - Evidence: `AllObjects.txt:2925358` — `EXIT;`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925365` — `ItemLedgEntry.SETFILTER("Expiration Date",'<>%1',ItemLedgEntry."Expiration Date");`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925366` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **error** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN → IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925368` — `ERROR(Text007,LotNo);`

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
  - Evidence: `AllObjects.txt:2924011` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924013` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924015` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924017` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924019` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924021` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924023` — `EXIT(TRUE);`
- **exit** — CASE (Type) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924025` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924027` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2924787` — `EXIT(FALSE);`
- **exit** — IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924790` — `EXIT(FALSE);`
- **exit** — IF (NOT (SNRequired OR LNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924794` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924796-2924797` — `WhseShipmentLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924798` — `WhseShipmentLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924799` — `WhseShipmentLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924800` — `WhseShipmentLine.SETRANGE("Source No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924801` — `WhseShipmentLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (NOT WhseShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924803` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924805-2924806` — `WhseWkshLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924807` — `WhseWkshLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924808` — `WhseWkshLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924809` — `WhseWkshLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924811` — `WhseWkshLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924812` — `WhseWkshLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924814` — `WhseWkshLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN → IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) THEN → IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924818` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924820-2924821` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924822` — `WhseActivLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924823` — `WhseActivLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924824` — `WhseActivLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924826` — `WhseActivLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924827` — `WhseActivLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924829` — `WhseActivLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseActivLine.FINDFIRST) THEN → IF (WhseActivLine."Activity Type" IN [WhseActivLine."Activity Type"::Pick,
                                             WhseActivLine."Activity Type"::"Invt. Put-away",
                                             WhseActivLine."Activity Type"::"Invt. Pick"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924835` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924837` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2927228` — `CurrItemTrackingCode.TESTFIELD(Code);`
- **exit** — CASE (LookupMode) = LookupMode::"Serial No." → IF ((TrackingSpecification."Serial No." = '') OR (NOT CurrItemTrackingCode."SN Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927232` — `EXIT(TRUE);`
- **exit** — CASE (LookupMode) = LookupMode::"Lot No." → IF ((TrackingSpecification."Lot No." = '') OR (NOT CurrItemTrackingCode."Lot Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927235` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927241` — `TempGlobalEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927242` — `TempGlobalEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — CASE (LookupMode) = LookupMode::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927247` — `TempGlobalEntrySummary.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — CASE (LookupMode) = LookupMode::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927248` — `TempGlobalEntrySummary.SETFILTER("Total Available Quantity",'< %1',0);`
- **exit** — CASE (LookupMode) = LookupMode::"Serial No." → IF (CheckJobInPurchLine(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927250` — `EXIT(TempGlobalEntrySummary.FINDFIRST);`
- **exit** — CASE (LookupMode) = LookupMode::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927251` — `EXIT(TempGlobalEntrySummary.ISEMPTY);`
- **record_filter** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927255` — `TempGlobalEntrySummary.SETRANGE("Serial No.",'');`
- **record_filter** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927256` — `TempGlobalEntrySummary.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_calculation** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927257` — `TempGlobalEntrySummary.CALCSUMS("Total Available Quantity");`
- **exit** — CASE (LookupMode) = LookupMode::"Lot No." → IF (CheckJobInPurchLine(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927259` — `EXIT(TempGlobalEntrySummary.FINDFIRST);`
- **exit** — CASE (LookupMode) = LookupMode::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927260` — `EXIT(TempGlobalEntrySummary."Total Available Quantity" >= 0);`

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
  - Evidence: `AllObjects.txt:2926960` — `TempGlobalReservEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926961` — `TempGlobalReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926962` — `TempGlobalEntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926963` — `TempGlobalEntrySummary.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926965` — `ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926968-2926969` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Item Tracking","Reservation Status","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926970` — `ReservEntry.SETRANGE("Item No.",TrackingSpecification."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926971` — `ReservEntry.SETRANGE("Variant Code",TrackingSpecification."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926972` — `ReservEntry.SETRANGE("Location Code",TrackingSpecification."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926973` — `ReservEntry.SETFILTER("Item Tracking",'<>%1',ReservEntry."Item Tracking"::None);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926975` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926976-2926977` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code","Location Code","Item Tracking",
        "Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926978` — `ItemLedgEntry.SETRANGE("Item No.",TrackingSpecification."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926979` — `ItemLedgEntry.SETRANGE("Variant Code",TrackingSpecification."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926980` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926981` — `ItemLedgEntry.SETRANGE("Location Code",TrackingSpecification."Location Code");`
- **record_filter** — IF (FullDataSet) ELSE → IF (TrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926988-2926989` — `REPEAT
            ItemLedgEntry.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926990` — `ReservEntry.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926991` — `ItemLedgEntry.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926992` — `ReservEntry.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926998` — `TempGlobalEntrySummary.RESET;`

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
  - Evidence: `AllObjects.txt:2927280` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927282` — `TempGlobalChangedEntrySummary.GET(LastEntryNo);`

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
  - Evidence: `AllObjects.txt:2928616` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2928628-2928630` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2928632` — `ReservEntry.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2928633` — `ReservEntry.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2928634` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`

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
  - Evidence: `AllObjects.txt:2928653` — `EXIT;`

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
  - Evidence: `AllObjects.txt:3002039` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002040` — `TempTrkgSpec2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002041` — `TempTrkgSpec1.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002042` — `TempTrkgSpec2.DELETEALL;`
- **exit** — IF (Status < Status::Surplus) THEN → IF (InsertReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002048` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002050` — `InsertReservEntry.TESTFIELD("Source Type");`
- **record_validation** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002072` — `InsertReservEntry2.TESTFIELD("Source Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002124` — `ReservEntry.INSERT;`
- **record_write** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002128` — `ReservEntry2.INSERT;`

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
  - Evidence: `AllObjects.txt:3002162` — `InsertReservEntry.TESTFIELD("Qty. per Unit of Measure");`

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
  - Evidence: `AllObjects.txt:3002428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002474` — `EXIT(-1);`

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
  - Evidence: `AllObjects.txt:3003485` — `EXIT(QtyToAdd);`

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
  - Evidence: `AllObjects.txt:3003716` — `TempSurplusEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003717` — `TempReservEntry.RESET;`
- **exit** — IF (NOT TempSurplusEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003720` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003724` — `TempReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003727` — `TempSurplusEntry.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003729` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3003785` — `ActionMessageEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003786` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003787` — `ActionMessageEntry.SETRANGE("Reservation Entry",SurplusEntry."Entry No.");`
- **record_write** — IF (NOT ActionMessageEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003789` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (NOT (SurplusEntry."Reservation Status" = SurplusEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003791` — `EXIT;`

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
  - Evidence: `AllObjects.txt:3003751` — `ReservEntry.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003754` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003759` — `SurplusEntry.TESTFIELD("Entry No.",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003760` — `TempReservEntry.TESTFIELD("Item No.",Item."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003765` — `TempReservEntry.DELETE;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003768` — `ReservEntry.DELETE`
- **record_validation** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003770` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003771` — `ReservEntry.MODIFY;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (NOT TempReservEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003775` — `TempReservEntry.MODIFY;`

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
  - Evidence: `AllObjects.txt:3012091` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012093` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012099` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012116` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012117` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012126` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012127` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012138` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012142-3012143` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012147-3012149` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012153` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012154` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012159-3012162` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012159-3012162` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012171` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012175` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012176` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012182-3012186` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012193` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012194` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012221` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012223` — `CalcReservEntry4.MODIFY;`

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
  - Evidence: `AllObjects.txt:3012677-3012680` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012681` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012682` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012683` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012684` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012685` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012686` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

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
  - Evidence: `AllObjects.txt:71640` — `EXIT(ItemLedgEntry.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71642` — `EXIT(SalesLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71644` — `EXIT(ReqLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71646` — `EXIT(PurchLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Item Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71648` — `EXIT(ItemJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71650` — `EXIT(JobJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71652` — `EXIT(ProdOrderLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71654` — `EXIT(ProdOrderComp.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71656` — `EXIT(AssemblyHeader.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71658` — `EXIT(AssemblyLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71660` — `EXIT(TransLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71662` — `EXIT(ServLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71664` — `EXIT(Text001);`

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
  - Evidence: `AllObjects.txt:2797051` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797055` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797056` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797058-2797060` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797061-2797063` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797070` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797071-2797073` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797078` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797079` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797090` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797091-2797093` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797102` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797104-2797106` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797108` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797111` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797114` — `EXIT(NoSeriesLine."Last No. Used");`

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
  - Evidence: `AllObjects.txt:2924848` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924851` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924856` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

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
  - Evidence: `AllObjects.txt:2925331` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925332` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925334` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925335` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925336` — `ItemLedgEntry.SETRANGE("Variant Code",Variant);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925338` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo)`
- **record_filter** — IF (LotNo <> '') ELSE → IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925341` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925342` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **exit** — IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925345` — `EXIT(ItemLedgEntry.FINDLAST);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925347` — `ItemLedgEntry.SETRANGE(Open);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925348` — `EXIT(ItemLedgEntry.FINDLAST);`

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
  - Evidence: `AllObjects.txt:2924921` — `EXIT;`
- **message** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924924` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924925` — `EXIT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924959` — `TempTrkgSpec1.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924960` — `TempTrkgSpec2.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924961` — `TempTrkgSpec1.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924962` — `TempTrkgSpec2.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924964-2924965` — `REPEAT
            TempTrkgSpec2.SETRANGE("Lot No.",TempTrkgSpec1."Lot No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924966` — `TempTrkgSpec2.SETRANGE("Serial No.",TempTrkgSpec1."Serial No.");`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924970-2924971` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",
                  (TempTrkgSpec1."Quantity (Base)" * SignFactor1 - TempTrkgSpec2."Quantity (Base)" * SignFactor2));`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924973` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924975` — `TempTrkgSpec2.DELETE;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924978` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)" * SignFactor1);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924980` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924983` — `TempTrkgSpec1.DELETE;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924986` — `TempTrkgSpec2.RESET;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924991` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",-TempTrkgSpec2."Quantity (Base)" * SignFactor2);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924993` — `TempTrkgSpec3.INSERT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924997` — `TempTrkgSpec3.RESET;`
- **message** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925002` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925003` — `EXIT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925007` — `TempTrkgSpec3.MODIFYALL("Location Code",ReservEntry2."Location Code");`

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
  - Evidence: `AllObjects.txt:2927675` — `TempGlobalAdjustEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927676` — `TempGlobalAdjustEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927678` — `TempGlobalTrackingSpec.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927679` — `TempGlobalTrackingSpec.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927682` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927683` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927684` — `TempGlobalReservEntry.SETRANGE("Reservation Status",TempGlobalReservEntry."Reservation Status"::Prospect);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927685` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927686` — `TempGlobalReservEntry.SETRANGE("Source Subtype",5,6);`
- **exit** — IF (TempGlobalReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927688` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927690` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927691` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927692` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927693` — `TempGlobalReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927700` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927701` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927702` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927703` — `TempGlobalReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927710` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927711` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927712` — `TempGlobalReservEntry.SETRANGE("Reservation Status",TempGlobalReservEntry."Reservation Status"::Prospect);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927713` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927714` — `TempGlobalReservEntry.SETRANGE("Source Subtype",5,6);`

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
  - Evidence: `AllObjects.txt:2927888-2927890` — `WITH TrackingSpecification DO BEGIN
        IF ("Source Type" = DATABASE::"Purchase Line") AND ("Source Subtype" = "Source Subtype"::"3") THEN BEGIN
          PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927891` — `PurchLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927892` — `PurchLine.SETRANGE("Document No.","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927893` — `PurchLine.SETRANGE("Line No.","Source Ref. No.");`
- **exit** — IF (PurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927895` — `EXIT(PurchLine."Job No." <> '');`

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
  - Evidence: `AllObjects.txt:2927510` — `TempEntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927517` — `TempEntrySummary.MODIFY;`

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
  - Evidence: `AllObjects.txt:2927331` — `TempGlobalChangedEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927332` — `TempGlobalChangedEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`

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
  - Evidence: `AllObjects.txt:2927299` — `TempGlobalChangedEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927300` — `TempGlobalChangedEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927302` — `TempGlobalChangedEntrySummary.SETRANGE("Serial No.",TempItemTrackLineChanged."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927303` — `TempGlobalChangedEntrySummary.SETRANGE("Lot No.",TempItemTrackLineChanged."Lot No.");`
- **record_write** — IF (TempGlobalChangedEntrySummary.FINDFIRST) THEN → IF (LineIsDemand) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927308` — `TempGlobalChangedEntrySummary.MODIFY;`
- **record_filter** — IF (TempGlobalChangedEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927311` — `TempGlobalChangedEntrySummary.RESET;`
- **record_write** — IF (TempGlobalChangedEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927321` — `TempGlobalChangedEntrySummary.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927324` — `EXIT(TempGlobalChangedEntrySummary."Entry No.");`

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
  - Evidence: `AllObjects.txt:2927351` — `TempGlobalEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927355` — `TempGlobalEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927357` — `TempGlobalEntrySummary.SETRANGE("Serial No.",ChangedEntrySummary."Serial No.");`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927358` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_write** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF (TempGlobalEntrySummary.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927363` — `TempGlobalEntrySummary.MODIFY;`
- **record_write** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF (TempGlobalEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927371` — `TempGlobalEntrySummary.INSERT;`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927375` — `TempGlobalEntrySummary.SETFILTER("Serial No.",'<>%1','');`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927376` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_calculation** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927377` — `TempGlobalEntrySummary.CALCSUMS("Current Pending Quantity","Current Requested Quantity");`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927384` — `TempGlobalEntrySummary.SETRANGE("Serial No.",'');`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927385` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927388` — `TempGlobalEntrySummary.SETRANGE("Table ID",0)`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (ChangedEntrySummary."Serial No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927390` — `TempGlobalEntrySummary.SETFILTER("Table ID",'<>%1',0);`
- **record_write** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (TempGlobalEntrySummary.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927401` — `TempGlobalEntrySummary.MODIFY;`
- **record_write** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (TempGlobalEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2927413` — `TempGlobalEntrySummary.INSERT;`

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
  - Evidence: `AllObjects.txt:2929484` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2929486` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:3002483` — `EXIT;`
- **error** — IF (IsError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002511` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:3002555` — `TempTrkgSpec1.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002560` — `TempTrkgSpec1.INSERT;`
- **exit** — IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002564` — `EXIT;`
- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002575` — `TempTrkgSpec2.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002580` — `TempTrkgSpec2.INSERT;`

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
  - Evidence: `AllObjects.txt:3002723` — `EXIT(FALSE)`
- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002726` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002729` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002730` — `TempTrkgSpec1.RESET;`
- **exit** — IF (NOT TempTrkgSpec1.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002732` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002739` — `ReservEntry.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002742` — `TempTrkgSpec1.DELETE;`
- **record_lookup** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002745` — `TempTrkgSpec2.GET(TempTrkgSpec1."Entry No.");`
- **record_validation** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002751` — `ReservEntry2.VALIDATE("Quantity (Base)",TempTrkgSpec2."Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002756` — `TempTrkgSpec2.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002759` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3003070` — `ReservEntry.DELETE;`
- **exit** — IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003072` — `EXIT;`
- **record_lookup** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003078` — `ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003085` — `ReservEntry2.DELETE`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003096` — `ReservEntry2.MODIFY;`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003101` — `ReservEntry2.DELETE(TRUE);`
- **record_validation** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003103` — `ReservEntry2.VALIDATE("Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003104` — `ReservEntry2.MODIFY;`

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
  - Evidence: `AllObjects.txt:3003798` — `Item.GET(ItemNo);`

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
  - Evidence: `AllObjects.txt:3003494` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003496` — `TempReservEntry.SETRANGE("Reservation Status",ReservStatus);`
- **record_lookup** — IF (TempReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003498-3003502` — `REPEAT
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
  - Evidence: `AllObjects.txt:3011437` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3011440` — `EXIT;`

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
  - Evidence: `AllObjects.txt:3014064` — `SynchronizingSalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — IF (ReservEntry."Source Type" = DATABASE::"Sales Line") THEN → IF ((Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) AND
           (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly) AND
           (SynchronizingSalesLine."Quantity (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3014070` — `EXIT(ReservEntry."Quantity (Base)" * CreateReservEntry.SignFactor(ReservEntry));`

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
  - Evidence: `AllObjects.txt:3014117` — `EXIT;`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN → IF (DeleteAll) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3014121` — `ERROR(Text010,ReservEntry."Item No.",ReservEntry.TextCaption);`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN → IF (NOT ProdJnlLineEntry(ReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3014123` — `ERROR(Text008,ReservEntry."Item No.",ReservEntry.TextCaption);`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::Match) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3014127` — `ERROR(Text009,CurrentSerialNo,CurrentLotNo,ABS(QtyToRelease));`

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
  - Evidence: `AllObjects.txt:3012945` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012946` — `TargetTrackingSpecification.RESET;`
- **exit** — IF (NOT TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012949` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012953` — `TargetTrackingSpecification.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012956` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012958` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3013222` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013224` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013229` — `MfgSetup.GET;`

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
  - Evidence: `AllObjects.txt:3013271` — `SurplusEntry.TESTFIELD("Quantity (Base)");`
- **record_validation** — IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013273` — `SurplusEntry.FIELDERROR("Reservation Status");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013274` — `SurplusEntry.CALCFIELDS("Action Message Adjustment");`
- **exit** — IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013276` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013278` — `ActionMessageEntry.RESET;`
- **exit** — IF (SurplusEntry."Quantity (Base)" > 0) THEN → IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013290` — `EXIT;`
- **exit** — IF (SurplusEntry."Quantity (Base)" > 0) THEN → IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013293` — `EXIT;`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013305` — `ReservEntry.SETRANGE("Reservation Status");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013309-3013311` — `ReservEntry.SETCURRENTKEY(
                  "Item No.","Variant Code","Location Code","Reservation Status",
                  "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013312` — `ReservEntry.SETRANGE("Item No.",SurplusEntry."Item No.");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013313` — `ReservEntry.SETRANGE("Variant Code",SurplusEntry."Variant Code");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013314` — `ReservEntry.SETRANGE("Location Code",SurplusEntry."Location Code");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013315` — `ReservEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter(SurplusEntry."Shipment Date"));`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE → IF (FieldFilterNeeded(SurplusEntry,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013317` — `ReservEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE → IF (FieldFilterNeeded(SurplusEntry,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013319` — `ReservEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013320` — `ReservEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013322` — `ReservEntry.SETRANGE(Binding,ReservEntry.Binding::" ");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013323` — `ReservEntry.SETRANGE("Planning Flexibility",ReservEntry."Planning Flexibility"::Unlimited);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013324` — `ReservEntry.SETFILTER("Source Type",'=%1|=%2',DATABASE::"Purchase Line",DATABASE::"Prod. Order Line");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013330-3013331` — `ReservEntry3.SETRANGE(
                "Reservation Status",ReservEntry3."Reservation Status"::Reservation,ReservEntry3."Reservation Status"::Tracking);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013332` — `ReservEntry3.SETRANGE(Binding,ReservEntry3.Binding::"Order-to-Order");`
- **record_lookup** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" → IF (ReservEntry3.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013334` — `ReservEntry3.GET(ReservEntry3."Entry No.",NOT ReservEntry3.Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013391-3013392` — `ReservEntry2.SETRANGE(
        "Reservation Status",ReservEntry2."Reservation Status"::Reservation,ReservEntry2."Reservation Status"::Tracking);`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013406-3013407` — `ActionMessageEntry2.SETCURRENTKEY(
                "Source Type","Source Subtype","Source ID","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013408` — `ActionMessageEntry2.SETRANGE("Source Type",ActionMessageEntry."Source Type");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013409` — `ActionMessageEntry2.SETRANGE("Source Subtype",ActionMessageEntry."Source Subtype");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013410` — `ActionMessageEntry2.SETRANGE("Source ID",ActionMessageEntry."Source ID");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013411` — `ActionMessageEntry2.SETRANGE("Source Batch Name",ActionMessageEntry."Source Batch Name");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013412` — `ActionMessageEntry2.SETRANGE("Source Prod. Order Line",ActionMessageEntry."Source Prod. Order Line");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013413` — `ActionMessageEntry2.SETRANGE("Source Ref. No.",ActionMessageEntry."Source Ref. No.");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013414` — `ActionMessageEntry2.SETRANGE(Quantity,0);`
- **record_write** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013415` — `ActionMessageEntry2.DELETEALL;`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013416` — `ActionMessageEntry2.RESET;`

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
  - Evidence: `AllObjects.txt:3012819` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012822-3012824` — `SurplusEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012825` — `SurplusEntry.SETRANGE("Item No.",ReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012826` — `SurplusEntry.SETRANGE("Variant Code",ReservEntry."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012827` — `SurplusEntry.SETRANGE("Location Code",ReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012828` — `SurplusEntry.SETRANGE("Reservation Status",SurplusEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012833` — `SurplusEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012834` — `SurplusEntry.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012839` — `SurplusEntry.SETFILTER("Shipment Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012840` — `SurplusEntry.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012843` — `SurplusEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012845` — `SurplusEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012855` — `SurplusEntry.DELETE;`
- **record_validation** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012859` — `SurplusEntry.VALIDATE("Quantity (Base)",SurplusEntry."Quantity (Base)" + QtyToTrack);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012860` — `SurplusEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012868` — `EXIT(QtyToTrack);`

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
  - Evidence: `AllObjects.txt:3013435` — `ActionMessageEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013436` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013437` — `ActionMessageEntry.SETRANGE("Reservation Entry",RelatedToEntryNo);`
- **record_write** — IF (Delete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013440` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (Delete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013441` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013443` — `ActionMessageEntry.SETRANGE("New Date",0D);`
- **record_write** — IF (ActionMessageEntry.FINDFIRST) THEN → IF (ActionMessageEntry.Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013448` — `ActionMessageEntry.DELETE`
- **record_write** — IF (ActionMessageEntry.FINDFIRST) THEN → IF (ActionMessageEntry.Quantity = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013450` — `ActionMessageEntry.MODIFY;`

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
  - Evidence: `AllObjects.txt:3012738` — `ReservEntry2.CALCSUMS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012741` — `EXIT(QtyTracked);`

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
  - Evidence: `AllObjects.txt:3012751` — `ReservEntry2.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012752` — `ReservEntry2.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012753-3012754` — `ReservEntry2.SETRANGE("Reservation Status",
        ReservEntry2."Reservation Status"::Tracking,ReservEntry2."Reservation Status"::Prospect);`
- **record_calculation** — IF (NOT ReservEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012756` — `ReservEntry2.CALCSUMS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012759` — `EXIT(QtyTracked);`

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
  - Evidence: `AllObjects.txt:3013952` — `EXIT;`
- **exit** — IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013955` — `EXIT;`
- **exit** — IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013958` — `EXIT;`
- **record_validation** — IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013961` — `ReservEntry.FIELDERROR("Quantity (Base)");`
- **record_validation** — IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013966` — `ReservEntry.FIELDERROR("Quantity (Base)");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013971` — `ReservEntry.VALIDATE("Quantity (Base)",NewQtyBase);`
- **record_validation** — IF (SignFactor * QtyToHandleThisLine < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013974` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",ReservEntry."Qty. to Handle (Base)" + QtyToHandleThisLine);`
- **record_validation** — IF (SignFactor * QtyToInvoiceThisLine < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013979` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",ReservEntry."Qty. to Invoice (Base)" + QtyToInvoiceThisLine);`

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
  - Evidence: `AllObjects.txt:3012925` — `EXIT;`
- **exit** — IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012927` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012928` — `TempTrackingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012929` — `TempTrackingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_validation** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012931-3012932` — `TempTrackingSpecification.VALIDATE("Quantity (Base)",
          TempTrackingSpecification."Quantity (Base)" + QtyReleased);`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012933` — `TempTrackingSpecification.MODIFY;`
- **record_validation** — IF (TempTrackingSpecification.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012936` — `TempTrackingSpecification.VALIDATE("Quantity (Base)",QtyReleased);`
- **record_write** — IF (TempTrackingSpecification.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012937` — `TempTrackingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012939` — `TempTrackingSpecification.RESET;`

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
  - Evidence: `AllObjects.txt:1645` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1646` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1647` — `EXIT(WhseSetup."Require Pick");`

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
  - Evidence: `AllObjects.txt:1661` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1662` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1663` — `EXIT(WhseSetup."Require Put-away");`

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
  - Evidence: `AllObjects.txt:71718` — `Rec2.SETCURRENTKEY("Item No.");`
- **record_filter** — IF ("Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71720` — `Rec2.SETRANGE("Item No.","Item No.");`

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
- Source: AllObjects.txt:2978588
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')
- Source: AllObjects.txt:2978594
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
- Source: AllObjects.txt:2978598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Color <> 0
- Source: AllObjects.txt:2978600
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
- Source: AllObjects.txt:2978622
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExpDate <> 0D
- Source: AllObjects.txt:2978644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(             "Item No.","Variant Code",             "Lot No.","Serial No.",FALSE,EntriesExist) (source line 2978640)
      - Upstream EntriesExist has no tracked assignment on this path
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(             "Item No.","Variant Code",             "Lot No.","Serial No.",FALSE,EntriesExist) (source line 2978640)
      - Upstream EntriesExist has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Buffer Status" = 0
- Source: AllObjects.txt:2978650
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True -> IF (ExpDate <> 0D) = True
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False -> IF (ExpDate <> 0D) = True
  - Incoming path 3: IF (TempTrackingSpecification.FIND('-')) = True -> IF (ExpDate <> 0D) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignLotNo

IF condition: (SourceQuantityArray[1] * UndefinedQtyArray[1] <= 0) OR          (ABS(SourceQuantityArray[1]) < ABS(UndefinedQtyArray[1]))
- Source: AllObjects.txt:2979515
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, UndefinedQtyArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignLotNoDate

IF condition: (SourceQuantityArray[1] * UndefinedQtyArray[1] <= 0) OR          (ABS(SourceQuantityArray[1]) < ABS(UndefinedQtyArray[1]))
- Source: AllObjects.txt:2980089
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, UndefinedQtyArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AssignSerialNo

IF condition: QtyToCreate < 0
- Source: AllObjects.txt:2979455
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToCreate := UndefinedQtyArray[1] * QtySignFactor (source line 2979454)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
      - Upstream QtySignFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToCreate MOD 1 <> 0
- Source: AllObjects.txt:2979458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToCreate < 0) = True
    - QtyToCreate := 0 (source line 2979456)
  - Incoming path 2: IF (QtyToCreate < 0) = False
    - QtyToCreate := UndefinedQtyArray[1] * QtySignFactor (source line 2979454)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
      - Upstream QtySignFactor has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EnterQuantityToCreate.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2979466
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
- Source: AllObjects.txt:2979480
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToCreate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateLotNo
- Source: AllObjects.txt:2979485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToCreate MOD 1 <> 0) = True
    - Unresolved incoming values: CreateLotNo
  - Incoming path 2: IF (QtyToCreate MOD 1 <> 0) = False
    - Unresolved incoming values: CreateLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.BinContentItemTrackingInsert

IF condition: (NOT InsertIsBlocked) AND (NOT ZeroLineExists)
- Source: AllObjects.txt:2979794
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InsertIsBlocked, ZeroLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestTempSpecificationExists
- Source: AllObjects.txt:2979795
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT InsertIsBlocked) AND (NOT ZeroLineExists)) = True
    - Unresolved incoming values: TestTempSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CheckLine

IF condition: TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0
- Source: AllObjects.txt:2978751
- Table field references:
  - TrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingLine."Quantity (Base)", SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceQuantityArray[1] < 0
- Source: AllObjects.txt:2978752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) = True
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CollectPostedOutputEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line"
- Source: AllObjects.txt:2979382
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecification."Source Subtype" = 3)
- Source: AllObjects.txt:2979385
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
- Source: AllObjects.txt:2979391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CollectPostedTransferEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Transfer Line"
- Source: AllObjects.txt:2979340
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TrackingSpecification."Source Subtype"
- Source: AllObjects.txt:2979347
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FIND('-')
- Source: AllObjects.txt:2979358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (0)
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (1)
  - Incoming path 3: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" unmatched
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.F6LookupAvailable

IF condition: SNAvailabilityActive
- Source: AllObjects.txt:2979868
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNAvailabilityActive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotAvailabilityActive
- Source: AllObjects.txt:2979870
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNAvailabilityActive) = True
    - Unresolved incoming values: LotAvailabilityActive
  - Incoming path 2: IF (SNAvailabilityActive) = False
    - Unresolved incoming values: LotAvailabilityActive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.GetItem

IF condition: Item."No." <> ItemNo
- Source: AllObjects.txt:2978716
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: AllObjects.txt:2978719
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.ModifyFieldsWithinFilter

IF condition: ReservEntry1.FIND('-')
- Source: AllObjects.txt:2979222
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.ModifyTrackingSpecification

IF condition: FIND('-')
- Source: AllObjects.txt:2979832
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.QtySignFactor

IF condition: SourceQuantityArray[1] < 0
- Source: AllObjects.txt:2979689
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.ReestablishReservations

IF condition: TempItemTrackLineReserv.FINDSET
- Source: AllObjects.txt:2979935
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemTrackLineReserv.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.RegisterChange

IF condition: CurrentSignFactor < 0
- Source: AllObjects.txt:2979035
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ChangeType
- Source: AllObjects.txt:2979038
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot No." = '') AND                 (OldTrackingSpecification."Serial No." = ''))
- Source: AllObjects.txt:2979041
- Table field references:
  - OldTrackingSpecification.Quantity (Base) Lot No.: unresolved (field_not_found)
  - OldTrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert)
    - Unresolved incoming values: OldTrackingSpecification."Quantity (Base)", OldTrackingSpecification."Lot No.", OldTrackingSpecification."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.RetrieveLostReservQty(LostReservQty)
- Source: AllObjects.txt:2979058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True
    - Unresolved incoming values: LostReservQty
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False
    - Unresolved incoming values: LostReservQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTrackingSpecification."Quantity (Base)" = 0
- Source: AllObjects.txt:2979064
- Table field references:
  - OldTrackingSpecification -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True
    - OldTrackingSpecification."Quantity (Base)" := CurrentSignFactor *               ReservEngineMgt.AddItemTrackingToTempRecSet(                 TempReservEntry,NewTrackingSpecification,                 CurrentSignFactor * OldTrackingSpecification."Quantity (Base)",QtyToAddAsBlank,       … (source line 2979048)
      - Upstream CurrentSignFactor has no tracked assignment on this path
      - Upstream TempReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = False -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = True
    - OldTrackingSpecification."Quantity (Base)" := CurrentSignFactor *               ReservEngineMgt.AddItemTrackingToTempRecSet(                 TempReservEntry,NewTrackingSpecification,                 CurrentSignFactor * OldTrackingSpecification."Quantity (Base)",QtyToAddAsBlank,       … (source line 2979048)
      - Upstream CurrentSignFactor has no tracked assignment on this path
      - Upstream TempReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Insert) -> IF ((OldTrackingSpecification."Quantity (Base)" = 0) OR                ((OldTrackingSpecification."Lot …) = True -> IF (ReservEngineMgt.RetrieveLostReservQty(LostReservQty)) = False
    - OldTrackingSpecification."Quantity (Base)" := CurrentSignFactor *               ReservEngineMgt.AddItemTrackingToTempRecSet(                 TempReservEntry,NewTrackingSpecification,                 CurrentSignFactor * OldTrackingSpecification."Quantity (Base)",QtyToAddAsBlank,       … (source line 2979048)
      - Upstream CurrentSignFactor has no tracked assignment on this path
      - Upstream TempReservEntry has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FormRunMode = FormRunMode::Reclass) OR MoveBinContent
- Source: AllObjects.txt:2979067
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
- Source: AllObjects.txt:2979096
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
- Source: AllObjects.txt:2979099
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
- Source: AllObjects.txt:2979107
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
- Source: AllObjects.txt:2979119
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify)
    - Unresolved incoming values: ReservEntry1, ReservEntry2, IdenticalArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")
- Source: AllObjects.txt:2979122
- Table field references:
  - OldTrackingSpecification.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = True
    - Unresolved incoming values: OldTrackingSpecification."Quantity (Base)", NewTrackingSpecification."Quantity (Base)"
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = False
    - Unresolved incoming values: OldTrackingSpecification."Quantity (Base)", NewTrackingSpecification."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.RetrieveLostReservQty(LostReservQty)
- Source: AllObjects.txt:2979138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = True -> IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) = True
    - Unresolved incoming values: LostReservQty
  - Incoming path 2: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::Modify) -> IF (EntriesAreIdentical(ReservEntry1,ReservEntry2,IdenticalArray)) = False -> IF (ABS(OldTrackingSpecification."Quantity (Base)") < ABS(NewTrackingSpecification."Quantity (Base)")) = True
    - Unresolved incoming values: LostReservQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangeType = ChangeType::FullDelete
- Source: AllObjects.txt:2979178
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::FullDelete,ChangeType::PartDelete)
    - Unresolved incoming values: ChangeType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySharedFields
- Source: AllObjects.txt:2979197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSignFactor < 0) = False -> CASE ChangeType IN (ChangeType::FullDelete,ChangeType::PartDelete) -> IF (ChangeType = ChangeType::FullDelete) = False
    - Unresolved incoming values: ModifySharedFields
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.RegisterItemTrackingLines

IF condition: NOT CalledFromSynchWhseItemTrkg
- Source: AllObjects.txt:2979702
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromSynchWhseItemTrkg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSpecification.FIND('-')
- Source: AllObjects.txt:2979704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblTotalItemTracking.FIND('-')
- Source: AllObjects.txt:2979716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2979727
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCorrection
- Source: AllObjects.txt:2979728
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
- Source: AllObjects.txt:2979751
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (tblTotalItemTracking.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateUndefinedQty
- Source: AllObjects.txt:2979760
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
- Source: AllObjects.txt:2979767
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
- Source: AllObjects.txt:2979887
- Assignment provenance: path_specific; symbolic only, not evaluated
    - MaxQuantity := UndefinedQtyArray[1] (source line 2979886)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2979892
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.GET("Entry No.")
- Source: AllObjects.txt:2979899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = True
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False -> IF (FINDSET) = True
  - Incoming path 3: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetFilters

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 1)
- Source: AllObjects.txt:2978734
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetQtyToHandleAndInvoice

IF condition: IsCorrection
- Source: AllObjects.txt:2979244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsCorrection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)
- Source: AllObjects.txt:2979251
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True
    - TotalQtyToInvoice := TrackingSpecification."Qty. to Invoice (Base)" * CurrentSignFactor (source line 2979249)
      - Upstream TrackingSpecification."Qty. to Invoice (Base)" has no tracked assignment on this path
      - Upstream CurrentSignFactor has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToHandle
  - Incoming path 2: IF (IsCorrection) = False
    - TotalQtyToInvoice := TrackingSpecification."Qty. to Invoice (Base)" * CurrentSignFactor (source line 2979249)
      - Upstream TrackingSpecification."Qty. to Invoice (Base)" has no tracked assignment on this path
      - Upstream CurrentSignFactor has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')
- Source: AllObjects.txt:2979260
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
- Source: AllObjects.txt:2979267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)
- Source: AllObjects.txt:2979272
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
- Source: AllObjects.txt:2979275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 2979273)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: QtyAlreadyHandledToInvoice
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 2979273)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: QtyAlreadyHandledToInvoice
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 2979273)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: QtyAlreadyHandledToInvoice
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine
- Source: AllObjects.txt:2979281
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Qty. to Invoice (Base) [Field 51, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True
    - QtyToInvoiceThisLine := QtyAlreadyHandledToInvoice (source line 2979276)
      - Depends on QtyAlreadyHandledToInvoice assigned 0 at line 2979277
    - Unresolved incoming values: TrackingSpecification."Qty. to Invoice (Base)"
  - Incoming path 2: IF (IsCorrection) = False -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = True -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True
    - QtyToInvoiceThisLine := QtyAlreadyHandledToInvoice (source line 2979276)
      - Depends on QtyAlreadyHandledToInvoice assigned 0 at line 2979277
    - Unresolved incoming values: TrackingSpecification."Qty. to Invoice (Base)"
  - Incoming path 3: IF (IsCorrection) = True -> IF (ABS(TotalQtyToHandle) > ABS(TotalQtyToInvoice)) = False -> IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True
    - QtyToInvoiceThisLine := QtyAlreadyHandledToInvoice (source line 2979276)
      - Depends on QtyAlreadyHandledToInvoice assigned 0 at line 2979277
    - Unresolved incoming values: TrackingSpecification."Qty. to Invoice (Base)"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Lot No." <> ''
- Source: AllObjects.txt:2979293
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
- Source: AllObjects.txt:2979298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True -> IF (TrackingSpecification."Lot No." <> '') = True
  - Incoming path 2: IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True -> IF (TrackingSpecification."Lot No." <> '') = True
  - Incoming path 3: IF ((TrackingSpecification."Lot No." <> '') OR          (TrackingSpecification."Serial No." <> '')) = True -> IF (TrackingSpecification.FIND('-')) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> IF (ABS(QtyToInvoiceThisLine) > ABS(QtyAlreadyHandledToInvoice)) = True -> IF (TrackingSpecification."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) = True -> IF (TrackingSpecification."Lot No." <> '') = True
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)
- Source: AllObjects.txt:2979303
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
- Source: AllObjects.txt:2979305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE 
    - QtyToInvoiceThisLine := QtyToHandleThisLine (source line 2979301)
      - Depends on QtyToHandleThisLine assigned TotalQtyToHandle at line 2979304
    - Unresolved incoming values: TotalQtyToInvoice
  - Incoming path 2: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE 
    - QtyToInvoiceThisLine := QtyToHandleThisLine (source line 2979301)
      - Depends on QtyToHandleThisLine assigned TotalQtyToHandle at line 2979304
    - Unresolved incoming values: TotalQtyToInvoice
  - Incoming path 3: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE 
    - QtyToInvoiceThisLine := QtyToHandleThisLine (source line 2979301)
      - Depends on QtyToHandleThisLine assigned TotalQtyToHandle at line 2979304
    - Unresolved incoming values: TotalQtyToInvoice
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qty. to Invoice (Base)" <> QtyToInvoiceThisLine) AND NOT ReservEntry1.Correction
- Source: AllObjects.txt:2979308
- Table field references:
  - ReservEntry1.Qty. to Handle (Base) Qty. to Invoice (Base): unresolved (field_not_found)
  - ReservEntry1 -> Table 337 (Reservation Entry).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE 
    - QtyToHandleThisLine := TotalQtyToHandle (source line 2979304)
      - Upstream TotalQtyToHandle has no tracked assignment on this path
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 2979306)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", ReservEntry1."Qty. to Invoice (Base)", ReservEntry1.Correction
  - Incoming path 2: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE 
    - QtyToHandleThisLine := TotalQtyToHandle (source line 2979304)
      - Upstream TotalQtyToHandle has no tracked assignment on this path
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 2979306)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", ReservEntry1."Qty. to Invoice (Base)", ReservEntry1.Correction
  - Incoming path 3: CASE  -> IF (ABS(QtyToHandleThisLine) > ABS(TotalQtyToHandle)) = True -> CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE 
    - QtyToHandleThisLine := TotalQtyToHandle (source line 2979304)
      - Upstream TotalQtyToHandle has no tracked assignment on this path
    - QtyToInvoiceThisLine := TotalQtyToInvoice (source line 2979306)
      - Upstream TotalQtyToInvoice has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry1."Qty. to Handle (Base)", ReservEntry1."Qty. to Invoice (Base)", ReservEntry1.Correction
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry1.FIND('-')
- Source: AllObjects.txt:2979324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> IF (ABS(QtyToInvoiceThisLine) > ABS(TotalQtyToInvoice)) = True -> CASE  -> IF ((ReservEntry1."Qty. to Handle (Base)" <> QtyToHandleThisLine) OR                  (ReservEntry1."Qt…) = True -> CASE  -> CASE 
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry1."Qty. to Handle (Base)" <> TotalQtyToHandle) OR              (ReservEntry1."Qty. to Invoice (Base)" <> TotalQtyToInvoice) AND NOT ReservEntry1.Correction
- Source: AllObjects.txt:2979325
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
- Source: AllObjects.txt:2978568
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: AllObjects.txt:2978386
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABASE::"Item Journal Line",           DATABASE::"Job Journal Line",           //DATABASE::"BOM Journal Line",           //DATABASE::"Kit BOM Jou…
- Source: AllObjects.txt:2978393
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
- Source: AllObjects.txt:2978407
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
- Source: AllObjects.txt:2978426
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
- Source: AllObjects.txt:2978428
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
- Source: AllObjects.txt:2978448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 2978444)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 2978444)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 2978444)
      - Upstream ReservEntry has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment View"
- Source: AllObjects.txt:2978475
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment No." <> ''
- Source: AllObjects.txt:2978477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 2: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 3: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: AllObjects.txt:2978486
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
- Source: AllObjects.txt:2978513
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
- Source: AllObjects.txt:2978520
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
- Source: AllObjects.txt:2978524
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
- Source: AllObjects.txt:2978525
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
- Source: AllObjects.txt:2978529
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
- Source: AllObjects.txt:2978536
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
- Source: AllObjects.txt:2979775
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SecondSourceRowID = ''
- Source: AllObjects.txt:2979777
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSourceRowID = '') = True
    - Unresolved incoming values: SecondSourceRowID
  - Incoming path 2: IF (CurrentSourceRowID = '') = False
    - Unresolved incoming values: SecondSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.TempItemTrackingDef

IF condition: (NOT InsertIsBlocked) AND (NOT ZeroLineExists)
- Source: AllObjects.txt:2979807
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InsertIsBlocked, ZeroLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestTempSpecificationExists
- Source: AllObjects.txt:2979808
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT InsertIsBlocked) AND (NOT ZeroLineExists)) = True
    - Unresolved incoming values: TestTempSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.TempRecIsValid

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2978811
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EntriesAreIdentical(ReservEntry,TempReservEntry,IdenticalArray)
- Source: AllObjects.txt:2978815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry, TempReservEntry, IdenticalArray
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: ReservEntry, TempReservEntry, IdenticalArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.TestTempSpecificationExists

IF condition: "Serial No." = ''
- Source: AllObjects.txt:2979668
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Exists AND CurrentFormIsOpen
- Source: AllObjects.txt:2979674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." = '') = True
    - Unresolved incoming values: Exists, CurrentFormIsOpen
  - Incoming path 2: IF ("Serial No." = '') = False
    - Unresolved incoming values: Exists, CurrentFormIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." = ''
- Source: AllObjects.txt:2979675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." = '') = True -> IF (Exists AND CurrentFormIsOpen) = True
  - Incoming path 2: IF ("Serial No." = '') = False -> IF (Exists AND CurrentFormIsOpen) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.UpdateOrderTracking

IF condition: NOT ReservEngineMgt.CollectAffectedSurplusEntries(TempReservEntry)
- Source: AllObjects.txt:2979212
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempReservEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: AllObjects.txt:2979214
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
- Source: AllObjects.txt:2978781
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")
- Source: AllObjects.txt:2978789
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Qty. to Handle (Base) [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Handle (Base)"
  - Incoming path 2: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = False
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SourceQuantityArray[3]) < ABS(TotalItemTrackingLine."Qty. to Invoice (Base)")
- Source: AllObjects.txt:2978794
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
- Source: AllObjects.txt:2978890
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempRecIsValid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: AllObjects.txt:2978893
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
- Source: AllObjects.txt:2978905
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")
- Source: AllObjects.txt:2978912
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
- Source: AllObjects.txt:2978918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
  - Incoming path 2: IF (NOT TempRecIsValid) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")
- Source: AllObjects.txt:2978923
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
- Source: AllObjects.txt:2978924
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
- Source: AllObjects.txt:2978931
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
- Source: AllObjects.txt:2978943
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
  - Incoming path 2: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
  - Incoming path 3: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (TempItemTrackLineModify.FIND('-')) = True -> IF (xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.")) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                  (x…) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")
- Source: AllObjects.txt:2978948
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
- Source: AllObjects.txt:2978950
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
- Source: AllObjects.txt:2978952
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
- Source: AllObjects.txt:2978964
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
- Source: AllObjects.txt:2978967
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
- Source: AllObjects.txt:2978980
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2978984
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE 
  - Incoming path 2: IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE 
  - Incoming path 3: IF (NOT TempRecIsValid) = True -> CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE  -> IF (xTempItemTrackingLine.FIND('-')) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisterChange(xTempItemTrackingLine,TrackSpec,ChangeType::Modify,FALSE)
- Source: AllObjects.txt:2978985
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
- Source: AllObjects.txt:2979001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockCommit
- Source: AllObjects.txt:2979017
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
- Source: AllObjects.txt:2925356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)
- Source: AllObjects.txt:2925364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2925367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsOrderNetworkEntity

CASE condition: Type
- Source: AllObjects.txt:2924009
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrkgIsManagedByWhse

IF condition: NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",                        DATABASE::"Transfer Line",                        DATABASE::"Assembly Header",                        DATABASE::"Assembly Line",…
- Source: AllObjects.txt:2924779
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))
- Source: AllObjects.txt:2924789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired)
- Source: AllObjects.txt:2924793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 2924792)
    - LNRequired := FALSE (source line 2924792)
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 2924792)
    - LNRequired := FALSE (source line 2924792)
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False
    - SNRequired := FALSE (source line 2924792)
    - LNRequired := FALSE (source line 2924792)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShipmentLine.ISEMPTY
- Source: AllObjects.txt:2924802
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
- Source: AllObjects.txt:2924810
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
- Source: AllObjects.txt:2924815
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
- Source: AllObjects.txt:2924816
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
- Source: AllObjects.txt:2924817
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
- Source: AllObjects.txt:2924825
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
- Source: AllObjects.txt:2924830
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
- Source: AllObjects.txt:2924831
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
- Source: AllObjects.txt:2927229
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Serial No." = '') OR (NOT CurrItemTrackingCode."SN Specific Tracking")
- Source: AllObjects.txt:2927231
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - CurrItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode IN (LookupMode::"Serial No.")
    - Unresolved incoming values: TrackingSpecification."Serial No.", CurrItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Lot No." = '') OR (NOT CurrItemTrackingCode."Lot Specific Tracking")
- Source: AllObjects.txt:2927234
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - CurrItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode IN (LookupMode::"Lot No.")
    - Unresolved incoming values: TrackingSpecification."Lot No.", CurrItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PartialGlobalDataSetExists OR FullGlobalDataSetExists)
- Source: AllObjects.txt:2927238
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
- Source: AllObjects.txt:2927244
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckJobInPurchLine(TrackingSpecification)
- Source: AllObjects.txt:2927249
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode unmatched -> IF (NOT (PartialGlobalDataSetExists OR FullGlobalDataSetExists)) = False -> CASE LookupMode IN (LookupMode::"Serial No.")
    - Unresolved incoming values: TrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckJobInPurchLine(TrackingSpecification)
- Source: AllObjects.txt:2927258
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupMode unmatched -> IF (NOT (PartialGlobalDataSetExists OR FullGlobalDataSetExists)) = False -> CASE LookupMode IN (LookupMode::"Lot No.")
    - Unresolved incoming values: TrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.RetrieveLookupData

IF condition: ReservEntry.FINDLAST
- Source: AllObjects.txt:2926966
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FullDataSet
- Source: AllObjects.txt:2926983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDLAST) = True
    - Unresolved incoming values: FullDataSet
  - Incoming path 2: IF (ReservEntry.FINDLAST) = False
    - Unresolved incoming values: FullDataSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FIND('-')
- Source: AllObjects.txt:2926987
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDLAST) = True -> IF (FullDataSet) = False
  - Incoming path 2: IF (ReservEntry.FINDLAST) = False -> IF (FullDataSet) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SetCurrentBinAndItemTrkgCode

IF condition: xBinCode <> BinCode
- Source: AllObjects.txt:2927474
- Assignment provenance: path_specific; symbolic only, not evaluated
    - xBinCode := CurrBinCode (source line 2927470)
      - Depends on CurrBinCode assigned BinCode at line 2927471
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartialGlobalDataSetExists
- Source: AllObjects.txt:2927475
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xBinCode <> BinCode) = True
    - Unresolved incoming values: PartialGlobalDataSetExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateLotSNDataSetWithChange

IF condition: (TempItemTrackLineChanged."Serial No." = '') AND (TempItemTrackLineChanged."Lot No." = '')
- Source: AllObjects.txt:2927279
- Table field references:
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemTrackLineChanged."Serial No.", TempItemTrackLineChanged."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6502.ReserveItemTrackingLine

IF condition: QtyToReserveBase <= 0
- Source: AllObjects.txt:2928615
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToReserveBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Handled (Base)" (source line 2928613)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Handled (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" < 0
- Source: AllObjects.txt:2928620
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <= 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToReserveBase <= 0) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2928635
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
- Source: AllObjects.txt:2928640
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
- Source: AllObjects.txt:2928652
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" < 0
- Source: AllObjects.txt:2928657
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
- Source: AllObjects.txt:3002046
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertReservEntry."Quantity (Base)" = 0
- Source: AllObjects.txt:3002047
- Table field references:
  - InsertReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True
    - Unresolved incoming values: InsertReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)
- Source: AllObjects.txt:3002064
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
- Source: AllObjects.txt:3002066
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
- Source: AllObjects.txt:3002071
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
- Source: AllObjects.txt:3002089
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
- Source: AllObjects.txt:3002096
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
- Source: AllObjects.txt:3002097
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
- Source: AllObjects.txt:3002110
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
- Source: AllObjects.txt:3002111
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
- Source: AllObjects.txt:3002117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 3002113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 3002113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 2: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 3002113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 3002113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 3002113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 3002113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: AllObjects.txt:3002125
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
- Source: AllObjects.txt:3002425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: AllObjects.txt:3002427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: AllObjects.txt:3002432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: AllObjects.txt:3002437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: AllObjects.txt:3002442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: AllObjects.txt:3002445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: AllObjects.txt:3002464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: AllObjects.txt:3002469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.CollectAffectedSurplusEntries

IF condition: NOT TempSurplusEntry.FINDSET
- Source: AllObjects.txt:3003719
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSurplusEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.UpdateActionMessages

IF condition: NOT ActionMessageEntry.ISEMPTY
- Source: AllObjects.txt:3003788
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ActionMessageEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SurplusEntry."Reservation Status" = SurplusEntry."Reservation Status"::Surplus)
- Source: AllObjects.txt:3003790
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
- Source: AllObjects.txt:3003745
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)
- Source: AllObjects.txt:3003761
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
- Source: AllObjects.txt:3003762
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
- Source: AllObjects.txt:3003766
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
- Source: AllObjects.txt:3003767
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3003763)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3003763)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempReservEntry.INSERT
- Source: AllObjects.txt:3003774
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
- Source: AllObjects.txt:3012092
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: AllObjects.txt:3012106
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: AllObjects.txt:3012107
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
- Source: AllObjects.txt:3012111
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
- Source: AllObjects.txt:3012113
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: AllObjects.txt:3012121
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: AllObjects.txt:3012123
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 3012122)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: AllObjects.txt:3012134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 3012102)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 3012108)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 3012108
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 3012124
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 3012122
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: AllObjects.txt:3012137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 3012102)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 3012108)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 3012108
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 3012124
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 3012122
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: AllObjects.txt:3012144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 3012140)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 3012102
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 3012108
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 3012140)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 3012125
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 3012140)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 3012125
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: AllObjects.txt:3012145
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: AllObjects.txt:3012163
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
- Source: AllObjects.txt:3012167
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
- Source: AllObjects.txt:3012187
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
- Source: AllObjects.txt:3012188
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
- Source: AllObjects.txt:3012197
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
- Source: AllObjects.txt:3012198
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
- Source: AllObjects.txt:3012207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 3012203)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 3012203)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 3012203)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: AllObjects.txt:3012210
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
- Source: AllObjects.txt:3012216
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
- Source: AllObjects.txt:3012220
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
- Source: AllObjects.txt:3012229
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
- Source: AllObjects.txt:3012235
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
- Source: AllObjects.txt:3012238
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
- Source: AllObjects.txt:3012241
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
- Source: AllObjects.txt:71638
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: AllObjects.txt:2797045
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: AllObjects.txt:2797048
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: AllObjects.txt:2797049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: AllObjects.txt:2797053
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
- Source: AllObjects.txt:2797054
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
- Source: AllObjects.txt:2797057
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
- Source: AllObjects.txt:2797068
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
- Source: AllObjects.txt:2797069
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
- Source: AllObjects.txt:2797076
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
- Source: AllObjects.txt:2797077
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
- Source: AllObjects.txt:2797082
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
- Source: AllObjects.txt:2797086
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797089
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
- Source: AllObjects.txt:2797095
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
- Source: AllObjects.txt:2797101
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
- Source: AllObjects.txt:2797110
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
- Source: AllObjects.txt:2924847
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2924849
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: AllObjects.txt:2924850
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
- Source: AllObjects.txt:2924855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetLotSNDataSet

IF condition: LotNo <> ''
- Source: AllObjects.txt:2925337
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2925340
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2925344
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
- Source: AllObjects.txt:2924919
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.ISEMPTY
- Source: AllObjects.txt:2924920
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True
    - Unresolved incoming values: FromReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DialogText <> ''
- Source: AllObjects.txt:2924922
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(DialogText)
- Source: AllObjects.txt:2924923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: AllObjects.txt:2924930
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
- Source: AllObjects.txt:2924938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 2924933)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 2924933)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 2924933)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: AllObjects.txt:2924942
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - FromReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)
- Source: AllObjects.txt:2924947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" > 0
- Source: AllObjects.txt:2924952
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
- Source: AllObjects.txt:2924963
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
- Source: AllObjects.txt:2924967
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
- Source: AllObjects.txt:2924968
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
- Source: AllObjects.txt:2924988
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
- Source: AllObjects.txt:2924999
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
- Source: AllObjects.txt:2925000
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
- Source: AllObjects.txt:2925001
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
- Source: AllObjects.txt:2925006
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
- Source: AllObjects.txt:2925010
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
- Source: AllObjects.txt:2927687
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: AllObjects.txt:2927694
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: AllObjects.txt:2927704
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
- Source: AllObjects.txt:2927716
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
- Source: AllObjects.txt:2927894
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.RefreshBinContent

IF condition: TempEntrySummary.FINDSET
- Source: AllObjects.txt:2927511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.TransferItemLedgToTempRec

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2927009
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.Positive
- Source: AllObjects.txt:2927025
- Table field references:
  - TempGlobalReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDSET) = True
    - TempGlobalReservEntry.Positive := ItemLedgEntry.Positive (source line 2927015)
      - Upstream ItemLedgEntry.Positive has no tracked assignment on this path
  - Incoming path 2: IF (ItemLedgEntry.FINDSET) = False
    - TempGlobalReservEntry.Positive := ItemLedgEntry.Positive (source line 2927015)
      - Upstream ItemLedgEntry.Positive has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.INSERT
- Source: AllObjects.txt:2927032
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
- Source: AllObjects.txt:2927040
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.INSERT
- Source: AllObjects.txt:2927044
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
- Source: AllObjects.txt:2927333
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateLotSNGlobalChangeRec

IF condition: (ChangeType = ChangeType::Delete) OR NOT LineIsDemand
- Source: AllObjects.txt:2927291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChangeType, LineIsDemand
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor > 0
- Source: AllObjects.txt:2927296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 2: IF ((ChangeType = ChangeType::Delete) OR NOT LineIsDemand) = False
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalChangedEntrySummary.FINDFIRST
- Source: AllObjects.txt:2927305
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
- Source: AllObjects.txt:2927306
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
- Source: AllObjects.txt:2927312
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
- Source: AllObjects.txt:2927319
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
- Source: AllObjects.txt:2927352
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalEntrySummary.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: AllObjects.txt:2927356
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalEntrySummary.FINDFIRST
- Source: AllObjects.txt:2927359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot
- Source: AllObjects.txt:2927374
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
- Source: AllObjects.txt:2927383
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
- Source: AllObjects.txt:2927387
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
- Source: AllObjects.txt:2927392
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
- Source: AllObjects.txt:2927393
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
- Source: AllObjects.txt:2927406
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
- Source: AllObjects.txt:2929481
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, ItemTrackingCode."SN Specific Tracking", LotNo, ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

IF condition: ReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: AllObjects.txt:3002532
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" > 0
- Source: AllObjects.txt:3002533
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CheckValidity

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation
- Source: AllObjects.txt:3002482
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservEntry."Source Type"
- Source: AllObjects.txt:3002485
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsError
- Source: AllObjects.txt:3002510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 3002487)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 3002489)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Prod. Order Line",         DATABASE::"Prod. Order Componen…
    - IsError := (ReservEntry."Source Subtype" = 4) OR             ((ReservEntry."Source Subtype" = 1) AND (ReservEntry.Binding = ReservEntry.Binding::" ")) (source line 3002492)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
      - Upstream ReservEntry.Binding has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SetupSplitReservEntry

IF condition: TempTrkgSpec1.FINDSET
- Source: AllObjects.txt:3002547
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: AllObjects.txt:3002552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False
    - NonReleasedQty := ReservEntry."Quantity (Base)" (source line 3002546)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: AllObjects.txt:3002556
- Table field references:
  - TempTrkgSpec1 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)
- Source: AllObjects.txt:3002563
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
- Source: AllObjects.txt:3002567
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
- Source: AllObjects.txt:3002572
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
- Source: AllObjects.txt:3002576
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
- Source: AllObjects.txt:3002721
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FirstSplit
- Source: AllObjects.txt:3002722
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True
    - Unresolved incoming values: FirstSplit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrkgSpec1.FINDFIRST
- Source: AllObjects.txt:3002731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001
- Source: AllObjects.txt:3002740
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
- Source: AllObjects.txt:3002744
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
- Source: AllObjects.txt:3002752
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
- Source: AllObjects.txt:3002754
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
- Source: AllObjects.txt:3003071
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Prospect - unverified; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus
- Source: AllObjects.txt:3003076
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
- Source: AllObjects.txt:3003079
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
- Source: AllObjects.txt:3003089
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False
    - Unresolved incoming values: ReservEntry2.Positive
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False
    - Unresolved incoming values: ReservEntry2.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" = 0
- Source: AllObjects.txt:3003100
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 3003097)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 3003097)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 3003097)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: AllObjects.txt:3003106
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
- Source: AllObjects.txt:3003108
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
- Source: AllObjects.txt:3003117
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
- Source: AllObjects.txt:3003797
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyItemTrkgByReservStatus

IF condition: QtyToAdd = 0
- Source: AllObjects.txt:3003493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToAdd
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.FINDSET
- Source: AllObjects.txt:3003497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToAdd = 0) = True
    - Unresolved incoming values: TempReservEntry.FINDSET
  - Incoming path 2: IF (QtyToAdd = 0) = False
    - Unresolved incoming values: TempReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry"
- Source: AllObjects.txt:3003503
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
- Source: AllObjects.txt:3011439
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RemainingQtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(CalcReservEntry."Item No.")
- Source: AllObjects.txt:3011442
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True
    - Unresolved incoming values: CalcReservEntry."Item No."
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:3011447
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
- Source: AllObjects.txt:3011450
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
- Source: AllObjects.txt:3011464
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

IF condition: ReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: AllObjects.txt:3014063
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) AND            (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND            (Item."Replenishment System" = Item."Replenishment System"::Assembly)…
- Source: AllObjects.txt:3014065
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
- Source: AllObjects.txt:3014116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToRelease
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: AllObjects.txt:3014119
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: IF (QtyToRelease = 0) = False
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: AllObjects.txt:3014120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ProdJnlLineEntry(ReservEntry)
- Source: AllObjects.txt:3014122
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
- Source: AllObjects.txt:3014126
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
- Source: AllObjects.txt:3012948
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: AllObjects.txt:3013221
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:3013223
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.IssueActionMessage

IF condition: SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus
- Source: AllObjects.txt:3013272
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SurplusEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0
- Source: AllObjects.txt:3013275
- Table field references:
  - SurplusEntry.Quantity (Base) Action Message Adjustment: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", SurplusEntry."Action Message Adjustment"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", SurplusEntry."Action Message Adjustment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.FINDLAST
- Source: AllObjects.txt:3013280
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
- Source: AllObjects.txt:3013288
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
- Source: AllObjects.txt:3013289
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
- Source: AllObjects.txt:3013291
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
- Source: AllObjects.txt:3013300
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseGlobalSettings
- Source: AllObjects.txt:3013303
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ")
    - Unresolved incoming values: UseGlobalSettings
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded(SurplusEntry,0)
- Source: AllObjects.txt:3013316
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False
    - Unresolved incoming values: SurplusEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded(SurplusEntry,1)
- Source: AllObjects.txt:3013318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True
    - Unresolved incoming values: SurplusEntry
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False
    - Unresolved incoming values: SurplusEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry3.FINDFIRST
- Source: AllObjects.txt:3013333
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::"Order-to-Order")
    - Unresolved incoming values: ReservEntry3.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FreeBinding
- Source: AllObjects.txt:3013347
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
- Source: AllObjects.txt:3013348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllDeletedEntry."Entry No." > 0
- Source: AllObjects.txt:3013349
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
- Source: AllObjects.txt:3013358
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
- Source: AllObjects.txt:3013365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3013362)
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3013362)
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3013362)
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SKU."Replenishment System"
- Source: AllObjects.txt:3013374
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Replenishment System [Field 5419, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: AllObjects.txt:3013394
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
- Source: AllObjects.txt:3013395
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
- Source: AllObjects.txt:3013397
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3013396)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - Incoming path 2: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3013396)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - Incoming path 3: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3013396)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FORMAT(MfgSetup."Default Dampener Period") = '') OR                ((ReservEntry2.Binding = ReservEntry2.Binding::"Order-to-Order") AND                 (ReservEntry2."Reservation Status" = ReservEntry2."Reservation Status"::Reservation))
- Source: AllObjects.txt:3013398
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
- Source: AllObjects.txt:3013405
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
- Source: AllObjects.txt:3012875
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry."Planning Flexibility" <> FromReservEntry."Planning Flexibility"::Unlimited
- Source: AllObjects.txt:3012882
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
- Source: AllObjects.txt:3012818
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToTrack
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: AllObjects.txt:3012829
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,0)
- Source: AllObjects.txt:3012842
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
- Source: AllObjects.txt:3012844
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
- Source: AllObjects.txt:3012846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 3012831)
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 3012831)
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '-' (source line 3012837)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)
- Source: AllObjects.txt:3012849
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
- Source: AllObjects.txt:3012856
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
- Source: AllObjects.txt:3012862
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
- Source: AllObjects.txt:3013439
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Delete
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.FINDFIRST
- Source: AllObjects.txt:3013445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Delete) = True
    - Unresolved incoming values: ActionMessageEntry.FINDFIRST
  - Incoming path 2: IF (Delete) = False
    - Unresolved incoming values: ActionMessageEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.Quantity = 0
- Source: AllObjects.txt:3013447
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
- Source: AllObjects.txt:3012736
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.QuantityTracked2

IF condition: NOT ReservEntry2.ISEMPTY
- Source: AllObjects.txt:3012755
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SaveItemTrackingAsSurplus

IF condition: QtyToSaveBase = 0
- Source: AllObjects.txt:3013951
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3013949)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None
- Source: AllObjects.txt:3013954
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
- Source: AllObjects.txt:3013957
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
- Source: AllObjects.txt:3013960
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3013949)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3013949)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3013949)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)"
- Source: AllObjects.txt:3013965
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3013963)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3013963)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3013963)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToHandleThisLine < 0
- Source: AllObjects.txt:3013973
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
- Source: AllObjects.txt:3013978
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
- Source: AllObjects.txt:3013987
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
- Source: AllObjects.txt:3012924
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')
- Source: AllObjects.txt:3012926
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
- Source: AllObjects.txt:3012930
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
- Source: AllObjects.txt:1644
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1660
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.ClearApplFromToItemEntry

IF condition: Positive
- Source: AllObjects.txt:71791
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.Lock

IF condition: "Item No." <> ''
- Source: AllObjects.txt:71719
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec2.FINDLAST
- Source: AllObjects.txt:71722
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

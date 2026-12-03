# NAV Business Process: Codeunit 22

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 22`
- Maximum call depth: `2`
- Procedures discovered: `148`
- CALL edges: `255`
- Procedures with condition analysis: `148`
- Table metadata loaded: `91`
- Traversal truncated: `True`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 148 |
| Call edges | 255 |
| Tables referenced | 142 |
| Unresolved call targets | 0 |
| Table usage READ | 1537 |
| Table usage REF | 337 |
| Table usage RELATION | 114 |
| Table usage SOURCE | 1 |
| Table usage VAR | 899 |
| Table usage WRITE | 154 |
| Source effect error | 32 |
| Source effect exit | 113 |
| Source effect record_calculation | 12 |
| Source effect record_filter | 143 |
| Source effect record_lookup | 77 |
| Source effect record_validation | 64 |
| Source effect record_write | 83 |

## 3. Procedure call paths

### Codeunit 22.AllowAdjmtOnPosting

- Depth: 0
- Call path: Codeunit 22.AllowAdjmtOnPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759206-2759209` — `WITH InvtSetup DO
        CASE "Automatic Cost Adjustment" OF
          "Automatic Cost Adjustment"::Never:
            EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759210-2759211` — `"Automatic Cost Adjustment"::Day:
            EXIT(TheDate >= CALCDATE('<-1D>',WORKDATE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759212-2759213` — `"Automatic Cost Adjustment"::Week:
            EXIT(TheDate >= CALCDATE('<-1W>',WORKDATE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759214-2759215` — `"Automatic Cost Adjustment"::Month:
            EXIT(TheDate >= CALCDATE('<-1M>',WORKDATE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759216-2759217` — `"Automatic Cost Adjustment"::Quarter:
            EXIT(TheDate >= CALCDATE('<-1Q>',WORKDATE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759218-2759219` — `"Automatic Cost Adjustment"::Year:
            EXIT(TheDate >= CALCDATE('<-1Y>',WORKDATE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759221` — `EXIT(TRUE);`

---

### Codeunit 22.AllowProdApplication

- Depth: 0
- Call path: Codeunit 22.AllowProdApplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756815-2756819` — `EXIT(
        (OldItemLedgEntry."Entry Type" = ItemLedgEntry."Entry Type") OR
        (OldItemLedgEntry."Order No." <> ItemLedgEntry."Order No.") OR
        ((OldItemLedgEntry."Order No." = ItemLedgEntry."Order No.") AND
         (OldItemLedgEntry."Order Line No." <> ItemLedgEntry."Order Line No.")));`

---

### Codeunit 22.AnyTouchedEntries

- Depth: 0
- Call path: Codeunit 22.AnyTouchedEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759511` — `EXIT(TouchedItemLedgerEntries.FIND('-'))`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759511` — `EXIT(TouchedItemLedgerEntries.FIND('-'))`

---

### Codeunit 22.ApplyCapNeed

- Depth: 0
- Call path: Codeunit 22.ApplyCapNeed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5410 | READ | 13 |
| Table 5410 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755753` — `ProdOrderCapNeed.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755754-2755755` — `ProdOrderCapNeed.SETCURRENTKEY(
          Status,"Prod. Order No.","Routing Reference No.","Operation No.",Date,"Starting Time");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755756` — `ProdOrderCapNeed.SETRANGE(Status,ProdOrderCapNeed.Status::Released);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755757` — `ProdOrderCapNeed.SETRANGE("Prod. Order No.","Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755758` — `ProdOrderCapNeed.SETRANGE("Requested Only",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755759` — `ProdOrderCapNeed.SETRANGE("Routing No.","Routing No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755760` — `ProdOrderCapNeed.SETRANGE("Routing Reference No.","Routing Reference No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755761` — `ProdOrderCapNeed.SETRANGE("Operation No.","Operation No.");`
- **record_write** — IF (Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755764` — `ProdOrderCapNeed.MODIFYALL("Allocated Time",0)`
- **record_filter** — IF (Finished) ELSE → IF (PostedSetupTime <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755767` — `ProdOrderCapNeed.SETRANGE("Time Type",ProdOrderCapNeed."Time Type"::Setup);`
- **record_write** — IF (Finished) ELSE → IF (PostedSetupTime <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755776` — `ProdOrderCapNeed.MODIFY;`
- **record_filter** — IF (Finished) ELSE → IF (PostedRunTime <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755782` — `ProdOrderCapNeed.SETRANGE("Time Type",ProdOrderCapNeed."Time Type"::Run);`
- **record_write** — IF (Finished) ELSE → IF (PostedRunTime <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755791` — `ProdOrderCapNeed.MODIFY;`

---

### Codeunit 22.ApplyItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.ApplyItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 61

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |
| Table 32 | READ | 25 |
| Table 337 | READ | 7 |
| Table 5802 | READ | 4 |
| Table 83 | READ | 2 |
| Table 32 | REF | 1 |
| Table 32 | WRITE | 1 |
| Table 5802 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ItemLedgEntry."Remaining Quantity" = 0) OR
         (ItemLedgEntry."Drop Shipment" AND (ItemLedgEntry."Applies-to Entry" = 0)) OR
         ((Item."Costing Method" = Item."Costing Method"::Specific) AND ItemLedgEntry.Positive)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756530` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756536-2756537` — `REPEAT
        ItemJnlLine.CALCFIELDS("Reserved Qty. (Base)");`
- **record_validation** — IF (ItemJnlLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756539` — `ItemJnlLine.TESTFIELD("Reserved Qty. (Base)");`
- **record_validation** — IF (ItemJnlLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756540` — `ItemJnlLine.TESTFIELD("Applies-to Entry");`
- **record_validation** — IF (ItemJnlLine."Assemble to Order") ELSE → IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756544-2756545` — `ItemLedgEntry.FIELDERROR(
                "Applies-to Entry",Text99000000);`
- **record_validation** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756550` — `ItemJnlLine.TESTFIELD("Serial No.");`
- **record_filter** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (FirstReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756554` — `ReservEntry.RESET;`
- **record_filter** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (FirstReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756555-2756557` — `ReservEntry.SETCURRENTKEY(
              "Source ID","Source Ref. No.","Source Type","Source Subtype",
              "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (FirstReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756558` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_lookup** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756562` — `UseReservationApplication := ReservEntry.FINDFIRST;`
- **record_filter** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (NOT UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756565-2756567` — `ReservEntry.SETRANGE(
              "Reservation Status",ReservEntry."Reservation Status"::Tracking,
              ReservEntry."Reservation Status"::Prospect);`
- **record_lookup** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756576` — `ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **error** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN → IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ItemLedgEntry.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756579` — `ERROR(Text003,ReservEntry."Item No.");`
- **record_lookup** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756580` — `OldItemLedgEntry.GET(ReservEntry2."Source Ref. No.");`
- **error** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN → IF (ItemLedgEntry.Quantity < 0) THEN → IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756583` — `ERROR(Text003,ReservEntry2."Item No.");`
- **record_validation** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756585` — `OldItemLedgEntry.TESTFIELD("Item No.",ItemJnlLine."Item No.");`
- **record_validation** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756586` — `OldItemLedgEntry.TESTFIELD("Variant Code",ItemJnlLine."Variant Code");`
- **record_validation** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756587` — `OldItemLedgEntry.TESTFIELD("Location Code",ItemJnlLine."Location Code");`
- **record_calculation** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756589` — `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- **record_calculation** — IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) THEN → IF (UseReservationApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756590` — `ItemJnlLine.CALCFIELDS("Reserved Qty. (Base)");`
- **record_calculation** — IF (StartApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756597` — `ItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- **record_lookup** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756601` — `OldItemLedgEntry.GET(ItemLedgEntry."Applies-to Entry");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756602` — `OldItemLedgEntry.TESTFIELD("Item No.",ItemLedgEntry."Item No.");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756603` — `OldItemLedgEntry.TESTFIELD("Variant Code",ItemLedgEntry."Variant Code");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756605` — `OldItemLedgEntry.TESTFIELD(Positive,NOT ItemLedgEntry.Positive);`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756606` — `OldItemLedgEntry.TESTFIELD("Location Code",ItemLedgEntry."Location Code");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF (Location.GET(ItemLedgEntry."Location Code")) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756609` — `OldItemLedgEntry.TESTFIELD("Order Type",OldItemLedgEntry."Order Type"::Transfer);`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF (Location.GET(ItemLedgEntry."Location Code")) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756610` — `OldItemLedgEntry.TESTFIELD("Order No.",ItemLedgEntry."Order No.");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF (ItemTrackingCode."SN Specific Tracking" OR ItemLedgEntry."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756614` — `OldItemLedgEntry.TESTFIELD("Serial No.",ItemLedgEntry."Serial No.");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF (ItemTrackingCode."Lot Specific Tracking" OR ItemLedgEntry."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756616` — `OldItemLedgEntry.TESTFIELD("Lot No.",ItemLedgEntry."Lot No.");`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF (NOT (OldItemLedgEntry.Open AND
                       (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >=
                        ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))) THEN → IF ((ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=
                     ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity"))) THEN → IF (NOT MoveApplication(ItemLedgEntry,OldItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756626` — `OldItemLedgEntry.FIELDERROR("Remaining Quantity",Text004);`
- **record_validation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF (NOT (OldItemLedgEntry.Open AND
                       (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >=
                        ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))) THEN → IF ((ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=
                     ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity"))) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756629` — `OldItemLedgEntry.TESTFIELD(Open,TRUE);`
- **record_calculation** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756632` — `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- **error** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) THEN → IF ((OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND
                 (OldItemLedgEntry."Order No." <> '')) THEN → IF (NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756642-2756647` — `ERROR(
                    Text022,
                    ItemLedgEntry."Entry Type",
                    OldItemLedgEntry."Entry Type",
                    OldItemLedgEntry."Item No.",
                    OldItemLedgEntry."Order No.")`
- **exit** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) THEN → IF (FirstApplication) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756649` — `EXIT;`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756653-2756654` — `ItemLedgEntry2.SETCURRENTKEY(
                "Item No.",Open,"Variant Code",Positive,"Location Code","Posting Date");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756655` — `ItemLedgEntry2.SETRANGE("Item No.",ItemLedgEntry."Item No.");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756656` — `ItemLedgEntry2.SETRANGE(Open,TRUE);`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756657` — `ItemLedgEntry2.SETRANGE("Variant Code",ItemLedgEntry."Variant Code");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756658` — `ItemLedgEntry2.SETRANGE(Positive,NOT ItemLedgEntry.Positive);`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756659` — `ItemLedgEntry2.SETRANGE("Location Code",ItemLedgEntry."Location Code");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (ItemLedgEntry."Job Purchase") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756662` — `ItemLedgEntry2.SETRANGE("Job No.",ItemLedgEntry."Job No.");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (ItemLedgEntry."Job Purchase") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756663` — `ItemLedgEntry2.SETRANGE("Job Task No.",ItemLedgEntry."Job Task No.");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (ItemLedgEntry."Job Purchase") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756664` — `ItemLedgEntry2.SETRANGE("Document Type",ItemLedgEntry."Document Type");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (ItemLedgEntry."Job Purchase") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756665` — `ItemLedgEntry2.SETRANGE("Document No.",ItemLedgEntry."Document No.");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (ItemTrackingCode."SN Specific Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756669` — `ItemLedgEntry2.SETRANGE("Serial No.",ItemLedgEntry."Serial No.");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (ItemTrackingCode."Lot Specific Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756671` — `ItemLedgEntry2.SETRANGE("Lot No.",ItemLedgEntry."Lot No.");`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (Location.GET(ItemLedgEntry."Location Code")) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756675` — `ItemLedgEntry2.SETRANGE("Order Type",ItemLedgEntry."Order Type"::Transfer);`
- **record_filter** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (Location.GET(ItemLedgEntry."Location Code")) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756676` — `ItemLedgEntry2.SETRANGE("Order No.",ItemLedgEntry."Order No.");`
- **exit** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) THEN → IF (NOT ItemLedgEntry2.FIND(EntryFindMethod)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756684` — `EXIT;`
- **exit** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) ELSE → CASE (EntryFindMethod) = '-' → IF (ItemLedgEntry2.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756689` — `EXIT;`
- **exit** — IF (StartApplication) THEN → IF (ItemLedgEntry."Applies-to Entry" <> 0) ELSE → IF (FirstApplication) ELSE → CASE (EntryFindMethod) = '+' → IF (ItemLedgEntry2.NEXT(-1) = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756692` — `EXIT;`
- **record_calculation** — IF (StartApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756697` — `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- **record_lookup** — IF (StartApplication) THEN → IF (ItemJnlLine."Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756715` — `AppliesFromItemLedgEntry.GET(ItemJnlLine."Applies-from Entry");`
- **record_filter** — IF (AppliedQty <> 0) THEN → IF (NOT OldItemLedgEntry.Positive AND
             (OldItemLedgEntry."Remaining Quantity" = -AppliedQty) AND
             (OldItemLedgEntry."Entry No." = ItemLedgEntry."Applies-to Entry")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756734` — `OldValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — IF (AppliedQty <> 0) THEN → IF (NOT OldItemLedgEntry.Positive AND
             (OldItemLedgEntry."Remaining Quantity" = -AppliedQty) AND
             (OldItemLedgEntry."Entry No." = ItemLedgEntry."Applies-to Entry")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756735` — `OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");`
- **record_write** — IF (AppliedQty <> 0) THEN → IF (NOT OldItemLedgEntry.Positive AND
             (OldItemLedgEntry."Remaining Quantity" = -AppliedQty) AND
             (OldItemLedgEntry."Entry No." = ItemLedgEntry."Applies-to Entry")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756740` — `OldValueEntry.MODIFY;`
- **record_validation** — IF (ItemLedgEntry.Positive) ELSE → IF (ItemTrackingCode."Strict Expiration Posting" AND (OldItemLedgEntry."Expiration Date" <> 0D) AND
               NOT ItemLedgEntry.Correction) THEN → IF (ItemLedgEntry."Posting Date" > OldItemLedgEntry."Expiration Date") THEN → IF ((ItemLedgEntry."Entry Type" <> ItemLedgEntry."Entry Type"::"Negative Adjmt.") AND
                   NOT ItemJnlLine.IsReclass(ItemJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756768` — `OldItemLedgEntry.FIELDERROR("Expiration Date",Text017);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756778` — `OldItemLedgEntry.MODIFY;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756799` — `ItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- **exit** — IF (ItemLedgEntry."Remaining Quantity" + ItemLedgEntry."Reserved Quantity" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756801` — `EXIT;`

---

### Codeunit 22.AutoTrack

- Depth: 0
- Call path: Codeunit 22.AutoTrack
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758418` — `EXIT;`

---

### Codeunit 22.CalcAdjustedCost

- Depth: 0
- Call path: Codeunit 22.CalcAdjustedCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CalcCapQty

- Depth: 0
- Call path: Codeunit 22.CalcCapQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CalcCostPerUnit

- Depth: 0
- Call path: Codeunit 22.CalcCostPerUnit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758225` — `EXIT(ROUND(Cost / Quantity,RndgPrec));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758226` — `EXIT(0);`

---

### Codeunit 22.CalcDirAndIndirCostAmts

- Depth: 0
- Call path: Codeunit 22.CalcDirAndIndirCostAmts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CalcExpCostToBalance

- Depth: 0
- Call path: Codeunit 22.CalcExpCostToBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758399` — `EXIT(-ROUND(InvoicedQty / Quantity * ExpectedCost,RoundPrecision));`

---

### Codeunit 22.CalcExpectedCost

- Depth: 0
- Call path: Codeunit 22.CalcExpectedCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CalcOutboundCostAmt

- Depth: 0
- Call path: Codeunit 22.CalcOutboundCostAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CalcPosShares

- Depth: 0
- Call path: Codeunit 22.CalcPosShares
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CalcPurchCorrShares

- Depth: 0
- Call path: Codeunit 22.CalcPurchCorrShares
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 5802 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758278-2758279` — `WITH ItemJnlLine DO BEGIN
        OldValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758280` — `OldValueEntry.SETRANGE("Item Ledger Entry No.","Applies-to Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758281` — `OldValueEntry.SETRANGE("Entry Type",OldValueEntry."Entry Type"::"Indirect Cost");`
- **record_lookup** — IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758290` — `OldItemLedgEntry.GET("Applies-to Entry");`
- **record_filter** — IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) ELSE → IF (Item."Costing Method" = Item."Costing Method"::Standard) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758306` — `OldValueEntry.SETRANGE("Entry Type",OldValueEntry."Entry Type"::Variance);`
- **record_lookup** — IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) ELSE → IF (Item."Costing Method" = Item."Costing Method"::Standard) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758307` — `VarianceRequired := OldValueEntry.FINDFIRST;`

---

### Codeunit 22.CalcRevExpCostToBalance

- Depth: 0
- Call path: Codeunit 22.CalcRevExpCostToBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CheckApplFromInProduction

- Depth: 0
- Call path: Codeunit 22.CheckApplFromInProduction
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AppliesFRomEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759398` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759400-2759402` — `WITH GlobalItemLedgerEntry DO
        IF ("Order Type" = "Order Type"::Production) AND ("Order No." <> '') THEN BEGIN
          OldItemLedgerEntry.GET(AppliesFRomEntryNo);`
- **error** — IF (NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759404-2759409` — `ERROR(
              Text022,
              OldItemLedgerEntry."Entry Type",
              "Entry Type",
              "Item No.",
              "Order No.");`
- **error** — IF (ItemApplnEntry.CheckIsCyclicalLoop(GlobalItemLedgerEntry,OldItemLedgerEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759412-2759417` — `ERROR(
              Text022,
              OldItemLedgerEntry."Entry Type",
              "Entry Type",
              "Item No.",
              "Order No.");`

---

### Codeunit 22.CheckApplication

- Depth: 0
- Call path: Codeunit 22.CheckApplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <
         ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759390` — `OldItemLedgEntry.FIELDERROR("Remaining Quantity",Text004)`

---

### Codeunit 22.CheckExpirationDate

- Depth: 0
- Call path: Codeunit 22.CheckExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_validation** — IF (SignFactor * ItemJnlLine2.Quantity > 0) THEN → IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) THEN → IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") THEN → IF (NOT TempTrackingSpecification.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758690` — `TempTrackingSpecification.TESTFIELD("Expiration Date");`
- **record_validation** — IF (SignFactor * ItemJnlLine2.Quantity > 0) THEN → IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758704` — `TempTrackingSpecification.TESTFIELD("Expiration Date",ExistingExpirationDate);`
- **record_validation** — IF (SignFactor * ItemJnlLine2.Quantity > 0) ELSE → IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) THEN → IF ((TempTrackingSpecification."New Lot No." <> '') AND
             ((ItemJnlLine2."Order Type" <> ItemJnlLine2."Order Type"::Transfer) OR
              (ItemJnlLine2."Order No." = ''))) THEN → IF ((SumOfEntries > 0) AND
               ((SumOfEntries <> SumLot) OR (TempTrackingSpecification."New Lot No." <> TempTrackingSpecification."Lot No."))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758732` — `TempTrackingSpecification.TESTFIELD("New Expiration Date",ExistingExpirationDate);`
- **record_validation** — IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND
         ((ItemJnlLine2."Order Type" <> ItemJnlLine2."Order Type"::Transfer) OR
          (ItemJnlLine2."Order No." = ''))) THEN → IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758743` — `TempTrackingSpecification.TESTFIELD("New Expiration Date");`

---

### Codeunit 22.CheckItemTracking

- Depth: 0
- Call path: Codeunit 22.CheckItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **error** — IF (SNRequired AND (ItemJnlLine."Serial No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758993` — `ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");`
- **error** — IF (LotRequired AND (ItemJnlLine."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758995` — `ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");`
- **record_validation** — IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758998` — `ItemJnlLine.TESTFIELD("New Serial No.");`
- **record_validation** — IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) THEN → IF (LotRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759000` — `ItemJnlLine.TESTFIELD("New Lot No.");`

---

### Codeunit 22.CheckItemTrackingInfo

- Depth: 0
- Call path: Codeunit 22.CheckItemTrackingInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6504 | READ | 4 |
| Table 6505 | READ | 4 |

**Source-level effects by branch**

- **record_lookup** — IF (SNInfoRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759010-2759011` — `SerialNoInfo.GET(
          ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."Serial No.");`
- **record_validation** — IF (SNInfoRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759012` — `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_lookup** — IF (SNInfoRequired) THEN → IF (TrackingSpecification."New Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759014-2759015` — `SerialNoInfo.GET(
            ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."New Serial No.");`
- **record_validation** — IF (SNInfoRequired) THEN → IF (TrackingSpecification."New Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759016` — `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (SNInfoRequired) ELSE → IF (SerialNoInfo.GET(
             ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759022` — `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (SNInfoRequired) ELSE → IF (TrackingSpecification."New Serial No." <> '') THEN → IF (SerialNoInfo.GET(
               ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."New Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759027` — `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_lookup** — IF (LotInfoRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759032-2759033` — `LotNoInfo.GET(
          ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."Lot No.");`
- **record_validation** — IF (LotInfoRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759034` — `LotNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_lookup** — IF (LotInfoRequired) THEN → IF (TrackingSpecification."New Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759036-2759037` — `LotNoInfo.GET(
            ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."New Lot No.");`
- **record_validation** — IF (LotInfoRequired) THEN → IF (TrackingSpecification."New Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759038` — `LotNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (LotInfoRequired) ELSE → IF (LotNoInfo.GET(
             ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."Lot No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759044` — `LotNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (LotInfoRequired) ELSE → IF (TrackingSpecification."New Lot No." <> '') THEN → IF (LotNoInfo.GET(
               ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."New Lot No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759049` — `LotNoInfo.TESTFIELD(Blocked,FALSE);`

---

### Codeunit 22.CheckItemTrackingOfComp

- Depth: 0
- Call path: Codeunit 22.CheckItemTrackingOfComp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759626` — `ItemJnlLine.TESTFIELD("Serial No.",TempHandlingSpecification."Serial No.");`
- **record_validation** — IF (LotRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759628` — `ItemJnlLine.TESTFIELD("Lot No.",TempHandlingSpecification."Lot No.");`

---

### Codeunit 22.CheckRemainingQty

- Depth: 0
- Call path: Codeunit 22.CheckRemainingQty
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50035 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759987` — `Rec_OLE.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759988` — `Rec_OLE.SETCURRENTKEY("Item No.","Location Code",Owner,"Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759989` — `Rec_OLE.SETRANGE("Item No.", Cod_Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759990` — `Rec_OLE.SETRANGE("Location Code", Cod_Location);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759991` — `Rec_OLE.SETRANGE(Owner, Cod_Owner);`
- **record_calculation** — IF (Rec_OLE.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759993` — `Rec_OLE.CALCSUMS(Quantity);`
- **exit** — IF (Rec_OLE.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759994` — `EXIT(Rec_OLE.Quantity);`
- **exit** — IF (Rec_OLE.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759996` — `EXIT(0);`

---

### Codeunit 22.Code

- Depth: 0
- Call path: Codeunit 22.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 1 |
| Table 32 | READ | 1 |
| Table 5802 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755215-2755218` — `WITH ItemJnlLine DO BEGIN
        IF EmptyLine AND NOT Correction AND NOT Adjustment THEN
          IF NOT IsValueEntryForDeletedItem THEN
            EXIT;`
- **record_lookup** — IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
           ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755304` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`

---

### Codeunit 22.CollectItemEntryRelation

- Depth: 0
- Call path: Codeunit 22.CollectItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758645` — `TempItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758646` — `TargetItemEntryRelation.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758651` — `TargetItemEntryRelation.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758654` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758656` — `TempItemEntryRelation.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758658` — `EXIT(TRUE);`

---

### Codeunit 22.CollectTrackingSpecification

- Depth: 0
- Call path: Codeunit 22.CollectTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758607` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758608` — `TargetTrackingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758609` — `TargetTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758614` — `TargetTrackingSpecification.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758617` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758619` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758621` — `EXIT(TRUE);`

---

### Codeunit 22.CollectValueEntryRelation

- Depth: 0
- Call path: Codeunit 22.CollectValueEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758626` — `TempValueEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758627` — `TargetValueEntryRelation.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758633` — `TargetValueEntryRelation.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758636` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758638` — `TempValueEntryRelation.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758640` — `EXIT(TRUE);`

---

### Codeunit 22.CopyCommentLines

- Depth: 0
- Call path: Codeunit 22.CopyCommentLines
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5748 | READ | 4 |
| Table 5748 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2760005` — `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2760006` — `InvtCommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2760012` — `InvtCommentLine2.INSERT;`

---

### Codeunit 22.CorrectOutputValuationDate

- Depth: 0
- Call path: Codeunit 22.CorrectOutputValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5405 | READ | 1 |
| Table 5802 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759661` — `EXIT;`
- **exit** — IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759664` — `EXIT;`
- **exit** — IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759667` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759671` — `ValueEntry.SETCURRENTKEY("Order Type","Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759672` — `ValueEntry.SETFILTER("Valuation Date",'<%1',ValuationDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759673` — `ValueEntry.SETRANGE("Order No.",ItemLedgerEntry."Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759674` — `ValueEntry.SETRANGE("Item Ledger Entry Type",ValueEntry."Item Ledger Entry Type"::Output);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759678` — `TempValueEntry.INSERT;`

---

### Codeunit 22.CostAdjust

- Depth: 0
- Call path: Codeunit 22.CostAdjust
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759471` — `InvtSetup.GET;`

---

### Codeunit 22.CostApply

- Depth: 0
- Call path: Codeunit 22.CostApply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756491` — `OldItemLedgEntry.GET(ApplyWithItemLedgEntry."Entry No.");`

---

### Codeunit 22.CreateItemJNLLinefromEntry

- Depth: 0
- Call path: Codeunit 22.CreateItemJNLLinefromEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.EnsureValueEntryLoaded

- Depth: 0
- Call path: Codeunit 22.EnsureValueEntryLoaded
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756808` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756809` — `ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntry."Entry No.");`

---

### Codeunit 22.FlushOperation

- Depth: 0
- Call path: Codeunit 22.FlushOperation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5409 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemJnlLine."Operation No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756120` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756123` — `OldTempSplitItemJnlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756124` — `OldTempSplitItemJnlLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756125` — `TempSplitItemJnlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756129` — `OldTempSplitItemJnlLine.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756137-2756142` — `ProdOrderRtngLine.GET(
        ProdOrderRtngLine.Status::Released,
        OldItemJnlLine."Order No.",
        OldItemJnlLine."Routing Reference No.",
        OldItemJnlLine."Routing No.",
        OldItemJnlLine."Operation No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756164` — `TempSplitItemJnlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756165` — `TempSplitItemJnlLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756169` — `TempSplitItemJnlLine.INSERT;`

---

### Codeunit 22.GetAppliedFromValues

- Depth: 0
- Call path: Codeunit 22.GetAppliedFromValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.GetGLSetup

- Depth: 0
- Call path: Codeunit 22.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758749` — `GLSetup.GET;`
- **record_lookup** — IF (NOT GLSetupRead) THEN → IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758751` — `Currency.GET(GLSetup."Additional Reporting Currency");`
- **record_validation** — IF (NOT GLSetupRead) THEN → IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758752` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_validation** — IF (NOT GLSetupRead) THEN → IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758753` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 22.GetInvtSetup

- Depth: 0
- Call path: Codeunit 22.GetInvtSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT InvtSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758769` — `InvtSetup.GET;`
- **record_lookup** — IF (NOT InvtSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758770` — `SourceCodeSetup.GET;`

---

### Codeunit 22.GetLastDirectCostValEntry

- Depth: 0
- Call path: Codeunit 22.GetLastDirectCostValEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (ItemLedgEntryNo = DirCostValueEntry."Item Ledger Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758317` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758318` — `DirCostValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758319` — `DirCostValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758320` — `DirCostValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758321` — `DirCostValueEntry.SETRANGE("Entry Type",DirCostValueEntry."Entry Type"::"Direct Cost");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758322` — `DirCostValueEntry.SETFILTER("Item Charge No.",'%1','');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758323` — `Found := DirCostValueEntry.FINDLAST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758324` — `DirCostValueEntry.SETRANGE("Item Charge No.");`
- **record_lookup** — IF (NOT Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758326` — `DirCostValueEntry.FINDLAST;`

---

### Codeunit 22.GetLocation

- Depth: 0
- Call path: Codeunit 22.GetLocation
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
  - Evidence: `AllObjects.txt:2758987` — `Location.GET(LocationCode);`

---

### Codeunit 22.GetMaxAppliedValuationdate

- Depth: 0
- Call path: Codeunit 22.GetMaxAppliedValuationdate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759537-2759539` — `REPEAT
            IF FromInbound THEN
              ItemLedgerEntry.GET("Outbound Item Entry No.")`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759541` — `ItemLedgerEntry.GET("Inbound Item Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759547` — `EXIT(MaxDate);`

---

### Codeunit 22.GetMaxValuationDate

- Depth: 0
- Call path: Codeunit 22.GetMaxValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757990` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757991` — `ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgerEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757992` — `ValueEntry.SETRANGE("Entry Type",ValueEntry."Entry Type"::Revaluation);`
- **record_filter** — IF (NOT ValueEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757994` — `ValueEntry.SETRANGE("Entry Type");`
- **record_lookup** — IF (NOT ValueEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757995` — `ValueEntry.FINDLAST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757997` — `EXIT(ValueEntry."Valuation Date");`

---

### Codeunit 22.GetMfgSetup

- Depth: 0
- Call path: Codeunit 22.GetMfgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT MfgSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758762` — `MfgSetup.GET;`

---

### Codeunit 22.GetOutputComplInvcdDate

- Depth: 0
- Call path: Codeunit 22.GetOutputComplInvcdDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757288-2757290` — `WITH ItemApplnEntry DO BEGIN
        IF Quantity > 0 THEN
          EXIT("Posting Date");`
- **exit** — IF (OutbndItemLedgEntry.GET("Outbound Item Entry No.")) THEN → IF (OutbndItemLedgEntry."Completely Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757293` — `EXIT(OutbndItemLedgEntry."Last Invoice Date");`

---

### Codeunit 22.GetPostItemJnlLine

- Depth: 0
- Call path: Codeunit 22.GetPostItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759101` — `EXIT(PostItemJnlLine);`

---

### Codeunit 22.GetSourceNo

- Depth: 0
- Call path: Codeunit 22.GetSourceNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ItemJnlLine."Invoice-to Source No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759710` — `EXIT(ItemJnlLine."Invoice-to Source No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759711` — `EXIT(ItemJnlLine."Source No.");`

---

### Codeunit 22.GetValuationDate

- Depth: 0
- Call path: Codeunit 22.GetValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 6 |
| Table 5802 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758004-2758005` — `WITH OldItemLedgEntry DO BEGIN
        OldValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758006` — `OldValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758007` — `OldValueEntry.SETRANGE("Entry Type",OldValueEntry."Entry Type"::Revaluation);`
- **record_filter** — IF (NOT OldValueEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758009` — `OldValueEntry.SETRANGE("Entry Type");`
- **record_lookup** — IF (NOT OldValueEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758010` — `OldValueEntry.FINDLAST;`
- **record_write** — IF (Positive) ELSE → IF (OldValueEntry."Valuation Date" < ValueEntry."Valuation Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758031` — `OldValueEntry.MODIFYALL("Valuation Date",ValueEntry."Valuation Date");`

---

### Codeunit 22.InitCorrItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.InitCorrItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758887` — `NewItemLedgEntry.INSERT;`

---

### Codeunit 22.InitItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.InitItemLedgEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756909` — `Rec_ILE.GET(ItemJnlLineOrigin."Applies-to Entry");`
- **record_lookup** — IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) THEN → IF (NewLocation.Code <> "New Location Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756920` — `NewLocation.GET("New Location Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756923` — `ItemLedgEntry."Entry/Exit Point" := "Entry/Exit Point";`

---

### Codeunit 22.InitTransValueEntry

- Depth: 0
- Call path: Codeunit 22.InitTransValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.InitValueEntry

- Depth: 0
- Call path: Codeunit 22.InitValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.InsertApplEntry

- Depth: 0
- Call path: Codeunit 22.InsertApplEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 339 | READ | 6 |
| Table 343 | READ | 2 |
| Table 339 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (Item.Type = Item.Type::Service) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757200` — `EXIT;`
- **record_filter** — IF (ItemApplnEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757203` — `ItemApplnEntry.RESET;`
- **record_filter** — IF (ItemApplnEntryNo = 0) THEN → IF (ItemApplnEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757207` — `ItemApplHistoryEntry.RESET;`
- **record_filter** — IF (ItemApplnEntryNo = 0) THEN → IF (ItemApplnEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757209` — `ItemApplHistoryEntry.SETCURRENTKEY("Entry No.");`
- **record_filter** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757219` — `OldItemApplnEntry.SETCURRENTKEY("Inbound Item Entry No.","Item Ledger Entry No.","Outbound Item Entry No.");`
- **record_filter** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757220` — `OldItemApplnEntry.SETRANGE("Inbound Item Entry No.",InboundItemEntry);`
- **record_filter** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757221` — `OldItemApplnEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- **record_filter** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757222` — `OldItemApplnEntry.SETRANGE("Outbound Item Entry No.",OutboundItemEntry);`
- **record_write** — IF (Quantity < 0) THEN → IF (OldItemApplnEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757228` — `ItemApplnEntry.MODIFY;`
- **record_lookup** — IF (NOT ItemApplnEntryExists) THEN → IF (AverageTransfer) ELSE → CASE (TRUE) = ItemJnlLine.Correction (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757255` — `ApplItemLedgEntry.GET(ItemApplnEntry."Item Ledger Entry No.");`
- **record_write** — IF (NOT ItemApplnEntryExists) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757268` — `ItemApplnEntry.INSERT;`

---

### Codeunit 22.InsertAsmItemEntryRelation

- Depth: 0
- Call path: Codeunit 22.InsertAsmItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759731` — `Item.GET(ItemLedgerEntry."Item No.");`
- **record_write** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759736` — `TempItemEntryRelation.INSERT;`

---

### Codeunit 22.InsertBalanceExpCostRevEntry

- Depth: 0
- Call path: Codeunit 22.InsertBalanceExpCostRevEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quantity") = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759233` — `EXIT;`

---

### Codeunit 22.InsertCapLedgEntry

- Depth: 0
- Call path: Codeunit 22.InsertCapLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5832 | READ | 1 |
| Table 5832 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755891` — `CapLedgEntry.INSERT;`

---

### Codeunit 22.InsertCapValueEntry

- Depth: 0
- Call path: Codeunit 22.InsertCapValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | WRITE | 1 |
| Table 5832 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755901-2755903` — `WITH ItemJnlLine DO BEGIN
        IF (InvdQty = 0) AND (AdjdCost = 0) THEN
          EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755971` — `ValueEntry.INSERT;`
- **record_write** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755980` — `TempValueEntryRelation.INSERT;`
- **record_write** — IF (("Item Shpt. Entry No." <> 0) AND
           (ValueEntryType = "Value Entry Type"::"Direct Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755990` — `CapLedgEntry.MODIFY;`

---

### Codeunit 22.InsertConsumpEntry

- Depth: 0
- Call path: Codeunit 22.InsertConsumpEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (ModifyProdOrderComp) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755704` — `ProdOrderComp.MODIFY;`

---

### Codeunit 22.InsertCorrValueEntry

- Depth: 0
- Call path: Codeunit 22.InsertCorrValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758952` — `NewValueEntry.INSERT;`

---

### Codeunit 22.InsertCountryCode

- Depth: 0
- Call path: Codeunit 22.InsertCountryCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (ItemLedgEntry."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759591` — `EXIT;`
- **record_lookup** — IF (NewItemLedgEntry."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759593` — `Location.GET(ItemLedgEntry."Location Code");`
- **record_lookup** — IF (NewItemLedgEntry."Location Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759596` — `Location.GET(NewItemLedgEntry."Location Code");`
- **record_lookup** — IF (NewItemLedgEntry."Location Code" = '') ELSE → IF (NOT Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759598` — `Location.GET(ItemLedgEntry."Location Code");`

---

### Codeunit 22.InsertItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.InsertItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Receipt"]) AND
                  ("Job No." <> ''))) THEN → IF ((ItemLedgEntry.Quantity < 0) AND
               (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756993` — `ERROR(Text018,"Serial No.","Lot No.","Item No.","Variant Code");`
- **error** — IF (ItemTrackingCode."SN Specific Tracking") THEN → IF (ItemLedgEntry.Quantity > 0) THEN → IF ("Entry Type" = "Entry Type"::Transfer) THEN → IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756999` — `ERROR(Text014,"New Serial No.");`
- **error** — IF (ItemTrackingCode."SN Specific Tracking") THEN → IF (ItemLedgEntry.Quantity > 0) THEN → IF ("Entry Type" = "Entry Type"::Transfer) ELSE → IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757002` — `ERROR(Text014,"Serial No.");`
- **error** — IF (ItemTrackingCode."SN Specific Tracking") THEN → IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757006` — `ERROR(Text033);`
- **error** — IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) THEN → IF ((Item.Reserve = Item.Reserve::Always) AND
               (ItemLedgEntry.Quantity < 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757013` — `ERROR(Text012,ItemLedgEntry."Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757047` — `ItemLedgEntry.INSERT;`

---

### Codeunit 22.InsertItemReg

- Depth: 0
- Call path: Codeunit 22.InsertItemReg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 46 | READ | 1 |
| Table 46 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757075` — `ItemReg.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757104` — `ItemReg.MODIFY;`

---

### Codeunit 22.InsertOHValueEntry

- Depth: 0
- Call path: Codeunit 22.InsertOHValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Item."Inventory Value Zero") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757692` — `EXIT;`

---

### Codeunit 22.InsertOwnership

- Depth: 0
- Call path: Codeunit 22.InsertOwnership
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50035 | READ | 1 |
| Table 50035 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Location.Ownership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759917` — `EXIT;`
- **error** — IF (("Entry Type" <> "Entry Type"::Transfer)) THEN → IF ("Entry Type" IN
              ["Entry Type"::Sale
              ,"Entry Type"::"Negative Adjmt."
              ,"Entry Type"::Consumption]) THEN → IF (Dec_RemainingQty < "Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759947` — `ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")`
- **error** — IF (("Entry Type" <> "Entry Type"::Transfer)) ELSE → IF ("Document Type" = "Document Type"::"Transfer Shipment") THEN → IF (Dec_RemainingQty < "Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759960` — `ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759976` — `Ownership.INSERT;`

---

### Codeunit 22.InsertPhysInventoryEntry

- Depth: 0
- Call path: Codeunit 22.InsertPhysInventoryEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 281 | READ | 1 |
| Table 281 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757160` — `PhysInvtLedgEntry.INSERT;`

---

### Codeunit 22.InsertPostValueEntryToGL

- Depth: 0
- Call path: Codeunit 22.InsertPostValueEntryToGL
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5811 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (IsPostToGL(ValueEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759330` — `PostValueEntryToGL.INSERT;`

---

### Codeunit 22.InsertTempTrkgSpecification

- Depth: 0
- Call path: Codeunit 22.InsertTempTrkgSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759060` — `TempTrackingSpecification.GET(TempTrackingSpecification2."Item Ledger Entry No.");`
- **record_write** — IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759061` — `TempTrackingSpecification.DELETE;`
- **record_write** — IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759063` — `TempTrackingSpecification.INSERT;`
- **record_write** — IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759065` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 22.InsertTransferEntry

- Depth: 0
- Call path: Codeunit 22.InsertTransferEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756852` — `TempItemEntryRelation.INSERT;`

---

### Codeunit 22.InsertValueEntry

- Depth: 0
- Call path: Codeunit 22.InsertValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 1 |
| Table 32 | WRITE | 1 |
| Table 5802 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) ELSE → IF (UpdateItemLedgEntry(ValueEntry,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757643` — `ItemLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757673` — `ValueEntry.INSERT;`
- **record_write** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757684` — `TempValueEntryRelation.INSERT;`

---

### Codeunit 22.InsertVarValueEntry

- Depth: 0
- Call path: Codeunit 22.InsertVarValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757724` — `EXIT;`
- **exit** — IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757726` — `EXIT;`

---

### Codeunit 22.IsBalanceExpectedCostFromRev

- Depth: 0
- Call path: Codeunit 22.IsBalanceExpectedCostFromRev
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759276-2759279` — `WITH ItemJnlLine2 DO
        EXIT((Item."Costing Method" = Item."Costing Method"::Standard) AND
          (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR
           (Adjustment AND NOT GlobalValueEntry."Expected Cost")));`

---

### Codeunit 22.IsFirstValueEntry

- Depth: 0
- Call path: Codeunit 22.IsFirstValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758333` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758334` — `ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758335` — `EXIT(ValueEntry.ISEMPTY);`

---

### Codeunit 22.IsInterimRevaluation

- Depth: 0
- Call path: Codeunit 22.IsInterimRevaluation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759318-2759319` — `WITH ItemJnlLine DO
        EXIT(("Value Entry Type" = "Value Entry Type"::Revaluation) AND (Quantity <> 0));`

---

### Codeunit 22.IsNotInternalWhseMovement

- Depth: 0
- Call path: Codeunit 22.IsNotInternalWhseMovement
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759071-2759078` — `WITH ItemJnlLine DO BEGIN
        IF ("Entry Type" = "Entry Type"::Transfer) AND
           ("Location Code" = "New Location Code") AND
           ("Dimension Set ID" = "New Dimension Set ID") AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           NOT Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759079` — `EXIT(TRUE)`

---

### Codeunit 22.IsPostToGL

- Depth: 0
- Call path: Codeunit 22.IsPostToGL
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759337-2759341` — `WITH ValueEntry DO
        EXIT(
          Inventoriable AND NOT PostToGL AND
          (((NOT "Expected Cost") AND (("Cost Amount (Actual)" <> 0) OR ("Cost Amount (Actual) (ACY)" <> 0))) OR
           (InvtSetup."Expected Cost Posting to G/L" AND (("Cost Amount (Expected)" <> 0) OR ("Cost Amount (Expected) (ACY)" <> 0)))));`

---

### Codeunit 22.ItemQtyPosting

- Depth: 0
- Call path: Codeunit 22.ItemQtyPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.ItemUsedInConsumptionAndOutput

- Depth: 0
- Call path: Codeunit 22.ItemUsedInConsumptionAndOutput
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759793` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759796` — `EXIT(NOT ISEMPTY);`

---

### Codeunit 22.ItemValuePosting

- Depth: 0
- Call path: Codeunit 22.ItemValuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '')) THEN → IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) THEN → IF (GlobalItemLedgEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756068` — `GlobalItemLedgEntry.MODIFY;`

---

### Codeunit 22.Max

- Depth: 0
- Call path: Codeunit 22.Max
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Date1 > Date2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759553` — `EXIT(Date1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759554` — `EXIT(Date2);`

---

### Codeunit 22.MaxConsumptionValuationDate

- Depth: 0
- Call path: Codeunit 22.MaxConsumptionValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759649` — `EXIT(ValuationDate);`

---

### Codeunit 22.MoveApplication

- Depth: 0
- Call path: Codeunit 22.MoveApplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |
| Table 339 | READ | 5 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759352` — `OldItemLedgEntry.TESTFIELD(Positive,TRUE);`
- **record_filter** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759358` — `Application.RESET;`
- **record_filter** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759359` — `Application.SETCURRENTKEY("Inbound Item Entry No.");`
- **record_filter** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759360` — `Application.SETRANGE("Inbound Item Entry No.","Applies-to Entry");`
- **record_filter** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759361` — `Application.SETFILTER("Outbound Item Entry No.",'<>0');`
- **record_lookup** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) THEN → IF (Application.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759367` — `OldItemLedgEntry.GET(OldItemLedgEntry."Entry No.");`
- **record_calculation** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) THEN → IF (Application.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759368` — `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- **exit** — IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759376` — `EXIT(FALSE);`
- **error** — IF (NOT Enough AND FixedApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759378` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759379` — `EXIT(Enough);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759381` — `EXIT(TRUE);`

---

### Codeunit 22.MoveValEntryDimToValEntryDim

- Depth: 0
- Call path: Codeunit 22.MoveValEntryDimToValEntryDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.NextOperationExist

- Depth: 0
- Call path: Codeunit 22.NextOperationExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759096` — `EXIT(ProdOrderRtngLine."Next Operation No." <> '');`

---

### Codeunit 22.PostAssemblyResourceConsump

- Depth: 0
- Call path: Codeunit 22.PostAssemblyResourceConsump
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.PostConsumption

- Depth: 0
- Call path: Codeunit 22.PostConsumption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |
| Table 336 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755377-2755378` — `WITH ProdOrderComp DO BEGIN
        ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);`
- **record_filter** — IF (FINDSET) THEN → IF (UseItemTrackingApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755396` — `TempHandlingSpecification.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — IF (FINDSET) THEN → IF (UseItemTrackingApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755397` — `TempHandlingSpecification.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`
- **error** — IF (FINDSET) THEN → IF (UseItemTrackingApplication) ELSE → IF (ReservationExists(ItemJnlLine)) THEN → IF (SNRequired AND (ItemJnlLine."Serial No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755402` — `ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");`
- **error** — IF (FINDSET) THEN → IF (UseItemTrackingApplication) ELSE → IF (ReservationExists(ItemJnlLine)) THEN → IF (LotRequired AND (ItemJnlLine."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755404` — `ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755407-2755409` — `REPEAT
            IF UseItemTrackingApplication THEN BEGIN
              TempHandlingSpecification.SETRANGE("Source Ref. No.","Line No.");`
- **error** — IF (FINDSET) THEN → IF (LastLoop) THEN → IF (RemQtyToPostThisLine * RemQtyToPost < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755418` — `ERROR(Text001);`
- **record_write** — IF (FINDSET) THEN → IF (LastLoop) ELSE → IF (TempHandlingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755422` — `TempHandlingSpecification.DELETE;`
- **record_filter** — IF (FINDSET) THEN → IF (LastLoop) ELSE → IF (TempHandlingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755424` — `TempHandlingSpecification.SETRANGE("Serial No.");`
- **record_filter** — IF (FINDSET) THEN → IF (LastLoop) ELSE → IF (TempHandlingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755425` — `TempHandlingSpecification.SETRANGE("Lot No.");`
- **record_lookup** — IF (FINDSET) THEN → IF (LastLoop) ELSE → IF (TempHandlingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755426` — `TempHandlingSpecification.FINDFIRST;`
- **record_filter** — IF (UseItemTrackingApplication) THEN → IF (NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755469` — `TempHandlingSpecification.RESET;`

---

### Codeunit 22.PostFlushedConsump

- Depth: 0
- Call path: Codeunit 22.PostFlushedConsump
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756186` — `CompItem.GET(ProdOrderComp."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756187` — `CompItem.TESTFIELD("Rounding Precision");`
- **exit** — IF (QtyToPost = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756199` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756224` — `OldTempTrackingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756225` — `OldTempTrackingSpecification.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756226` — `TempTrackingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756230` — `OldTempTrackingSpecification.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756235-2756237` — `WHILE SplitJnlLine(ItemJnlLine,PostItemJnlLine2) DO BEGIN
          IF SNRequired AND ("Serial No." = '') THEN
            ERROR(SerialNoRequiredErr,"Item No.");`
- **error** — IF (LotRequired AND ("Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756239` — `ERROR(LotNoRequiredErr,"Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756260` — `TempTrackingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756261` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756265` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 22.PostInventoryToGL

- Depth: 0
- Call path: Codeunit 22.PostInventoryToGL
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757168-2757170` — `WITH ValueEntry DO BEGIN
        IF CalledFromAdjustment AND NOT PostToGL THEN
          EXIT;`

---

### Codeunit 22.PostItem

- Depth: 0
- Call path: Codeunit 22.PostItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 2 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755624-2755625` — `WITH ItemJnlLine DO BEGIN
        SKUExists := SKU.GET("Location Code","Item No.","Variant Code");`
- **record_validation** — IF (Item.GET("Item No.")) THEN → IF (NOT CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755633` — `Item.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755638` — `Item.TESTFIELD("Inventory Posting Group");`
- **record_lookup** — IF ((Quantity <> 0) AND
           ("Item Charge No." = '') AND
           NOT ("Value Entry Type" IN ["Value Entry Type"::Revaluation,"Value Entry Type"::Rounding]) AND
           NOT Adjustment) ELSE → IF (("Invoiced Quantity" <> 0) OR Adjustment OR
             IsInterimRevaluation) THEN → IF ("Value Entry Type" = "Value Entry Type"::"Direct Cost") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755677` — `GlobalItemLedgEntry.GET("Item Shpt. Entry No.")`
- **record_lookup** — IF ((Quantity <> 0) AND
           ("Item Charge No." = '') AND
           NOT ("Value Entry Type" IN ["Value Entry Type"::Revaluation,"Value Entry Type"::Rounding]) AND
           NOT Adjustment) ELSE → IF (("Invoiced Quantity" <> 0) OR Adjustment OR
             IsInterimRevaluation) THEN → IF ("Value Entry Type" = "Value Entry Type"::"Direct Cost") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755679` — `GlobalItemLedgEntry.GET("Applies-to Entry");`

---

### Codeunit 22.PostOutput

- Depth: 0
- Call path: Codeunit 22.PostOutput
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 32 | READ | 1 |
| Table 5405 | READ | 1 |
| Table 5406 | READ | 1 |
| Table 5409 | READ | 6 |
| Table 5700 | READ | 1 |
| Table 5832 | READ | 1 |
| Table 99000754 | READ | 1 |
| Table 99000758 | READ | 1 |
| Table 5409 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (OnlyStopTime) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755504` — `EXIT;`
- **exit** — IF (OutputValuePosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755509` — `EXIT;`
- **record_validation** — IF (Item.GET("Item No.")) THEN → IF (NOT CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755519` — `Item.TESTFIELD("Inventory Value Zero",FALSE);`
- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755522` — `CapLedgEntry.GET("Item Shpt. Entry No.")`
- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755525` — `ProdOrder.GET(ProdOrder.Status::Released,"Order No.");`
- **record_validation** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755526` — `ProdOrder.TESTFIELD(Blocked,FALSE);`
- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755528` — `ProdOrderLine.GET(ProdOrder.Status::Released,"Order No.","Order Line No.");`
- **record_filter** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755532` — `ProdOrderRtngLine.SETRANGE(Status,ProdOrderRtngLine.Status::Released);`
- **record_filter** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755533` — `ProdOrderRtngLine.SETRANGE("Prod. Order No.","Order No.");`
- **record_filter** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755534` — `ProdOrderRtngLine.SETRANGE("Routing Reference No.","Routing Reference No.");`
- **record_filter** — IF ("Item Shpt. Entry No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755535` — `ProdOrderRtngLine.SETRANGE("Routing No.","Routing No.");`
- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) ELSE → IF (ProdOrderRtngLine.FINDFIRST) THEN → IF (Type = Type::"Machine Center") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755541` — `MachCenter.GET("No.");`
- **record_validation** — IF ("Item Shpt. Entry No." <> 0) ELSE → IF (ProdOrderRtngLine.FINDFIRST) THEN → IF (Type = Type::"Machine Center") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755542` — `MachCenter.TESTFIELD(Blocked,FALSE);`
- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) ELSE → IF (ProdOrderRtngLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755544` — `WorkCenter.GET("Work Center No.");`
- **record_validation** — IF ("Item Shpt. Entry No." <> 0) ELSE → IF (ProdOrderRtngLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755545` — `WorkCenter.TESTFIELD(Blocked,FALSE);`
- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) ELSE → IF ("Operation No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755551-2755553` — `ProdOrderRtngLine.GET(
              ProdOrderRtngLine.Status::Released,"Order No.",
              "Routing Reference No.","Routing No.","Operation No.");`
- **record_write** — IF ("Item Shpt. Entry No." <> 0) ELSE → IF ("Operation No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755559` — `ProdOrderRtngLine.MODIFY;`
- **record_lookup** — IF (LastOperation AND ("Output Quantity" <> 0)) THEN → IF (("Output Quantity" < 0) AND NOT Adjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755580` — `ItemLedgerEntry.GET("Applies-to Entry");`
- **record_lookup** — IF (LastOperation AND ("Output Quantity" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755584` — `MfgItem.GET(ProdOrderLine."Item No.");`
- **record_validation** — IF (LastOperation AND ("Output Quantity" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755585` — `MfgItem.TESTFIELD("Gen. Prod. Posting Group");`

---

### Codeunit 22.ReApply

- Depth: 0
- Call path: Codeunit 22.ReApply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 32 | READ | 1 |
| Table 32 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756405` — `Item.GET(ItemLedgEntry."Item No.");`
- **record_lookup** — IF (ApplyWith <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756418` — `ItemLedgEntry2.GET(ApplyWith);`
- **record_write** — IF (ApplyWith <> 0) THEN → IF (CostApplication) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756447` — `ItemLedgEntry2.MODIFY;`
- **record_write** — IF (ApplyWith <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756464` — `ItemLedgEntry.MODIFY;`

---

### Codeunit 22.RedoApplications

- Depth: 0
- Call path: Codeunit 22.RedoApplications
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759428` — `TouchedItemLedgerEntries.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Location Code","Posting Date");`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759432` — `Count := TouchedItemLedgerEntries.COUNT;`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759438` — `TouchedItemLedgEntry.GET(TouchedItemLedgerEntries."Entry No.");`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN → IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759441` — `TouchedItemLedgEntry.GET(TouchedItemLedgerEntries."Entry No.");`
- **record_write** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759446` — `TouchedItemLedgerEntries.DELETEALL;`

---

### Codeunit 22.ReservationExists

- Depth: 0
- Call path: Codeunit 22.ReservationExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759894` — `EXIT(NOT ISEMPTY);`

---

### Codeunit 22.ReservationPreventsApplication

- Depth: 0
- Call path: Codeunit 22.ReservationPreventsApplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759614-2759620` — `ERROR(
        Text029,
        ReservationsEntry.FIELDCAPTION("Applies-to Entry"),
        ApplicationEntry,
        Item.FIELDCAPTION("No."),
        ItemNo,
        ReservEngineMgt.CreateForText(ReservationEntries));`

---

### Codeunit 22.RetrieveCostPerUnit

- Depth: 0
- Call path: Codeunit 22.RetrieveCostPerUnit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758175-2758183` — `WITH ItemJnlLine DO BEGIN
        IF (Item."Costing Method" = Item."Costing Method"::Standard) AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           ("Item Charge No." = '') AND
           ("Applies-from Entry" = 0) AND
           NOT Adjustment
        THEN BEGIN
          IF SKUExists THEN
            EXIT(SKU."Unit Cost");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758184` — `EXIT(Item."Unit Cost");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758186` — `EXIT("Unit Cost");`

---

### Codeunit 22.RetrieveCostPerUnitACY

- Depth: 0
- Call path: Codeunit 22.RetrieveCostPerUnitACY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758195-2758200` — `WITH ItemJnlLine DO BEGIN
        IF Adjustment OR ("Source Currency Code" = GLSetup."Additional Reporting Currency") AND
           ((Item."Costing Method" <> Item."Costing Method"::Standard) OR
            (("Discount Amount" = 0) AND ("Indirect Cost %" = 0) AND ("Overhead Rate" = 0)))
        THEN
          EXIT("Unit Cost (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758205-2758209` — `EXIT(ROUND(CurrExchRate.ExchangeAmtLCYToFCY(
              PostingDate,GLSetup."Additional Reporting Currency",
              CostPerUnit,CurrExchRate.ExchangeRate(
                PostingDate,GLSetup."Additional Reporting Currency")),
            Currency."Unit-Amount Rounding Precision"));`

---

### Codeunit 22.RoundAmtValueEntry

- Depth: 0
- Call path: Codeunit 22.RoundAmtValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.RunWithCheck

- Depth: 0
- Call path: Codeunit 22.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetAdjmtProp

- Depth: 0
- Call path: Codeunit 22.SetAdjmtProp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetCalledFromAdjustment

- Depth: 0
- Call path: Codeunit 22.SetCalledFromAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetCalledFromInvtPutawayPick

- Depth: 0
- Call path: Codeunit 22.SetCalledFromInvtPutawayPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetItemAdjmtProp

- Depth: 0
- Call path: Codeunit 22.SetItemAdjmtProp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759124` — `EXIT;`
- **exit** — IF (Adjustment) THEN → IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,
                                      ValueEntry."Item Ledger Entry Type"::"Assembly Output"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759129` — `EXIT;`

---

### Codeunit 22.SetOrderAdjmtProp

- Depth: 0
- Call path: Codeunit 22.SetOrderAdjmtProp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | READ | 1 |
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,
                            ValueEntry."Order Type"::Assembly])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759161` — `EXIT;`
- **exit** — IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,
                               ValueEntry."Item Ledger Entry Type"::"Assembly Output"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759166` — `EXIT;`
- **record_lookup** — CASE (OrderType) = "Order Type"::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759187` — `ProdOrderLine.GET(ProdOrderLine.Status::Released,OrderNo,OrderLineNo);`
- **record_lookup** — CASE (OrderType) = "Order Type"::Assembly → IF (OrderLineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759194` — `AssemblyHeader.GET(AssemblyHeader."Document Type"::Order,OrderNo);`

---

### Codeunit 22.SetPostponeReservationHandling

- Depth: 0
- Call path: Codeunit 22.SetPostponeReservationHandling
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetProdOrderCompModified

- Depth: 0
- Call path: Codeunit 22.SetProdOrderCompModified
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetServUndoConsumption

- Depth: 0
- Call path: Codeunit 22.SetServUndoConsumption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetupSplitJnlLine

- Depth: 0
- Call path: Codeunit 22.SetupSplitJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758450` — `TempSplitItemJnlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758451` — `TempSplitItemJnlLine.DELETEALL;`
- **record_validation** — IF (Item.GET(ItemJnlLine2."Item No.")) THEN → IF (NOT CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758458` — `Item.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758470` — `Item.TESTFIELD("Item Tracking Code");`
- **record_validation** — IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758471` — `ItemTrackingCode.TESTFIELD("SN Specific Tracking",TRUE);`
- **error** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) THEN → IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758489` — `ERROR(Text021,ItemJnlLine2.FIELDCAPTION("Operation No."),ItemJnlLine2."Operation No.");`
- **error** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE → IF (TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758492` — `ERROR(Text100);`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758493` — `ItemJnlLine2.TESTFIELD("Serial No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758494` — `ItemJnlLine2.TESTFIELD("Lot No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758495` — `ItemJnlLine2.TESTFIELD("New Serial No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758496` — `ItemJnlLine2.TESTFIELD("New Lot No.",'');`
- **record_calculation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758507-2758508` — `TempTrackingSpecification.CALCSUMS(
            "Qty. to Handle (Base)","Qty. to Invoice (Base)","Qty. to Handle","Qty. to Invoice");`
- **record_lookup** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758521` — `TempTrackingSpecification.FINDSET;`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758522-2758524` — `REPEAT
            IF ItemTrackingCode."Man. Warranty Date Entry Reqd." THEN
              TempTrackingSpecification.TESTFIELD("Warranty Date");`
- **record_write** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758532` — `TempTrackingSpecification.MODIFY;`
- **record_write** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758540` — `TempSplitItemJnlLine.INSERT;`

---

### Codeunit 22.SetupTempSplitItemJnlLine

- Depth: 0
- Call path: Codeunit 22.SetupTempSplitItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetValuationDateAllValueEntrie

- Depth: 0
- Call path: Codeunit 22.SetValuationDateAllValueEntrie
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetValueEntry

- Depth: 0
- Call path: Codeunit 22.SetValueEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SplitJnlLine

- Depth: 0
- Call path: Codeunit 22.SplitJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **record_filter** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758565` — `TempTrackingSpecification.SETRANGE("Serial No.",ItemJnlLine2."Serial No.");`
- **record_filter** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758566` — `TempTrackingSpecification.SETRANGE("Lot No.",ItemJnlLine2."Lot No.");`
- **record_write** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758569` — `TempTrackingSpecification.DELETE;`
- **record_validation** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758570` — `ItemJnlLine2.TESTFIELD("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_validation** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758571` — `ItemJnlLine2.TESTFIELD("Lot No.",TempTrackingSpecification."Lot No.");`
- **error** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) ELSE → IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) THEN → IF (NOT ItemJnlLine2.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758590` — `ERROR(Text011);`
- **record_write** — IF (TempSplitItemJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758597` — `TempSplitItemJnlLine.DELETE;`
- **exit** — IF (TempSplitItemJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758598` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758602` — `EXIT(FALSE);`

---

### Codeunit 22.TouchEntry

- Depth: 0
- Call path: Codeunit 22.TouchEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759487` — `TouchedItemLedgEntry.GET(EntryNo);`

---

### Codeunit 22.TouchItemEntryCost

- Depth: 0
- Call path: Codeunit 22.TouchItemEntryCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.TransReserveFromJobPlanningLine

- Depth: 0
- Call path: Codeunit 22.TransReserveFromJobPlanningLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759772` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759773` — `JobPlanningLine.SETRANGE("Job Contract Entry No.",FromJobContractEntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759774` — `JobPlanningLine.FINDFIRST;`

---

### Codeunit 22.UnApply

- Depth: 0
- Call path: Codeunit 22.UnApply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 1 |
| Table 32 | WRITE | 3 |
| Table 339 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756323` — `ItemLedgEntry1.GET(Application."Inbound Item Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756324` — `ItemLedgEntry2.GET(Application."Outbound Item Entry No.");`
- **error** — IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") THEN → IF (ItemLedgEntry1.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756328` — `ERROR(Text025);`
- **error** — IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") THEN → IF (ItemLedgEntry2.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756331` — `ERROR(Text025);`
- **error** — IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756334` — `ERROR(Text024);`
- **error** — IF (ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756337` — `ERROR(Text023);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756339` — `Application.TESTFIELD("Transferred-from Entry No.",0);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756342` — `Item.GET(ItemLedgEntry1."Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756343` — `CostItemLedgEntry.GET(Application.CostReceiver);`
- **record_write** — IF (NOT Application.CostApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756355` — `ItemLedgEntry1.MODIFY;`
- **record_write** — IF (NOT Application.CostApplication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756359` — `ItemLedgEntry2.MODIFY;`
- **record_validation** — IF (NOT Application.CostApplication) ELSE → IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756363` — `ItemLedgEntry2.FIELDERROR("Shipped Qty. Not Returned",Text004);`
- **record_write** — IF (NOT Application.CostApplication) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756364` — `ItemLedgEntry2.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756383` — `Application.DELETE;`

---

### Codeunit 22.UndoQuantityPosting

- Depth: 0
- Call path: Codeunit 22.UndoQuantityPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 2 |
| Table 5802 | READ | 6 |
| Table 32 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",
                                      ItemJnlLine."Entry Type"::"Assembly Output"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758787` — `EXIT;`
- **record_lookup** — IF (ItemJnlLine."Applies-to Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758790` — `OldItemLedgEntry.GET(ItemJnlLine."Applies-to Entry");`
- **record_lookup** — IF (ItemJnlLine."Applies-to Entry" <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758794` — `OldItemLedgEntry.GET(ItemJnlLine."Applies-from Entry");`
- **record_validation** — IF (Item.GET(OldItemLedgEntry."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758797` — `Item.TESTFIELD(Blocked,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758807` — `OldValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758808` — `OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758809` — `OldValueEntry.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758810` — `OldValueEntry2.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758847` — `NewItemLedgEntry.MODIFY;`

---

### Codeunit 22.UpdateAdjmtProp

- Depth: 0
- Call path: Codeunit 22.UpdateAdjmtProp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.UpdateAvgCostAdjmtEntryPoint

- Depth: 0
- Call path: Codeunit 22.UpdateAvgCostAdjmtEntryPoint
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.UpdateItemApplnEntry

- Depth: 0
- Call path: Codeunit 22.UpdateItemApplnEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.UpdateItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.UpdateItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND
             (ItemJnlLine."Item Charge No." = '') AND
             (ItemJnlLine.Quantity = 0) AND (ValueEntry."Invoiced Quantity" <> 0)) THEN → IF (ValueEntry."Invoiced Quantity" <> 0) THEN → IF (ABS("Invoiced Quantity") > ABS(Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757790` — `ERROR(Text030,"Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757821` — `EXIT(ModifyEntry);`

---

### Codeunit 22.UpdateLinkedValuationDate

- Depth: 0
- Call path: Codeunit 22.UpdateLinkedValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.UpdateLinkedValuationUnapply

- Depth: 0
- Call path: Codeunit 22.UpdateLinkedValuationUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DirCostValueEntry."Valuation Date" < FromValuationDate) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758088` — `ItemLedgerEntry.GET("Inbound Item Entry No.");`

---

### Codeunit 22.UpdateOldItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.UpdateOldItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758905` — `OldItemLedgEntry.MODIFY;`

---

### Codeunit 22.UpdateOrigAppliedFromEntry

- Depth: 0
- Call path: Codeunit 22.UpdateOrigAppliedFromEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 339 | READ | 5 |
| Table 32 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758967` — `ItemApplEntry.SETCURRENTKEY("Outbound Item Entry No.","Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758968` — `ItemApplEntry.SETRANGE("Outbound Item Entry No.",OldItemLedgEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758969` — `ItemApplEntry.SETFILTER("Item Ledger Entry No.",'<>%1',OldItemLedgEntryNo);`
- **record_lookup** — IF (ItemApplEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758971-2758975` — `REPEAT
          IF ItemLedgEntry.GET(ItemApplEntry."Inbound Item Entry No.") AND
             NOT ItemLedgEntry."Applied Entry to Adjust"
          THEN BEGIN
            ItemLedgEntry."Applied Entry to Adjust" := TRUE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758976` — `ItemLedgEntry.MODIFY;`

---

### Codeunit 22.UpdateOutboundItemLedgEntry

- Depth: 0
- Call path: Codeunit 22.UpdateOutboundItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (GlobalItemLedgEntry.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2757849` — `GlobalItemLedgEntry.FIELDERROR(Quantity);`

---

### Codeunit 22.UpdateOutputEntryAndChain

- Depth: 0
- Call path: Codeunit 22.UpdateOutputEntryAndChain
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 1 |
| Table 5802 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759689` — `TempValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_lookup** — IF (TempValueEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759691-2759692` — `REPEAT
          ValueEntry.GET(TempValueEntry."Entry No.");`
- **record_write** — IF (ValueEntry."Valuation Date" < ValuationDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759700` — `ValueEntry.MODIFY;`

---

### Codeunit 22.UpdateProdOrderLine

- Depth: 0
- Call path: Codeunit 22.UpdateProdOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.UpdateUnitCost

- Depth: 0
- Call path: Codeunit 22.UpdateUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 27 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Item.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756279` — `EXIT;`
- **record_write** — IF ("Drop Shipment") THEN → IF (LastDirectCost <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756299` — `Item.MODIFY;`

---

### Codeunit 22.UpdateValuationDate

- Depth: 0
- Call path: Codeunit 22.UpdateValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |
| Table 5802 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758104` — `ToValueEntry2.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758105` — `ToValueEntry2.SETRANGE("Item Ledger Entry No.",FromItemLedgEntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758106` — `ToValueEntry2.FIND('-');`
- **record_write** — IF (FromInbound) THEN → IF (ToValueEntry2."Valuation Date" < FromValuationDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758109` — `ToValueEntry2.MODIFYALL("Valuation Date",FromValuationDate);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758115` — `ToValueEntry2.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2758119` — `ToValueEntry2.MODIFY;`

---

### Codeunit 22.UpdateValuedByAverageCost

- Depth: 0
- Call path: Codeunit 22.UpdateValuedByAverageCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 3 |
| Table 5802 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (CostItemLedgEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759456` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759458` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759459` — `ValueEntry.SETRANGE("Item Ledger Entry No.",CostItemLedgEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759460` — `ValueEntry.SETRANGE("Valued By Average Cost",NOT ValuedByAverage);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759461` — `ValueEntry.MODIFYALL("Valued By Average Cost",ValuedByAverage);`

---

### Codeunit 22.ValuateAppliedAvgEntry

- Depth: 0
- Call path: Codeunit 22.ValuateAppliedAvgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.VerifyInvoicedQty

- Depth: 0
- Call path: Codeunit 22.VerifyInvoicedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 32 | READ | 1 |
| Table 339 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Purchase))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759748` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759750` — `ItemApplnEntry.SETCURRENTKEY("Inbound Item Entry No.","Item Ledger Entry No.","Outbound Item Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759751` — `ItemApplnEntry.SETRANGE("Inbound Item Entry No.",ItemLedgerEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759752` — `ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',ItemLedgerEntry."Entry No.");`
- **record_lookup** — IF (ItemApplnEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759754-2759755` — `REPEAT
          ItemLedgEntry2.GET(ItemApplnEntry."Item Ledger Entry No.");`
- **record_lookup** — IF (ItemApplnEntry.FINDSET) THEN → IF (ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759759` — `SalesShipmentHeader.GET(ItemLedgEntry2."Document No.");`
- **error** — IF (ItemApplnEntry.FINDSET) THEN → IF (ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty)) THEN → IF (ItemLedgerEntry."Item Tracking" = ItemLedgerEntry."Item Tracking"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759761` — `ERROR(Text032,ItemLedgerEntry."Item No.",SalesShipmentHeader."Order No.");`
- **error** — IF (ItemApplnEntry.FINDSET) THEN → IF (ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759762-2759763` — `ERROR(
            Text031,ItemLedgerEntry."Item No.",ItemLedgerEntry."Lot No.",ItemLedgerEntry."Serial No.",SalesShipmentHeader."Order No.")`

---

### Codeunit 22.VerifyTouchedOnInventory

- Depth: 0
- Call path: Codeunit 22.VerifyTouchedOnInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2759904-2759905` — `REPEAT
          ItemLedgEntryApplied.GET("Entry No.");`

---

### Codeunit 22.ZeroApplication

- Depth: 0
- Call path: Codeunit 22.ZeroApplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 339 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756505` — `Application.SETCURRENTKEY("Inbound Item Entry No.","Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756506` — `Application.SETRANGE("Item Ledger Entry No.",EntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756507` — `Application.SETRANGE("Inbound Item Entry No.",EntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756508` — `Application.SETRANGE("Outbound Item Entry No.",0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2756509` — `EXIT(NOT Application.ISEMPTY);`

---

### Codeunit 5836.CalcOvhdCost

- Depth: 1
- Call path: Codeunit 22.CalcPosShares → Codeunit 5836.CalcOvhdCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2901702` — `EXIT(DirCost * IndirCostPct / 100 + OvhdRate * QtyBase);`

---

### Codeunit 5837.CalcACYAmt

- Depth: 1
- Call path: Codeunit 22.CalcOutboundCostAmt → Codeunit 5837.CalcACYAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT InitCodeunit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2902378` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2902379-2902384` — `EXIT(
        RoundACYAmt(
          CurrExchRate.ExchangeAmtLCYToFCY(
            PostingDate,GLSetup."Additional Reporting Currency",Amount,
            CurrExchRate.ExchangeRate(PostingDate,GLSetup."Additional Reporting Currency")),
          IsUnitAmount));`

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 1
- Call path: Codeunit 22.CheckExpirationDate → Codeunit 6500.ExistingExpirationDate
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

### Codeunit 6500.ExistingExpirationDateAndQty

- Depth: 1
- Call path: Codeunit 22.CheckExpirationDate → Codeunit 6500.ExistingExpirationDateAndQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925378` — `EXIT;`

---

### Codeunit 6500.SumNewLotOnTrackingSpec

- Depth: 1
- Call path: Codeunit 22.CheckExpirationDate → Codeunit 6500.SumNewLotOnTrackingSpec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925511` — `TempTrackingSpecification.SETRANGE("New Lot No.",TempTrackingSpecification."New Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925517` — `EXIT(SumLot);`

---

### Codeunit 99000831.CloseReservEntry

- Depth: 1
- Call path: Codeunit 22.ApplyItemLedgEntry → Codeunit 99000831.CloseReservEntry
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

### Codeunit 99000831.CloseSurplusTrackingEntry

- Depth: 1
- Call path: Codeunit 22.ApplyItemLedgEntry → Codeunit 99000831.CloseSurplusTrackingEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003127` — `ReservEntry.DELETE;`
- **exit** — IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003130` — `EXIT;`
- **record_lookup** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003134` — `ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003135` — `ReservEntry2.DELETE;`

---

### Codeunit 99000835.FilterReservFor

- Depth: 1
- Call path: Codeunit 22.ApplyItemLedgEntry → Codeunit 99000835.FilterReservFor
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
  - Evidence: `AllObjects.txt:3006721` — `FilterReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006722` — `FilterReservEntry.SETRANGE("Source Subtype",ItemJnlLine."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006723` — `FilterReservEntry.SETRANGE("Source ID",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006724` — `FilterReservEntry.SETRANGE("Source Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006725` — `FilterReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006726` — `FilterReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006728` — `FilterReservEntry.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006729` — `FilterReservEntry.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`

---

### Codeunit 99000845.AutoTrack

- Depth: 1
- Call path: Codeunit 22.AutoTrack → Codeunit 99000845.AutoTrack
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
  - Evidence: `AllObjects.txt:3012769` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012771` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012775` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012779` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012784` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012792` — `EXIT;`

---

### Codeunit 99000845.ClearSurplus

- Depth: 1
- Call path: Codeunit 22.AutoTrack → Codeunit 99000845.ClearSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 10 |
| Table 99000849 | READ | 2 |
| Table 337 | WRITE | 2 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012693` — `CalcReservEntry.TESTFIELD("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012696` — `ReservEntry2.SETRANGE("Reservation Status",ReservEntry2."Reservation Status"::Surplus);`
- **record_filter** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012699` — `ReservEntry2.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012700` — `ReservEntry2.SETRANGE("Lot No.",'');`
- **exit** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN → IF (NOT ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012706` — `EXIT;`
- **record_filter** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012707` — `ActionMessageEntry.RESET;`
- **record_filter** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012708` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012709-3012710` — `REPEAT
          ActionMessageEntry.SETRANGE("Reservation Entry",ReservEntry2."Entry No.");`
- **record_write** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012711` — `ActionMessageEntry.DELETEALL;`
- **record_write** — IF (ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012716-3012717` — `REPEAT
          ReservEntry2.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012720` — `ReservEntry2.SETRANGE("Reservation Status",ReservEntry2."Reservation Status"::Prospect);`
- **record_write** — IF (ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012722-3012723` — `REPEAT
          ReservEntry2.DELETE;`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 1
- Call path: Codeunit 22.AutoTrack → Codeunit 99000845.DeleteReservEntries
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

### Codeunit 99000845.SetItemLedgEntry

- Depth: 1
- Call path: Codeunit 22.AutoTrack → Codeunit 99000845.SetItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3010613` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetItemTrackingHandling

- Depth: 1
- Call path: Codeunit 22.AutoTrack → Codeunit 99000845.SetItemTrackingHandling
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 1
- Call path: Codeunit 22.CalcPosShares → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69783` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69824` — `EXIT(Amount);`

---

### Table 330.ExchangeRate

- Depth: 1
- Call path: Codeunit 22.CalcPosShares → Table 330.ExchangeRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69897` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69926` — `EXIT(CurrencyFactor);`

---

### Table 339.CheckIsCyclicalLoop

- Depth: 1
- Call path: Codeunit 22.ApplyItemLedgEntry → Table 339.CheckIsCyclicalLoop
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **exit** — IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72102` — `EXIT(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72103` — `VisitedItemApplnEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72104` — `ItemLedgEntryInChainNo.DELETEALL;`
- **exit** — IF (FromItemLedgEntry.Positive) THEN → IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72108` — `EXIT(TRUE);`
- **exit** — IF (FromItemLedgEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72109` — `EXIT(CheckCyclicFwdToInbndTransfers(CheckItemLedgEntry,FromItemLedgEntry."Entry No."));`
- **exit** — IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) THEN → IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72113` — `EXIT(TRUE);`
- **exit** — IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::"Assembly Consumption") THEN → IF (CheckCyclicAsmCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72116` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:72117` — `EXIT(CheckCyclicFwdToAppliedInbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No."));`

---

### Table 83.IsReclass

- Depth: 1
- Call path: Codeunit 22.ApplyItemLedgEntry → Table 83.IsReclass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) AND
         ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Transfer) OR (ItemJnlLine."Order No." = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36845` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36846` — `EXIT(FALSE);`

---

## 4. Condition-to-data lineage

### Codeunit 22.ApplyCapNeed

IF condition: Finished
- Source: AllObjects.txt:2755763
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedSetupTime <> 0
- Source: AllObjects.txt:2755766
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Finished) = False
    - Unresolved incoming values: PostedSetupTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderCapNeed.FINDSET
- Source: AllObjects.txt:2755768
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Finished) = False -> IF (PostedSetupTime <> 0) = True
    - Unresolved incoming values: ProdOrderCapNeed.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedRunTime <> 0
- Source: AllObjects.txt:2755781
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Finished) = False -> IF (PostedSetupTime <> 0) = True -> IF (ProdOrderCapNeed.FINDSET) = True
    - Unresolved incoming values: PostedRunTime
  - Incoming path 2: IF (Finished) = False -> IF (PostedSetupTime <> 0) = True -> IF (ProdOrderCapNeed.FINDSET) = False
    - Unresolved incoming values: PostedRunTime
  - Incoming path 3: IF (Finished) = False -> IF (PostedSetupTime <> 0) = False
    - Unresolved incoming values: PostedRunTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderCapNeed.FINDSET
- Source: AllObjects.txt:2755783
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Finished) = False -> IF (PostedSetupTime <> 0) = True -> IF (ProdOrderCapNeed.FINDSET) = True -> IF (PostedRunTime <> 0) = True
    - Unresolved incoming values: ProdOrderCapNeed.FINDSET
  - Incoming path 2: IF (Finished) = False -> IF (PostedSetupTime <> 0) = True -> IF (ProdOrderCapNeed.FINDSET) = False -> IF (PostedRunTime <> 0) = True
    - Unresolved incoming values: ProdOrderCapNeed.FINDSET
  - Incoming path 3: IF (Finished) = False -> IF (PostedSetupTime <> 0) = False -> IF (PostedRunTime <> 0) = True
    - Unresolved incoming values: ProdOrderCapNeed.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ApplyItemLedgEntry

IF condition: (ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEntry."Applies-to Entry" = 0)) OR          ((Item."Costing Method" = Item."Costing Method"::Specific) AND ItemLedgEntry.Positive)
- Source: AllObjects.txt:2756526
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Drop Shipment [Field 47, Boolean]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Option member: Costing Method::Specific - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Drop Shipment", ItemLedgEntry."Applies-to Entry", Item."Costing Method", ItemLedgEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Assemble to Order"
- Source: AllObjects.txt:2756538
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Assemble to Order [Field 904, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True
    - Unresolved incoming values: ItemJnlLine."Assemble to Order"
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False
    - Unresolved incoming values: ItemJnlLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Reserved Qty. (Base)" <> 0
- Source: AllObjects.txt:2756542
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Reserved Qty. (Base) [Field 5468, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = False
    - Unresolved incoming values: ItemJnlLine."Reserved Qty. (Base)"
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = False
    - Unresolved incoming values: ItemJnlLine."Reserved Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry."Applies-to Entry" <> 0
- Source: AllObjects.txt:2756543
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = False -> IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True
    - Unresolved incoming values: ItemLedgEntry."Applies-to Entry"
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = False -> IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True
    - Unresolved incoming values: ItemLedgEntry."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CausedByTransfer AND NOT PostponeReservationHandling
- Source: AllObjects.txt:2756548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = True
    - Unresolved incoming values: CausedByTransfer, PostponeReservationHandling
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = True
    - Unresolved incoming values: CausedByTransfer, PostponeReservationHandling
  - Incoming path 3: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = False -> IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: CausedByTransfer, PostponeReservationHandling
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Specific
- Source: AllObjects.txt:2756549
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Specific - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = False -> IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True
    - Unresolved incoming values: Item."Costing Method"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstReservation
- Source: AllObjects.txt:2756552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - FirstReservation := TRUE (source line 2756533)
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - FirstReservation := TRUE (source line 2756533)
  - Incoming path 3: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = False -> IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - FirstReservation := TRUE (source line 2756533)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseReservationApplication
- Source: AllObjects.txt:2756564
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True
    - UseReservationApplication := ReservEntry.FINDFIRST (source line 2756562)
      - Upstream ReservEntry.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True
    - UseReservationApplication := ReservEntry.FINDFIRST (source line 2756562)
      - Upstream ReservEntry.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF (ItemJnlLine."Assemble to Order") = False -> IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True
    - UseReservationApplication := ReservEntry.FINDFIRST (source line 2756562)
      - Upstream ReservEntry.FINDFIRST has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2756568
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = True -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF ((ItemLedgEntry."Remaining Quantity" = 0) OR          (ItemLedgEntry."Drop Shipment" AND (ItemLedgEn…) = False -> IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 3: IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseReservationApplication
- Source: AllObjects.txt:2756575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: UseReservationApplication
  - Incoming path 2: IF (ItemJnlLine."Assemble to Order") = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: UseReservationApplication
  - Incoming path 3: IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: UseReservationApplication
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: AllObjects.txt:2756577
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True -> IF (UseReservationApplication) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True -> IF (UseReservationApplication) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True -> IF (UseReservationApplication) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.Quantity < 0
- Source: AllObjects.txt:2756578
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True -> IF (UseReservationApplication) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True -> IF (UseReservationApplication) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - Incoming path 3: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF (FirstReservation) = True -> IF (NOT UseReservationApplication) = True -> IF (ReservEntry.FINDSET) = True -> IF (UseReservationApplication) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.Quantity < 0
- Source: AllObjects.txt:2756581
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)"
- Source: AllObjects.txt:2756582
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ItemLedgEntry.Quantity < 0) = True
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", ReservEntry2."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF (ItemLedgEntry.Quantity < 0) = True
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", ReservEntry2."Quantity (Base)"
  - Incoming path 3: CASE  -> CASE  -> IF (ItemLedgEntry.Quantity < 0) = True
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", ReservEntry2."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartApplication
- Source: AllObjects.txt:2756596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ItemLedgEntry.Quantity < 0) = True -> IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: StartApplication
  - Incoming path 2: CASE  -> IF (ItemLedgEntry.Quantity < 0) = True -> IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: StartApplication
  - Incoming path 3: CASE  -> IF (ItemLedgEntry.Quantity < 0) = True -> IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: StartApplication
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry."Applies-to Entry" <> 0
- Source: AllObjects.txt:2756598
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.Quantity < 0) = True -> IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Applies-to Entry"
  - Incoming path 2: IF (ItemLedgEntry.Quantity < 0) = True -> IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Applies-to Entry"
  - Incoming path 3: IF (ItemLedgEntry.Quantity < 0) = True -> IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Applies-to Entry"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstApplication
- Source: AllObjects.txt:2756599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: FirstApplication
  - Incoming path 2: IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: FirstApplication
  - Incoming path 3: IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: FirstApplication
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET(ItemLedgEntry."Location Code")
- Source: AllObjects.txt:2756607
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Location Code [Field 8, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Location Code"
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Location Code"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Location Code"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use As In-Transit"
- Source: AllObjects.txt:2756608
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True -> IF (Location.GET(ItemLedgEntry."Location Code")) = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - Incoming path 2: CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True -> IF (Location.GET(ItemLedgEntry."Location Code")) = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - Incoming path 3: CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True -> IF (Location.GET(ItemLedgEntry."Location Code")) = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemLedgEntry."Drop Shipment"
- Source: AllObjects.txt:2756613
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Drop Shipment [Field 47, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True -> IF (Location.GET(ItemLedgEntry."Location Code")) = True -> IF (Location."Use As In-Transit") = True -> CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemLedgEntry."Drop Shipment"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemLedgEntry."Drop Shipment"
  - Incoming path 3: IF (ItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (FirstApplication) = True -> IF (Location.GET(ItemLedgEntry."Location Code")) = True -> IF (Location."Use As In-Transit") = True -> CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemLedgEntry."Drop Shipment"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Lot Specific Tracking" OR ItemLedgEntry."Drop Shipment"
- Source: AllObjects.txt:2756615
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Drop Shipment [Field 47, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", ItemLedgEntry."Drop Shipment"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", ItemLedgEntry."Drop Shipment"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", ItemLedgEntry."Drop Shipment"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >=                         ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")…
- Source: AllObjects.txt:2756618
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=                      ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity"))
- Source: AllObjects.txt:2756622
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - …) = True
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - Incoming path 2: CASE  -> CASE  -> IF (NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - …) = True
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - Incoming path 3: CASE  -> CASE  -> IF (NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - …) = True
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MoveApplication(ItemLedgEntry,OldItemLedgEntry)
- Source: AllObjects.txt:2756625
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - …) = True -> IF ((ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=              …) = True
    - Unresolved incoming values: ItemLedgEntry, OldItemLedgEntry
  - Incoming path 2: CASE  -> CASE  -> IF (NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - …) = True -> IF ((ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=              …) = True
    - Unresolved incoming values: ItemLedgEntry, OldItemLedgEntry
  - Incoming path 3: CASE  -> CASE  -> IF (NOT (OldItemLedgEntry.Open AND                        (ABS(OldItemLedgEntry."Remaining Quantity" - …) = True -> IF ((ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=              …) = True
    - Unresolved incoming values: ItemLedgEntry, OldItemLedgEntry
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(OldItemLedgEntry."Remaining Quantity") <= ABS(OldItemLedgEntry."Reserved Quantity")
- Source: AllObjects.txt:2756635
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND                  (OldItemLedgEntry."Order No." <> '')
- Source: AllObjects.txt:2756638
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Order Type [Field 90, Option]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Order Type", OldItemLedgEntry."Order No."
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Order Type", OldItemLedgEntry."Order No."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Order Type", OldItemLedgEntry."Order No."
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry)
- Source: AllObjects.txt:2756641
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND                  (O…) = True
    - Unresolved incoming values: OldItemLedgEntry, ItemLedgEntry
  - Incoming path 2: CASE  -> CASE  -> IF ((OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND                  (O…) = True
    - Unresolved incoming values: OldItemLedgEntry, ItemLedgEntry
  - Incoming path 3: CASE  -> CASE  -> IF ((OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND                  (O…) = True
    - Unresolved incoming values: OldItemLedgEntry, ItemLedgEntry
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstApplication
- Source: AllObjects.txt:2756651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False
    - Unresolved incoming values: FirstApplication
  - Incoming path 2: IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False
    - Unresolved incoming values: FirstApplication
  - Incoming path 3: IF (OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)") = True -> CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False
    - Unresolved incoming values: FirstApplication
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry."Job Purchase"
- Source: AllObjects.txt:2756661
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Job Purchase [Field 1002, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Job Purchase"
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Job Purchase"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True
    - Unresolved incoming values: ItemLedgEntry."Job Purchase"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking"
- Source: AllObjects.txt:2756668
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True -> IF (ItemLedgEntry."Job Purchase") = True -> CASE 
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True -> IF (ItemLedgEntry."Job Purchase") = True -> CASE 
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 3: CASE  -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True -> IF (ItemLedgEntry."Job Purchase") = True -> CASE 
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Lot Specific Tracking"
- Source: AllObjects.txt:2756670
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True -> IF (ItemLedgEntry."Job Purchase") = True -> CASE  -> IF (ItemTrackingCode."SN Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = True -> IF (ItemLedgEntry."Job Purchase") = True -> CASE  -> IF (ItemTrackingCode."SN Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET(ItemLedgEntry."Location Code")
- Source: AllObjects.txt:2756673
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Location Code [Field 8, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Location Code"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Location Code"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Location Code"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use As In-Transit"
- Source: AllObjects.txt:2756674
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Location.GET(ItemLedgEntry."Location Code")) = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - Incoming path 2: CASE  -> CASE  -> IF (Location.GET(ItemLedgEntry."Location Code")) = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - Incoming path 3: CASE  -> CASE  -> IF (Location.GET(ItemLedgEntry."Location Code")) = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::LIFO
- Source: AllObjects.txt:2756679
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::LIFO - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (ItemTrackingCode."Lot Specific Tracking") = True -> CASE  -> IF (Location.GET(ItemLedgEntry."Location Code")) = True -> IF (Location."Use As In-Transit") = True -> CASE  -> CASE 
    - Unresolved incoming values: Item."Costing Method"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry2.FIND(EntryFindMethod)
- Source: AllObjects.txt:2756683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - EntryFindMethod := '+' (source line 2756680)
  - Incoming path 2: CASE  -> CASE 
    - EntryFindMethod := '+' (source line 2756680)
  - Incoming path 3: CASE  -> CASE 
    - EntryFindMethod := '+' (source line 2756680)
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryFindMethod
- Source: AllObjects.txt:2756686
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.NEXT = 0
- Source: AllObjects.txt:2756688
- Table field references:
  - ItemLedgEntry2.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = False -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = False -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = False -> CASE EntryFindMethod IN ('-')
    - Unresolved incoming values: ItemLedgEntry2.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.NEXT(-1) = 0
- Source: AllObjects.txt:2756691
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Reserved Qty. (Base)" <> 0) = False -> IF (NOT CausedByTransfer AND NOT PostponeReservationHandling) = False -> IF (StartApplication) = True -> IF (ItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (FirstApplication) = False -> CASE EntryFindMethod IN ('+')
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >              ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")
- Source: AllObjects.txt:2756699
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry."Entry Type" = ItemLedgEntry."Entry Type"::Transfer
- Source: AllObjects.txt:2756706
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Entry Type"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Entry Type"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Entry Type"
  - 101 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 23 additional IF/CASE nodes omitted for report size.

### Codeunit 22.AutoTrack

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: AllObjects.txt:2758413
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CalcCostPerUnit

IF condition: IsACY
- Source: AllObjects.txt:2758219
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsACY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> 0
- Source: AllObjects.txt:2758224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsACY) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (IsACY) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CalcExpectedCost

IF condition: FINDSET AND "Expected Cost"
- Source: AllObjects.txt:2758351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReminder
- Source: AllObjects.txt:2758352
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET AND "Expected Cost") = True
    - Unresolved incoming values: CalcReminder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2758358
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = True
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvdValueEntry.Adjustment AND                (InvdValueEntry."Entry Type" = InvdValueEntry."Entry Type"::"Direct Cost")
- Source: AllObjects.txt:2758363
- Table field references:
  - InvdValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = False
    - Unresolved incoming values: InvdValueEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2758368
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = False -> IF (InvdValueEntry.Adjustment AND                (InvdValueEntry."Entry Type" = InvdValueEntry."Entry T…) = True
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2758377
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = False -> IF (InvdValueEntry.Adjustment AND                (InvdValueEntry."Entry Type" = InvdValueEntry."Entry T…) = False
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2758387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 2: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = True -> IF (NOT CalledFromAdjustment) = False
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 3: IF (FINDSET AND "Expected Cost") = True -> IF (CalcReminder) = False -> IF (InvdValueEntry.Adjustment AND                (InvdValueEntry."Entry Type" = InvdValueEntry."Entry T…) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: CalledFromAdjustment
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CalcOutboundCostAmt

IF condition: ItemJnlLine."Item Charge No." <> ''
- Source: AllObjects.txt:2757568
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Item Charge No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757570
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Item Charge No." <> '') = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CalcPosShares

IF condition: CalcPurchVar
- Source: AllObjects.txt:2758247
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcPurchVar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2758255
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcPurchVar) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalcPurchVar) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CalcPurchCorrShares

IF condition: OldValueEntry.FINDSET
- Source: AllObjects.txt:2758282
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldValueEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CostAmt <> 0) OR (CostAmtACY <> 0)
- Source: AllObjects.txt:2758289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldValueEntry.FINDSET) = True
    - CostAmtACY := CostAmtACY + OldValueEntry."Cost Amount (Actual) (ACY)" (source line 2758286)
      - Depends on CostAmtACY assigned CostAmtACY + OldValueEntry."Cost Amount (Actual) (ACY)" at line 2758286
      - Upstream OldValueEntry."Cost Amount (Actual) (ACY)" has no tracked assignment on this path
    - Unresolved incoming values: CostAmt
  - Incoming path 2: IF (OldValueEntry.FINDSET) = False
    - CostAmtACY := CostAmtACY + OldValueEntry."Cost Amount (Actual) (ACY)" (source line 2758286)
      - Depends on CostAmtACY assigned CostAmtACY + OldValueEntry."Cost Amount (Actual) (ACY)" at line 2758286
      - Upstream OldValueEntry."Cost Amount (Actual) (ACY)" has no tracked assignment on this path
    - Unresolved incoming values: CostAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: AllObjects.txt:2758297
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldValueEntry.FINDSET) = True -> IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (OldValueEntry.FINDSET) = False -> IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) = True
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: AllObjects.txt:2758305
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldValueEntry.FINDSET) = True -> IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) = False
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (OldValueEntry.FINDSET) = False -> IF ((CostAmt <> 0) OR (CostAmtACY <> 0)) = False
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CalcRevExpCostToBalance

IF condition: GlobalItemLedgEntry.Quantity <> GlobalItemLedgEntry."Invoiced Quantity"
- Source: AllObjects.txt:2759293
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity, GlobalItemLedgEntry."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2759297
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.Quantity <> GlobalItemLedgEntry."Invoiced Quantity") = True
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2759307
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.Quantity <> GlobalItemLedgEntry."Invoiced Quantity") = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckApplFromInProduction

IF condition: AppliesFRomEntryNo = 0
- Source: AllObjects.txt:2759397
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppliesFRomEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry)
- Source: AllObjects.txt:2759403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AppliesFRomEntryNo = 0) = True
    - Unresolved incoming values: OldItemLedgerEntry, GlobalItemLedgEntry
  - Incoming path 2: IF (AppliesFRomEntryNo = 0) = False
    - Unresolved incoming values: OldItemLedgerEntry, GlobalItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplnEntry.CheckIsCyclicalLoop(GlobalItemLedgerEntry,OldItemLedgerEntry)
- Source: AllObjects.txt:2759411
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AppliesFRomEntryNo = 0) = True -> IF (NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry)) = True
    - Unresolved incoming values: GlobalItemLedgerEntry, OldItemLedgerEntry
  - Incoming path 2: IF (AppliesFRomEntryNo = 0) = False -> IF (NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry)) = True
    - Unresolved incoming values: GlobalItemLedgerEntry, OldItemLedgerEntry
  - Incoming path 3: IF (AppliesFRomEntryNo = 0) = True -> IF (NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry)) = False
    - Unresolved incoming values: GlobalItemLedgerEntry, OldItemLedgerEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckApplication

IF condition: ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <          ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")
- Source: AllObjects.txt:2759387
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", OldItemLedgEntry."Reserved Quantity", ItemLedgEntry."Remaining Quantity", ItemLedgEntry."Reserved Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckExpirationDate

IF condition: NOT (EntriesExist OR ExpirationDateChecked)
- Source: AllObjects.txt:2758677
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntriesExist, ExpirationDateChecked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer
- Source: AllObjects.txt:2758681
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Expiration Date" = 0D
- Source: AllObjects.txt:2758682
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Expiration Date [Field 41, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: TempTrackingSpecification."Expiration Date"
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: TempTrackingSpecification."Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * ItemJnlLine2.Quantity > 0
- Source: AllObjects.txt:2758686
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)
- Source: AllObjects.txt:2758687
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Man. Expir. Date Entry Reqd."
- Source: AllObjects.txt:2758688
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Man. Expir. Date Entry Reqd. [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd."
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd."
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.Correction
- Source: AllObjects.txt:2758689
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True
    - Unresolved incoming values: TempTrackingSpecification.Correction
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True
    - Unresolved incoming values: TempTrackingSpecification.Correction
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True
    - Unresolved incoming values: TempTrackingSpecification.Correction
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcExpirationDate <> 0D
- Source: AllObjects.txt:2758692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True
    - Unresolved incoming values: CalcExpirationDate
  - Incoming path 2: IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True
    - Unresolved incoming values: CalcExpirationDate
  - Incoming path 3: IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True
    - Unresolved incoming values: CalcExpirationDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExistingExpirationDate <> 0D
- Source: AllObjects.txt:2758693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True
    - Unresolved incoming values: ExistingExpirationDate
  - Incoming path 2: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True
    - ExistingExpirationDate := ItemTrackingMgt.ExistingExpirationDate(           TempTrackingSpecification."Item No.",           TempTrackingSpecification."Variant Code",           TempTrackingSpecification."Lot No.",           TempTrackingSpecification."Serial No.",   … (source line 2758668)
      - Upstream TempTrackingSpecification."Item No." has no tracked assignment on this path
      - Upstream TempTrackingSpecification."Variant Code" has no tracked assignment on this path
  - Incoming path 3: IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True
    - Unresolved incoming values: ExistingExpirationDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer
- Source: AllObjects.txt:2758696
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True -> IF (ExistingExpirationDate <> 0D) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 2: IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True -> IF (ExistingExpirationDate <> 0D) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 3: IF (SignFactor * ItemJnlLine2.Quantity > 0) = True -> IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True -> IF (ExistingExpirationDate <> 0D) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."New Expiration Date" = 0D
- Source: AllObjects.txt:2758697
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Expiration Date [Field 6505, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True -> IF (ExistingExpirationDate <> 0D) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: TempTrackingSpecification."New Expiration Date"
  - Incoming path 2: IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True -> IF (ExistingExpirationDate <> 0D) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: TempTrackingSpecification."New Expiration Date"
  - Incoming path 3: IF (NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer)) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd.") = True -> IF (NOT TempTrackingSpecification.Correction) = True -> IF (CalcExpirationDate <> 0D) = True -> IF (ExistingExpirationDate <> 0D) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: TempTrackingSpecification."New Expiration Date"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Expiration Date" = 0D
- Source: AllObjects.txt:2758700
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Expiration Date [Field 41, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification."Expiration Date"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification."Expiration Date"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification."Expiration Date"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: AllObjects.txt:2758703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE 
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: CASE  -> CASE  -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE 
    - Unresolved incoming values: EntriesExist
  - Incoming path 3: CASE  -> CASE  -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE 
    - Unresolved incoming values: EntriesExist
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer
- Source: AllObjects.txt:2758706
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False
    - Unresolved incoming values: ItemJnlLine2."Entry Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."Order No." <> '')
- Source: AllObjects.txt:2758715
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Order Type [Field 90, Option]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
- Option member: Order Type::Transfer - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True
    - Unresolved incoming values: ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."New Expiration Date" = 0D
- Source: AllObjects.txt:2758718
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Expiration Date [Field 6505, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True
    - Unresolved incoming values: TempTrackingSpecification."New Expiration Date"
  - Incoming path 2: IF (NOT (EntriesExist OR ExpirationDateChecked)) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True
    - Unresolved incoming values: TempTrackingSpecification."New Expiration Date"
  - Incoming path 3: IF (NOT (EntriesExist OR ExpirationDateChecked)) = True -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True
    - Unresolved incoming values: TempTrackingSpecification."New Expiration Date"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> ItemJnlLine2."Order Type"::Transfer) OR               (ItemJnlLine2."Order No." = ''))
- Source: AllObjects.txt:2758721
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Order Type [Field 90, Option]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
- Option member: Order Type::Transfer - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True
    - Unresolved incoming values: TempTrackingSpecification."New Lot No.", ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - Incoming path 2: IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True
    - Unresolved incoming values: TempTrackingSpecification."New Lot No.", ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - Incoming path 3: IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True
    - Unresolved incoming values: TempTrackingSpecification."New Lot No.", ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."New Serial No." <> ''
- Source: AllObjects.txt:2758725
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Serial No. [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True -> IF ((TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> Ite…) = True
    - Unresolved incoming values: TempTrackingSpecification."New Serial No."
  - Incoming path 2: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True -> IF ((TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> Ite…) = True
    - Unresolved incoming values: TempTrackingSpecification."New Serial No."
  - Incoming path 3: IF (TempTrackingSpecification."Expiration Date" = 0D) = False -> IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True -> IF ((TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> Ite…) = True
    - Unresolved incoming values: TempTrackingSpecification."New Serial No."
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SumOfEntries > 0) AND                ((SumOfEntries <> SumLot) OR (TempTrackingSpecification."New Lot No." <> TempTrackingSpecification."Lot No."))
- Source: AllObjects.txt:2758729
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True -> IF ((TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> Ite…) = True -> IF (TempTrackingSpecification."New Serial No." <> '') = True
    - SumLot := SignFactor * ItemTrackingMgt.SumNewLotOnTrackingSpec(TempTrackingSpecification) (source line 2758726)
      - Upstream SignFactor has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
    - Unresolved incoming values: SumOfEntries, TempTrackingSpecification."New Lot No.", TempTrackingSpecification."Lot No."
  - Incoming path 2: IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True -> IF ((TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> Ite…) = True -> IF (TempTrackingSpecification."New Serial No." <> '') = True
    - SumLot := SignFactor * ItemTrackingMgt.SumNewLotOnTrackingSpec(TempTrackingSpecification) (source line 2758726)
      - Upstream SignFactor has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
    - Unresolved incoming values: SumOfEntries, TempTrackingSpecification."New Lot No.", TempTrackingSpecification."Lot No."
  - Incoming path 3: IF (SignFactor * ItemJnlLine2.Quantity > 0) = False -> IF (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) = True -> IF ((ItemJnlLine2."Order Type" = ItemJnlLine2."Order Type"::Transfer) AND              (ItemJnlLine2."O…) = True -> IF (TempTrackingSpecification."New Expiration Date" = 0D) = True -> IF ((TempTrackingSpecification."New Lot No." <> '') AND              ((ItemJnlLine2."Order Type" <> Ite…) = True -> IF (TempTrackingSpecification."New Serial No." <> '') = True
    - SumLot := SignFactor * ItemTrackingMgt.SumNewLotOnTrackingSpec(TempTrackingSpecification) (source line 2758726)
      - Upstream SignFactor has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
    - Unresolved incoming values: SumOfEntries, TempTrackingSpecification."New Lot No.", TempTrackingSpecification."Lot No."
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          ((ItemJnlLine2."Order Type" <> ItemJnlLine2."Order Type"::Transfer) OR           (ItemJnlLine2."Order No." = ''))
- Source: AllObjects.txt:2758738
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Order Type [Field 90, Option]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Order Type::Transfer - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE  -> IF (EntriesExist) = True -> CASE  -> CASE 
    - Unresolved incoming values: ItemJnlLine2."Entry Type", ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - Incoming path 2: CASE  -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE  -> IF (EntriesExist) = True -> CASE  -> CASE 
    - Unresolved incoming values: ItemJnlLine2."Entry Type", ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - Incoming path 3: CASE  -> IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE  -> IF (EntriesExist) = True -> CASE  -> CASE 
    - Unresolved incoming values: ItemJnlLine2."Entry Type", ItemJnlLine2."Order Type", ItemJnlLine2."Order No."
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Man. Expir. Date Entry Reqd."
- Source: AllObjects.txt:2758742
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Man. Expir. Date Entry Reqd. [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE  -> IF (EntriesExist) = True -> CASE  -> CASE  -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          ((ItemJnlLine2."Orde…) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd."
  - Incoming path 2: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE  -> IF (EntriesExist) = True -> CASE  -> CASE  -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          ((ItemJnlLine2."Orde…) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd."
  - Incoming path 3: IF (TempTrackingSpecification."Expiration Date" = 0D) = True -> CASE  -> IF (EntriesExist) = True -> CASE  -> CASE  -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          ((ItemJnlLine2."Orde…) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd."
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckItemTracking

IF condition: SNRequired AND (ItemJnlLine."Serial No." = '')
- Source: AllObjects.txt:2758992
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Serial No. [Field 6500, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNRequired, ItemJnlLine."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotRequired AND (ItemJnlLine."Lot No." = '')
- Source: AllObjects.txt:2758994
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True
    - Unresolved incoming values: LotRequired, ItemJnlLine."Lot No."
  - Incoming path 2: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = False
    - Unresolved incoming values: LotRequired, ItemJnlLine."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer
- Source: AllObjects.txt:2758996
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = True
    - Unresolved incoming values: ItemJnlLine."Entry Type"
  - Incoming path 2: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = False -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = True
    - Unresolved incoming values: ItemJnlLine."Entry Type"
  - Incoming path 3: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = False
    - Unresolved incoming values: ItemJnlLine."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: AllObjects.txt:2758997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = True -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = False -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = True -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = False -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) = True
    - Unresolved incoming values: SNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotRequired
- Source: AllObjects.txt:2758999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = True -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) = True -> IF (SNRequired) = True
    - Unresolved incoming values: LotRequired
  - Incoming path 2: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = False -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = True -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) = True -> IF (SNRequired) = True
    - Unresolved incoming values: LotRequired
  - Incoming path 3: IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True -> IF (LotRequired AND (ItemJnlLine."Lot No." = '')) = False -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) = True -> IF (SNRequired) = True
    - Unresolved incoming values: LotRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckItemTrackingInfo

IF condition: SNInfoRequired
- Source: AllObjects.txt:2759009
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNInfoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."New Serial No." <> ''
- Source: AllObjects.txt:2759013
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).New Serial No. [Field 80, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = True
    - Unresolved incoming values: TrackingSpecification."New Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."Serial No.")
- Source: AllObjects.txt:2759019
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Variant Code [Field 5402, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = False
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."New Serial No." <> ''
- Source: AllObjects.txt:2759023
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).New Serial No. [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True
    - Unresolved incoming values: TrackingSpecification."New Serial No."
  - Incoming path 2: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = False
    - Unresolved incoming values: TrackingSpecification."New Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."New Serial No.")
- Source: AllObjects.txt:2759024
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Variant Code [Field 5402, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).New Serial No. [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True -> IF (TrackingSpecification."New Serial No." <> '') = True
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."New Serial No."
  - Incoming path 2: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = False -> IF (TrackingSpecification."New Serial No." <> '') = True
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."New Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotInfoRequired
- Source: AllObjects.txt:2759031
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = True
    - Unresolved incoming values: LotInfoRequired
  - Incoming path 2: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = False
    - Unresolved incoming values: LotInfoRequired
  - Incoming path 3: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (SerialNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecif…) = True
    - Unresolved incoming values: LotInfoRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."New Lot No." <> ''
- Source: AllObjects.txt:2759035
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (LotInfoRequired) = True
    - Unresolved incoming values: TrackingSpecification."New Lot No."
  - Incoming path 2: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = False -> IF (LotInfoRequired) = True
    - Unresolved incoming values: TrackingSpecification."New Lot No."
  - Incoming path 3: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (SerialNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecif…) = True -> IF (LotInfoRequired) = True
    - Unresolved incoming values: TrackingSpecification."New Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."Lot No.")
- Source: AllObjects.txt:2759041
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Variant Code [Field 5402, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (LotInfoRequired) = False
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."Lot No."
  - Incoming path 2: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = False -> IF (LotInfoRequired) = False
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."Lot No."
  - Incoming path 3: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (SerialNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecif…) = True -> IF (LotInfoRequired) = False
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."New Lot No." <> ''
- Source: AllObjects.txt:2759045
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (LotInfoRequired) = False -> IF (LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificati…) = True
    - Unresolved incoming values: TrackingSpecification."New Lot No."
  - Incoming path 2: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = False -> IF (LotInfoRequired) = False -> IF (LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificati…) = True
    - Unresolved incoming values: TrackingSpecification."New Lot No."
  - Incoming path 3: IF (SNInfoRequired) = False -> IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (SerialNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecif…) = True -> IF (LotInfoRequired) = False -> IF (LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificati…) = True
    - Unresolved incoming values: TrackingSpecification."New Lot No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecification."New Lot No.")
- Source: AllObjects.txt:2759046
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Variant Code [Field 5402, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (LotInfoRequired) = False -> IF (LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificati…) = True -> IF (TrackingSpecification."New Lot No." <> '') = True
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."New Lot No."
  - Incoming path 2: IF (SNInfoRequired) = True -> IF (TrackingSpecification."New Serial No." <> '') = False -> IF (LotInfoRequired) = False -> IF (LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificati…) = True -> IF (TrackingSpecification."New Lot No." <> '') = True
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."New Lot No."
  - Incoming path 3: IF (SerialNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecific…) = True -> IF (TrackingSpecification."New Serial No." <> '') = True -> IF (SerialNoInfo.GET(                ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecif…) = True -> IF (LotInfoRequired) = False -> IF (LotNoInfo.GET(              ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificati…) = True -> IF (TrackingSpecification."New Lot No." <> '') = True
    - Unresolved incoming values: ItemJnlLine2."Item No.", ItemJnlLine2."Variant Code", TrackingSpecification."New Lot No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckItemTrackingOfComp

IF condition: SNRequired
- Source: AllObjects.txt:2759625
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotRequired
- Source: AllObjects.txt:2759627
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True
    - Unresolved incoming values: LotRequired
  - Incoming path 2: IF (SNRequired) = False
    - Unresolved incoming values: LotRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CheckRemainingQty

IF condition: Rec_OLE.FINDSET
- Source: AllObjects.txt:2759992
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_OLE.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.Code

IF condition: "Document Date" = 0D
- Source: AllObjects.txt:2755225
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryNo = 0
- Source: AllObjects.txt:2755228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True
    - Unresolved incoming values: ItemLedgEntryNo
  - Incoming path 2: IF ("Document Date" = 0D) = False
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.FINDLAST
- Source: AllObjects.txt:2755230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.FINDLAST
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)
- Source: AllObjects.txt:2755244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])
- Source: AllObjects.txt:2755252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Transfer Receipt"
- Source: AllObjects.txt:2755254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryNo = 0
- Source: AllObjects.txt:2755264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalValueEntry.FINDLAST
- Source: AllObjects.txt:2755266
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - Incoming path 3: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2755270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 2: IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 3: IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND            NOT DisableItemTracking AND NOT Adjustment AND            NOT Subcontracting AND NOT IsAssembly…
- Source: AllObjects.txt:2755273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 3: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Correction
- Source: AllObjects.txt:2755280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - Incoming path 2: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - Incoming path 3: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembly Consumption","Entry Type"::"Assembly Output"]) AND            NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND            NO…
- Source: AllObjects.txt:2755283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 2: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 3: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: AllObjects.txt:2755288
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAssemblyOutputLine
- Source: AllObjects.txt:2755295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - Incoming path 2: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - Incoming path 3: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2755301
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2755306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - Incoming path 2: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - Incoming path 3: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Cap. Unit of Measure" = 0
- Source: AllObjects.txt:2755308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE  -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE  -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyResourceConsumpLine)
- Source: AllObjects.txt:2755319
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2755341
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: AllObjects.txt:2755358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyR…) = True -> CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyR…) = True -> CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CollectItemEntryRelation

IF condition: TempItemEntryRelation.FINDSET
- Source: AllObjects.txt:2758648
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CollectTrackingSpecification

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2758611
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CollectValueEntryRelation

IF condition: TempValueEntryRelation.FINDSET
- Source: AllObjects.txt:2758629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempValueEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CopyCommentLines

IF condition: InvtCommentLine.FIND('-')
- Source: AllObjects.txt:2760007
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CorrectOutputValuationDate

IF condition: NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output])
- Source: AllObjects.txt:2759660
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgerEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")
- Source: AllObjects.txt:2759663
- Table field references:
  - ProductionOrder -> Table 5405 (Production Order).Status [Field 1, Option]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True
    - Unresolved incoming values: ProductionOrder.Status, ItemLedgerEntry."Order No."
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False
    - Unresolved incoming values: ProductionOrder.Status, ItemLedgerEntry."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")
- Source: AllObjects.txt:2759666
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - Incoming path 3: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = False
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: AllObjects.txt:2759675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = False -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CostAdjust

IF condition: InvtSetup."Automatic Cost Adjustment" <>          InvtSetup."Automatic Cost Adjustment"::Never
- Source: AllObjects.txt:2759473
- Table field references:
  - InvtSetup -> Table 313 (Inventory Setup).Automatic Cost Adjustment [Field 30, Option]
- Option member: Automatic Cost Adjustment::Never - resolved; allowed values: Never, Day, Week, Month, Quarter, Year, Always
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtSetup."Automatic Cost Adjustment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Opendate <> 0D
- Source: AllObjects.txt:2759476
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtSetup."Automatic Cost Adjustment" <>          InvtSetup."Automatic Cost Adjustment"::Never) = True
    - Unresolved incoming values: Opendate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CostApply

IF condition: ItemLedgEntry.Quantity > 0
- Source: AllObjects.txt:2756476
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry)
- Source: AllObjects.txt:2756484
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.Quantity > 0) = True
    - ApplyWithItemLedgEntry := ItemLedgEntry2 (source line 2756478)
      - Upstream ItemLedgEntry2 has no tracked assignment on this path
    - GlobalItemLedgEntry := ItemLedgEntry (source line 2756477)
      - Upstream ItemLedgEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemLedgEntry.Quantity > 0) = False
    - ApplyWithItemLedgEntry := ItemLedgEntry (source line 2756482)
      - Upstream ItemLedgEntry has no tracked assignment on this path
    - GlobalItemLedgEntry := ItemLedgEntry2 (source line 2756481)
      - Upstream ItemLedgEntry2 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.EnsureValueEntryLoaded

IF condition: ValueEntry.FIND('-')
- Source: AllObjects.txt:2756810
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.FlushOperation

IF condition: ItemJnlLine."Operation No." = ''
- Source: AllObjects.txt:2756119
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Operation No. [Field 5838, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Operation No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSplitItemJnlLine.FINDSET
- Source: AllObjects.txt:2756126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Operation No." = '') = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDSET
  - Incoming path 2: IF (ItemJnlLine."Operation No." = '') = False
    - Unresolved incoming values: TempSplitItemJnlLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRtngLine."Routing Link Code" <> ''
- Source: AllObjects.txt:2756143
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).Routing Link Code [Field 34, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Operation No." = '') = True -> IF (TempSplitItemJnlLine.FINDSET) = True
    - Unresolved incoming values: ProdOrderRtngLine."Routing Link Code"
  - Incoming path 2: IF (ItemJnlLine."Operation No." = '') = False -> IF (TempSplitItemJnlLine.FINDSET) = True
    - Unresolved incoming values: ProdOrderRtngLine."Routing Link Code"
  - Incoming path 3: IF (ItemJnlLine."Operation No." = '') = True -> IF (TempSplitItemJnlLine.FINDSET) = False
    - Unresolved incoming values: ProdOrderRtngLine."Routing Link Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2756151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Operation No." = '') = True -> IF (TempSplitItemJnlLine.FINDSET) = True -> IF (ProdOrderRtngLine."Routing Link Code" <> '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ItemJnlLine."Operation No." = '') = False -> IF (TempSplitItemJnlLine.FINDSET) = True -> IF (ProdOrderRtngLine."Routing Link Code" <> '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (ItemJnlLine."Operation No." = '') = True -> IF (TempSplitItemJnlLine.FINDSET) = False -> IF (ProdOrderRtngLine."Routing Link Code" <> '') = True
    - Unresolved incoming values: FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTempSplitItemJnlLine.FINDSET
- Source: AllObjects.txt:2756166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Operation No." = '') = True -> IF (TempSplitItemJnlLine.FINDSET) = True -> IF (ProdOrderRtngLine."Routing Link Code" <> '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: OldTempSplitItemJnlLine.FINDSET
  - Incoming path 2: IF (ItemJnlLine."Operation No." = '') = False -> IF (TempSplitItemJnlLine.FINDSET) = True -> IF (ProdOrderRtngLine."Routing Link Code" <> '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: OldTempSplitItemJnlLine.FINDSET
  - Incoming path 3: IF (ItemJnlLine."Operation No." = '') = True -> IF (TempSplitItemJnlLine.FINDSET) = False -> IF (ProdOrderRtngLine."Routing Link Code" <> '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: OldTempSplitItemJnlLine.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetAppliedFromValues

IF condition: NOT FINDLAST
- Source: AllObjects.txt:2758144
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Valuation Date" > ValueEntry."Posting Date"
- Source: AllObjects.txt:2758149
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Posting Date [Field 3, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDLAST) = True
    - Unresolved incoming values: ValueEntry."Posting Date"
  - Incoming path 2: IF (NOT FINDLAST) = False
    - Unresolved incoming values: ValueEntry."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetGLSetup

IF condition: NOT GLSetupRead
- Source: AllObjects.txt:2758748
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2758750
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetInvtSetup

IF condition: NOT InvtSetupRead
- Source: AllObjects.txt:2758768
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetLastDirectCostValEntry

IF condition: ItemLedgEntryNo = DirCostValueEntry."Item Ledger Entry No."
- Source: AllObjects.txt:2758316
- Table field references:
  - DirCostValueEntry -> Table 5802 (Value Entry).Item Ledger Entry No. [Field 11, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntryNo, DirCostValueEntry."Item Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: AllObjects.txt:2758325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = DirCostValueEntry."Item Ledger Entry No.") = True
    - Found := DirCostValueEntry.FINDLAST (source line 2758323)
      - Upstream DirCostValueEntry.FINDLAST has no tracked assignment on this path
  - Incoming path 2: IF (ItemLedgEntryNo = DirCostValueEntry."Item Ledger Entry No.") = False
    - Found := DirCostValueEntry.FINDLAST (source line 2758323)
      - Upstream DirCostValueEntry.FINDLAST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2758983
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2758986
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetMaxAppliedValuationdate

IF condition: FINDSET
- Source: AllObjects.txt:2759535
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetMaxValuationDate

IF condition: NOT ValueEntry.FINDLAST
- Source: AllObjects.txt:2757993
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetMfgSetup

IF condition: NOT MfgSetupRead
- Source: AllObjects.txt:2758761
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MfgSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetOutputComplInvcdDate

IF condition: OutbndItemLedgEntry.GET("Outbound Item Entry No.")
- Source: AllObjects.txt:2757291
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutbndItemLedgEntry."Completely Invoiced"
- Source: AllObjects.txt:2757292
- Table field references:
  - OutbndItemLedgEntry -> Table 32 (Item Ledger Entry).Completely Invoiced [Field 5800, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry.GET("Outbound Item Entry No.")) = True
    - Unresolved incoming values: OutbndItemLedgEntry."Completely Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetSourceNo

IF condition: ItemJnlLine."Invoice-to Source No." <> ''
- Source: AllObjects.txt:2759709
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Invoice-to Source No. [Field 5820, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Invoice-to Source No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.GetValuationDate

IF condition: NOT OldValueEntry.FINDLAST
- Source: AllObjects.txt:2758008
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldValueEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:2758012
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldValueEntry.FINDLAST) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (NOT OldValueEntry.FINDLAST) = False
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ValueEntry."Posting Date" < OldValueEntry."Valuation Date") OR              (ItemJnlLine."Applies-to Entry" <> 0)
- Source: AllObjects.txt:2758013
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Posting Date [Field 3, Date]
  - OldValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
  - ItemJnlLine -> Table 83 (Item Journal Line).Applies-to Entry [Field 29, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldValueEntry.FINDLAST) = True -> IF (Positive) = True
    - Unresolved incoming values: ValueEntry."Posting Date", OldValueEntry."Valuation Date", ItemJnlLine."Applies-to Entry"
  - Incoming path 2: IF (NOT OldValueEntry.FINDLAST) = False -> IF (Positive) = True
    - Unresolved incoming values: ValueEntry."Posting Date", OldValueEntry."Valuation Date", ItemJnlLine."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldValueEntry."Valuation Date" < ValueEntry."Valuation Date"
- Source: AllObjects.txt:2758029
- Table field references:
  - OldValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
  - ValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldValueEntry.FINDLAST) = True -> IF (Positive) = False
    - Unresolved incoming values: OldValueEntry."Valuation Date", ValueEntry."Valuation Date"
  - Incoming path 2: IF (NOT OldValueEntry.FINDLAST) = False -> IF (Positive) = False
    - Unresolved incoming values: OldValueEntry."Valuation Date", ValueEntry."Valuation Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InitCorrItemLedgEntry

IF condition: ItemLedgEntryNo = 0
- Source: AllObjects.txt:2758863
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewItemLedgEntry.Quantity > 0
- Source: AllObjects.txt:2758872
- Table field references:
  - NewItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True
    - NewItemLedgEntry.Quantity := -OldItemLedgEntry.Quantity (source line 2758870)
      - Upstream OldItemLedgEntry.Quantity has no tracked assignment on this path
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = False
    - NewItemLedgEntry.Quantity := -OldItemLedgEntry.Quantity (source line 2758870)
      - Upstream OldItemLedgEntry.Quantity has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldItemLedgEntry.Positive
- Source: AllObjects.txt:2758883
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True -> IF (NewItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: OldItemLedgEntry.Positive
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = False -> IF (NewItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: OldItemLedgEntry.Positive
  - Incoming path 3: IF (ItemLedgEntryNo = 0) = True -> IF (NewItemLedgEntry.Quantity > 0) = False
    - Unresolved incoming values: OldItemLedgEntry.Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewItemLedgEntry."Item Tracking" <> NewItemLedgEntry."Item Tracking"::None
- Source: AllObjects.txt:2758889
- Table field references:
  - NewItemLedgEntry -> Table 32 (Item Ledger Entry).Item Tracking [Field 6510, Option]
- Option member: Item Tracking::None - resolved; allowed values: None, Lot No., Lot and Serial No., Serial No.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True -> IF (NewItemLedgEntry.Quantity > 0) = True -> IF (OldItemLedgEntry.Positive) = True
    - Unresolved incoming values: NewItemLedgEntry."Item Tracking"
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = False -> IF (NewItemLedgEntry.Quantity > 0) = True -> IF (OldItemLedgEntry.Positive) = True
    - Unresolved incoming values: NewItemLedgEntry."Item Tracking"
  - Incoming path 3: IF (ItemLedgEntryNo = 0) = True -> IF (NewItemLedgEntry.Quantity > 0) = False -> IF (OldItemLedgEntry.Positive) = True
    - Unresolved incoming values: NewItemLedgEntry."Item Tracking"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InitItemLedgEntry

IF condition: ItemJnlLineOrigin."Applies-to Entry" <> 0
- Source: AllObjects.txt:2756908
- Table field references:
  - ItemJnlLineOrigin -> Table 83 (Item Journal Line).Applies-to Entry [Field 29, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLineOrigin."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")
- Source: AllObjects.txt:2756910
- Table field references:
  - Rec_ILE -> Table 32 (Item Ledger Entry).Lot No. [Field 6501, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')
- Source: AllObjects.txt:2756918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = True
  - Incoming path 2: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = False
  - Incoming path 3: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewLocation.Code <> "New Location Code"
- Source: AllObjects.txt:2756919
- Table field references:
  - NewLocation -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True
    - Unresolved incoming values: NewLocation.Code
  - Incoming path 2: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True
    - Unresolved incoming values: NewLocation.Code
  - Incoming path 3: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True
    - Unresolved incoming values: NewLocation.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.Description = Item.Description
- Source: AllObjects.txt:2756929
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Description [Field 7, Text50]
  - Item -> Table 27 (Item).Description [Field 3, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True
    - ItemLedgEntry.Description := Description (source line 2756904)
      - Upstream Description has no tracked assignment on this path
    - Unresolved incoming values: Item.Description
  - Incoming path 2: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True
    - ItemLedgEntry.Description := Description (source line 2756904)
      - Upstream Description has no tracked assignment on this path
    - Unresolved incoming values: Item.Description
  - Incoming path 3: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True
    - ItemLedgEntry.Description := Description (source line 2756904)
      - Upstream Description has no tracked assignment on this path
    - Unresolved incoming values: Item.Description
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posted Transfer Receipt No." <> ''
- Source: AllObjects.txt:2756958
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True
  - Incoming path 2: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True
  - Incoming path 3: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN            ["Entry Type"::Sale,             "Entry Type"::"Negative Adjmt.",             "Entry Type"::Transfer,             "Entry Type"::Consumption,             "Entry Type"::"Assembly Consumption"]
- Source: AllObjects.txt:2756964
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True -> IF ("Posted Transfer Receipt No." <> '') = True
  - Incoming path 2: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = True -> IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True -> IF ("Posted Transfer Receipt No." <> '') = True
  - Incoming path 3: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True -> IF ("Posted Transfer Receipt No." <> '') = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemLedgEntry.Quantity < 0) AND ("Entry Type" <> "Entry Type"::Transfer)
- Source: AllObjects.txt:2756977
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True -> IF ("Posted Transfer Receipt No." <> '') = True -> IF ("Entry Type" IN            ["Entry Type"::Sale,             "Entry Type"::"Negative Adjmt.",       …) = True
    - ItemLedgEntry.Quantity := -Quantity (source line 2756971)
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 2: IF (("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True -> IF ("Posted Transfer Receipt No." <> '') = True -> IF ("Entry Type" IN            ["Entry Type"::Sale,             "Entry Type"::"Negative Adjmt.",       …) = True
    - ItemLedgEntry.Quantity := -Quantity (source line 2756971)
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 3: IF (ItemJnlLineOrigin."Applies-to Entry" <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '')) = True -> IF (NewLocation.Code <> "New Location Code") = True -> IF (ItemLedgEntry.Description = Item.Description) = True -> IF ("Posted Transfer Receipt No." <> '') = True -> IF ("Entry Type" IN            ["Entry Type"::Sale,             "Entry Type"::"Negative Adjmt.",       …) = True
    - ItemLedgEntry.Quantity := -Quantity (source line 2756971)
      - Upstream Quantity has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InitTransValueEntry

IF condition: AverageTransfer
- Source: AllObjects.txt:2757871
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AverageTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757890
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AverageTransfer) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InitValueEntry

IF condition: "Value Entry Type" = "Value Entry Type"::Variance
- Source: AllObjects.txt:2757308
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Partial Revaluation"
- Source: AllObjects.txt:2757319
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True
  - Incoming path 2: IF ("Value Entry Type" = "Value Entry Type"::Variance) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '')) OR            ("Entry Type" IN ["Entry Type"::Output,"…
- Source: AllObjects.txt:2757322
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Invoiced Quantity", Adjustment
  - Incoming path 2: IF ("Value Entry Type" = "Value Entry Type"::Variance) = False -> IF ("Partial Revaluation") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Invoiced Quantity", Adjustment
  - Incoming path 3: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = False
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Invoiced Quantity", Adjustment
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '') OR Adjustment
- Source: AllObjects.txt:2757330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True
    - Unresolved incoming values: Quantity, Adjustment
  - Incoming path 2: IF ("Value Entry Type" = "Value Entry Type"::Variance) = False -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True
    - Unresolved incoming values: Quantity, Adjustment
  - Incoming path 3: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = False -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True
    - Unresolved incoming values: Quantity, Adjustment
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.Inventoriable AND ("Item Charge No." = '')
- Source: AllObjects.txt:2757335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True
  - Incoming path 2: IF ("Value Entry Type" = "Value Entry Type"::Variance) = False -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True
  - Incoming path 3: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = False -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2757339
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" < DirCostValueEntry."Valuation Date"
- Source: AllObjects.txt:2757345
- Table field references:
  - DirCostValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = False -> IF ("Partial Revaluation") = False -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = False -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = False -> CASE TRUE IN (("Value Entry Type" = "Value Entry Type"::Revaluation))
    - Unresolved incoming values: DirCostValueEntry."Valuation Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Description = Item.Description
- Source: AllObjects.txt:2757355
- Table field references:
  - Item -> Table 27 (Item).Description [Field 3, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True -> IF (ValueEntry.Inventoriable AND ("Item Charge No." = '')) = True -> CASE TRUE IN (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR           (("Value Entry Type" = "Value…
    - Unresolved incoming values: Description, Item.Description
  - Incoming path 2: IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True -> IF (ValueEntry.Inventoriable AND ("Item Charge No." = '')) = True -> CASE TRUE IN (("Value Entry Type" = "Value Entry Type"::Revaluation)) -> IF ("Posting Date" < DirCostValueEntry."Valuation Date") = True
    - Unresolved incoming values: Description, Item.Description
  - Incoming path 3: IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True -> IF (ValueEntry.Inventoriable AND ("Item Charge No." = '')) = True -> CASE TRUE IN (("Value Entry Type" = "Value Entry Type"::Revaluation)) -> IF ("Posting Date" < DirCostValueEntry."Valuation Date") = False
    - Unresolved incoming values: Description, Item.Description
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '')
- Source: AllObjects.txt:2757362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True -> IF (ValueEntry.Inventoriable AND ("Item Charge No." = '')) = True -> CASE 
  - Incoming path 2: IF ("Value Entry Type" = "Value Entry Type"::Variance) = True -> IF ("Partial Revaluation") = True -> IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True -> IF (ValueEntry.Inventoriable AND ("Item Charge No." = '')) = True -> CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2757381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry.Quantity > 0) OR            (ItemLedgEntry."Invoiced Quantity" > 0) OR            ((…) = True -> IF (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR            ("Value Entry Type" <> "Value Entry T…) = True -> IF (ValueEntry.Inventoriable AND ("Item Charge No." = '')) = True -> CASE  -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '')) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Invoiced Quantity" <> 0
- Source: AllObjects.txt:2757385
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE  -> IF ("Job No." <> '') = True -> CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '')
- Source: AllObjects.txt:2757387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Invoiced Quantity" <> 0) = True
  - Incoming path 2: CASE  -> IF ("Job No." <> '') = True -> CASE  -> IF ("Invoiced Quantity" <> 0) = True
  - Incoming path 3: CASE  -> IF ("Invoiced Quantity" <> 0) = True
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Output) OR                (ItemLedgEntry."Invoiced Quantity" = 0)
- Source: AllObjects.txt:2757390
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Invoiced Quantity" <> 0) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '')) = True
    - Unresolved incoming values: ItemLedgEntry."Invoiced Quantity"
  - Incoming path 2: CASE  -> IF ("Job No." <> '') = True -> CASE  -> IF ("Invoiced Quantity" <> 0) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '')) = True
    - Unresolved incoming values: ItemLedgEntry."Invoiced Quantity"
  - Incoming path 3: CASE  -> IF ("Invoiced Quantity" <> 0) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '')) = True
    - Unresolved incoming values: ItemLedgEntry."Invoiced Quantity"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Expected Cost" OR ("Invoice No." = '')
- Source: AllObjects.txt:2757401
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - ValueEntry."Expected Cost" := FALSE (source line 2757394)
  - Incoming path 2: CASE 
    - ValueEntry."Expected Cost" := FALSE (source line 2757394)
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - ValueEntry."Expected Cost" := FALSE (source line 2757394)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN [                                  "Document Type"::"Purchase Receipt","Document Type"::"Purchase Return Shipment",                                  "Document Type"::"Sales Shipment","Document Type"::"Sales Return Receip…
- Source: AllObjects.txt:2757405
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False
  - Incoming path 2: CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Adjustment
- Source: AllObjects.txt:2757414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 3: CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> CASE 
    - Unresolved incoming values: Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Value Entry Type" <> "Value Entry Type"::Rounding
- Source: AllObjects.txt:2757420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> CASE  -> IF (Adjustment) = True -> CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::Revaluation)
- Source: AllObjects.txt:2757421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True
  - Incoming path 2: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True
  - Incoming path 3: CASE  -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> CASE  -> IF (Adjustment) = True -> CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757428
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> CASE  -> IF (Adjustment) = True -> CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [ValueEntry."Item Ledger Entry Type"::Purchase,                                                         ValueEntry."Item Ledger Entry Type"::"Ass…
- Source: AllObjects.txt:2757431
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Type [Field 4, Option]
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Item Ledger Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Assembly Output - unverified; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> CASE 
    - Unresolved incoming values: ValueEntry."Valued Quantity", ValueEntry."Item Ledger Entry Type", ValueEntry."Entry Type", Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: ValueEntry."Valued Quantity", ValueEntry."Item Ledger Entry Type", ValueEntry."Entry Type", Adjustment
  - Incoming path 3: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> CASE 
    - Unresolved incoming values: ValueEntry."Valued Quantity", ValueEntry."Item Ledger Entry Type", ValueEntry."Entry Type", Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: AllObjects.txt:2757437
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = True
    - Unresolved incoming values: Item."Costing Method"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OverheadAmount <> 0) OR                  (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision") <> 0) OR                  CalcUnitCost OR ValueEntry."Expected Cost"
- Source: AllObjects.txt:2757443
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
  - ValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - OverheadAmount := ROUND(               CostCalcMgt.CalcOvhdCost(                 Amount,"Indirect Cost %","Overhead Rate","Invoiced Quantity"),               GLSetup."Amount Rounding Precision") (source line 2757439)
      - Upstream Amount has no tracked assignment on this path
      - Upstream GLSetup."Amount Rounding Precision" has no tracked assignment on this path
    - VarianceAmount := 0 (source line 2757439)
    - Unresolved incoming values: GLSetup."Amount Rounding Precision", CalcUnitCost, ValueEntry."Expected Cost"
  - Incoming path 2: CASE 
    - OverheadAmount := ROUND(               CostCalcMgt.CalcOvhdCost(                 Amount,"Indirect Cost %","Overhead Rate","Invoiced Quantity"),               GLSetup."Amount Rounding Precision") (source line 2757439)
      - Upstream Amount has no tracked assignment on this path
      - Upstream GLSetup."Amount Rounding Precision" has no tracked assignment on this path
    - VarianceAmount := 0 (source line 2757439)
    - Unresolved incoming values: GLSetup."Amount Rounding Precision", CalcUnitCost, ValueEntry."Expected Cost"
  - Incoming path 3: CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> CASE 
    - OverheadAmount := ROUND(               CostCalcMgt.CalcOvhdCost(                 Amount,"Indirect Cost %","Overhead Rate","Invoiced Quantity"),               GLSetup."Amount Rounding Precision") (source line 2757439)
      - Upstream Amount has no tracked assignment on this path
      - Upstream GLSetup."Amount Rounding Precision" has no tracked assignment on this path
    - VarianceAmount := 0 (source line 2757439)
    - Unresolved incoming values: GLSetup."Amount Rounding Precision", CalcUnitCost, ValueEntry."Expected Cost"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757450
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((OverheadAmount <> 0) OR                  (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision"…) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: CASE  -> IF ((OverheadAmount <> 0) OR                  (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision"…) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> CASE  -> IF ((OverheadAmount <> 0) OR                  (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision"…) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Adjustment
- Source: AllObjects.txt:2757455
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = False
    - Unresolved incoming values: Adjustment
  - Incoming path 2: CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = False
    - Unresolved incoming values: Adjustment
  - Incoming path 3: CASE  -> IF ("Value Entry Type" <> "Value Entry Type"::Rounding) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              ("Value Entry Type" <> "Value Entry Type"::R…) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> CASE  -> IF ((ValueEntry."Valued Quantity" > 0) AND                (ValueEntry."Item Ledger Entry Type" IN [Valu…) = False
    - Unresolved incoming values: Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Invoiced Quantity" < 0) AND ("Applies-to Entry" <> 0) AND                ("Entry Type" = "Entry Type"::Purchase) AND ("Item Charge No." = '') AND                (ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost")
- Source: AllObjects.txt:2757462
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ValueEntry."Entry Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ValueEntry."Entry Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ValueEntry."Entry Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment
- Source: AllObjects.txt:2757473
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ValueEntry."Entry Type", Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: ValueEntry."Entry Type", Adjustment
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ValueEntry."Entry Type", Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ValueEntry."Item Ledger Entry Type" IN               [ValueEntry."Item Ledger Entry Type"::Sale,                ValueEntry."Item Ledger Entry Type"::"Negative Adjmt.",                ValueEntry."Item Ledger Entry Type"::Consumption,      …
- Source: AllObjects.txt:2757474
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Type [Field 4, Option]
- Option member: Item Ledger Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry Type"
  - Incoming path 2: CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry Type"
  - Incoming path 3: CASE  -> CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Item Ledger Entry Type" = ValueEntry."Item Ledger Entry Type"::Transfer
- Source: AllObjects.txt:2757484
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Type [Field 4, Option]
- Option member: Item Ledger Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True -> IF ((ValueEntry."Item Ledger Entry Type" IN               [ValueEntry."Item Ledger Entry Type"::Sale,  …) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry Type"
  - Incoming path 2: CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True -> IF ((ValueEntry."Item Ledger Entry Type" IN               [ValueEntry."Item Ledger Entry Type"::Sale,  …) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry Type"
  - Incoming path 3: CASE  -> CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True -> IF ((ValueEntry."Item Ledger Entry Type" IN               [ValueEntry."Item Ledger Entry Type"::Sale,  …) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Value Entry Type" <> "Value Entry Type"::Rounding
- Source: AllObjects.txt:2757489
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF ((ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment) = True -> IF ((ValueEntry."Item Ledger Entry Type" IN               [ValueEntry."Item Ledger Entry Type"::Sale,  …) = True -> IF (ValueEntry."Item Ledger Entry Type" = ValueEntry."Item Ledger Entry Type"::Transfer) = True -> CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Adjustment
- Source: AllObjects.txt:2757494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Inventory Value Zero" OR              (("Entry Type" = "Entry Type"::Transfer) AND               (ValueEntry."Valued Quantity" < 0) AND NOT AverageTransfer) OR              (("Entry Type" = "Entry Type"::Sale) AND               ("Ite…
- Source: AllObjects.txt:2757495
- Table field references:
  - Item -> Table 27 (Item).Inventory Value Zero [Field 5409, Boolean]
  - ValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT Adjustment) = True
    - ValueEntry."Valued Quantity" := -ValueEntry."Valued Quantity" (source line 2757482)
      - Depends on ValueEntry."Valued Quantity" assigned -ValueEntry."Valued Quantity" at line 2757482
    - Unresolved incoming values: Item."Inventory Value Zero", AverageTransfer
  - Incoming path 2: CASE  -> IF (NOT Adjustment) = True
    - ValueEntry."Valued Quantity" := -ValueEntry."Valued Quantity" (source line 2757482)
      - Depends on ValueEntry."Valued Quantity" assigned -ValueEntry."Valued Quantity" at line 2757482
    - Unresolved incoming values: Item."Inventory Value Zero", AverageTransfer
  - Incoming path 3: CASE  -> CASE  -> IF (NOT Adjustment) = True
    - ValueEntry."Valued Quantity" := -ValueEntry."Valued Quantity" (source line 2757482)
      - Depends on ValueEntry."Valued Quantity" assigned -ValueEntry."Valued Quantity" at line 2757482
    - Unresolved incoming values: Item."Inventory Value Zero", AverageTransfer
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2757507
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Adjustment AND ("Value Entry Type" = "Value Entry Type"::"Direct Cost")
- Source: AllObjects.txt:2757522
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE TRUE IN ((NOT ValueEntry."Expected Cost") AND ValueEntry.Inventoriable)
    - Unresolved incoming values: Adjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: AllObjects.txt:2757523
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Adjustment
- Source: AllObjects.txt:2757534
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE TRUE IN (ValueEntry."Expected Cost" AND ValueEntry.Inventoriable)
    - Unresolved incoming values: Adjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: AllObjects.txt:2757535
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Sale
- Source: AllObjects.txt:2757545
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE TRUE IN ((NOT ValueEntry."Expected Cost") AND (NOT ValueEntry.Inventoriable))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.Type = Item.Type::Service
- Source: AllObjects.txt:2757547
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Service - resolved; allowed values: Inventory, Service
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE TRUE IN ((NOT ValueEntry."Expected Cost") AND (NOT ValueEntry.Inventoriable)) -> IF ("Entry Type" = "Entry Type"::Sale) = True
    - Unresolved incoming values: Item.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Purchase
- Source: AllObjects.txt:2757555
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE TRUE IN ((NOT ValueEntry."Expected Cost") AND (NOT ValueEntry.Inventoriable)) -> IF ("Entry Type" = "Entry Type"::Sale) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertApplEntry

IF condition: Item.Type = Item.Type::Service
- Source: AllObjects.txt:2757199
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Service - resolved; allowed values: Inventory, Service
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplnEntryNo = 0
- Source: AllObjects.txt:2757202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemApplnEntryNo
  - Incoming path 2: IF (Item.Type = Item.Type::Service) = False
    - Unresolved incoming values: ItemApplnEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplnEntry.FINDLAST
- Source: AllObjects.txt:2757205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True
    - Unresolved incoming values: ItemApplnEntry.FINDLAST
  - Incoming path 2: IF (Item.Type = Item.Type::Service) = False -> IF (ItemApplnEntryNo = 0) = True
    - Unresolved incoming values: ItemApplnEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplHistoryEntry.FINDLAST
- Source: AllObjects.txt:2757210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True
    - Unresolved incoming values: ItemApplHistoryEntry.FINDLAST
  - Incoming path 2: IF (Item.Type = Item.Type::Service) = False -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True
    - Unresolved incoming values: ItemApplHistoryEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo
- Source: AllObjects.txt:2757211
- Table field references:
  - ItemApplHistoryEntry -> Table 343 (Item Application Entry History).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True
    - ItemApplnEntryNo := ItemApplnEntry."Entry No." (source line 2757206)
      - Upstream ItemApplnEntry."Entry No." has no tracked assignment on this path
    - Unresolved incoming values: ItemApplHistoryEntry."Entry No."
  - Incoming path 2: IF (Item.Type = Item.Type::Service) = False -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True
    - ItemApplnEntryNo := ItemApplnEntry."Entry No." (source line 2757206)
      - Upstream ItemApplnEntry."Entry No." has no tracked assignment on this path
    - Unresolved incoming values: ItemApplHistoryEntry."Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: AllObjects.txt:2757218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Item.Type = Item.Type::Service) = False -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = False
    - Unresolved incoming values: Quantity
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldItemApplnEntry.FINDFIRST
- Source: AllObjects.txt:2757223
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True
    - Unresolved incoming values: OldItemApplnEntry.FINDFIRST
  - Incoming path 2: IF (Item.Type = Item.Type::Service) = False -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True
    - Unresolved incoming values: OldItemApplnEntry.FINDFIRST
  - Incoming path 3: IF (Item.Type = Item.Type::Service) = True -> IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = False -> IF (Quantity < 0) = True
    - Unresolved incoming values: OldItemApplnEntry.FINDFIRST
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemApplnEntryExists
- Source: AllObjects.txt:2757233
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True
    - ItemApplnEntryExists := TRUE (source line 2757229)
  - Incoming path 2: IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True
    - ItemApplnEntryExists := TRUE (source line 2757229)
  - Incoming path 3: IF (ItemApplnEntryNo = 0) = True -> IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = False -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True
    - ItemApplnEntryExists := TRUE (source line 2757229)
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageTransfer
- Source: AllObjects.txt:2757245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True -> IF (NOT ItemApplnEntryExists) = True
    - Unresolved incoming values: AverageTransfer
  - Incoming path 2: IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True -> IF (NOT ItemApplnEntryExists) = True
    - Unresolved incoming values: AverageTransfer
  - Incoming path 3: IF (ItemApplnEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = False -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True -> IF (NOT ItemApplnEntryExists) = True
    - Unresolved incoming values: AverageTransfer
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity > 0) OR (ItemJnlLine."Document Type" = ItemJnlLine."Document Type"::"Transfer Receipt")
- Source: AllObjects.txt:2757246
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Document Type [Field 79, Option]
- Option member: Document Type::Transfer Receipt - resolved; allowed values: [, Sales Shipment, Sales Invoice, Sales Return Receipt, Sales Credit Memo, Purchase Receipt, Purchase Invoice, Purchase Return Shipment, Purchase Credit Memo, Transfer Shipment, Transfer Receipt, Service Shipment, Service Invoice, Service Credit Memo, Posted Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True -> IF (NOT ItemApplnEntryExists) = True -> IF (AverageTransfer) = True
    - Unresolved incoming values: Quantity, ItemJnlLine."Document Type"
  - Incoming path 2: IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = True -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True -> IF (NOT ItemApplnEntryExists) = True -> IF (AverageTransfer) = True
    - Unresolved incoming values: Quantity, ItemJnlLine."Document Type"
  - Incoming path 3: IF (ItemApplHistoryEntry.FINDLAST) = True -> IF (ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo) = False -> IF (Quantity < 0) = True -> IF (OldItemApplnEntry.FINDFIRST) = True -> IF (NOT ItemApplnEntryExists) = True -> IF (AverageTransfer) = True
    - Unresolved incoming values: Quantity, ItemJnlLine."Document Type"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2757249
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Applies-to Entry" <> 0) OR                  (CostToApply AND ItemJnlLine.IsInbound)
- Source: AllObjects.txt:2757260
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Applies-to Entry [Field 29, Integer]
  - ItemJnlLine.IsInbound: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Service) = False -> IF (ItemApplnEntryNo = 0) = False -> IF (Quantity < 0) = False -> IF (NOT ItemApplnEntryExists) = True -> IF (AverageTransfer) = False -> CASE TRUE unmatched
    - Unresolved incoming values: ItemJnlLine."Applies-to Entry", CostToApply, ItemJnlLine.IsInbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertAsmItemEntryRelation

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2759732
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertBalanceExpCostRevEntry

IF condition: GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quantity") = 0
- Source: AllObjects.txt:2759232
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
  - ValueEntry -> Table 5802 (Value Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity, GlobalItemLedgEntry."Invoiced Quantity", ValueEntry."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2759239
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quan…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quan…) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (RevExpCostToBalance <> 0) OR (RevExpCostToBalanceACY <> 0)
- Source: AllObjects.txt:2759242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quan…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: RevExpCostToBalance, RevExpCostToBalanceACY
  - Incoming path 2: IF (GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quan…) = False -> IF (FINDSET) = True
    - Unresolved incoming values: RevExpCostToBalance, RevExpCostToBalanceACY
  - Incoming path 3: IF (GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quan…) = True -> IF (FINDSET) = False
    - Unresolved incoming values: RevExpCostToBalance, RevExpCostToBalanceACY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertCapLedgEntry

IF condition: CapLedgEntry.FINDLAST
- Source: AllObjects.txt:2755829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CapLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit Cost Calculation" = "Unit Cost Calculation"::Time
- Source: AllObjects.txt:2755854
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CapLedgEntry.FINDLAST) = True
  - Incoming path 2: IF (CapLedgEntry.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertCapValueEntry

IF condition: Type = Type::Resource
- Source: AllObjects.txt:2755932
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Expected Cost" OR ("Invoice No." = '')
- Source: AllObjects.txt:2755944
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Resource) = True
    - Unresolved incoming values: ValueEntry."Expected Cost"
  - Incoming path 2: IF (Type = Type::Resource) = False
    - Unresolved incoming values: ValueEntry."Expected Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN              ["Document Type"::"Purchase Receipt","Document Type"::"Purchase Return Shipment",               "Document Type"::"Sales Shipment","Document Type"::"Sales Return Receipt",               "Document Type"::"Serv…
- Source: AllObjects.txt:2755948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False
  - Incoming path 2: IF (Type = Type::Resource) = False -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtPost.BufferInvtPosting(ValueEntry)
- Source: AllObjects.txt:2755968
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True
    - Unresolved incoming values: ValueEntry
  - Incoming path 2: IF (Type = Type::Resource) = False -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True
    - Unresolved incoming values: ValueEntry
  - Incoming path 3: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False -> IF ("Document Type" IN              ["Document Type"::"Purchase Receipt","Document Type"::"Purchase Ret…) = True
    - Unresolved incoming values: ValueEntry
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2755977
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Type = Type::Resource) = False -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 3: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False -> IF ("Document Type" IN              ["Document Type"::"Purchase Receipt","Document Type"::"Purchase Ret…) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Item Shpt. Entry No." <> 0) AND            (ValueEntryType = "Value Entry Type"::"Direct Cost")
- Source: AllObjects.txt:2755982
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF (Item."Item Tracking Code" <> '') = True
  - Incoming path 2: IF (Type = Type::Resource) = False -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF (Item."Item Tracking Code" <> '') = True
  - Incoming path 3: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False -> IF ("Document Type" IN              ["Document Type"::"Purchase Receipt","Document Type"::"Purchase Ret…) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF (Item."Item Tracking Code" <> '') = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: AllObjects.txt:2755986
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (("Item Shpt. Entry No." <> 0) AND            (ValueEntryType = "Value Entry Type"::"Direct Cost")) = True
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: IF (Type = Type::Resource) = False -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (("Item Shpt. Entry No." <> 0) AND            (ValueEntryType = "Value Entry Type"::"Direct Cost")) = True
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: IF (Type = Type::Resource) = True -> IF (ValueEntry."Expected Cost" OR ("Invoice No." = '')) = False -> IF ("Document Type" IN              ["Document Type"::"Purchase Receipt","Document Type"::"Purchase Ret…) = True -> IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (("Item Shpt. Entry No." <> 0) AND            (ValueEntryType = "Value Entry Type"::"Direct Cost")) = True
    - Unresolved incoming values: Subcontracting
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertConsumpEntry

IF condition: ModifyProdOrderComp
- Source: AllObjects.txt:2755701
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ModifyProdOrderComp
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromInvtPutawayPick
- Source: AllObjects.txt:2755702
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyProdOrderComp) = True
    - Unresolved incoming values: CalledFromInvtPutawayPick
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Value Entry Type" <> "Value Entry Type"::Revaluation
- Source: AllObjects.txt:2755707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyProdOrderComp) = True -> IF (NOT CalledFromInvtPutawayPick) = True
  - Incoming path 2: IF (ModifyProdOrderComp) = True -> IF (NOT CalledFromInvtPutawayPick) = False
  - Incoming path 3: IF (ModifyProdOrderComp) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)
- Source: AllObjects.txt:2755709
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyProdOrderComp) = True -> IF (NOT CalledFromInvtPutawayPick) = True -> IF ("Value Entry Type" <> "Value Entry Type"::Revaluation) = True
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - Incoming path 2: IF (ModifyProdOrderComp) = True -> IF (NOT CalledFromInvtPutawayPick) = False -> IF ("Value Entry Type" <> "Value Entry Type"::Revaluation) = True
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - Incoming path 3: IF (ModifyProdOrderComp) = False -> IF ("Value Entry Type" <> "Value Entry Type"::Revaluation) = True
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostWhseJnlLine
- Source: AllObjects.txt:2755718
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyProdOrderComp) = True -> IF (NOT CalledFromInvtPutawayPick) = True -> IF ("Value Entry Type" <> "Value Entry Type"::Revaluation) = True -> IF (Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)) = True
    - PostWhseJnlLine := TRUE (source line 2755712)
  - Incoming path 2: IF (ModifyProdOrderComp) = True -> IF (NOT CalledFromInvtPutawayPick) = False -> IF ("Value Entry Type" <> "Value Entry Type"::Revaluation) = True -> IF (Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)) = True
    - PostWhseJnlLine := TRUE (source line 2755712)
  - Incoming path 3: IF (ModifyProdOrderComp) = False -> IF ("Value Entry Type" <> "Value Entry Type"::Revaluation) = True -> IF (Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)) = True
    - PostWhseJnlLine := TRUE (source line 2755712)
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertCorrValueEntry

IF condition: NOT NewValueEntry."Expected Cost"
- Source: AllObjects.txt:2758920
- Table field references:
  - NewValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - NewValueEntry."Expected Cost" := QtyToInvoice = 0 (source line 2758919)
      - Upstream QtyToInvoice has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToShip = 0
- Source: AllObjects.txt:2758923
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NewValueEntry."Expected Cost") = True
    - Unresolved incoming values: QtyToShip
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewValueEntry.Inventoriable
- Source: AllObjects.txt:2758949
- Table field references:
  - NewValueEntry -> Table 5802 (Value Entry).Inventoriable [Field 103, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NewValueEntry."Expected Cost") = True -> IF (QtyToShip = 0) = True
    - Unresolved incoming values: NewValueEntry.Inventoriable
  - Incoming path 2: IF (NOT NewValueEntry."Expected Cost") = True -> IF (QtyToShip = 0) = False
    - Unresolved incoming values: NewValueEntry.Inventoriable
  - Incoming path 3: IF (NOT NewValueEntry."Expected Cost") = False
    - Unresolved incoming values: NewValueEntry.Inventoriable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertCountryCode

IF condition: ItemLedgEntry."Location Code" = ''
- Source: AllObjects.txt:2759590
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Location Code [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewItemLedgEntry."Location Code" = ''
- Source: AllObjects.txt:2759592
- Table field references:
  - NewItemLedgEntry -> Table 32 (Item Ledger Entry).Location Code [Field 8, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry."Location Code" = '') = True
    - Unresolved incoming values: NewItemLedgEntry."Location Code"
  - Incoming path 2: IF (ItemLedgEntry."Location Code" = '') = False
    - Unresolved incoming values: NewItemLedgEntry."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Use As In-Transit"
- Source: AllObjects.txt:2759597
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry."Location Code" = '') = True -> IF (NewItemLedgEntry."Location Code" = '') = False
    - Unresolved incoming values: Location."Use As In-Transit"
  - Incoming path 2: IF (ItemLedgEntry."Location Code" = '') = False -> IF (NewItemLedgEntry."Location Code" = '') = False
    - Unresolved incoming values: Location."Use As In-Transit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Use As In-Transit"
- Source: AllObjects.txt:2759599
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry."Location Code" = '') = True -> IF (NewItemLedgEntry."Location Code" = '') = False -> IF (NOT Location."Use As In-Transit") = True
    - Unresolved incoming values: Location."Use As In-Transit"
  - Incoming path 2: IF (ItemLedgEntry."Location Code" = '') = False -> IF (NewItemLedgEntry."Location Code" = '') = False -> IF (NOT Location."Use As In-Transit") = True
    - Unresolved incoming values: Location."Use As In-Transit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertItemLedgEntry

IF condition: NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Receipt"]) AND                   ("Job No." <> ''))
- Source: AllObjects.txt:2756987
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking")
- Source: AllObjects.txt:2756990
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking"
- Source: AllObjects.txt:2756995
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.Quantity > 0
- Source: AllObjects.txt:2756996
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - Incoming path 2: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemLedgEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2756997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True
  - Incoming path 2: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")
- Source: AllObjects.txt:2756998
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
  - Incoming path 2: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.FindInInventory("Item No.","Variant Code","Serial No.")
- Source: AllObjects.txt:2757001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
  - Incoming path 2: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ItemLedgEntry.Quantity IN [-1,0,1])
- Source: AllObjects.txt:2757005
- Table field references:
  - ItemLedgEntry.Quantity IN: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True
    - Unresolved incoming values: ItemLedgEntry.Quantity IN
  - Incoming path 2: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True
    - Unresolved incoming values: ItemLedgEntry.Quantity IN
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True
    - Unresolved incoming values: ItemLedgEntry.Quantity IN
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')
- Source: AllObjects.txt:2757009
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = True -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True
  - Incoming path 2: IF ((ItemLedgEntry.Quantity < 0) AND                (ItemTrackingCode."SN Specific Tracking" OR ItemTra…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True
  - Incoming path 3: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = False -> IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True
  - 30 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item.Reserve = Item.Reserve::Always) AND                (ItemLedgEntry.Quantity < 0)
- Source: AllObjects.txt:2757010
- Table field references:
  - Item -> Table 27 (Item).Reserve [Field 100, Option]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Option member: Reserve::Always - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True -> IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) = True
    - Unresolved incoming values: Item.Reserve, ItemLedgEntry.Quantity
  - Incoming path 2: IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True -> IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) = True
    - Unresolved incoming values: Item.Reserve, ItemLedgEntry.Quantity
  - Incoming path 3: IF (ItemTrackingCode."SN Specific Tracking") = True -> IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True -> IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) = True
    - Unresolved incoming values: Item.Reserve, ItemLedgEntry.Quantity
  - 30 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferItem
- Source: AllObjects.txt:2757017
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True -> IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) = True -> IF ((Item.Reserve = Item.Reserve::Always) AND                (ItemLedgEntry.Quantity < 0)) = True
    - Unresolved incoming values: TransferItem
  - Incoming path 2: IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True -> IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) = True -> IF ((Item.Reserve = Item.Reserve::Always) AND                (ItemLedgEntry.Quantity < 0)) = True
    - Unresolved incoming values: TransferItem
  - Incoming path 3: IF (ItemLedgEntry.Quantity > 0) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.")) = True -> IF (NOT (ItemLedgEntry.Quantity IN [-1,0,1])) = True -> IF (("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '')) = True -> IF ((Item.Reserve = Item.Reserve::Always) AND                (ItemLedgEntry.Quantity < 0)) = True
    - Unresolved incoming values: TransferItem
  - 96 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Entry Type" IN ["Entry Type"::Transfer,"Entry Type"::Output]) AND            (ItemLedgEntry.Quantity = ItemLedgEntry."Invoiced Quantity")
- Source: AllObjects.txt:2757027
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Re…) = True -> CASE 
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Invoiced Quantity"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Invoiced Quantity"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Invoiced Quantity"
  - 96 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '') AND            ("Invoiced Quantity" <> 0) AND ("Posting Date" > ItemLedgEntry."Last Invoice Date")
- Source: AllObjects.txt:2757032
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Last Invoice Date [Field 5801, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ItemLedgEntry."Last Invoice Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ItemLedgEntry."Last Invoice Date"
  - Incoming path 3: CASE  -> IF (NOT ("Entry Type" IN ["Entry Type"::Transfer,"Entry Type"::Output]) AND            (ItemLedgEntry.Q…) = True -> CASE 
    - Unresolved incoming values: ItemLedgEntry."Last Invoice Date"
  - 96 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Consumption
- Source: AllObjects.txt:2757037
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '') AND          …) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 96 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2757040
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Consumption) = True -> CASE 
  - 96 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertItemReg

IF condition: ItemReg.FINDLAST
- Source: AllObjects.txt:2757058
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemReg.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg."From Entry No." = 0) AND (ItemLedgEntryNo > 0))
- Source: AllObjects.txt:2757077
- Table field references:
  - ItemReg -> Table 46 (Item Register).From Entry No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemReg.FINDLAST) = True
    - ItemReg."From Entry No." := ItemLedgEntryNo (source line 2757063)
      - Upstream ItemLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntryNo
  - Incoming path 2: IF (ItemReg.FINDLAST) = False
    - ItemReg."From Entry No." := ItemLedgEntryNo (source line 2757063)
      - Upstream ItemLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryNo > ItemReg."To Entry No."
- Source: AllObjects.txt:2757081
- Table field references:
  - ItemReg -> Table 46 (Item Register).To Entry No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True
    - ItemReg."To Entry No." := ItemLedgEntryNo (source line 2757064)
      - Upstream ItemLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntryNo
  - Incoming path 2: IF (ItemReg.FINDLAST) = False -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True
    - ItemReg."To Entry No." := ItemLedgEntryNo (source line 2757064)
      - Upstream ItemLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntryNo
  - Incoming path 3: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = False
    - ItemReg."To Entry No." := ItemLedgEntryNo (source line 2757064)
      - Upstream ItemLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntryNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR              ((ItemReg."From Phys. Inventory Entry No." = 0) AND (PhysInvtEntryNo > 0))
- Source: AllObjects.txt:2757084
- Table field references:
  - ItemReg -> Table 46 (Item Register).From Phys. Inventory Entry No. [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True
    - ItemReg."From Phys. Inventory Entry No." := PhysInvtEntryNo (source line 2757065)
      - Upstream PhysInvtEntryNo has no tracked assignment on this path
    - Unresolved incoming values: PhysInvtEntryNo
  - Incoming path 2: IF (ItemReg.FINDLAST) = False -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True
    - ItemReg."From Phys. Inventory Entry No." := PhysInvtEntryNo (source line 2757065)
      - Upstream PhysInvtEntryNo has no tracked assignment on this path
    - Unresolved incoming values: PhysInvtEntryNo
  - Incoming path 3: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = False -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True
    - ItemReg."From Phys. Inventory Entry No." := PhysInvtEntryNo (source line 2757065)
      - Upstream PhysInvtEntryNo has no tracked assignment on this path
    - Unresolved incoming values: PhysInvtEntryNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No."
- Source: AllObjects.txt:2757088
- Table field references:
  - ItemReg -> Table 46 (Item Register).To Phys. Inventory Entry No. [Field 11, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True
    - ItemReg."To Phys. Inventory Entry No." := PhysInvtEntryNo (source line 2757066)
      - Upstream PhysInvtEntryNo has no tracked assignment on this path
    - Unresolved incoming values: PhysInvtEntryNo
  - Incoming path 2: IF (ItemReg.FINDLAST) = False -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True
    - ItemReg."To Phys. Inventory Entry No." := PhysInvtEntryNo (source line 2757066)
      - Upstream PhysInvtEntryNo has no tracked assignment on this path
    - Unresolved incoming values: PhysInvtEntryNo
  - Incoming path 3: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = False -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True
    - ItemReg."To Phys. Inventory Entry No." := PhysInvtEntryNo (source line 2757066)
      - Upstream PhysInvtEntryNo has no tracked assignment on this path
    - Unresolved incoming values: PhysInvtEntryNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg."From Value Entry No." = 0) AND (ValueEntryNo > 0))
- Source: AllObjects.txt:2757091
- Table field references:
  - ItemReg -> Table 46 (Item Register).From Value Entry No. [Field 5800, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True
    - ItemReg."From Value Entry No." := ValueEntryNo (source line 2757067)
      - Upstream ValueEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 2: IF (ItemReg.FINDLAST) = False -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True
    - ItemReg."From Value Entry No." := ValueEntryNo (source line 2757067)
      - Upstream ValueEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 3: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = False -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True
    - ItemReg."From Value Entry No." := ValueEntryNo (source line 2757067)
      - Upstream ValueEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ValueEntryNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryNo > ItemReg."To Value Entry No."
- Source: AllObjects.txt:2757095
- Table field references:
  - ItemReg -> Table 46 (Item Register).To Value Entry No. [Field 5801, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True -> IF (((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg…) = True
    - ItemReg."To Value Entry No." := ValueEntryNo (source line 2757068)
      - Upstream ValueEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 2: IF (ItemReg.FINDLAST) = False -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True -> IF (((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg…) = True
    - ItemReg."To Value Entry No." := ValueEntryNo (source line 2757068)
      - Upstream ValueEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 3: IF (ItemReg.FINDLAST) = True -> IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = False -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True -> IF (((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg…) = True
    - ItemReg."To Value Entry No." := ValueEntryNo (source line 2757068)
      - Upstream ValueEntryNo has no tracked assignment on this path
    - Unresolved incoming values: ValueEntryNo
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CapLedgEntryNo < ItemReg."From Capacity Entry No.") AND (CapLedgEntryNo <> 0)) OR              ((ItemReg."From Capacity Entry No." = 0) AND (CapLedgEntryNo > 0))
- Source: AllObjects.txt:2757097
- Table field references:
  - ItemReg -> Table 46 (Item Register).From Capacity Entry No. [Field 5831, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True -> IF (((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ValueEntryNo > ItemReg."To Value Entry No.") = True
    - ItemReg."From Capacity Entry No." := CapLedgEntryNo (source line 2757069)
      - Upstream CapLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: CapLedgEntryNo
  - Incoming path 2: IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True -> IF (((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ValueEntryNo > ItemReg."To Value Entry No.") = True
    - ItemReg."From Capacity Entry No." := CapLedgEntryNo (source line 2757069)
      - Upstream CapLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: CapLedgEntryNo
  - Incoming path 3: IF (((ItemLedgEntryNo < ItemReg."From Entry No.") AND (ItemLedgEntryNo <> 0)) OR              ((ItemReg…) = False -> IF (ItemLedgEntryNo > ItemReg."To Entry No.") = True -> IF (((PhysInvtEntryNo < ItemReg."From Phys. Inventory Entry No.") AND (PhysInvtEntryNo <> 0)) OR       …) = True -> IF (PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No.") = True -> IF (((ValueEntryNo < ItemReg."From Value Entry No.") AND (ValueEntryNo <> 0)) OR              ((ItemReg…) = True -> IF (ValueEntryNo > ItemReg."To Value Entry No.") = True
    - ItemReg."From Capacity Entry No." := CapLedgEntryNo (source line 2757069)
      - Upstream CapLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: CapLedgEntryNo
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CapLedgEntryNo > ItemReg."To Capacity Entry No."
- Source: AllObjects.txt:2757101
- Table field references:
  - ItemReg -> Table 46 (Item Register).To Capacity Entry No. [Field 5832, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - ItemReg."To Capacity Entry No." := CapLedgEntryNo (source line 2757070)
      - Upstream CapLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: CapLedgEntryNo
  - Incoming path 2: CASE 
    - ItemReg."To Capacity Entry No." := CapLedgEntryNo (source line 2757070)
      - Upstream CapLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: CapLedgEntryNo
  - Incoming path 3: CASE 
    - ItemReg."To Capacity Entry No." := CapLedgEntryNo (source line 2757070)
      - Upstream CapLedgEntryNo has no tracked assignment on this path
    - Unresolved incoming values: CapLedgEntryNo
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertOHValueEntry

IF condition: Item."Inventory Value Zero"
- Source: AllObjects.txt:2757691
- Table field references:
  - Item -> Table 27 (Item).Inventory Value Zero [Field 5409, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Inventory Value Zero"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757714
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Inventory Value Zero") = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (Item."Inventory Value Zero") = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertOwnership

IF condition: NOT Location.Ownership
- Source: AllObjects.txt:2759917
- Table field references:
  - Location -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ownership.FINDLAST
- Source: AllObjects.txt:2759925
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True
    - Unresolved incoming values: Ownership.FINDLAST
  - Incoming path 2: IF (NOT Location.Ownership) = False
    - Unresolved incoming values: Ownership.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Transfer)
- Source: AllObjects.txt:2759937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = True
  - Incoming path 2: IF (NOT Location.Ownership) = False -> IF (Ownership.FINDLAST) = True
  - Incoming path 3: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."               ,"Entry Type"::Consumption]
- Source: AllObjects.txt:2759939
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True
  - Incoming path 2: IF (NOT Location.Ownership) = False -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True
  - Incoming path 3: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = False -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dec_RemainingQty < "Quantity (Base)"
- Source: AllObjects.txt:2759946
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True -> IF ("Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."   …) = True
    - Dec_RemainingQty := CheckRemainingQty("Item No.",Lokasi,Owner) (source line 2759945)
      - Upstream Lokasi has no tracked assignment on this path
      - Upstream Owner has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location.Ownership) = False -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True -> IF ("Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."   …) = True
    - Dec_RemainingQty := CheckRemainingQty("Item No.",Lokasi,Owner) (source line 2759945)
      - Upstream Lokasi has no tracked assignment on this path
      - Upstream Owner has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = False -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True -> IF ("Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."   …) = True
    - Dec_RemainingQty := CheckRemainingQty("Item No.",Lokasi,Owner) (source line 2759945)
      - Upstream Lokasi has no tracked assignment on this path
      - Upstream Owner has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Transfer Shipment"
- Source: AllObjects.txt:2759956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = False
  - Incoming path 2: IF (NOT Location.Ownership) = False -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = False
  - Incoming path 3: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = False -> IF (("Entry Type" <> "Entry Type"::Transfer)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dec_RemainingQty < "Quantity (Base)"
- Source: AllObjects.txt:2759959
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = False -> IF ("Document Type" = "Document Type"::"Transfer Shipment") = True
    - Dec_RemainingQty := CheckRemainingQty("Item No.",Lokasi,Owner) (source line 2759958)
      - Upstream Lokasi has no tracked assignment on this path
      - Upstream Owner has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location.Ownership) = False -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = False -> IF ("Document Type" = "Document Type"::"Transfer Shipment") = True
    - Dec_RemainingQty := CheckRemainingQty("Item No.",Lokasi,Owner) (source line 2759958)
      - Upstream Lokasi has no tracked assignment on this path
      - Upstream Owner has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = False -> IF (("Entry Type" <> "Entry Type"::Transfer)) = False -> IF ("Document Type" = "Document Type"::"Transfer Shipment") = True
    - Dec_RemainingQty := CheckRemainingQty("Item No.",Lokasi,Owner) (source line 2759958)
      - Upstream Lokasi has no tracked assignment on this path
      - Upstream Owner has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Transfer Receipt"
- Source: AllObjects.txt:2759971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True -> IF ("Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."   …) = True -> IF (Dec_RemainingQty < "Quantity (Base)") = True
  - Incoming path 2: IF (NOT Location.Ownership) = False -> IF (Ownership.FINDLAST) = True -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True -> IF ("Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."   …) = True -> IF (Dec_RemainingQty < "Quantity (Base)") = True
  - Incoming path 3: IF (NOT Location.Ownership) = True -> IF (Ownership.FINDLAST) = False -> IF (("Entry Type" <> "Entry Type"::Transfer)) = True -> IF ("Entry Type" IN               ["Entry Type"::Sale               ,"Entry Type"::"Negative Adjmt."   …) = True -> IF (Dec_RemainingQty < "Quantity (Base)") = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertPhysInventoryEntry

IF condition: PhysInvtLedgEntry.FINDLAST
- Source: AllObjects.txt:2757116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PhysInvtLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PhysInvtLedgEntry.Description = Item.Description
- Source: AllObjects.txt:2757144
- Table field references:
  - PhysInvtLedgEntry -> Table 281 (Phys. Inventory Ledger Entry).Description [Field 7, Text50]
  - Item -> Table 27 (Item).Description [Field 3, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PhysInvtLedgEntry.FINDLAST) = True
    - PhysInvtLedgEntry.Description := Description (source line 2757130)
      - Upstream Description has no tracked assignment on this path
    - Unresolved incoming values: Item.Description
  - Incoming path 2: IF (PhysInvtLedgEntry.FINDLAST) = False
    - PhysInvtLedgEntry.Description := Description (source line 2757130)
      - Upstream Description has no tracked assignment on this path
    - Unresolved incoming values: Item.Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertPostValueEntryToGL

IF condition: IsPostToGL(ValueEntry)
- Source: AllObjects.txt:2759326
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertTempTrkgSpecification

IF condition: NOT TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2759058
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertTransferEntry

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2756848
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageTransfer
- Source: AllObjects.txt:2756856
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: AverageTransfer
  - Incoming path 2: IF (Item."Item Tracking Code" <> '') = False
    - Unresolved incoming values: AverageTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewItemLedgEntry.Quantity > 0
- Source: AllObjects.txt:2756868
- Table field references:
  - NewItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" <> '') = True -> IF (AverageTransfer) = True
    - Unresolved incoming values: NewItemLedgEntry.Quantity
  - Incoming path 2: IF (Item."Item Tracking Code" <> '') = False -> IF (AverageTransfer) = True
    - Unresolved incoming values: NewItemLedgEntry.Quantity
  - Incoming path 3: IF (Item."Item Tracking Code" <> '') = True -> IF (AverageTransfer) = False
    - Unresolved incoming values: NewItemLedgEntry.Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertValueEntry

IF condition: (GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (GlobalValueEntry."Item Charge No." <> '') AND              (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Variance)
- Source: AllObjects.txt:2757591
- Table field references:
  - GlobalValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
  - GlobalValueEntry -> Table 5802 (Value Entry).Item Charge No. [Field 99, Code20]
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Option member: Entry Type::Variance - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalValueEntry."Entry Type", GlobalValueEntry."Item Charge No.", ValueEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding
- Source: AllObjects.txt:2757606
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Rounding - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True
    - Unresolved incoming values: ValueEntry."Entry Type"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False
    - Unresolved incoming values: ValueEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")
- Source: AllObjects.txt:2757615
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry No. [Field 11, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Cost per Unit" = 0
- Source: AllObjects.txt:2757619
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Cost per Unit [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ValueEntry."Cost per Unit"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ValueEntry."Cost per Unit"
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = False
    - Unresolved incoming values: ValueEntry."Cost per Unit"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = GLSetup."Additional Reporting Currency"
- Source: AllObjects.txt:2757629
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = False -> IF (ValueEntry."Cost per Unit" = 0) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Expected Cost"
- Source: AllObjects.txt:2757630
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = False -> IF ("Source Currency Code" = GLSetup."Additional Reporting Currency") = True
    - Unresolved incoming values: ValueEntry."Expected Cost"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = False -> IF ("Source Currency Code" = GLSetup."Additional Reporting Currency") = True
    - Unresolved incoming values: ValueEntry."Expected Cost"
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = False -> IF (ValueEntry."Cost per Unit" = 0) = False -> IF ("Source Currency Code" = GLSetup."Additional Reporting Currency") = True
    - Unresolved incoming values: ValueEntry."Expected Cost"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation
- Source: AllObjects.txt:2757634
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = False -> IF ("Source Currency Code" = GLSetup."Additional Reporting Currency") = True -> IF (ValueEntry."Expected Cost") = False
    - Unresolved incoming values: ValueEntry."Entry Type"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = False -> IF ("Source Currency Code" = GLSetup."Additional Reporting Currency") = True -> IF (ValueEntry."Expected Cost") = False
    - Unresolved incoming values: ValueEntry."Entry Type"
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = False -> IF (ValueEntry."Cost per Unit" = 0) = False -> IF ("Source Currency Code" = GLSetup."Additional Reporting Currency") = True -> IF (ValueEntry."Expected Cost") = False
    - Unresolved incoming values: ValueEntry."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateItemLedgEntry(ValueEntry,ItemLedgEntry)
- Source: AllObjects.txt:2757642
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = True
    - Unresolved incoming values: ValueEntry, ItemLedgEntry
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = True
    - Unresolved incoming values: ValueEntry, ItemLedgEntry
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = False -> IF (ValueEntry."Cost per Unit" = 0) = True
    - Unresolved incoming values: ValueEntry, ItemLedgEntry
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."Item Charge No." = '')) AND            (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR             (Adjustment AND NOT ValueEntry."Expecte…
- Source: AllObjects.txt:2757646
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
  - ValueEntry -> Table 5802 (Value Entry).Item Charge No. [Field 99, Code20]
  - ValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = True
    - Unresolved incoming values: ValueEntry."Entry Type", ValueEntry."Item Charge No.", Quantity, Adjustment, ValueEntry."Expected Cost"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = True
    - Unresolved incoming values: ValueEntry."Entry Type", ValueEntry."Item Charge No.", Quantity, Adjustment, ValueEntry."Expected Cost"
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = True -> IF (UpdateItemLedgEntry(ValueEntry,ItemLedgEntry)) = True
    - Unresolved incoming values: ValueEntry."Entry Type", ValueEntry."Item Charge No.", Quantity, Adjustment, ValueEntry."Expected Cost"
  - 39 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Invoiced Quantity" = 0
- Source: AllObjects.txt:2757651
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = True -> IF (((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."It…) = True
    - ValueEntry."Invoiced Quantity" := 0 (source line 2757608)
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = True -> IF (((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."It…) = True
    - ValueEntry."Invoiced Quantity" := 0 (source line 2757608)
  - Incoming path 3: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = True -> IF (UpdateItemLedgEntry(ValueEntry,ItemLedgEntry)) = True -> IF (((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."It…) = True
    - Unresolved incoming values: ValueEntry."Invoiced Quantity"
  - 39 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvdValueEntry.GET(ValueEntry."Applies-to Entry")
- Source: AllObjects.txt:2757652
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = True -> IF (((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."It…) = True -> IF (ValueEntry."Invoiced Quantity" = 0) = True
    - Unresolved incoming values: ValueEntry."Applies-to Entry"
  - Incoming path 2: IF ((GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND              (Gl…) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = True -> IF (((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."It…) = True -> IF (ValueEntry."Invoiced Quantity" = 0) = True
    - Unresolved incoming values: ValueEntry."Applies-to Entry"
  - Incoming path 3: IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) = False -> IF (IsFirstValueEntry(ValueEntry."Item Ledger Entry No.")) = True -> IF (ValueEntry."Cost per Unit" = 0) = True -> IF (UpdateItemLedgEntry(ValueEntry,ItemLedgEntry)) = True -> IF (((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND             (ValueEntry."It…) = True -> IF (ValueEntry."Invoiced Quantity" = 0) = True
    - Unresolved incoming values: ValueEntry."Applies-to Entry"
  - 39 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.Inventoriable
- Source: AllObjects.txt:2757670
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Inventoriable [Field 103, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ValueEntry.Inventoriable
  - Incoming path 2: CASE 
    - Unresolved incoming values: ValueEntry.Inventoriable
  - Incoming path 3: CASE 
    - Unresolved incoming values: ValueEntry.Inventoriable
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2757681
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ValueEntry.Inventoriable) = True -> CASE 
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: CASE  -> IF (ValueEntry.Inventoriable) = True -> CASE 
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 3: CASE  -> IF (ValueEntry.Inventoriable) = True -> CASE 
    - Unresolved incoming values: Item."Item Tracking Code"
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.InsertVarValueEntry

IF condition: (NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero"
- Source: AllObjects.txt:2757723
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Inventoriable [Field 103, Boolean]
  - Item -> Table 27 (Item).Inventory Value Zero [Field 5409, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry.Inventoriable, Item."Inventory Value Zero"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VarianceAmount = 0) AND (VarianceAmountACY = 0)
- Source: AllObjects.txt:2757725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = True
    - Unresolved incoming values: VarianceAmount, VarianceAmountACY
  - Incoming path 2: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = False
    - Unresolved incoming values: VarianceAmount, VarianceAmountACY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757747
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = True -> IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = False -> IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = True -> IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ROUND(VarianceAmount,GLSetup."Amount Rounding Precision") =            ROUND(-GlobalValueEntry."Cost Amount (Actual)",GLSetup."Amount Rounding Precision")
- Source: AllObjects.txt:2757748
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
  - GlobalValueEntry.Cost Amount (Actual) Amount Rounding Precision: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = True -> IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) = True -> IF (GLSetup."Additional Reporting Currency" <> '') = True
    - Unresolved incoming values: VarianceAmount, GLSetup."Amount Rounding Precision", GlobalValueEntry."Cost Amount (Actual)"
  - Incoming path 2: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = False -> IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) = True -> IF (GLSetup."Additional Reporting Currency" <> '') = True
    - Unresolved incoming values: VarianceAmount, GLSetup."Amount Rounding Precision", GlobalValueEntry."Cost Amount (Actual)"
  - Incoming path 3: IF ((NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero") = True -> IF ((VarianceAmount = 0) AND (VarianceAmountACY = 0)) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True
    - Unresolved incoming values: VarianceAmount, GLSetup."Amount Rounding Precision", GlobalValueEntry."Cost Amount (Actual)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ItemQtyPosting

IF condition: Item.Type = Item.Type::Inventory
- Source: AllObjects.txt:2756005
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Inventory - resolved; allowed values: Inventory, Service
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer
- Source: AllObjects.txt:2756013
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Inventory) = True
    - Unresolved incoming values: GlobalItemLedgEntry."Entry Type"
  - Incoming path 2: IF (Item.Type = Item.Type::Inventory) = False
    - Unresolved incoming values: GlobalItemLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.Quantity > 0
- Source: AllObjects.txt:2756016
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - Incoming path 2: IF (Item.Type = Item.Type::Inventory) = False -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - Incoming path 3: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = False
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer
- Source: AllObjects.txt:2756017
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry."Entry Type"
  - Incoming path 2: IF (Item.Type = Item.Type::Inventory) = False -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry."Entry Type"
  - Incoming path 3: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = False -> IF (GlobalItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer
- Source: AllObjects.txt:2756025
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: AverageTransfer
  - Incoming path 2: IF (Item.Type = Item.Type::Inventory) = False -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: AverageTransfer
  - Incoming path 3: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = False -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: AverageTransfer
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: AllObjects.txt:2756028
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True
  - Incoming path 2: IF (Item.Type = Item.Type::Inventory) = False -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True
  - Incoming path 3: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = False -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT "Phys. Inventory") OR (Quantity <> 0)
- Source: AllObjects.txt:2756031
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Item.Type = Item.Type::Inventory) = False -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (Item.Type = Item.Type::Inventory) = True -> IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = False -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Quantity
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.Positive
- Source: AllObjects.txt:2756033
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF ((NOT "Phys. Inventory") OR (Quantity <> 0)) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Positive
  - Incoming path 2: IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF ((NOT "Phys. Inventory") OR (Quantity <> 0)) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Positive
  - Incoming path 3: IF (GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer) = False -> IF (GlobalItemLedgEntry.Quantity > 0) = True -> IF (GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer) = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF ((NOT "Phys. Inventory") OR (Quantity <> 0)) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Positive
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ItemUsedInConsumptionAndOutput

IF condition: ISEMPTY
- Source: AllObjects.txt:2759792
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ItemValuePosting

IF condition: (GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)
- Source: AllObjects.txt:2756055
- Table field references:
  - GlobalValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Average
- Source: AllObjects.txt:2756056
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Average - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')
- Source: AllObjects.txt:2756063
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)
- Source: AllObjects.txt:2756066
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True
    - Unresolved incoming values: Adjustment
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True
    - Unresolved incoming values: Adjustment
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True
    - Unresolved incoming values: Adjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.Positive
- Source: AllObjects.txt:2756067
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Positive
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Positive
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Assembly Output"]))) AND                (OverheadAmount <> 0)
- Source: AllObjects.txt:2756069
- Table field references:
  - GlobalValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", OverheadAmount
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", OverheadAmount
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", OverheadAmount
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Standard) AND                ("Entry Type" = "Entry Type"::Purchase) AND                (GlobalValueEntry."Entry Type" <> GlobalValueEntry."Entry Type"::Revaluation)
- Source: AllObjects.txt:2756074
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
  - GlobalValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Option member: Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry…) = True
    - Unresolved incoming values: Item."Costing Method", GlobalValueEntry."Entry Type"
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry…) = True
    - Unresolved incoming values: Item."Costing Method", GlobalValueEntry."Entry Type"
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry…) = True
    - Unresolved incoming values: Item."Costing Method", GlobalValueEntry."Entry Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsBalanceExpectedCostFromRev(ItemJnlLine)
- Source: AllObjects.txt:2756084
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False
    - Unresolved incoming values: ItemJnlLine
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False
    - Unresolved incoming values: ItemJnlLine
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False
    - Unresolved incoming values: ItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((GlobalValueEntry."Valued Quantity" > 0) OR               (("Applies-to Entry" <> 0) AND ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Assembly Output"]))) AND              (OverheadAmount <> 0)
- Source: AllObjects.txt:2756087
- Table field references:
  - GlobalValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False -> IF (IsBalanceExpectedCostFromRev(ItemJnlLine)) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", OverheadAmount
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False -> IF (IsBalanceExpectedCostFromRev(ItemJnlLine)) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", OverheadAmount
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False -> IF (IsBalanceExpectedCostFromRev(ItemJnlLine)) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", OverheadAmount
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((GlobalValueEntry."Valued Quantity" > 0) OR ("Applies-to Entry" <> 0)) AND              ("Entry Type" = "Entry Type"::Purchase) AND              (Item."Costing Method" = Item."Costing Method"::Standard) AND              (ROUND(VarianceAmo…
- Source: AllObjects.txt:2756093
- Table field references:
  - GlobalValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False -> IF (IsBalanceExpectedCostFromRev(ItemJnlLine)) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR               (("Applies-to Entry" <> 0) AND ("Entry T…) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", Item."Costing Method", VarianceAmount, GLSetup."Amount Rounding Precision", VarianceRequired
  - Incoming path 2: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = True -> IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False -> IF (IsBalanceExpectedCostFromRev(ItemJnlLine)) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR               (("Applies-to Entry" <> 0) AND ("Entry T…) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", Item."Costing Method", VarianceAmount, GLSetup."Amount Rounding Precision", VarianceRequired
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = False -> IF (IsBalanceExpectedCostFromRev(ItemJnlLine)) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR               (("Applies-to Entry" <> 0) AND ("Entry T…) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", Item."Costing Method", VarianceAmount, GLSetup."Amount Rounding Precision", VarianceRequired
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GlobalValueEntry."Valued Quantity" < 0) AND            (GlobalItemLedgEntry.Quantity = GlobalItemLedgEntry."Invoiced Quantity")
- Source: AllObjects.txt:2756101
- Table field references:
  - GlobalValueEntry -> Table 5802 (Value Entry).Valued Quantity [Field 12, Decimal]
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry…) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND                ("Entry Type" = "Entry…) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", GlobalItemLedgEntry.Quantity, GlobalItemLedgEntry."Invoiced Quantity"
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Average) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry…) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND                ("Entry Type" = "Entry…) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", GlobalItemLedgEntry.Quantity, GlobalItemLedgEntry."Invoiced Quantity"
  - Incoming path 3: IF ((GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) = False -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')) = True -> IF (("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) = True -> IF (GlobalItemLedgEntry.Positive) = True -> IF (((GlobalValueEntry."Valued Quantity" > 0) OR                 (("Applies-to Entry" <> 0) AND ("Entry…) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND                ("Entry Type" = "Entry…) = True
    - Unresolved incoming values: GlobalValueEntry."Valued Quantity", GlobalItemLedgEntry.Quantity, GlobalItemLedgEntry."Invoiced Quantity"
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.Max

IF condition: Date1 > Date2
- Source: AllObjects.txt:2759552
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Date1, Date2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.MaxConsumptionValuationDate

IF condition: FINDSET
- Source: AllObjects.txt:2759642
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.MoveApplication

IF condition: (OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND            (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)
- Source: AllObjects.txt:2759354
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldItemLedgEntry."Remaining Quantity", Quantity, OldItemLedgEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Application.FINDSET
- Source: AllObjects.txt:2759363
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND            (OldItemLedgEntry."Remaining…) = True
    - Unresolved incoming values: Application.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Enough AND FixedApplication
- Source: AllObjects.txt:2759377
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND            (OldItemLedgEntry."Remaining…) = True -> IF (Application.FINDSET) = True
    - Unresolved incoming values: Enough, FixedApplication
  - Incoming path 2: IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND            (OldItemLedgEntry."Remaining…) = True -> IF (Application.FINDSET) = False
    - Unresolved incoming values: Enough, FixedApplication
  - Incoming path 3: IF ((OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND            (OldItemLedgEntry."Remaining…) = False
    - Unresolved incoming values: Enough, FixedApplication
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.PostConsumption

IF condition: ItemJnlLine."Prod. Order Comp. Line No." <> 0
- Source: AllObjects.txt:2755384
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Prod. Order Comp. Line No. [Field 5884, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Prod. Order Comp. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2755390
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT
- Source: AllObjects.txt:2755391
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Serial No. [Field 6500, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ItemJnlLine."Serial No.", ItemJnlLine."Lot No.", BlockRetrieveIT
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True
    - Unresolved incoming values: ItemJnlLine."Serial No.", ItemJnlLine."Lot No.", BlockRetrieveIT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseItemTrackingApplication
- Source: AllObjects.txt:2755395
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True
    - UseItemTrackingApplication := ItemTrackingMgt.RetrieveConsumpItemTracking(ItemJnlLine,TempHandlingSpecification) (source line 2755392)
      - Upstream ItemJnlLine has no tracked assignment on this path
      - Upstream TempHandlingSpecification has no tracked assignment on this path
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True
    - UseItemTrackingApplication := ItemTrackingMgt.RetrieveConsumpItemTracking(ItemJnlLine,TempHandlingSpecification) (source line 2755392)
      - Upstream ItemJnlLine has no tracked assignment on this path
      - Upstream TempHandlingSpecification has no tracked assignment on this path
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False
    - Unresolved incoming values: UseItemTrackingApplication
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationExists(ItemJnlLine)
- Source: AllObjects.txt:2755400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = False
    - Unresolved incoming values: ItemJnlLine
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = False
    - Unresolved incoming values: ItemJnlLine
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = False
    - Unresolved incoming values: ItemJnlLine
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired AND (ItemJnlLine."Serial No." = '')
- Source: AllObjects.txt:2755401
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = False -> IF (ReservationExists(ItemJnlLine)) = True
    - Unresolved incoming values: SNRequired, ItemJnlLine."Serial No."
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = False -> IF (ReservationExists(ItemJnlLine)) = True
    - Unresolved incoming values: SNRequired, ItemJnlLine."Serial No."
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = False -> IF (ReservationExists(ItemJnlLine)) = True
    - Unresolved incoming values: SNRequired, ItemJnlLine."Serial No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotRequired AND (ItemJnlLine."Lot No." = '')
- Source: AllObjects.txt:2755403
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = False -> IF (ReservationExists(ItemJnlLine)) = True -> IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True
    - Unresolved incoming values: LotRequired, ItemJnlLine."Lot No."
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = False -> IF (ReservationExists(ItemJnlLine)) = True -> IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True
    - Unresolved incoming values: LotRequired, ItemJnlLine."Lot No."
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = False -> IF (ReservationExists(ItemJnlLine)) = True -> IF (SNRequired AND (ItemJnlLine."Serial No." = '')) = True
    - Unresolved incoming values: LotRequired, ItemJnlLine."Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLoop
- Source: AllObjects.txt:2755410
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True
    - LastLoop := FALSE (source line 2755398)
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True
    - LastLoop := FALSE (source line 2755398)
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = True
    - LastLoop := FALSE (source line 2755398)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2755412
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToPostThisLine * RemQtyToPost < 0
- Source: AllObjects.txt:2755417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = True -> IF (TempHandlingSpecification.FINDSET) = True
    - Unresolved incoming values: RemQtyToPostThisLine, RemQtyToPost
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = True -> IF (TempHandlingSpecification.FINDSET) = True
    - Unresolved incoming values: RemQtyToPostThisLine, RemQtyToPost
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = True -> IF (TempHandlingSpecification.FINDSET) = True
    - Unresolved incoming values: RemQtyToPostThisLine, RemQtyToPost
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDFIRST
- Source: AllObjects.txt:2755420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - Incoming path 2: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = False -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = True -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - Incoming path 3: IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) = True -> IF (FINDSET) = True -> IF (((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT) = False -> IF (UseItemTrackingApplication) = True -> IF (LastLoop) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToPostThisLine > RemQtyToPost
- Source: AllObjects.txt:2755431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RemQtyToPostThisLine, RemQtyToPost
  - Incoming path 2: CASE 
    - Unresolved incoming values: RemQtyToPostThisLine, RemQtyToPost
  - Incoming path 3: CASE 
    - Unresolved incoming values: RemQtyToPostThisLine, RemQtyToPost
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewRemainingQty * "Expected Qty. (Base)") < 0
- Source: AllObjects.txt:2755442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE 
    - NewRemainingQty := ROUND(NewRemainingQty,0.00001) (source line 2755441)
      - Depends on NewRemainingQty assigned ROUND(NewRemainingQty,0.00001) at line 2755441
  - Incoming path 2: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE 
    - NewRemainingQty := ROUND(NewRemainingQty,0.00001) (source line 2755441)
      - Depends on NewRemainingQty assigned ROUND(NewRemainingQty,0.00001) at line 2755441
  - Incoming path 3: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE 
    - NewRemainingQty := ROUND(NewRemainingQty,0.00001) (source line 2755441)
      - Depends on NewRemainingQty assigned ROUND(NewRemainingQty,0.00001) at line 2755441
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Remaining Qty. (Base)" * "Expected Qty. (Base)") >= 0
- Source: AllObjects.txt:2755446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = False
  - Incoming path 2: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = False
  - Incoming path 3: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = False
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPost <> 0
- Source: AllObjects.txt:2755455
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE 
    - Unresolved incoming values: QtyToPost
  - Incoming path 2: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE 
    - Unresolved incoming values: QtyToPost
  - Incoming path 3: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE 
    - Unresolved incoming values: QtyToPost
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderCompModified
- Source: AllObjects.txt:2755458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE  -> IF (QtyToPost <> 0) = True
    - Unresolved incoming values: ProdOrderCompModified
  - Incoming path 2: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE  -> IF (QtyToPost <> 0) = True
    - Unresolved incoming values: ProdOrderCompModified
  - Incoming path 3: CASE  -> IF (RemQtyToPostThisLine > RemQtyToPost) = True -> CASE  -> IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE  -> IF (QtyToPost <> 0) = True
    - Unresolved incoming values: ProdOrderCompModified
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseItemTrackingApplication
- Source: AllObjects.txt:2755464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE  -> IF (QtyToPost <> 0) = True -> IF (ProdOrderCompModified) = True -> CASE  -> CASE 
    - Unresolved incoming values: UseItemTrackingApplication
  - Incoming path 2: IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE  -> IF (QtyToPost <> 0) = True -> IF (ProdOrderCompModified) = True -> CASE  -> CASE 
    - Unresolved incoming values: UseItemTrackingApplication
  - Incoming path 3: IF ((NewRemainingQty * "Expected Qty. (Base)") < 0) = True -> CASE  -> IF (QtyToPost <> 0) = True -> IF (ProdOrderCompModified) = True -> CASE  -> CASE 
    - Unresolved incoming values: UseItemTrackingApplication
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NEXT = 0
- Source: AllObjects.txt:2755465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToPost <> 0) = True -> IF (ProdOrderCompModified) = True -> CASE  -> CASE  -> IF (UseItemTrackingApplication) = True
    - Unresolved incoming values: NEXT
  - Incoming path 2: CASE  -> IF (QtyToPost <> 0) = True -> IF (ProdOrderCompModified) = True -> CASE  -> CASE  -> IF (UseItemTrackingApplication) = True
    - Unresolved incoming values: NEXT
  - Incoming path 3: CASE  -> IF (QtyToPost <> 0) = True -> IF (ProdOrderCompModified) = True -> CASE  -> CASE  -> IF (UseItemTrackingApplication) = True
    - Unresolved incoming values: NEXT
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToPost <> 0
- Source: AllObjects.txt:2755477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (UseItemTrackingApplication) = True -> IF (NEXT = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: RemQtyToPost
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: RemQtyToPost
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: RemQtyToPost
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.PostFlushedConsump

IF condition: ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderComp."Flushing Method"::"Pick + Backward"]
- Source: AllObjects.txt:2756189
- Table field references:
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Flushing Method [Field 28, Option]
- Option member: Flushing Method::Backward - resolved; allowed values: Manual, Forward, Backward, Pick + Forward, Pick + Backward
- Option member: Flushing Method::Pick + Backward - resolved; allowed values: Manual, Forward, Backward, Pick + Forward, Pick + Backward
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderComp."Flushing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPost = 0
- Source: AllObjects.txt:2756198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True
    - QtyToPost := ROUND(QtyToPost,CompItem."Rounding Precision",'>') (source line 2756196)
      - Depends on QtyToPost assigned ROUND(QtyToPost,CompItem."Rounding Precision",'>') at line 2756196
      - Upstream CompItem."Rounding Precision" has no tracked assignment on this path
  - Incoming path 2: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = False
    - QtyToPost := ROUND(QtyToPost,CompItem."Rounding Precision",'>') (source line 2756196)
      - Depends on QtyToPost assigned ROUND(QtyToPost,CompItem."Rounding Precision",'>') at line 2756196
      - Upstream CompItem."Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2756227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 2: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = False -> IF (QtyToPost = 0) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 3: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = False
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotRequired AND ("Lot No." = '')
- Source: AllObjects.txt:2756238
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = True -> IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: LotRequired
  - Incoming path 2: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = False -> IF (QtyToPost = 0) = True -> IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: LotRequired
  - Incoming path 3: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = False -> IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: LotRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimsAreTaken
- Source: AllObjects.txt:2756241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = True -> IF (TempTrackingSpecification.FINDSET) = True -> IF (LotRequired AND ("Lot No." = '')) = True
    - Unresolved incoming values: DimsAreTaken
  - Incoming path 2: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = False -> IF (QtyToPost = 0) = True -> IF (TempTrackingSpecification.FINDSET) = True -> IF (LotRequired AND ("Lot No." = '')) = True
    - Unresolved incoming values: DimsAreTaken
  - Incoming path 3: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = False -> IF (TempTrackingSpecification.FINDSET) = True -> IF (LotRequired AND ("Lot No." = '')) = True
    - Unresolved incoming values: DimsAreTaken
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2756262
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = True -> IF (TempTrackingSpecification.FINDSET) = True -> IF (LotRequired AND ("Lot No." = '')) = True -> IF (NOT DimsAreTaken) = True
    - Unresolved incoming values: OldTempTrackingSpecification.FINDSET
  - Incoming path 2: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = False -> IF (QtyToPost = 0) = True -> IF (TempTrackingSpecification.FINDSET) = True -> IF (LotRequired AND ("Lot No." = '')) = True -> IF (NOT DimsAreTaken) = True
    - Unresolved incoming values: OldTempTrackingSpecification.FINDSET
  - Incoming path 3: IF (ProdOrderComp."Flushing Method" IN          [ProdOrderComp."Flushing Method"::Backward,ProdOrderCom…) = True -> IF (QtyToPost = 0) = False -> IF (TempTrackingSpecification.FINDSET) = True -> IF (LotRequired AND ("Lot No." = '')) = True -> IF (NOT DimsAreTaken) = True
    - Unresolved incoming values: OldTempTrackingSpecification.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.PostInventoryToGL

IF condition: InvtPost.BufferInvtPosting(ValueEntry)
- Source: AllObjects.txt:2757172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Expected Cost"
- Source: AllObjects.txt:2757175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPost.BufferInvtPosting(ValueEntry)) = True
  - Incoming path 2: IF (InvtPost.BufferInvtPosting(ValueEntry)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtPost.BufferInvtPosting(ValueEntry)
- Source: AllObjects.txt:2757178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPost.BufferInvtPosting(ValueEntry)) = True -> IF ("Expected Cost") = True
    - Unresolved incoming values: ValueEntry
  - Incoming path 2: IF (InvtPost.BufferInvtPosting(ValueEntry)) = False -> IF ("Expected Cost") = True
    - Unresolved incoming values: ValueEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.PostItem

IF condition: "Item Shpt. Entry No." <> 0
- Source: AllObjects.txt:2755626
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET("Item No.")
- Source: AllObjects.txt:2755631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item Shpt. Entry No." <> 0) = True
  - Incoming path 2: IF ("Item Shpt. Entry No." <> 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2755632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 2: IF ("Item Shpt. Entry No." <> 0) = False -> IF (Item.GET("Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)
- Source: AllObjects.txt:2755637
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Inventory - resolved; allowed values: Inventory, Service
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: Item.Type
  - Incoming path 2: IF ("Item Shpt. Entry No." <> 0) = False -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: Item.Type
  - Incoming path 3: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = False
    - Unresolved incoming values: Item.Type
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Method"::Average) AND            ("Applies-to Entry" = 0)
- Source: AllObjects.txt:2755642
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Average - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF ("Item Shpt. Entry No." <> 0) = False -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True
    - Unresolved incoming values: Item."Costing Method"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job Contract Entry No." <> 0
- Source: AllObjects.txt:2755651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True
  - Incoming path 2: IF ("Item Shpt. Entry No." <> 0) = False -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True
  - Incoming path 3: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: AllObjects.txt:2755654
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True -> IF ("Job Contract Entry No." <> 0) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF ("Item Shpt. Entry No." <> 0) = False -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True -> IF ("Job Contract Entry No." <> 0) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF ("Item Shpt. Entry No." <> 0) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True -> IF ("Job Contract Entry No." <> 0) = True
    - Unresolved incoming values: Item."Costing Method"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR            ("Item Charge No." <> '')
- Source: AllObjects.txt:2755659
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True -> IF ("Job Contract Entry No." <> 0) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
  - Incoming path 2: IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True -> IF ("Job Contract Entry No." <> 0) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
  - Incoming path 3: IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory)) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND            (Item."Costing Method" = Item."Costing Metho…) = True -> IF ("Job Contract Entry No." <> 0) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN ["Value Entry Type"::Revaluation,"Value Entry Type"::Rounding]) AND            NOT Adjustment
- Source: AllObjects.txt:2755666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Quantity, Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: Quantity, Adjustment
  - Incoming path 3: CASE 
    - Unresolved incoming values: Quantity, Adjustment
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Invoiced Quantity" <> 0) OR Adjustment OR              IsInterimRevaluation
- Source: AllObjects.txt:2755673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = False
    - Unresolved incoming values: Adjustment, IsInterimRevaluation
  - Incoming path 2: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = False
    - Unresolved incoming values: Adjustment, IsInterimRevaluation
  - Incoming path 3: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = False
    - Unresolved incoming values: Adjustment, IsInterimRevaluation
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Value Entry Type" = "Value Entry Type"::"Direct Cost"
- Source: AllObjects.txt:2755676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = False -> IF (("Invoiced Quantity" <> 0) OR Adjustment OR              IsInterimRevaluation) = True
  - Incoming path 2: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = False -> IF (("Invoiced Quantity" <> 0) OR Adjustment OR              IsInterimRevaluation) = True
  - Incoming path 3: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = False -> IF (("Invoiced Quantity" <> 0) OR Adjustment OR              IsInterimRevaluation) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity <> 0) OR ("Invoiced Quantity" <> 0)
- Source: AllObjects.txt:2755684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE  -> IF ((Quantity <> 0) AND            ("Item Charge No." = '') AND            NOT ("Value Entry Type" IN […) = True -> CASE 
    - Unresolved incoming values: Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.PostOutput

IF condition: OnlyStopTime
- Source: AllObjects.txt:2755503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyStopTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutputValuePosting
- Source: AllObjects.txt:2755507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True
    - Unresolved incoming values: OutputValuePosting
  - Incoming path 2: IF (OnlyStopTime) = False
    - Unresolved incoming values: OutputValuePosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: AllObjects.txt:2755512
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = True
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: IF (OnlyStopTime) = False -> IF (OutputValuePosting) = True
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = False
    - Unresolved incoming values: Subcontracting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET("Item No.")
- Source: AllObjects.txt:2755517
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True
  - Incoming path 2: IF (OnlyStopTime) = False -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True
  - Incoming path 3: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = False -> IF (Subcontracting) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2755518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 2: IF (OnlyStopTime) = False -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 3: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = False -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Item Shpt. Entry No." <> 0
- Source: AllObjects.txt:2755521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
  - Incoming path 2: IF (OnlyStopTime) = False -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
  - Incoming path 3: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = False -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRtngLine.FINDFIRST
- Source: AllObjects.txt:2755536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: ProdOrderRtngLine.FINDFIRST
  - Incoming path 2: IF (OnlyStopTime) = False -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: ProdOrderRtngLine.FINDFIRST
  - Incoming path 3: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = False -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: ProdOrderRtngLine.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Machine Center"
- Source: AllObjects.txt:2755540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (OutputValuePosting) = False -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True
    - Unresolved incoming values: Type
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Operation No." <> ''
- Source: AllObjects.txt:2755550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True -> IF (Type = Type::"Machine Center") = True
  - Incoming path 2: IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True -> IF (Type = Type::"Machine Center") = True
  - Incoming path 3: IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True -> IF (Type = Type::"Machine Center") = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Finished
- Source: AllObjects.txt:2755554
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True -> IF (Type = Type::"Machine Center") = True -> IF ("Operation No." <> '') = True
    - Unresolved incoming values: Finished
  - Incoming path 2: IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True -> IF (Type = Type::"Machine Center") = True -> IF ("Operation No." <> '') = True
    - Unresolved incoming values: Finished
  - Incoming path 3: IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = False -> IF (ProdOrderRtngLine.FINDFIRST) = True -> IF (Type = Type::"Machine Center") = True -> IF ("Operation No." <> '') = True
    - Unresolved incoming values: Finished
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: AllObjects.txt:2755563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastOperation AND ("Output Quantity" <> 0)
- Source: AllObjects.txt:2755576
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = True
    - Unresolved incoming values: LastOperation
  - Incoming path 2: IF (OnlyStopTime) = False -> IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = True
    - Unresolved incoming values: LastOperation
  - Incoming path 3: IF (OnlyStopTime) = True -> IF (OutputValuePosting) = False -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = True
    - Unresolved incoming values: LastOperation
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Output Quantity" < 0) AND NOT Adjustment
- Source: AllObjects.txt:2755578
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = True -> IF (LastOperation AND ("Output Quantity" <> 0)) = True
    - Unresolved incoming values: Adjustment
  - Incoming path 2: IF (OutputValuePosting) = True -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = True -> IF (LastOperation AND ("Output Quantity" <> 0)) = True
    - Unresolved incoming values: Adjustment
  - Incoming path 3: IF (OutputValuePosting) = False -> IF (Subcontracting) = True -> IF (Item.GET("Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF ("Item Shpt. Entry No." <> 0) = True -> IF (LastOperation AND ("Output Quantity" <> 0)) = True
    - Unresolved incoming values: Adjustment
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")
- Source: AllObjects.txt:2755586
- Table field references:
  - ProdOrderLine -> Table 5406 (Prod. Order Line).Location Code [Field 20, Code10]
  - ProdOrderLine -> Table 5406 (Prod. Order Line).Item No. [Field 11, Code20]
  - ProdOrderLine -> Table 5406 (Prod. Order Line).Variant Code [Field 12, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ProdOrderLine."Location Code", ProdOrderLine."Item No.", ProdOrderLine."Variant Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ProdOrderLine."Location Code", ProdOrderLine."Item No.", ProdOrderLine."Variant Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ProdOrderLine."Location Code", ProdOrderLine."Item No.", ProdOrderLine."Variant Code"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0
- Source: AllObjects.txt:2755594
- Table field references:
  - ProdOrderLine -> Table 5406 (Prod. Order Line).Remaining Qty. (Base) [Field 83, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE 
    - Unresolved incoming values: ProdOrderLine."Remaining Qty. (Base)"
  - Incoming path 2: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE 
    - Unresolved incoming values: ProdOrderLine."Remaining Qty. (Base)"
  - Incoming path 3: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE 
    - Unresolved incoming values: ProdOrderLine."Remaining Qty. (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromInvtPutawayPick
- Source: AllObjects.txt:2755597
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = False
    - Unresolved incoming values: CalledFromInvtPutawayPick
  - Incoming path 2: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = False
    - Unresolved incoming values: CalledFromInvtPutawayPick
  - Incoming path 3: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = False
    - Unresolved incoming values: CalledFromInvtPutawayPick
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)
- Source: AllObjects.txt:2755602
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - Incoming path 2: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - Incoming path 3: CASE  -> IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: AllObjects.txt:2755608
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code")) = True -> CASE  -> IF ("Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0) = True -> CASE  -> IF (Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)) = True -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick)
- Source: AllObjects.txt:2755616
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory", CalledFromInvtPutawayPick
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ReApply

IF condition: NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")
- Source: AllObjects.txt:2756407
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Posting Date [Field 3, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyWith <> 0
- Source: AllObjects.txt:2756417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True
    - Unresolved incoming values: ApplyWith
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False
    - Unresolved incoming values: ApplyWith
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.Quantity > 0
- Source: AllObjects.txt:2756419
- Table field references:
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True
    - Unresolved incoming values: ItemLedgEntry2.Quantity
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False -> IF (ApplyWith <> 0) = True
    - Unresolved incoming values: ItemLedgEntry2.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLedgEntry."Entry Type" = ItemLedgEntry2."Entry Type"::Purchase) OR                  (ItemLedgEntry."Entry Type" = ItemLedgEntry2."Entry Type"::…
- Source: AllObjects.txt:2756425
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Positive Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Assembly Output - unverified; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True
    - ItemLedgEntry := ItemLedgEntry2 (source line 2756422)
      - Depends on ItemLedgEntry2 assigned OldItemLedgEntry at line 2756423
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Entry Type", ItemLedgEntry2."Entry Type"
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True
    - ItemLedgEntry := ItemLedgEntry2 (source line 2756422)
      - Depends on ItemLedgEntry2 assigned OldItemLedgEntry at line 2756423
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry."Entry Type", ItemLedgEntry2."Entry Type"
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = False
    - Unresolved incoming values: ItemLedgEntry.Quantity, ItemLedgEntry, ItemLedgEntry."Entry Type", ItemLedgEntry2."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)
- Source: AllObjects.txt:2756433
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True
    - Unresolved incoming values: ItemLedgEntry."Remaining Quantity", ItemLedgEntry2."Remaining Quantity"
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True
    - Unresolved incoming values: ItemLedgEntry."Remaining Quantity", ItemLedgEntry2."Remaining Quantity"
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = False -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True
    - Unresolved incoming values: ItemLedgEntry."Remaining Quantity", ItemLedgEntry2."Remaining Quantity"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostApplication
- Source: AllObjects.txt:2756435
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True
    - CostApplication := FALSE (source line 2756434)
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True
    - CostApplication := FALSE (source line 2756434)
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = False -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True
    - CostApplication := FALSE (source line 2756434)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyWith = ItemLedgEntry2."Entry No."
- Source: AllObjects.txt:2756439
- Table field references:
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = False
    - Unresolved incoming values: ApplyWith, ItemLedgEntry2."Entry No."
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = False
    - Unresolved incoming values: ApplyWith, ItemLedgEntry2."Entry No."
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = False -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = False
    - Unresolved incoming values: ApplyWith, ItemLedgEntry2."Entry No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)
- Source: AllObjects.txt:2756453
- Table field references:
  - ItemApplnEntry.CostReceiver: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True
    - Unresolved incoming values: ItemApplnEntry.CostReceiver
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = False -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True
    - Unresolved incoming values: ItemApplnEntry.CostReceiver
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date")) = True -> IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = False -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True
    - Unresolved incoming values: ItemApplnEntry.CostReceiver
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(ItemLedgEntry."Item No.")
- Source: AllObjects.txt:2756454
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True -> IF (ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) = True
    - Unresolved incoming values: ItemLedgEntry."Item No."
  - Incoming path 2: IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True -> IF (ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) = True
    - Unresolved incoming values: ItemLedgEntry."Item No."
  - Incoming path 3: IF (ApplyWith <> 0) = True -> IF (ItemLedgEntry2.Quantity > 0) = False -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True -> IF (ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) = True
    - Unresolved incoming values: ItemLedgEntry."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Average
- Source: AllObjects.txt:2756455
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Average - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True -> IF (ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) = True -> IF (Item.GET(ItemLedgEntry."Item No.")) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (ItemLedgEntry2.Quantity > 0) = True -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True -> IF (ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) = True -> IF (Item.GET(ItemLedgEntry."Item No.")) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (ItemLedgEntry2.Quantity > 0) = False -> IF (NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))                 ((ItemLed…) = True -> IF ((ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0)) = True -> IF (CostApplication) = True -> IF (ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) = True -> IF (Item.GET(ItemLedgEntry."Item No.")) = True
    - Unresolved incoming values: Item."Costing Method"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RedoApplications

IF condition: TouchedItemLedgerEntries.FIND('-')
- Source: AllObjects.txt:2759429
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TouchedItemLedgEntry."Remaining Quantity" <> 0
- Source: AllObjects.txt:2759439
- Table field references:
  - TouchedItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TouchedItemLedgerEntries.FIND('-')) = True
    - Unresolved incoming values: TouchedItemLedgEntry."Remaining Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnyTouchedEntries
- Source: AllObjects.txt:2759444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TouchedItemLedgerEntries.FIND('-')) = True -> IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) = True
    - Unresolved incoming values: AnyTouchedEntries
  - Incoming path 2: IF (TouchedItemLedgerEntries.FIND('-')) = True -> IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) = False
    - Unresolved incoming values: AnyTouchedEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ReservationExists

IF condition: ItemJnlLine."Prod. Order Comp. Line No." <> 0
- Source: AllObjects.txt:2759887
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Prod. Order Comp. Line No. [Field 5884, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Prod. Order Comp. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ReservationPreventsApplication

IF condition: ReservationEntries.FINDFIRST
- Source: AllObjects.txt:2759613
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntries.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RetrieveCostPerUnitACY

IF condition: ("Value Entry Type" = "Value Entry Type"::Revaluation) AND ItemLedgerEntry.GET("Applies-to Entry")
- Source: AllObjects.txt:2758201
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RunWithCheck

IF condition: NOT PostItemJnlLine
- Source: AllObjects.txt:2755202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetItemAdjmtProp

IF condition: ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" "
- Source: AllObjects.txt:2759123
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Type [Field 4, Option]
- Option member: Item Ledger Entry Type:: - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntryType, ValueEntry."Item Ledger Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Adjustment
- Source: AllObjects.txt:2759125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True
    - Unresolved incoming values: Adjustment
  - Incoming path 2: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = False
    - Unresolved incoming values: Adjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                       ValueEntry."Item Ledger Entry Type"::"Assembly Output"])
- Source: AllObjects.txt:2759126
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Type [Field 4, Option]
- Option member: Item Ledger Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Assembly Output - unverified; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True
    - Unresolved incoming values: ItemLedgEntryType, ValueEntry."Item Ledger Entry Type"
  - Incoming path 2: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = False -> IF (Adjustment) = True
    - Unresolved incoming values: ItemLedgEntryType, ValueEntry."Item Ledger Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Cost is Adjusted"
- Source: AllObjects.txt:2759134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True
  - Incoming path 2: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = False -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True
  - Incoming path 3: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Online Adjustment"
- Source: AllObjects.txt:2759138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True -> IF ("Cost is Adjusted") = True
  - Incoming path 2: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = False -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True -> IF ("Cost is Adjusted") = True
  - Incoming path 3: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = False -> IF ("Cost is Adjusted") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Costing Method" = "Costing Method"::Average
- Source: AllObjects.txt:2759139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True
  - Incoming path 2: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = False -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True
  - Incoming path 3: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = False -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyItem
- Source: AllObjects.txt:2759145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True -> IF ("Costing Method" = "Costing Method"::Average) = True
    - ModifyItem := ModifyItem OR NOT "Allow Online Adjustment" (source line 2759143)
      - Depends on ModifyItem assigned ModifyItem OR NOT "Allow Online Adjustment" at line 2759143
  - Incoming path 2: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = False -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = True -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True -> IF ("Costing Method" = "Costing Method"::Average) = True
    - ModifyItem := ModifyItem OR NOT "Allow Online Adjustment" (source line 2759143)
      - Depends on ModifyItem assigned ModifyItem OR NOT "Allow Online Adjustment" at line 2759143
  - Incoming path 3: IF (ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" ") = True -> IF (Adjustment) = True -> IF (NOT (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                            …) = False -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True -> IF ("Costing Method" = "Costing Method"::Average) = True
    - ModifyItem := ModifyItem OR NOT "Allow Online Adjustment" (source line 2759143)
      - Depends on ModifyItem assigned ModifyItem OR NOT "Allow Online Adjustment" at line 2759143
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetOrderAdjmtProp

IF condition: NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Order Type"::Assembly])
- Source: AllObjects.txt:2759158
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Order Type [Field 90, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Option member: Order Type::Assembly - unverified; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrderType, ValueEntry."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                ValueEntry."Item Ledger Entry Type"::"Assembly Output"]
- Source: AllObjects.txt:2759163
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Type [Field 4, Option]
- Option member: Item Ledger Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Item Ledger Entry Type::Assembly Output - unverified; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True
    - Unresolved incoming values: ItemLedgEntryType, ValueEntry."Item Ledger Entry Type"
  - Incoming path 2: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = False
    - Unresolved incoming values: ItemLedgEntryType, ValueEntry."Item Ledger Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Cost is Adjusted"
- Source: AllObjects.txt:2759172
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = True
  - Incoming path 2: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = False -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = True
  - Incoming path 3: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Online Adjustment"
- Source: AllObjects.txt:2759176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = True -> IF ("Cost is Adjusted") = True
  - Incoming path 2: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = False -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = True -> IF ("Cost is Adjusted") = True
  - Incoming path 3: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = False -> IF ("Cost is Adjusted") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyOrderAdjmt
- Source: AllObjects.txt:2759180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = True -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True
    - ModifyOrderAdjmt := ModifyOrderAdjmt OR NOT "Allow Online Adjustment" (source line 2759178)
      - Depends on ModifyOrderAdjmt assigned ModifyOrderAdjmt OR NOT "Allow Online Adjustment" at line 2759178
  - Incoming path 2: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = False -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = True -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True
    - ModifyOrderAdjmt := ModifyOrderAdjmt OR NOT "Allow Online Adjustment" (source line 2759178)
      - Depends on ModifyOrderAdjmt assigned ModifyOrderAdjmt OR NOT "Allow Online Adjustment" at line 2759178
  - Incoming path 3: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = True -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = False -> IF ("Cost is Adjusted") = True -> IF ("Allow Online Adjustment") = True
    - ModifyOrderAdjmt := ModifyOrderAdjmt OR NOT "Allow Online Adjustment" (source line 2759178)
      - Depends on ModifyOrderAdjmt assigned ModifyOrderAdjmt OR NOT "Allow Online Adjustment" at line 2759178
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: OrderType
- Source: AllObjects.txt:2759184
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OrderLineNo = 0
- Source: AllObjects.txt:2759193
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (OrderType IN [ValueEntry."Order Type"::Production,                             ValueEntry."Ord…) = False -> IF (ItemLedgEntryType IN [ValueEntry."Item Ledger Entry Type"::Output,                                V…) = False -> IF ("Cost is Adjusted") = False -> IF ("Allow Online Adjustment") = False -> IF (ModifyOrderAdjmt) = False -> CASE OrderType IN ("Order Type"::Assembly)
    - Unresolved incoming values: OrderLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetupSplitJnlLine

IF condition: Item.GET(ItemJnlLine2."Item No.")
- Source: AllObjects.txt:2758456
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: AllObjects.txt:2758457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Specific
- Source: AllObjects.txt:2758469
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Specific - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationHandling
- Source: AllObjects.txt:2758476
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)
- Source: AllObjects.txt:2758483
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity (Base) [Field 5413, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DisableItemTracking
- Source: AllObjects.txt:2758487
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2758488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2758491
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(ItemTrackingCode."Warranty Date Formula") <> ''
- Source: AllObjects.txt:2758498
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Warranty Date Formula [Field 3, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - Incoming path 2: IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(Item."Expiration Calculation") <> ''
- Source: AllObjects.txt:2758500
- Table field references:
  - Item -> Table 27 (Item).Expiration Calculation [Field 6502, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - Incoming path 3: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * ItemJnlLine2.Quantity < 0
- Source: AllObjects.txt:2758503
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 2: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 3: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: AllObjects.txt:2758504
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2758512
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Warranty Date" = 0D
- Source: AllObjects.txt:2758529
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Warranty Date [Field 40, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Invoice) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetupTempSplitItemJnlLine

IF condition: Invoice
- Source: AllObjects.txt:2759807
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Output Quantity" <> 0
- Source: AllObjects.txt:2759812
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Output Quantity [Field 5846, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True
    - Unresolved incoming values: ItemJnlLine2."Output Quantity"
  - Incoming path 2: IF (Invoice) = False
    - Unresolved incoming values: ItemJnlLine2."Output Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Phys. Inventory"
- Source: AllObjects.txt:2759817
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Phys. Inventory [Field 56, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = True
    - Unresolved incoming values: ItemJnlLine2."Phys. Inventory"
  - Incoming path 2: IF (Invoice) = False -> IF (ItemJnlLine2."Output Quantity" <> 0) = True
    - Unresolved incoming values: ItemJnlLine2."Phys. Inventory"
  - Incoming path 3: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = False
    - Unresolved incoming values: ItemJnlLine2."Phys. Inventory"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FloatingFactor < 1
- Source: AllObjects.txt:2759821
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True
    - FloatingFactor := Quantity / NonDistrQuantity (source line 2759820)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream NonDistrQuantity has no tracked assignment on this path
  - Incoming path 2: IF (Invoice) = False -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True
    - FloatingFactor := Quantity / NonDistrQuantity (source line 2759820)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream NonDistrQuantity has no tracked assignment on this path
  - Incoming path 3: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = False -> IF (ItemJnlLine2."Phys. Inventory") = True
    - FloatingFactor := Quantity / NonDistrQuantity (source line 2759820)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream NonDistrQuantity has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount
- Source: AllObjects.txt:2759846
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True
    - Unresolved incoming values: Quantity, GLSetup."Amount Rounding Precision", Amount
  - Incoming path 2: IF (Invoice) = False -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True
    - Unresolved incoming values: Quantity, GLSetup."Amount Rounding Precision", Amount
  - Incoming path 3: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = False -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True
    - Unresolved incoming values: Quantity, GLSetup."Amount Rounding Precision", Amount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit Amount" = "Unit Cost"
- Source: AllObjects.txt:2759847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True
  - Incoming path 2: IF (Invoice) = False -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True
  - Incoming path 3: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = False -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostItemJnlLine
- Source: AllObjects.txt:2759861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True -> IF ("Unit Amount" = "Unit Cost") = True
    - Unresolved incoming values: PostItemJnlLine
  - Incoming path 2: IF (Invoice) = False -> IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True -> IF ("Unit Amount" = "Unit Cost") = True
    - Unresolved incoming values: PostItemJnlLine
  - Incoming path 3: IF (Invoice) = True -> IF (ItemJnlLine2."Output Quantity" <> 0) = False -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True -> IF ("Unit Amount" = "Unit Cost") = True
    - Unresolved incoming values: PostItemJnlLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.Correction OR "Drop Shipment" OR IsServUndoConsumption
- Source: AllObjects.txt:2759871
- Table field references:
  - TempTrackingSpecification.Correction OR   OR IsServUndoConsumption: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True -> IF ("Unit Amount" = "Unit Cost") = True -> IF (NOT PostItemJnlLine) = True
    - Unresolved incoming values: TempTrackingSpecification.Correction OR   OR IsServUndoConsumption
  - Incoming path 2: IF (ItemJnlLine2."Output Quantity" <> 0) = True -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True -> IF ("Unit Amount" = "Unit Cost") = True -> IF (NOT PostItemJnlLine) = True
    - Unresolved incoming values: TempTrackingSpecification.Correction OR   OR IsServUndoConsumption
  - Incoming path 3: IF (ItemJnlLine2."Output Quantity" <> 0) = False -> IF (ItemJnlLine2."Phys. Inventory") = True -> IF (FloatingFactor < 1) = True -> IF (ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount) = True -> IF ("Unit Amount" = "Unit Cost") = True -> IF (NOT PostItemJnlLine) = True
    - Unresolved incoming values: TempTrackingSpecification.Correction OR   OR IsServUndoConsumption
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetValuationDateAllValueEntrie

IF condition: FINDSET
- Source: AllObjects.txt:2759565
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SplitJnlLine

IF condition: (ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))
- Source: AllObjects.txt:2758550
- Table field references:
  - ItemJnlLine2.Quantity (Base) Serial No.: unresolved (field_not_found)
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Lot No. [Field 6501, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2."Serial No.", ItemJnlLine2."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLine2."Entry Type"::"Negative Adjmt.",              ItemJnlLine2."Entry Type"::Consumption,              ItemJnlLine2."Entry Type"::"Assembly C…
- Source: AllObjects.txt:2758553
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDFIRST
- Source: AllObjects.txt:2758567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostItemJnlLine
- Source: AllObjects.txt:2758584
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True
    - Unresolved incoming values: PostItemJnlLine
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')
- Source: AllObjects.txt:2758588
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlLine2."Item Charge No.", ItemJnlLine2."Job No."
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlLine2."Item Charge No.", ItemJnlLine2."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine2.Correction
- Source: AllObjects.txt:2758589
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = False -> IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) = True
    - Unresolved incoming values: ItemJnlLine2.Correction
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = False -> IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) = True
    - Unresolved incoming values: ItemJnlLine2.Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSplitItemJnlLine.FINDFIRST
- Source: AllObjects.txt:2758593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - Incoming path 3: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = False
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - 8 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Phys. Inventory"
- Source: AllObjects.txt:2758600
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Phys. Inventory [Field 56, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - Incoming path 3: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = False -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.TouchEntry

IF condition: NOT TouchedItemLedgerEntries.INSERT
- Source: AllObjects.txt:2759489
- Table field references:
  - TouchedItemLedgerEntries.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TouchedItemLedgerEntries.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.TouchItemEntryCost

IF condition: NOT IsAdjustment
- Source: AllObjects.txt:2759503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.TransReserveFromJobPlanningLine

IF condition: JobPlanningLine."Remaining Qty. (Base)" >= ToItemJnlLine."Quantity (Base)"
- Source: AllObjects.txt:2759776
- Table field references:
  - JobPlanningLine.Remaining Qty. (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine."Remaining Qty. (Base)", ToItemJnlLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UnApply

IF condition: NOT InventoryPeriod.IsValidDate(Application."Posting Date")
- Source: AllObjects.txt:2756319
- Table field references:
  - Application -> Table 339 (Item Application Entry).Posting Date [Field 21, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Application."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Application."Item Ledger Entry No." = Application."Inbound Item Entry No."
- Source: AllObjects.txt:2756326
- Table field references:
  - Application -> Table 339 (Item Application Entry).Item Ledger Entry No. [Field 2, Integer]
  - Application -> Table 339 (Item Application Entry).Inbound Item Entry No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True
    - Unresolved incoming values: Application."Item Ledger Entry No.", Application."Inbound Item Entry No."
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = False
    - Unresolved incoming values: Application."Item Ledger Entry No.", Application."Inbound Item Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry1.Correction
- Source: AllObjects.txt:2756327
- Table field references:
  - ItemLedgEntry1 -> Table 32 (Item Ledger Entry).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True
    - Unresolved incoming values: ItemLedgEntry1.Correction
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = False -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True
    - Unresolved incoming values: ItemLedgEntry1.Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Application."Item Ledger Entry No." = Application."Outbound Item Entry No."
- Source: AllObjects.txt:2756329
- Table field references:
  - Application -> Table 339 (Item Application Entry).Item Ledger Entry No. [Field 2, Integer]
  - Application -> Table 339 (Item Application Entry).Outbound Item Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True
    - Unresolved incoming values: Application."Item Ledger Entry No.", Application."Outbound Item Entry No."
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = False -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True
    - Unresolved incoming values: Application."Item Ledger Entry No.", Application."Outbound Item Entry No."
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = False
    - Unresolved incoming values: Application."Item Ledger Entry No.", Application."Outbound Item Entry No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.Correction
- Source: AllObjects.txt:2756330
- Table field references:
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True
    - Unresolved incoming values: ItemLedgEntry2.Correction
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = False -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True
    - Unresolved incoming values: ItemLedgEntry2.Correction
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = False -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True
    - Unresolved incoming values: ItemLedgEntry2.Correction
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment"
- Source: AllObjects.txt:2756333
- Table field references:
  - ItemLedgEntry1 -> Table 32 (Item Ledger Entry).Drop Shipment [Field 47, Boolean]
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Drop Shipment [Field 47, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True
    - Unresolved incoming values: ItemLedgEntry1."Drop Shipment", ItemLedgEntry2."Drop Shipment"
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = False -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True
    - Unresolved incoming values: ItemLedgEntry1."Drop Shipment", ItemLedgEntry2."Drop Shipment"
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = False -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True
    - Unresolved incoming values: ItemLedgEntry1."Drop Shipment", ItemLedgEntry2."Drop Shipment"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer
- Source: AllObjects.txt:2756336
- Table field references:
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True -> IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") = True
    - Unresolved incoming values: ItemLedgEntry2."Entry Type"
  - Incoming path 2: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = False -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True -> IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") = True
    - Unresolved incoming values: ItemLedgEntry2."Entry Type"
  - Incoming path 3: IF (NOT InventoryPeriod.IsValidDate(Application."Posting Date")) = True -> IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = False -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True -> IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") = True
    - Unresolved incoming values: ItemLedgEntry2."Entry Type"
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry1."Applies-to Entry" = ItemLedgEntry2."Entry No."
- Source: AllObjects.txt:2756345
- Table field references:
  - ItemLedgEntry1 -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True -> IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") = True -> IF (ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer) = True
    - Unresolved incoming values: ItemLedgEntry1."Applies-to Entry", ItemLedgEntry2."Entry No."
  - Incoming path 2: IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = True -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True -> IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") = True -> IF (ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer) = True
    - Unresolved incoming values: ItemLedgEntry1."Applies-to Entry", ItemLedgEntry2."Entry No."
  - Incoming path 3: IF (Application."Item Ledger Entry No." = Application."Inbound Item Entry No.") = True -> IF (ItemLedgEntry1.Correction) = False -> IF (Application."Item Ledger Entry No." = Application."Outbound Item Entry No.") = True -> IF (ItemLedgEntry2.Correction) = True -> IF (ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment") = True -> IF (ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer) = True
    - Unresolved incoming values: ItemLedgEntry1."Applies-to Entry", ItemLedgEntry2."Entry No."
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No."
- Source: AllObjects.txt:2756348
- Table field references:
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
  - ItemLedgEntry1 -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ItemLedgEntry2."Applies-to Entry", ItemLedgEntry1."Entry No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: ItemLedgEntry2."Applies-to Entry", ItemLedgEntry1."Entry No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: ItemLedgEntry2."Applies-to Entry", ItemLedgEntry1."Entry No."
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Application.CostApplication
- Source: AllObjects.txt:2756352
- Table field references:
  - Application.CostApplication: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE 
    - Unresolved incoming values: Application.CostApplication
  - Incoming path 2: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE 
    - Unresolved incoming values: Application.CostApplication
  - Incoming path 3: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE 
    - Unresolved incoming values: Application.CostApplication
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)
- Source: AllObjects.txt:2756362
- Table field references:
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Shipped Qty. Not Returned [Field 5818, Decimal]
  - ItemLedgEntry2 -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False
    - ItemLedgEntry2."Shipped Qty. Not Returned" := ItemLedgEntry2."Shipped Qty. Not Returned" - ABS(Application.Quantity) (source line 2756361)
      - Depends on ItemLedgEntry2."Shipped Qty. Not Returned" assigned ItemLedgEntry2."Shipped Qty. Not Returned" - ABS(Application.Quantity) at line 2756361
      - Upstream Application.Quantity has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntry2.Quantity
  - Incoming path 2: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False
    - ItemLedgEntry2."Shipped Qty. Not Returned" := ItemLedgEntry2."Shipped Qty. Not Returned" - ABS(Application.Quantity) (source line 2756361)
      - Depends on ItemLedgEntry2."Shipped Qty. Not Returned" assigned ItemLedgEntry2."Shipped Qty. Not Returned" - ABS(Application.Quantity) at line 2756361
      - Upstream Application.Quantity has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntry2.Quantity
  - Incoming path 3: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False
    - ItemLedgEntry2."Shipped Qty. Not Returned" := ItemLedgEntry2."Shipped Qty. Not Returned" - ABS(Application.Quantity) (source line 2756361)
      - Depends on ItemLedgEntry2."Shipped Qty. Not Returned" assigned ItemLedgEntry2."Shipped Qty. Not Returned" - ABS(Application.Quantity) at line 2756361
      - Upstream Application.Quantity has no tracked assignment on this path
    - Unresolved incoming values: ItemLedgEntry2.Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Application.Quantity > 0
- Source: AllObjects.txt:2756367
- Table field references:
  - Application -> Table 339 (Item Application Entry).Quantity [Field 11, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False -> IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) = True -> CASE 
    - Unresolved incoming values: Application.Quantity
  - Incoming path 2: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False -> IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) = True -> CASE 
    - Unresolved incoming values: Application.Quantity
  - Incoming path 3: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False -> IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) = True -> CASE 
    - Unresolved incoming values: Application.Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ZeroApplication(Application."Item Ledger Entry No.")
- Source: AllObjects.txt:2756368
- Table field references:
  - Application -> Table 339 (Item Application Entry).Item Ledger Entry No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False -> IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) = True -> CASE  -> IF (Application.Quantity > 0) = True
    - Unresolved incoming values: Application."Item Ledger Entry No."
  - Incoming path 2: IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False -> IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) = True -> CASE  -> IF (Application.Quantity > 0) = True
    - Unresolved incoming values: Application."Item Ledger Entry No."
  - Incoming path 3: IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = False -> IF (ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity)) = True -> CASE  -> IF (Application.Quantity > 0) = True
    - Unresolved incoming values: Application."Item Ledger Entry No."
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Average
- Source: AllObjects.txt:2756375
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Average - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = True -> CASE 
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = True -> CASE 
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = True -> CASE 
    - Unresolved incoming values: Item."Costing Method"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Application.Fixed
- Source: AllObjects.txt:2756376
- Table field references:
  - Application.Fixed: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = True -> CASE  -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True
    - Unresolved incoming values: Application.Fixed
  - Incoming path 2: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = True -> CASE  -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True
    - Unresolved incoming values: Application.Fixed
  - Incoming path 3: CASE  -> IF (ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No.") = True -> CASE  -> IF (NOT Application.CostApplication) = True -> CASE  -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True
    - Unresolved incoming values: Application.Fixed
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Application."Outbound Item Entry No." <> 0
- Source: AllObjects.txt:2756381
- Table field references:
  - Application -> Table 339 (Item Application Entry).Outbound Item Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Application.CostApplication) = True -> CASE  -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (Application.Fixed) = True -> CASE  -> CASE 
    - Unresolved incoming values: Application."Outbound Item Entry No."
  - Incoming path 2: IF (NOT Application.CostApplication) = True -> CASE  -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (Application.Fixed) = True -> CASE  -> CASE 
    - Unresolved incoming values: Application."Outbound Item Entry No."
  - Incoming path 3: IF (NOT Application.CostApplication) = True -> CASE  -> IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (Application.Fixed) = True -> CASE  -> CASE 
    - Unresolved incoming values: Application."Outbound Item Entry No."
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Valuationdate = 0D
- Source: AllObjects.txt:2756386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (Application.Fixed) = True -> CASE  -> CASE  -> IF (Application."Outbound Item Entry No." <> 0) = True -> CASE 
    - Valuationdate := GetMaxAppliedValuationdate(CostItemLedgEntry) (source line 2756385)
      - Upstream CostItemLedgEntry has no tracked assignment on this path
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Average) = True -> IF (Application.Fixed) = True -> CASE  -> CASE  -> IF (Application."Outbound Item Entry No." <> 0) = True -> CASE 
    - Valuationdate := GetMaxAppliedValuationdate(CostItemLedgEntry) (source line 2756385)
      - Upstream CostItemLedgEntry has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - Valuationdate := GetMaxAppliedValuationdate(CostItemLedgEntry) (source line 2756385)
      - Upstream CostItemLedgEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UndoQuantityPosting

IF condition: ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                                       ItemJnlLine."Entry Type"::"Assembly Output"]
- Source: AllObjects.txt:2758784
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Assembly Output - unverified; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Applies-to Entry" <> 0
- Source: AllObjects.txt:2758789
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Applies-to Entry [Field 29, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True
    - Unresolved incoming values: ItemJnlLine."Applies-to Entry"
  - Incoming path 2: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = False
    - Unresolved incoming values: ItemJnlLine."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldItemLedgEntry.Positive
- Source: AllObjects.txt:2758791
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: OldItemLedgEntry.Positive
  - Incoming path 2: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = False -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: OldItemLedgEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(OldItemLedgEntry."Item No.")
- Source: AllObjects.txt:2758796
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True
    - Unresolved incoming values: OldItemLedgEntry."Item No."
  - Incoming path 2: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = False -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True
    - Unresolved incoming values: OldItemLedgEntry."Item No."
  - Incoming path 3: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = False
    - Unresolved incoming values: OldItemLedgEntry."Item No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldValueEntry2.FINDSET
- Source: AllObjects.txt:2758812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True
    - Unresolved incoming values: OldValueEntry2.FINDSET
  - Incoming path 2: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = False -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True
    - Unresolved incoming values: OldValueEntry2.FINDSET
  - Incoming path 3: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = False -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True
    - Unresolved incoming values: OldValueEntry2.FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldItemLedgEntry."Invoiced Quantity" = 0
- Source: AllObjects.txt:2758820
- Table field references:
  - OldItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True
    - Unresolved incoming values: OldItemLedgEntry."Invoiced Quantity"
  - Incoming path 2: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = False -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True
    - Unresolved incoming values: OldItemLedgEntry."Invoiced Quantity"
  - Incoming path 3: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = False -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True
    - Unresolved incoming values: OldItemLedgEntry."Invoiced Quantity"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.Quantity > 0
- Source: AllObjects.txt:2758838
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True -> IF (OldItemLedgEntry."Invoiced Quantity" = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - Incoming path 2: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = False -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True -> IF (OldItemLedgEntry."Invoiced Quantity" = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - Incoming path 3: IF (ItemJnlLine."Entry Type" IN [ItemJnlLine."Entry Type"::"Assembly Consumption",                     …) = True -> IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = False -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True -> IF (OldItemLedgEntry."Invoiced Quantity" = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine.IsATOCorrection
- Source: AllObjects.txt:2758842
- Table field references:
  - ItemJnlLine.IsATOCorrection: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True -> IF (OldItemLedgEntry."Invoiced Quantity" = 0) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: ItemJnlLine.IsATOCorrection
  - Incoming path 2: IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = True -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True -> IF (OldItemLedgEntry."Invoiced Quantity" = 0) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: ItemJnlLine.IsATOCorrection
  - Incoming path 3: IF (ItemJnlLine."Applies-to Entry" <> 0) = True -> IF (NOT OldItemLedgEntry.Positive) = False -> IF (Item.GET(OldItemLedgEntry."Item No.")) = True -> IF (OldValueEntry2.FINDSET) = True -> IF (OldItemLedgEntry."Invoiced Quantity" = 0) = True -> IF (GlobalItemLedgEntry.Quantity > 0) = True
    - Unresolved incoming values: ItemJnlLine.IsATOCorrection
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewItemLedgEntry.Positive
- Source: AllObjects.txt:2758850
- Table field references:
  - NewItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: NewItemLedgEntry.Positive
  - Incoming path 2: CASE 
    - Unresolved incoming values: NewItemLedgEntry.Positive
  - Incoming path 3: CASE 
    - Unresolved incoming values: NewItemLedgEntry.Positive
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateItemApplnEntry

IF condition: NOT ISEMPTY
- Source: AllObjects.txt:2757279
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateItemLedgEntry

IF condition: Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              (Item.Type = Item.Type::Inventory)
- Source: AllObjects.txt:2757776
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Inventory - resolved; allowed values: Inventory, Service
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, Quantity, Item.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."Item Charge No." = '') AND              (ItemJnlLine.Quantity = 0) AND (ValueEntry."Invoiced Quantity" <> 0)
- Source: AllObjects.txt:2757783
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
  - ValueEntry -> Table 5802 (Value Entry).Invoiced Quantity [Field 14, Decimal]
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True
    - Unresolved incoming values: ValueEntry."Entry Type", ItemJnlLine."Item Charge No.", ItemJnlLine.Quantity, ValueEntry."Invoiced Quantity"
  - Incoming path 2: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = False
    - Unresolved incoming values: ValueEntry."Entry Type", ItemJnlLine."Item Charge No.", ItemJnlLine.Quantity, ValueEntry."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Invoiced Quantity" <> 0
- Source: AllObjects.txt:2757787
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True
    - Unresolved incoming values: ValueEntry."Invoiced Quantity"
  - Incoming path 2: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = False -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True
    - Unresolved incoming values: ValueEntry."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Invoiced Quantity") > ABS(Quantity)
- Source: AllObjects.txt:2757789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = False -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND                NOT "Completely Invoiced"
- Source: AllObjects.txt:2757795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = False -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = False
    - Unresolved incoming values: Quantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Last Invoice Date" < ValueEntry."Posting Date"
- Source: AllObjects.txt:2757803
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Posting Date [Field 3, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True
    - Unresolved incoming values: ValueEntry."Posting Date"
  - Incoming path 2: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = False -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True
    - Unresolved incoming values: ValueEntry."Posting Date"
  - Incoming path 3: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = False -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True
    - Unresolved incoming values: ValueEntry."Posting Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Applies-from Entry" <> 0
- Source: AllObjects.txt:2757808
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Applies-from Entry [Field 5807, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True
    - Unresolved incoming values: ItemJnlLine."Applies-from Entry"
  - Incoming path 2: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = False -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True
    - Unresolved incoming values: ItemJnlLine."Applies-from Entry"
  - Incoming path 3: IF (Positive AND (Quantity <> "Remaining Quantity") AND NOT "Applied Entry to Adjust" AND              …) = True -> IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = False -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True
    - Unresolved incoming values: ItemJnlLine."Applies-from Entry"
  - 23 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ValueEntry."Source Code" = SourceCodeSetup."Adjust Cost") AND NOT "Applied Entry to Adjust"
- Source: AllObjects.txt:2757812
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Source Code [Field 25, Code10]
  - SourceCodeSetup -> Table 242 (Source Code Setup).Adjust Cost [Field 5801, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True -> IF (ItemJnlLine."Applies-from Entry" <> 0) = True
    - Unresolved incoming values: ValueEntry."Source Code", SourceCodeSetup."Adjust Cost"
  - Incoming path 2: IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True -> IF (ItemJnlLine."Applies-from Entry" <> 0) = True
    - Unresolved incoming values: ValueEntry."Source Code", SourceCodeSetup."Adjust Cost"
  - Incoming path 3: IF ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND              (ItemJnlLine."I…) = True -> IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = False -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True -> IF (ItemJnlLine."Applies-from Entry" <> 0) = True
    - Unresolved incoming values: ValueEntry."Source Code", SourceCodeSetup."Adjust Cost"
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive OR ItemApplnEntry.AppliedInbndEntryExists("Entry No.",TRUE) OR              ItemApplnEntry.AppliedInbndTransEntryExists("Entry No.",TRUE)
- Source: AllObjects.txt:2757813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True -> IF (ItemJnlLine."Applies-from Entry" <> 0) = True -> IF ((ValueEntry."Source Code" = SourceCodeSetup."Adjust Cost") AND NOT "Applied Entry to Adjust") = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = True -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True -> IF (ItemJnlLine."Applies-from Entry" <> 0) = True -> IF ((ValueEntry."Source Code" = SourceCodeSetup."Adjust Cost") AND NOT "Applied Entry to Adjust") = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (ValueEntry."Invoiced Quantity" <> 0) = True -> IF (ABS("Invoiced Quantity") > ABS(Quantity)) = False -> IF (("Entry Type" <> "Entry Type"::Output) AND                ("Invoiced Quantity" = Quantity) AND     …) = True -> IF ("Last Invoice Date" < ValueEntry."Posting Date") = True -> IF (ItemJnlLine."Applies-from Entry" <> 0) = True -> IF ((ValueEntry."Source Code" = SourceCodeSetup."Adjust Cost") AND NOT "Applied Entry to Adjust") = True
    - Unresolved incoming values: Positive
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateLinkedValuationDate

IF condition: FINDSET
- Source: AllObjects.txt:2758051
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirCostValueEntry."Valuation Date" < FromValuationDate
- Source: AllObjects.txt:2758055
- Table field references:
  - DirCostValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: DirCostValueEntry."Valuation Date", FromValuationDate
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: DirCostValueEntry."Valuation Date", FromValuationDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateLinkedValuationUnapply

IF condition: FIND('-')
- Source: AllObjects.txt:2758079
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirCostValueEntry."Valuation Date" < FromValuationDate
- Source: AllObjects.txt:2758083
- Table field references:
  - DirCostValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: DirCostValueEntry."Valuation Date", FromValuationDate
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: DirCostValueEntry."Valuation Date", FromValuationDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromValuationDate < DirCostValueEntry."Valuation Date"
- Source: AllObjects.txt:2758090
- Table field references:
  - DirCostValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (DirCostValueEntry."Valuation Date" < FromValuationDate) = False
    - FromValuationDate := GetMaxAppliedValuationdate(ItemLedgerEntry) (source line 2758089)
      - Upstream ItemLedgerEntry has no tracked assignment on this path
    - Unresolved incoming values: DirCostValueEntry."Valuation Date"
  - Incoming path 2: IF (FIND('-')) = False -> IF (DirCostValueEntry."Valuation Date" < FromValuationDate) = False
    - FromValuationDate := GetMaxAppliedValuationdate(ItemLedgerEntry) (source line 2758089)
      - Upstream ItemLedgerEntry has no tracked assignment on this path
    - Unresolved incoming values: DirCostValueEntry."Valuation Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateOrigAppliedFromEntry

IF condition: ItemApplEntry.FINDSET
- Source: AllObjects.txt:2758970
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemApplEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateOutboundItemLedgEntry

IF condition: Quantity > 0
- Source: AllObjects.txt:2757846
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.Quantity < 0
- Source: AllObjects.txt:2757848
- Table field references:
  - GlobalItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
  - Incoming path 2: IF (Quantity > 0) = False
    - Unresolved incoming values: GlobalItemLedgEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipped Qty. Not Returned" > 0
- Source: AllObjects.txt:2757852
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True -> IF (GlobalItemLedgEntry.Quantity < 0) = True
  - Incoming path 2: IF (Quantity > 0) = False -> IF (GlobalItemLedgEntry.Quantity < 0) = True
  - Incoming path 3: IF (Quantity > 0) = True -> IF (GlobalItemLedgEntry.Quantity < 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateOutputEntryAndChain

IF condition: TempValueEntry.FIND('-')
- Source: AllObjects.txt:2759690
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Valuation Date" < ValuationDate
- Source: AllObjects.txt:2759693
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempValueEntry.FIND('-')) = True
    - Unresolved incoming values: ValueEntry."Valuation Date", ValuationDate
  - Incoming path 2: IF (TempValueEntry.FIND('-')) = False
    - Unresolved incoming values: ValueEntry."Valuation Date", ValuationDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No."
- Source: AllObjects.txt:2759694
- Table field references:
  - TempValueEntry -> Table 5802 (Value Entry).Item Ledger Entry No. [Field 11, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempValueEntry.FIND('-')) = True -> IF (ValueEntry."Valuation Date" < ValuationDate) = True
    - Unresolved incoming values: ItemLedgerEntryNo, TempValueEntry."Item Ledger Entry No."
  - Incoming path 2: IF (TempValueEntry.FIND('-')) = False -> IF (ValueEntry."Valuation Date" < ValuationDate) = True
    - Unresolved incoming values: ItemLedgerEntryNo, TempValueEntry."Item Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Entry No." = DirCostValueEntry."Entry No."
- Source: AllObjects.txt:2759701
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry No. [Field 1, Integer]
  - DirCostValueEntry -> Table 5802 (Value Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempValueEntry.FIND('-')) = True -> IF (ValueEntry."Valuation Date" < ValuationDate) = True -> IF (ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No.") = True
    - Unresolved incoming values: ValueEntry."Entry No.", DirCostValueEntry."Entry No."
  - Incoming path 2: IF (TempValueEntry.FIND('-')) = False -> IF (ValueEntry."Valuation Date" < ValuationDate) = True -> IF (ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No.") = True
    - Unresolved incoming values: ValueEntry."Entry No.", DirCostValueEntry."Entry No."
  - Incoming path 3: IF (TempValueEntry.FIND('-')) = True -> IF (ValueEntry."Valuation Date" < ValuationDate) = True -> IF (ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No.") = False
    - Unresolved incoming values: ValueEntry."Entry No.", DirCostValueEntry."Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateProdOrderLine

IF condition: "Finished Qty. (Base)" < 0
- Source: AllObjects.txt:2755808
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Qty. (Base)" < 0
- Source: AllObjects.txt:2755811
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Finished Qty. (Base)" < 0) = True
  - Incoming path 2: IF ("Finished Qty. (Base)" < 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReTrack
- Source: AllObjects.txt:2755816
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Finished Qty. (Base)" < 0) = True -> IF ("Remaining Qty. (Base)" < 0) = True
    - Unresolved incoming values: ReTrack
  - Incoming path 2: IF ("Finished Qty. (Base)" < 0) = False -> IF ("Remaining Qty. (Base)" < 0) = True
    - Unresolved incoming values: ReTrack
  - Incoming path 3: IF ("Finished Qty. (Base)" < 0) = True -> IF ("Remaining Qty. (Base)" < 0) = False
    - Unresolved incoming values: ReTrack
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateUnitCost

IF condition: NOT Item.FIND
- Source: AllObjects.txt:2756278
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Item Ledger Entry Type"::"Positive Adjmt.",                "Item Ledger Entry Type"::Output,                "Item Ledger Entry Type"::"Assembly…
- Source: AllObjects.txt:2756281
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Value Entry Type [Field 5800, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
  - Item -> Table 27 (Item).Inventory Value Zero [Field 5409, Boolean]
- Option member: Value Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.FIND) = True
    - Unresolved incoming values: ItemJnlLine."Value Entry Type", ItemJnlLine."Item Charge No.", Item."Inventory Value Zero"
  - Incoming path 2: IF (NOT Item.FIND) = False
    - Unresolved incoming values: ItemJnlLine."Value Entry Type", ItemJnlLine."Item Charge No.", Item."Inventory Value Zero"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Drop Shipment"
- Source: AllObjects.txt:2756296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.FIND) = True -> IF (("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Ite…) = True
  - Incoming path 2: IF (NOT Item.FIND) = False -> IF (("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Ite…) = True
  - Incoming path 3: IF (NOT Item.FIND) = True -> IF (("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Ite…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastDirectCost <> 0
- Source: AllObjects.txt:2756297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.FIND) = True -> IF (("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Ite…) = True -> IF ("Drop Shipment") = True
    - LastDirectCost := ROUND(                 (ItemJnlLine.Amount + ItemJnlLine."Discount Amount") / "Invoiced Quantity",                 GLSetup."Unit-Amount Rounding Precision") (source line 2756292)
      - Upstream ItemJnlLine.Amount has no tracked assignment on this path
      - Upstream ItemJnlLine."Discount Amount" has no tracked assignment on this path
  - Incoming path 2: IF (NOT Item.FIND) = False -> IF (("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Ite…) = True -> IF ("Drop Shipment") = True
    - LastDirectCost := ROUND(                 (ItemJnlLine.Amount + ItemJnlLine."Discount Amount") / "Invoiced Quantity",                 GLSetup."Unit-Amount Rounding Precision") (source line 2756292)
      - Upstream ItemJnlLine.Amount has no tracked assignment on this path
      - Upstream ItemJnlLine."Discount Amount" has no tracked assignment on this path
  - Incoming path 3: IF (NOT Item.FIND) = True -> IF (("Item Ledger Entry Type" IN               ["Item Ledger Entry Type"::Purchase,                "Ite…) = False -> IF ("Drop Shipment") = True
    - Unresolved incoming values: LastDirectCost
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateValuationDate

IF condition: FromInbound
- Source: AllObjects.txt:2758107
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromInbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToValueEntry2."Valuation Date" < FromValuationDate
- Source: AllObjects.txt:2758108
- Table field references:
  - ToValueEntry2 -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromInbound) = True
    - Unresolved incoming values: ToValueEntry2."Valuation Date", FromValuationDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.UpdateValuedByAverageCost

IF condition: CostItemLedgEntryNo = 0
- Source: AllObjects.txt:2759455
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.ValuateAppliedAvgEntry

IF condition: Item."Inventory Value Zero"
- Source: AllObjects.txt:2757918
- Table field references:
  - Item -> Table 27 (Item).Inventory Value Zero [Field 5409, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Inventory Value Zero"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer
- Source: AllObjects.txt:2757922
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Inventory Value Zero") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)
- Source: AllObjects.txt:2757923
- Table field references:
  - InvtSetup -> Table 313 (Inventory Setup).Average Cost Calc. Type [Field 5804, Option]
- Option member: Average Cost Calc. Type::Item - resolved; allowed values: [, Item, Item & Location & Variant]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True
    - Unresolved incoming values: SKUExists, InvtSetup."Average Cost Calc. Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2757930
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True -> IF (SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True -> IF (SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Source Currency Code" = GLSetup."Additional Reporting Currency") AND                  ("Item Ledger Entry Type" <> "Item Ledger Entry Type"::Transfer)
- Source: AllObjects.txt:2757931
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Source Currency Code [Field 73, Code10]
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True -> IF (SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)) = True -> IF (GLSetup."Additional Reporting Currency" <> '') = True
    - Unresolved incoming values: ItemJnlLine."Source Currency Code", GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True -> IF (SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True
    - Unresolved incoming values: ItemJnlLine."Source Currency Code", GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True
    - Unresolved incoming values: ItemJnlLine."Source Currency Code", GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Expected Cost"
- Source: AllObjects.txt:2757945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Inventory Value Zero") = True
  - Incoming path 2: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True -> IF (SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)) = True -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> IF ((ItemJnlLine."Source Currency Code" = GLSetup."Additional Reporting Currency") AND                 …) = True
  - Incoming path 3: IF (Item."Inventory Value Zero") = False -> IF ("Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer) = True -> IF (SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item)) = False -> IF (GLSetup."Additional Reporting Currency" <> '') = True -> IF ((ItemJnlLine."Source Currency Code" = GLSetup."Additional Reporting Currency") AND                 …) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.VerifyInvoicedQty

IF condition: NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Purchase))
- Source: AllObjects.txt:2759747
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Drop Shipment [Field 47, Boolean]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgerEntry."Drop Shipment", ItemLedgerEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplnEntry.FINDSET
- Source: AllObjects.txt:2759753
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Typ…) = True
    - Unresolved incoming values: ItemApplnEntry.FINDSET
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Typ…) = False
    - Unresolved incoming values: ItemApplnEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty)
- Source: AllObjects.txt:2759758
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Typ…) = True -> IF (ItemApplnEntry.FINDSET) = True
    - Unresolved incoming values: ItemLedgerEntry."Invoiced Quantity", TotalInvoicedQty
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Typ…) = False -> IF (ItemApplnEntry.FINDSET) = True
    - Unresolved incoming values: ItemLedgerEntry."Invoiced Quantity", TotalInvoicedQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry."Item Tracking" = ItemLedgerEntry."Item Tracking"::None
- Source: AllObjects.txt:2759760
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Item Tracking [Field 6510, Option]
- Option member: Item Tracking::None - resolved; allowed values: None, Lot No., Lot and Serial No., Serial No.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Typ…) = True -> IF (ItemApplnEntry.FINDSET) = True -> IF (ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty)) = True
    - Unresolved incoming values: ItemLedgerEntry."Item Tracking"
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Typ…) = False -> IF (ItemApplnEntry.FINDSET) = True -> IF (ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty)) = True
    - Unresolved incoming values: ItemLedgerEntry."Item Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5837.CalcACYAmt

IF condition: NOT InitCodeunit
- Source: AllObjects.txt:2902377
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InitCodeunit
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

### Codeunit 6500.ExistingExpirationDateAndQty

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: AllObjects.txt:2925377
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2925381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumNewLotOnTrackingSpec

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2925512
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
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

### Codeunit 99000831.CloseSurplusTrackingEntry

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect
- Source: AllObjects.txt:3003129
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Prospect - unverified; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus
- Source: AllObjects.txt:3003133
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: AllObjects.txt:3012770
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: AllObjects.txt:3012774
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
- Source: AllObjects.txt:3012777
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
- Source: AllObjects.txt:3012778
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
- Source: AllObjects.txt:3012781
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
- Source: AllObjects.txt:3012783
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
- Source: AllObjects.txt:3012790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 3012788)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 3012788)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 3012788)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: AllObjects.txt:3012798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3012795)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3012795)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3012795)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: AllObjects.txt:3012799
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
- Source: AllObjects.txt:3012803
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

### Codeunit 99000845.ClearSurplus

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: AllObjects.txt:3012698
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: AllObjects.txt:3012703
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry2.FINDSET
- Source: AllObjects.txt:3012705
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ReservEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDSET
- Source: AllObjects.txt:3012715
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (NOT ReservEntry2.FINDSET) = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (NOT ReservEntry2.FINDSET) = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - Incoming path 3: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (NOT ReservEntry2.FINDSET) = False
    - Unresolved incoming values: ReservEntry2.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDSET
- Source: AllObjects.txt:3012721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (NOT ReservEntry2.FINDSET) = True -> IF (ReservEntry2.FINDSET) = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (NOT ReservEntry2.FINDSET) = True -> IF (ReservEntry2.FINDSET) = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - Incoming path 3: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (NOT ReservEntry2.FINDSET) = False -> IF (ReservEntry2.FINDSET) = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - 9 additional incoming paths omitted.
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

### Codeunit 99000845.SetItemLedgEntry

IF condition: Positive
- Source: AllObjects.txt:3010629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Positive := ForItemLedgEntry."Remaining Quantity" <= 0 (source line 3010627)
      - Upstream ForItemLedgEntry."Remaining Quantity" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: AllObjects.txt:69788
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: AllObjects.txt:69800
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: AllObjects.txt:69810
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69896
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69915
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 339.CheckIsCyclicalLoop

IF condition: CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No."
- Source: AllObjects.txt:72101
- Table field references:
  - CheckItemLedgEntry -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
  - FromItemLedgEntry -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckItemLedgEntry."Entry No.", FromItemLedgEntry."Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromItemLedgEntry.Positive
- Source: AllObjects.txt:72106
- Table field references:
  - FromItemLedgEntry -> Table 32 (Item Ledger Entry).Positive [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True
    - Unresolved incoming values: FromItemLedgEntry.Positive
  - Incoming path 2: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = False
    - Unresolved incoming values: FromItemLedgEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")
- Source: AllObjects.txt:72107
- Table field references:
  - FromItemLedgEntry -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry."Entry No."
  - Incoming path 2: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = False -> IF (FromItemLedgEntry.Positive) = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry."Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption
- Source: AllObjects.txt:72111
- Table field references:
  - FromItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True
    - Unresolved incoming values: FromItemLedgEntry."Entry Type"
  - Incoming path 2: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = False -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True
    - Unresolved incoming values: FromItemLedgEntry."Entry Type"
  - Incoming path 3: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = False
    - Unresolved incoming values: FromItemLedgEntry."Entry Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)
- Source: AllObjects.txt:72112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry
  - Incoming path 2: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = False -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry
  - Incoming path 3: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = False -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::"Assembly Consumption"
- Source: AllObjects.txt:72114
- Table field references:
  - FromItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True -> IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) = True
    - Unresolved incoming values: FromItemLedgEntry."Entry Type"
  - Incoming path 2: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = False -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True -> IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) = True
    - Unresolved incoming values: FromItemLedgEntry."Entry Type"
  - Incoming path 3: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = False -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True -> IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) = True
    - Unresolved incoming values: FromItemLedgEntry."Entry Type"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckCyclicAsmCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)
- Source: AllObjects.txt:72115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True -> IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::"Assembly Consumption") = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry
  - Incoming path 2: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = False -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True -> IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::"Assembly Consumption") = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry
  - Incoming path 3: IF (CheckItemLedgEntry."Entry No." = FromItemLedgEntry."Entry No.") = True -> IF (FromItemLedgEntry.Positive) = True -> IF (CheckCyclicFwdToAppliedOutbnds(CheckItemLedgEntry,FromItemLedgEntry."Entry No.")) = False -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::Consumption) = True -> IF (CheckCyclicProdCyclicalLoop(CheckItemLedgEntry,FromItemLedgEntry)) = True -> IF (FromItemLedgEntry."Entry Type" = FromItemLedgEntry."Entry Type"::"Assembly Consumption") = True
    - Unresolved incoming values: CheckItemLedgEntry, FromItemLedgEntry
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.IsReclass

IF condition: (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer) AND          ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Transfer) OR (ItemJnlLine."Order No." = ''))
- Source: AllObjects.txt:36842
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order Type [Field 90, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Order Type::Transfer - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Entry Type", ItemJnlLine."Order Type", ItemJnlLine."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 25 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 14 — Location | READ | 16 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 34 | 1 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 177 | 1 |
| Table 336 — Tracking Specification | READ | 44 | 0 |
| Table 337 — Reservation Entry | READ | 343 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 53 | 0 |
| Table 343 — Item Application Entry History | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 3 | 1 |
| Table 37 — Sales Line | READ | 34 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 29 | 0 |
| Table 4 — Currency | READ | 4 | 0 |
| Table 46 — Item Register | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 5 | 0 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 7 | 0 |
| Table 5406 — Prod. Order Line | READ | 31 | 0 |
| Table 5407 — Prod. Order Component | READ | 33 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 22 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 22 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 30 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 22 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 93 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | READ | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 27 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 5 | 1 |
| Table 6504 — Serial No. Information | READ | 6 | 0 |
| Table 6505 — Lot No. Information | READ | 6 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 7312 — Warehouse Entry | READ | 8 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 23 | 1 |
| Table 900 — Assembly Header | READ | 24 | 0 |
| Table 901 — Assembly Line | READ | 22 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 5 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 10 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 5 | 0 |
| Table 99000829 — Planning Component | READ | 15 | 0 |
| Table 99000849 — Action Message Entry | READ | 33 | 0 |
| Table 1003 — Job Planning Line | REF | 10 | 0 |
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
| Table 13 — Salesperson/Purchaser | REF | 5 | 0 |
| Table 210 — Job Journal Line | REF | 5 | 0 |
| Table 246 — Requisition Line | REF | 12 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 32 — Item Ledger Entry | REF | 24 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 26 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 25 | 0 |
| Table 5406 — Prod. Order Line | REF | 25 | 0 |
| Table 5407 — Prod. Order Component | REF | 32 | 0 |
| Table 5741 — Transfer Line | REF | 23 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 17 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 18 | 0 |
| Table 900 — Assembly Header | REF | 16 | 0 |
| Table 901 — Assembly Line | REF | 18 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 5 | 0 |
| Table 99000829 — Planning Component | REF | 13 | 0 |
| Table 14 — Location | RELATION | 12 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 5 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 233 — Item Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 22 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 5 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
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
| Table 7354 — Bin | RELATION | 3 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 82 — Item Journal Template | RELATION | 1 | 0 |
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
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 7 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 113 — Sales Invoice Line | VAR | 2 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 14 — Location | VAR | 13 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 2 | 0 |
| Table 210 — Job Journal Line | VAR | 5 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 8 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 22 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 138 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 36 | 0 |
| Table 337 — Reservation Entry | VAR | 170 | 1 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 23 | 0 |
| Table 343 — Item Application Entry History | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 3 | 1 |
| Table 37 — Sales Line | VAR | 19 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 13 | 0 |
| Table 4 — Currency | VAR | 4 | 0 |
| Table 46 — Item Register | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 11 | 0 |
| Table 5406 — Prod. Order Line | VAR | 27 | 0 |
| Table 5407 — Prod. Order Component | VAR | 17 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 14 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 4 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 8 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 2 | 1 |
| Table 5767 — Warehouse Activity Line | VAR | 8 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 77 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 3 | 0 |
| Table 5811 — Post Value Entry to G/L | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 9 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 12 | 0 |
| Table 5991 — Service Shipment Line | VAR | 3 | 0 |
| Table 5993 — Service Invoice Line | VAR | 2 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 7 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6661 — Return Receipt Line | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 53 | 0 |
| Table 900 — Assembly Header | VAR | 12 | 0 |
| Table 901 — Assembly Line | VAR | 8 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 99000754 — Work Center | VAR | 8 | 0 |
| Table 99000758 — Machine Center | VAR | 4 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 4 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 7 | 0 |
| Table 99000849 — Action Message Entry | VAR | 6 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 15 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 64 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 339 — Item Application Entry | WRITE | 5 | 0 |
| Table 343 — Item Application Entry History | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 46 — Item Register | WRITE | 2 | 0 |
| Table 50035 — Ownership Ledger Entry | WRITE | 1 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 3 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 5802 — Value Entry | WRITE | 10 | 0 |
| Table 5811 — Post Value Entry to G/L | WRITE | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 83 — Item Journal Line | WRITE | 1 | 1 |
| Table 99000849 — Action Message Entry | WRITE | 14 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 22.ApplyItemLedgEntry | MODIFIED_STANDARD | Codeunit 99000831.CloseReservEntry | STANDARD_UNCHANGED |
| Codeunit 22.ApplyItemLedgEntry | MODIFIED_STANDARD | Codeunit 99000831.CloseSurplusTrackingEntry | STANDARD_UNCHANGED |
| Codeunit 22.ApplyItemLedgEntry | MODIFIED_STANDARD | Codeunit 99000835.FilterReservFor | STANDARD_UNCHANGED |
| Codeunit 22.ApplyItemLedgEntry | MODIFIED_STANDARD | Table 339.CheckIsCyclicalLoop | STANDARD_UNCHANGED |
| Codeunit 22.AutoTrack | MODIFIED_STANDARD | Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED |
| Codeunit 22.AutoTrack | MODIFIED_STANDARD | Codeunit 99000845.ClearSurplus | STANDARD_UNCHANGED |
| Codeunit 22.AutoTrack | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 22.AutoTrack | MODIFIED_STANDARD | Codeunit 99000845.SetItemLedgEntry | STANDARD_UNCHANGED |
| Codeunit 22.AutoTrack | MODIFIED_STANDARD | Codeunit 99000845.SetItemTrackingHandling | STANDARD_UNCHANGED |
| Codeunit 22.CalcOutboundCostAmt | MODIFIED_STANDARD | Codeunit 5837.CalcACYAmt | STANDARD_UNCHANGED |
| Codeunit 22.CalcPosShares | MODIFIED_STANDARD | Codeunit 5837.CalcACYAmt | STANDARD_UNCHANGED |
| Codeunit 22.CheckApplFromInProduction | MODIFIED_STANDARD | Table 339.CheckIsCyclicalLoop | STANDARD_UNCHANGED |
| Codeunit 22.CheckRemainingQty | ADDED | Codeunit 22.Code | CHANGED |
| Codeunit 22.Code | CHANGED | Codeunit 22.CheckItemTracking | MODIFIED_STANDARD |
| Codeunit 22.Code | CHANGED | Codeunit 22.GetInvtSetup | MODIFIED_STANDARD |
| Codeunit 22.Code | CHANGED | Codeunit 22.InsertOwnership | ADDED |
| Codeunit 22.Code | CHANGED | Codeunit 22.PostAssemblyResourceConsump | MODIFIED_STANDARD |
| Codeunit 22.Code | CHANGED | Codeunit 22.PostConsumption | MODIFIED_STANDARD |
| Codeunit 22.Code | CHANGED | Codeunit 22.PostItem | MODIFIED_STANDARD |
| Codeunit 22.Code | CHANGED | Codeunit 22.PostOutput | MODIFIED_STANDARD |
| Codeunit 22.Code | CHANGED | Codeunit 22.UndoQuantityPosting | MODIFIED_STANDARD |
| Codeunit 22.CopyCommentLines | ADDED | Codeunit 22.Code | CHANGED |
| Codeunit 22.CostApply | MODIFIED_STANDARD | Table 339.CheckIsCyclicalLoop | STANDARD_UNCHANGED |
| Codeunit 22.GetLocation | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.GetSourceNo | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.InitItemLedgEntry | CHANGED | Codeunit 22.CopyCommentLines | ADDED |
| Codeunit 22.InsertCapValueEntry | MODIFIED_STANDARD | Codeunit 5837.CalcACYAmt | STANDARD_UNCHANGED |
| Codeunit 22.InsertOwnership | ADDED | Codeunit 22.Code | CHANGED |
| Codeunit 22.InsertOwnership | ADDED | Codeunit 22.GetLocation | MODIFIED_STANDARD |
| Codeunit 22.InsertTransferEntry | MODIFIED_STANDARD | Codeunit 22.InitItemLedgEntry | CHANGED |
| Codeunit 22.ItemQtyPosting | MODIFIED_STANDARD | Codeunit 22.InitItemLedgEntry | CHANGED |
| Codeunit 22.ItemUsedInConsumptionAndOutput | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.MaxConsumptionValuationDate | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.PostFlushedConsump | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.PostOutput | MODIFIED_STANDARD | Codeunit 5837.CalcACYAmt | STANDARD_UNCHANGED |
| Codeunit 22.ReservationPreventsApplication | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.RunWithCheck | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.SetAdjmtProp | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.SetItemAdjmtProp | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.SetOrderAdjmtProp | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 22.UpdateProdOrderLine | MODIFIED_STANDARD | Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED |
| Codeunit 22.UpdateProdOrderLine | MODIFIED_STANDARD | Codeunit 99000845.ClearSurplus | STANDARD_UNCHANGED |
| Codeunit 5837.CalcACYAmt | STANDARD_UNCHANGED | Table 330.ExchangeAmtLCYToFCY | MODIFIED_STANDARD |
| Codeunit 5837.CalcACYAmt | STANDARD_UNCHANGED | Table 330.ExchangeRate | MODIFIED_STANDARD |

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

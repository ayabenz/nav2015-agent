# NAV Business Process: Codeunit 5815

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5815`
- Maximum call depth: `2`
- Procedures discovered: `72`
- CALL edges: `79`
- Procedures with condition analysis: `72`
- Table metadata loaded: `158`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 72 |
| Call edges | 79 |
| Tables referenced | 190 |
| Unresolved call targets | 2 |
| Table usage READ | 1357 |
| Table usage REF | 272 |
| Table usage RELATION | 208 |
| Table usage SOURCE | 4 |
| Table usage VAR | 998 |
| Table usage WRITE | 113 |
| Source effect commit | 3 |
| Source effect confirmation | 1 |
| Source effect error | 8 |
| Source effect exit | 50 |
| Source effect record_filter | 73 |
| Source effect record_lookup | 25 |
| Source effect record_validation | 9 |
| Source effect record_write | 28 |

## 3. Procedure call paths

### Codeunit 5815.CheckSalesShptLine

- Depth: 0
- Call path: Codeunit 5815.CheckSalesShptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | REF | 1 |

**Source-level effects by branch**

- **error** — IF ("Qty. Shipped Not Invoiced" <> Quantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897168` — `ERROR(Text005);`

---

### Codeunit 5815.Code

- Depth: 0
- Call path: Codeunit 5815.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |
| Table 5940 | READ | 3 |
| Table 111 | REF | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897087` — `ServItem.SETCURRENTKEY("Sales/Serv. Shpt. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897088` — `ServItem.SETRANGE("Sales/Serv. Shpt. Document No.","Document No.");`
- **confirmation** — IF (ServItem.FINDFIRST) THEN → IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897091` — `DeleteServItems := CONFIRM(Text004,TRUE)`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897096-2897097` — `REPEAT
          TempGlobalItemLedgEntry.RESET;`
- **record_write** — IF (NOT TempGlobalItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897099` — `TempGlobalItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897100` — `TempGlobalItemEntryRelation.RESET;`
- **record_write** — IF (NOT TempGlobalItemEntryRelation.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897102` — `TempGlobalItemEntryRelation.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897125` — `TempWhseJnlLine.SETRANGE("Source Line No.","Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897149` — `InvtSetup.GET;`

---

### Codeunit 5815.DeleteSalesShptLineServItems

- Depth: 0
- Call path: Codeunit 5815.DeleteSalesShptLineServItems
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5940 | READ | 6 |
| Table 5940 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897347` — `ServItem.SETCURRENTKEY("Sales/Serv. Shpt. Document No.","Sales/Serv. Shpt. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897348` — `ServItem.SETRANGE("Sales/Serv. Shpt. Document No.",SalesShptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897349` — `ServItem.SETRANGE("Sales/Serv. Shpt. Line No.",SalesShptLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897350` — `ServItem.SETRANGE("Shipment Type",ServItem."Shipment Type"::Sales);`
- **record_write** — IF (ServItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897352-2897354` — `REPEAT
          IF ServItem.CheckIfCanBeDeleted = '' THEN
            IF ServItem.DELETE(TRUE) THEN;`

---

### Codeunit 5815.GetUnvoicedShptEntries

- Depth: 0
- Call path: Codeunit 5815.GetUnvoicedShptEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897430` — `ItemLedgEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897431` — `ItemLedgEntry.SETRANGE("Document Type",ItemLedgEntry."Document Type"::"Sales Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897432` — `ItemLedgEntry.SETRANGE("Document No.",SalesShptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897433` — `ItemLedgEntry.SETRANGE("Document Line No.",SalesShptLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897434` — `ItemLedgEntry.SETRANGE("Serial No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897435` — `ItemLedgEntry.SETRANGE("Lot No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897436` — `ItemLedgEntry.SETRANGE("Completely Invoiced",FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897437` — `EXIT(ItemLedgEntry.FINDSET)`

---

### Codeunit 5815.InsertItemEntryRelation

- Depth: 0
- Call path: Codeunit 5815.InsertItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897339` — `ItemEntryRelation.INSERT;`

---

### Codeunit 5815.InsertNewShipmentLine

- Depth: 0
- Call path: Codeunit 5815.InsertNewShipmentLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897286` — `NewSalesShptLine.INSERT;`

---

### Codeunit 5815.OpenATOProgressWindow

- Depth: 0
- Call path: Codeunit 5815.OpenATOProgressWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5815.PostItemJnlLine

- Depth: 0
- Call path: Codeunit 5815.PostItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 111 | READ | 3 |
| Table 242 | READ | 1 |
| Table 32 | READ | 1 |
| Table 111 | REF | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897206-2897207` — `WITH SalesShptLine DO BEGIN
        SalesShptLine2.SETRANGE("Document No.","Document No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897210` — `SalesShptLine2.FIND('=');`
- **error** — IF (SalesShptLine2.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897215` — `ERROR(Text002);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897220` — `SourceCodeSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897221` — `SalesShptHeader.GET("Document No.");`
- **exit** — IF (GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897257` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897265` — `EXIT(0);`

---

### Codeunit 5815.SetHideDialog

- Depth: 0
- Call path: Codeunit 5815.SetHideDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5815.SynchronizeATO

- Depth: 0
- Call path: Codeunit 5815.SynchronizeATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (AsmToOrderExists(AsmHeader) AND (AsmHeader.Status = AsmHeader.Status::Released)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897408` — `AsmHeader.MODIFY;`
- **record_write** — IF (AsmToOrderExists(AsmHeader) AND (AsmHeader.Status = AsmHeader.Status::Released)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897411` — `AsmHeader.MODIFY;`

---

### Codeunit 5815.UndoFinalizePostATO

- Depth: 0
- Call path: Codeunit 5815.UndoFinalizePostATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5815.UndoInitPostATO

- Depth: 0
- Call path: Codeunit 5815.UndoInitPostATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5815.UndoPostATO

- Depth: 0
- Call path: Codeunit 5815.UndoPostATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5815.UpdateBlanketOrder

- Depth: 0
- Call path: Codeunit 5815.UpdateBlanketOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897307-2897311` — `WITH SalesShptLine DO
        IF BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order","Blanket Order No.","Blanket Order Line No.")
        THEN BEGIN
          BlanketOrderSalesLine.TESTFIELD(Type,Type);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897307-2897311` — `WITH SalesShptLine DO
        IF BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order","Blanket Order No.","Blanket Order Line No.")
        THEN BEGIN
          BlanketOrderSalesLine.TESTFIELD(Type,Type);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897312` — `BlanketOrderSalesLine.TESTFIELD("No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897313` — `BlanketOrderSalesLine.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897325` — `BlanketOrderSalesLine.MODIFY;`

---

### Codeunit 5815.UpdateOrderLine

- Depth: 0
- Call path: Codeunit 5815.UpdateOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2897296-2897297` — `WITH SalesShptLine DO BEGIN
        SalesLine.GET(SalesLine."Document Type"::Order,"Order No.","Order Line No.");`

---

### Codeunit 5817.CheckItemLedgEntries

- Depth: 1
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.CheckItemLedgEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5802 | READ | 4 |
| Table 914 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898219` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898220` — `ItemRec.GET("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898222-2898228` — `REPEAT
          IF Positive THEN BEGIN
            IF ("Job No." = '') AND
               NOT (("Order Type" = "Order Type"::Assembly) AND
                    PostedATOLink.GET(PostedATOLink."Assembly Document Type"::Assembly,"Document No."))
            THEN
              TESTFIELD("Remaining Quantity",Quantity);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898234` — `ValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **error** — IF (ValueEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898236-2898238` — `REPEAT
              IF ValueEntry."Item Charge No." <> '' THEN
                ERROR(Text012,LineRef);`
- **error** — IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898240` — `ERROR(Text014,LineRef);`

---

### Codeunit 5817.CollectItemLedgEntries

- Depth: 1
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.CollectItemLedgEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 111 | REF | 1 |
| Table 5991 | REF | 1 |
| Table 6651 | REF | 1 |
| Table 911 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898295` — `TempItemLedgEntry.RESET;`
- **record_write** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898297` — `TempItemLedgEntry.DELETEALL;`
- **record_lookup** — IF (EntryRef <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898299` — `ItemLedgEntry.GET(EntryRef);`
- **record_write** — IF (EntryRef <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898301` — `TempItemLedgEntry.INSERT;`
- **error** — IF (EntryRef <> 0) ELSE → IF (NOT
           ItemTrackingMgt.CollectItemEntryRelation(
             TempItemLedgEntry,SourceType,0,DocumentNo,'',0,LineNo,BaseQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898313` — `ERROR(Text013,LineNo);`

---

### Codeunit 5817.PostItemJnlLineAppliedToList

- Depth: 1
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 5817.PostItemJnlLineAppliedToList
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898255` — `TempApplyToEntryList.FIND('-');`
- **record_validation** — IF (ItemJnlLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898257` — `ItemJnlLine.TESTFIELD(Correction,TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898284` — `TempItemEntryRelation.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898286` — `TempItemLedgEntry.INSERT;`

---

### Codeunit 5817.TestSalesShptLine

- Depth: 1
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | REF | 1 |
| Table 37 | REF | 1 |

---

### Codeunit 5817.UpdateSalesLine

- Depth: 1
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898363` — `SalesSetup.GET;`

---

### Codeunit 5895.MakeMultiLevelAdjmt

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.SetJobUpdateProperties

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 5895.SetJobUpdateProperties
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.SetProperties

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 5895.SetProperties
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7150.UpdateAll

- Depth: 1
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7152 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942063` — `ItemAnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942065` — `ItemAnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (ItemAnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942068` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942073` — `ItemAnalysisView2.SETFILTER("Last Entry No.",'<%1',LastValueEntryNo);`

---

### Codeunit 7320.FindPostedWhseShptLine

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 7320.FindPostedWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7323 | READ | 3 |
| Table 111 | REF | 1 |
| Table 5991 | REF | 1 |
| Table 6651 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (UndoType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957102` — `EXIT;`
- **record_filter** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957112` — `PostedWhseShptLine2.SETFILTER("No.",'<>%1',"No.");`
- **record_filter** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957113` — `PostedWhseShptLine2.SETFILTER("Line No.",'<>%1',"Line No.");`
- **error** — IF (FINDFIRST) THEN → IF (NOT PostedWhseShptLine2.ISEMPTY AND NOT IsATO(UndoType,UndoID,SourceRefNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957115` — `ERROR(Text000,TABLECAPTION);`

---

### Codeunit 7320.InsertTempWhseJnlLine

- Depth: 1
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956974-2956975` — `WITH ItemJnlLine DO BEGIN
        WhseEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956976` — `WhseEntry.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956977` — `WhseEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956978` — `WhseEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956979` — `WhseEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956980` — `WhseEntry.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956981` — `WhseEntry.SETRANGE("Reference No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956982` — `WhseEntry.SETRANGE("Item No.","Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957018` — `TempWhseJnlLine.INSERT;`

---

### Codeunit 7320.PostTempWhseJnlLine

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 7320.PostTempWhseJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7320.UndoPostedWhseShptLine

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 7320.UndoPostedWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957044` — `PostedWhseShptLine.TESTFIELD("Source Type");`

---

### Codeunit 7320.UpdateShptSourceDocLines

- Depth: 1
- Call path: Codeunit 5815.Code → Codeunit 7320.UpdateShptSourceDocLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.UndoFinalizePostATO

- Depth: 1
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.UndoInitPostATO

- Depth: 1
- Call path: Codeunit 5815.UndoInitPostATO → Codeunit 900.UndoInitPostATO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.UndoPostATO

- Depth: 1
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.UpdateBlanketATO

- Depth: 1
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 111.AsmToShipmentExists

- Depth: 1
- Call path: Codeunit 5815.UndoFinalizePostATO → Table 111.AsmToShipmentExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:40889` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:40890` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:40890` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`

---

### Table 37.InitOutstanding

- Depth: 1
- Call path: Codeunit 5815.UpdateBlanketOrder → Table 37.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5940.CheckIfCanBeDeleted

- Depth: 1
- Call path: Codeunit 5815.DeleteSalesShptLineServItems → Table 5940.CheckIfCanBeDeleted
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5941 | READ | 4 |
| Table 5964 | READ | 4 |
| Table 5965 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ServItemLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174096-174099` — `EXIT(
          STRSUBSTNO(
            Text000,
            TABLECAPTION,"No."));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174101` — `ServItemComponent.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174102` — `ServItemComponent.SETCURRENTKEY(Type,"No.",Active);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174103` — `ServItemComponent.SETRANGE(Type,ServItemComponent.Type::"Service Item");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174104` — `ServItemComponent.SETRANGE("No.","No.");`
- **exit** — IF (ServItemComponent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174106-174109` — `EXIT(
          STRSUBSTNO(
            Text001,
            TABLECAPTION,"No.",ServItemComponent.TABLECAPTION,ServItemComponent."Parent Service Item No."));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174111` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174112` — `ServContractLine.SETCURRENTKEY("Service Item No.","Contract Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174113` — `ServContractLine.SETRANGE("Service Item No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174114` — `ServContractLine.SETFILTER("Contract Status",'<>%1',ServContractLine."Contract Status"::Cancelled);`
- **exit** — IF (ServContractLine.FIND('-')) THEN → IF (ServContract.GET(ServContractLine."Contract Type",ServContractLine."Contract No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174117-174118` — `EXIT(
            STRSUBSTNO(Text002,TABLECAPTION,"No."));`

---

### Table 6507.TransferFieldsSalesShptLine

- Depth: 1
- Call path: Codeunit 5815.InsertItemEntryRelation → Table 6507.TransferFieldsSalesShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | REF | 1 |

---

### Codeunit 5775.GetSourceDocument

- Depth: 2
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 5775.GetSourceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890382` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890384` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890386` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890388` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890393` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890395` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890397` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890399` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890402` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890404` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890406` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890408` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890412` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890414` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890419` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890421` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890423` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890425` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890427` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890430` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890432` — `ERROR(Text000);`

---

### Codeunit 5817.PostItemJnlLine

- Depth: 2
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 5817.PostItemJnlLineAppliedToList → Codeunit 5817.PostItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ItemJnlLine2."Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898508` — `Job.GET(ItemJnlLine2."Job No.");`

---

### Codeunit 5817.RevertPostedItemTracking

- Depth: 2
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 1 |
| Table 336 | WRITE | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898472-2898475` — `WITH TempItemLedgEntry DO BEGIN
        IF FIND('-') THEN BEGIN
          REPEAT
            TrackingSpecification.GET("Entry No.");`
- **record_validation** — IF (NOT TrackingIsATO(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898479` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (NOT TrackingIsATO(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898487` — `ReservEntry.INSERT;`
- **record_write** — IF (NOT TrackingIsATO(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898490` — `TempReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2898492` — `TrackingSpecification.DELETE;`

---

### Codeunit 5817.TestAllTransactions

- Depth: 2
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | REF | 1 |
| Table 121 | REF | 1 |
| Table 5991 | REF | 1 |
| Table 6651 | REF | 1 |
| Table 6661 | REF | 1 |

---

### Codeunit 5895.AssemblyToAdjustExists

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.AssemblyToAdjustExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2906738` — `EXIT(ToInventoryAdjmtEntryOrder.FINDFIRST);`

---

### Codeunit 5895.FinalizeAdjmt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.FinalizeAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905350` — `AvgCostRndgBuf.DELETEALL;`

---

### Codeunit 5895.InitializeAdjmt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 313 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905335` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905336` — `GLSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905340` — `SourceCodeSetup.GET;`

---

### Codeunit 5895.InvtToAdjustExist

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InvtToAdjustExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905383` — `EXIT(NOT ToItem.ISEMPTY);`

---

### Codeunit 5895.MakeAssemblyAdjmt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2906766` — `InvtAdjmtEntryOrder.MODIFY;`

---

### Codeunit 5895.MakeSingleLevelAdjmt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905397` — `TheItem.SETCURRENTKEY("Low-Level Code");`
- **record_filter** — IF (TheItem.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905399` — `TheItem.SETRANGE("Low-Level Code",TheItem."Low-Level Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905408` — `TempAvgCostAdjmtEntryPoint.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2905409` — `TempAvgCostAdjmtEntryPoint.DELETEALL;`

---

### Codeunit 5895.MakeWIPAdjmt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeWIPAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2906661` — `InvtAdjmtEntryOrder.MODIFY;`

---

### Codeunit 5895.SetAppliedEntryToAdjustFromBuf

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.SetAppliedEntryToAdjustFromBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2907002-2907005` — `WITH AppliedEntryToAdjustBuf DO BEGIN
        IF FINDSET THEN BEGIN
          REPEAT
            ItemLedgEntry.GET(Number);`

---

### Codeunit 5895.UpdateJobItemCost

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.UpdateJobItemCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 315 | READ | 1 |

---

### Codeunit 5895.WIPToAdjustExist

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.WIPToAdjustExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2906633` — `EXIT(ToInventoryAdjmtEntryOrder.FINDFIRST);`

---

### Codeunit 6500.AdjustQuantityRounding

- Depth: 2
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 5817.PostItemJnlLineAppliedToList → Codeunit 6500.AdjustQuantityRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CollectItemEntryRelation

- Depth: 2
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.CollectItemLedgEntries → Codeunit 6500.CollectItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923928` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923929` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923930` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923931` — `ItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923932` — `ItemEntryRelation.SETRANGE("Source Subtype",SourceSubtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923933` — `ItemEntryRelation.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923934` — `ItemEntryRelation.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923935` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923936` — `ItemEntryRelation.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923938-2923939` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923941` — `TempItemLedgEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923944` — `EXIT(Quantity = TotalQty);`

---

### Codeunit 7150.InitLastEntryNo

- Depth: 2
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.InitLastEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942039` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942040` — `ItemBudgetEntry.RESET;`
- **exit** — IF (LastEntryNoIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942042` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942044` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942050` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942056` — `COMMIT;`

---

### Codeunit 7150.UpdateOne

- Depth: 2
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7134 | READ | 1 |
| Table 7154 | REF | 1 |
| Table 7156 | REF | 1 |
| Table 7152 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942094` — `ItemAnalysisView.TESTFIELD(Blocked,FALSE);`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         ItemAnalysisView."Include Budgets") THEN → IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942115` — `ItemBudgetEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         ItemAnalysisView."Include Budgets") THEN → IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942116` — `ItemBudgetEntry.SETRANGE("Entry No.",ItemAnalysisView."Last Budget Entry No." + 1,LastItemBudgetEntryNo);`
- **record_write** — IF (Updated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942125` — `ItemAnalysisView.MODIFY;`

---

### Codeunit 7302.CreateWhseJnlLine

- Depth: 2
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946466-2946471` — `WITH ItemJnlLine DO BEGIN
        IF ((NOT "Phys. Inventory") AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) OR
           ("Value Entry Type" IN ["Value Entry Type"::Rounding,"Value Entry Type"::Revaluation]) OR
           Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946587` — `EXIT(TRUE);`

---

### Codeunit 7320.DeleteWhseItemEntryRelationShpt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 7320.UndoPostedWhseShptLine → Codeunit 7320.DeleteWhseItemEntryRelationShpt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7323 | REF | 1 |

---

### Codeunit 7320.DeleteWhsePickRequest

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 7320.UndoPostedWhseShptLine → Codeunit 7320.DeleteWhsePickRequest
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7323 | READ | 3 |
| Table 7325 | READ | 2 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957213` — `PostedWhseShptLine2.SETRANGE("No.",PostedWhseShptLine."No.");`
- **record_filter** — IF (PostedWhseShptLine2.FIND('-')) THEN → IF (Sum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957220` — `WhsePickRequest.SETRANGE("Document Type",WhsePickRequest."Document Type"::Shipment);`
- **record_filter** — IF (PostedWhseShptLine2.FIND('-')) THEN → IF (Sum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957221` — `WhsePickRequest.SETRANGE("Document No.",PostedWhseShptLine."No.");`
- **record_write** — IF (PostedWhseShptLine2.FIND('-')) THEN → IF (Sum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957222` — `WhsePickRequest.DELETEALL;`

---

### Codeunit 7320.InsertPostedWhseShptLine

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 7320.UndoPostedWhseShptLine → Codeunit 7320.InsertPostedWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7323 | READ | 3 |
| Table 7323 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957164-2957165` — `WITH OldPostedWhseShptLine DO BEGIN
        NewPostedWhseShptLine.SETRANGE("No.","No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957168` — `NewPostedWhseShptLine.FIND('=');`
- **error** — IF (NewPostedWhseShptLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957173` — `ERROR(Text001);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957177` — `NewPostedWhseShptLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957183` — `NewPostedWhseShptLine.INSERT;`

---

### Codeunit 7320.IsATO

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 7320.FindPostedWhseShptLine → Codeunit 7320.IsATO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 914 | READ | 4 |
| Table 111 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957373` — `PostedATOLink.SETRANGE("Document Type",PostedATOLink."Document Type"::"Sales Shipment");`
- **record_filter** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957374` — `PostedATOLink.SETRANGE("Document No.",UndoID);`
- **record_filter** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957375` — `PostedATOLink.SETRANGE("Document Line No.",SourceRefNo);`
- **exit** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957376` — `EXIT(NOT PostedATOLink.ISEMPTY);`

---

### Codeunit 7320.UpdateWhseRequestShpt

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 7320.UpdateShptSourceDocLines → Codeunit 7320.UpdateWhseRequestShpt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 39 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957333-2957337` — `WITH PostedWhseShptLine DO BEGIN
        CASE "Source Type" OF
          DATABASE::"Sales Line":
            BEGIN
              SalesLine.GET("Source Subtype","Source No.","Source Line No.");`
- **exit** — IF (NOT (SalesLine."Quantity Shipped" < SalesLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957339` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957341-2957343` — `DATABASE::"Purchase Line":
            BEGIN
              PurchLine.GET("Source Subtype","Source No.","Source Line No.");`
- **exit** — IF (NOT (PurchLine."Return Qty. Shipped" < PurchLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957345` — `EXIT;`

---

### Codeunit 7320.UpdateWhseShptLine

- Depth: 2
- Call path: Codeunit 5815.Code → Codeunit 7320.UpdateShptSourceDocLines → Codeunit 7320.UpdateWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 1 |
| Table 7321 | READ | 6 |
| Table 7320 | WRITE | 1 |
| Table 7321 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957258-2957259` — `WITH PostedWhseShptLine DO BEGIN
        WhseShptLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957260` — `WhseShptLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957261` — `WhseShptLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957262` — `WhseShptLine.SETRANGE("Source No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957263` — `WhseShptLine.SETRANGE("Source Line No.","Source Line No.");`
- **record_validation** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957265` — `WhseShptLine.VALIDATE("Qty. Shipped",WhseShptLine."Qty. Shipped" - Quantity);`
- **record_validation** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957266` — `WhseShptLine.VALIDATE("Qty. Outstanding",WhseShptLine."Qty. Outstanding" + Quantity);`
- **record_lookup** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine."Qty. Shipped" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957270` — `WhseShptHeader.GET(WhseShptLine."No.");`
- **record_write** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine."Qty. Shipped" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957272` — `WhseShptHeader.MODIFY;`
- **record_write** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2957274` — `WhseShptLine.MODIFY;`

---

### Codeunit 900.UndoFinalizePost

- Depth: 2
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

---

### Codeunit 900.UndoInitPost

- Depth: 2
- Call path: Codeunit 5815.UndoInitPostATO → Codeunit 900.UndoInitPostATO → Codeunit 900.UndoInitPost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2829247` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2829248` — `TempItemLedgEntry.DELETEALL;`

---

### Codeunit 900.UndoPost

- Depth: 2
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost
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
  - Evidence: `AllObjects.txt:2829267` — `AssembledItem.GET(PostedAsmHeader."Item No.");`

---

### Codeunit 900.UpdateBlanketATOLines

- Depth: 2
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO → Codeunit 900.UpdateBlanketATOLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000832.VerifyQuantity

- Depth: 2
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004535` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004537-3004539` — `WITH NewSalesLine DO BEGIN
        IF ("Document Type" = "Document Type"::Invoice) AND ("Shipment No." = '') THEN
          EXIT;`
- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004542` — `EXIT;`
- **exit** — IF ("Document Type" = OldSalesLine."Document Type") THEN → IF ("Line No." = OldSalesLine."Line No.") THEN → IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004546` — `EXIT;`
- **exit** — IF ("Line No." = 0) THEN → IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004549` — `EXIT;`

---

### Table 37.AsmToOrderExists

- Depth: 2
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO → Table 37.AsmToOrderExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ATOLink.AsmExistsForSalesLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19611` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19612` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19612` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

---

### Table 37.InitOutstandingAmount

- Depth: 2
- Call path: Codeunit 5815.UpdateBlanketOrder → Table 37.InitOutstanding → Table 37.InitOutstandingAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5940.ServItemLinesExist

- Depth: 2
- Call path: Codeunit 5815.DeleteSalesShptLineServItems → Table 5940.CheckIfCanBeDeleted → Table 5940.ServItemLinesExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5901 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174044` — `ServItemLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174045` — `ServItemLine.SETCURRENTKEY("Service Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174046` — `ServItemLine.SETRANGE("Service Item No.","No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174047` — `EXIT(ServItemLine.FINDFIRST);`

---

### Table 910.IsAsmToOrder

- Depth: 2
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Table 910.IsAsmToOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98534` — `EXIT("Assemble to Order");`

---

### Table 914.AsmExistsForPostedShipmentLine

- Depth: 2
- Call path: Codeunit 5815.UndoFinalizePostATO → Table 111.AsmToShipmentExists → Table 914.AsmExistsForPostedShipmentLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98814` — `EXIT(FINDFIRST);`

---

## 4. Condition-to-data lineage

### Codeunit 5815.CheckSalesShptLine

IF condition: "Qty. Shipped Not Invoiced" <> Quantity
- Source: AllObjects.txt:2897167
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.Code

IF condition: ServItem.FINDFIRST
- Source: AllObjects.txt:2897089
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2897090
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempGlobalItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2897098
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: TempGlobalItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = False
    - Unresolved incoming values: TempGlobalItemLedgEntry.ISEMPTY
  - Incoming path 3: IF (ServItem.FINDFIRST) = False
    - Unresolved incoming values: TempGlobalItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempGlobalItemEntryRelation.ISEMPTY
- Source: AllObjects.txt:2897101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = True -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: TempGlobalItemEntryRelation.ISEMPTY
  - Incoming path 2: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: TempGlobalItemEntryRelation.ISEMPTY
  - Incoming path 3: IF (ServItem.FINDFIRST) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: TempGlobalItemEntryRelation.ISEMPTY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2897104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = True -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (ServItem.FINDFIRST) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True
    - Unresolved incoming values: HideDialog
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseShptLineFound
- Source: AllObjects.txt:2897122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = True -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: PostedWhseShptLineFound
  - Incoming path 2: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: PostedWhseShptLineFound
  - Incoming path 3: IF (ServItem.FINDFIRST) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: PostedWhseShptLineFound
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseShptLineFound
- Source: AllObjects.txt:2897131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = True -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True
    - Unresolved incoming values: PostedWhseShptLineFound
  - Incoming path 2: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True
    - Unresolved incoming values: PostedWhseShptLineFound
  - Incoming path 3: IF (ServItem.FINDFIRST) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True
    - Unresolved incoming values: PostedWhseShptLineFound
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Blanket Order No." <> '') AND ("Blanket Order Line No." <> 0)
- Source: AllObjects.txt:2897134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True -> IF (PostedWhseShptLineFound) = True
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True -> IF (PostedWhseShptLineFound) = True
  - Incoming path 3: IF (ServItem.FINDFIRST) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True -> IF (PostedWhseShptLineFound) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteServItems
- Source: AllObjects.txt:2897137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> CASE 
    - Unresolved incoming values: DeleteServItems
  - Incoming path 2: CASE 
    - Unresolved incoming values: DeleteServItems
  - Incoming path 3: CASE 
    - Unresolved incoming values: DeleteServItems
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtSetup."Automatic Cost Adjustment" <>            InvtSetup."Automatic Cost Adjustment"::Never
- Source: AllObjects.txt:2897150
- Table field references:
  - InvtSetup -> Table 313 (Inventory Setup).Automatic Cost Adjustment [Field 30, Option]
- Option member: Automatic Cost Adjustment::Never - resolved; allowed values: Never, Day, Week, Month, Quarter, Year, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: InvtSetup."Automatic Cost Adjustment"
  - Incoming path 2: CASE 
    - Unresolved incoming values: InvtSetup."Automatic Cost Adjustment"
  - Incoming path 3: CASE  -> IF (DeleteServItems) = True -> CASE 
    - Unresolved incoming values: InvtSetup."Automatic Cost Adjustment"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.DeleteSalesShptLineServItems

IF condition: ServItem.FIND('-')
- Source: AllObjects.txt:2897351
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.InsertItemEntryRelation

IF condition: TempItemEntryRelation.FIND('-')
- Source: AllObjects.txt:2897335
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.PostItemJnlLine

IF condition: SalesShptLine2.FIND('>')
- Source: AllObjects.txt:2897212
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2897214
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine2.FIND('>')) = True
    - LineSpacing := (SalesShptLine2."Line No." - "Line No.") DIV 2 (source line 2897213)
      - Depends on SalesShptLine2."Line No." assigned "Line No." at line 2897209
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)
- Source: AllObjects.txt:2897248
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine2.FIND('>')) = True -> IF (LineSpacing = 0) = True
    - Unresolved incoming values: SalesShptLine, ItemLedgEntryNotInvoiced
  - Incoming path 2: IF (SalesShptLine2.FIND('>')) = True -> IF (LineSpacing = 0) = False
    - Unresolved incoming values: SalesShptLine, ItemLedgEntryNotInvoiced
  - Incoming path 3: IF (SalesShptLine2.FIND('>')) = False
    - Unresolved incoming values: SalesShptLine, ItemLedgEntryNotInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryNotInvoiced.NEXT = 0
- Source: AllObjects.txt:2897255
- Table field references:
  - ItemLedgEntryNotInvoiced.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine2.FIND('>')) = True -> IF (LineSpacing = 0) = True -> IF (GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)) = True
    - Unresolved incoming values: ItemLedgEntryNotInvoiced.NEXT
  - Incoming path 2: IF (SalesShptLine2.FIND('>')) = True -> IF (LineSpacing = 0) = False -> IF (GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)) = True
    - Unresolved incoming values: ItemLedgEntryNotInvoiced.NEXT
  - Incoming path 3: IF (SalesShptLine2.FIND('>')) = False -> IF (GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)) = True
    - Unresolved incoming values: ItemLedgEntryNotInvoiced.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.SynchronizeATO

IF condition: AsmToOrderExists(AsmHeader) AND (AsmHeader.Status = AsmHeader.Status::Released)
- Source: AllObjects.txt:2897406
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader, AsmHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UndoFinalizePostATO

IF condition: SalesShptLine.AsmToShipmentExists(PostedAsmHeader)
- Source: AllObjects.txt:2897388
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UndoInitPostATO

IF condition: SalesShptLine.AsmToShipmentExists(PostedAsmHeader)
- Source: AllObjects.txt:2897362
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UndoPostATO

IF condition: SalesShptLine.AsmToShipmentExists(PostedAsmHeader)
- Source: AllObjects.txt:2897375
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UpdateBlanketOrder

IF condition: BlanketOrderSalesLine."Qty. per Unit of Measure" = "Qty. per Unit of Measure"
- Source: AllObjects.txt:2897316
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.CheckItemLedgEntries

IF condition: ValueEntry.FIND('-')
- Source: AllObjects.txt:2898235
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation
- Source: AllObjects.txt:2898239
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntry.FIND('-')) = True
    - Unresolved incoming values: ValueEntry."Entry Type"
  - Incoming path 2: IF (ValueEntry.FIND('-')) = False
    - Unresolved incoming values: ValueEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec."Costing Method" = ItemRec."Costing Method"::Specific
- Source: AllObjects.txt:2898243
- Table field references:
  - ItemRec -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Specific - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntry.FIND('-')) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation) = True
    - Unresolved incoming values: ItemRec."Costing Method"
  - Incoming path 2: IF (ValueEntry.FIND('-')) = False -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation) = True
    - Unresolved incoming values: ItemRec."Costing Method"
  - Incoming path 3: IF (ValueEntry.FIND('-')) = True -> IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation) = False
    - Unresolved incoming values: ItemRec."Costing Method"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.CollectItemLedgEntries

IF condition: NOT TempItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2898296
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryRef <> 0
- Source: AllObjects.txt:2898298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempItemLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: EntryRef
  - Incoming path 2: IF (NOT TempItemLedgEntry.ISEMPTY) = False
    - Unresolved incoming values: EntryRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipment Line",                           DATABASE::"Service Shipment Line",                           DATABASE::"Posted Assembly Line"]
- Source: AllObjects.txt:2898303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempItemLedgEntry.ISEMPTY) = True -> IF (EntryRef <> 0) = False
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (NOT TempItemLedgEntry.ISEMPTY) = False -> IF (EntryRef <> 0) = False
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT            ItemTrackingMgt.CollectItemEntryRelation(              TempItemLedgEntry,SourceType,0,DocumentNo,'',0,LineNo,BaseQty)
- Source: AllObjects.txt:2898309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempItemLedgEntry.ISEMPTY) = True -> IF (EntryRef <> 0) = False -> IF (SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipmen…) = True
    - BaseQty := BaseQty * -1 (source line 2898308)
      - Depends on BaseQty assigned BaseQty * -1 at line 2898308
    - Unresolved incoming values: TempItemLedgEntry, SourceType, DocumentNo, LineNo
  - Incoming path 2: IF (NOT TempItemLedgEntry.ISEMPTY) = False -> IF (EntryRef <> 0) = False -> IF (SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipmen…) = True
    - BaseQty := BaseQty * -1 (source line 2898308)
      - Depends on BaseQty assigned BaseQty * -1 at line 2898308
    - Unresolved incoming values: TempItemLedgEntry, SourceType, DocumentNo, LineNo
  - Incoming path 3: IF (NOT TempItemLedgEntry.ISEMPTY) = True -> IF (EntryRef <> 0) = False -> IF (SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipmen…) = False
    - Unresolved incoming values: TempItemLedgEntry, SourceType, DocumentNo, LineNo, BaseQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.PostItemJnlLineAppliedToList

IF condition: ItemJnlLine."Job No." = ''
- Source: AllObjects.txt:2898256
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.UpdateSalesLine

CASE condition: "Document Type"
- Source: AllObjects.txt:2898366
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: AllObjects.txt:2898372
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::"Return Order")
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: AllObjects.txt:2898382
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order)
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeMultiLevelAdjmt

IF condition: AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)
- Source: AllObjects.txt:2905312
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WIPToAdjustExist(TempInventoryAdjmtEntryOrder)
- Source: AllObjects.txt:2905314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)) = True
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
  - Incoming path 2: IF (AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)) = False
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateAll

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2942064
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.ISEMPTY
- Source: AllObjects.txt:2942067
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2942072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (ItemAnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = False
    - Unresolved incoming values: DirectlyFromPosting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.FINDSET
- Source: AllObjects.txt:2942076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (ItemAnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.FindPostedWhseShptLine

CASE condition: UndoType
- Source: AllObjects.txt:2957095
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2957110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Sales Shipment Line",           DATABASE::"Service Shipment Line")
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Shipment Line")
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: CASE UndoType unmatched
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostedWhseShptLine2.ISEMPTY AND NOT IsATO(UndoType,UndoID,SourceRefNo)
- Source: AllObjects.txt:2957114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Sales Shipment Line",           DATABASE::"Service Shipment Line") -> IF (FINDFIRST) = True
    - Unresolved incoming values: UndoType, UndoID, SourceRefNo
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Shipment Line") -> IF (FINDFIRST) = True
    - Unresolved incoming values: UndoType, UndoID, SourceRefNo
  - Incoming path 3: CASE UndoType unmatched -> IF (FINDFIRST) = True
    - Unresolved incoming values: UndoType, UndoID, SourceRefNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.InsertTempWhseJnlLine

IF condition: WhseEntry.FIND('+')
- Source: AllObjects.txt:2956983
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt."
- Source: AllObjects.txt:2956986
- Table field references:
  - WhseEntry -> Table 7312 (Warehouse Entry).Entry Type [Field 55, Option]
- Option member: Entry Type::Positive Adjmt. - resolved; allowed values: Negative Adjmt., Positive Adjmt., Movemen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntry.FIND('+')) = True
    - Unresolved incoming values: WhseEntry."Entry Type"
  - Incoming path 2: IF (WhseEntry.FIND('+')) = False
    - Unresolved incoming values: WhseEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::"Negative Adjmt."
- Source: AllObjects.txt:2957011
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntry.FIND('+')) = True -> IF (WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt.") = True
  - Incoming path 2: IF (WhseEntry.FIND('+')) = False -> IF (WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt.") = True
  - Incoming path 3: IF (WhseEntry.FIND('+')) = True -> IF (WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.PostTempWhseJnlLine

IF condition: TempWhseJnlLine.FIND('-')
- Source: AllObjects.txt:2957028
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoFinalizePostATO

IF condition: PostedAsmHeader.IsAsmToOrder
- Source: AllObjects.txt:2829639
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoInitPostATO

IF condition: PostedAsmHeader.IsAsmToOrder
- Source: AllObjects.txt:2829627
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoPostATO

IF condition: PostedAsmHeader.IsAsmToOrder
- Source: AllObjects.txt:2829633
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UpdateBlanketATO

IF condition: BlanketOrderSalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:2829676
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 111.AsmToShipmentExists

IF condition: NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)
- Source: AllObjects.txt:40888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:17496
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5940.CheckIfCanBeDeleted

IF condition: ServItemLinesExist
- Source: AllObjects.txt:174095
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServItemLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItemComponent.FINDFIRST
- Source: AllObjects.txt:174105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItemLinesExist) = True
    - Unresolved incoming values: ServItemComponent.FINDFIRST
  - Incoming path 2: IF (ServItemLinesExist) = False
    - Unresolved incoming values: ServItemComponent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:174115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItemLinesExist) = True -> IF (ServItemComponent.FINDFIRST) = True
  - Incoming path 2: IF (ServItemLinesExist) = False -> IF (ServItemComponent.FINDFIRST) = True
  - Incoming path 3: IF (ServItemLinesExist) = True -> IF (ServItemComponent.FINDFIRST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContract.GET(ServContractLine."Contract Type",ServContractLine."Contract No.")
- Source: AllObjects.txt:174116
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Type [Field 1, Option]
  - ServContractLine -> Table 5964 (Service Contract Line).Contract No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItemLinesExist) = True -> IF (ServItemComponent.FINDFIRST) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - Incoming path 2: IF (ServItemLinesExist) = False -> IF (ServItemComponent.FINDFIRST) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - Incoming path 3: IF (ServItemLinesExist) = True -> IF (ServItemComponent.FINDFIRST) = False -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSourceDocument

CASE condition: SourceType
- Source: AllObjects.txt:2890378
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890380
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890391
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890410
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890417
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.PostItemJnlLine

IF condition: ItemJnlLine2."Job No." <> ''
- Source: AllObjects.txt:2898506
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.RevertPostedItemTracking

IF condition: NOT TrackingIsATO(TrackingSpecification)
- Source: AllObjects.txt:2898476
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Positive
- Source: AllObjects.txt:2898481
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingIsATO(TrackingSpecification)) = True
    - Unresolved incoming values: ReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestAllTransactions

IF condition: NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,SourceID,SourceRefNo)
- Source: AllObjects.txt:2897868
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UndoType, UndoID, UndoLineNo, SourceType, SourceSubtype, SourceID, SourceRefNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (UndoType IN [DATABASE::"Purch. Rcpt. Line",DATABASE::"Return Receipt Line"])
- Source: AllObjects.txt:2897876
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = True
    - Unresolved incoming values: UndoType, DATABASE
  - Incoming path 2: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = False
    - Unresolved incoming values: UndoType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (UndoType IN [DATABASE::"Sales Shipment Line",DATABASE::"Return Shipment Line",DATABASE::"Service Shipment Line"])
- Source: AllObjects.txt:2897878
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = True -> IF (NOT (UndoType IN [DATABASE::"Purch. Rcpt. Line",DATABASE::"Return Receipt Line"])) = True
    - Unresolved incoming values: UndoType, DATABASE
  - Incoming path 2: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = False -> IF (NOT (UndoType IN [DATABASE::"Purch. Rcpt. Line",DATABASE::"Return Receipt Line"])) = True
    - Unresolved incoming values: UndoType, DATABASE
  - Incoming path 3: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = True -> IF (NOT (UndoType IN [DATABASE::"Purch. Rcpt. Line",DATABASE::"Return Receipt Line"])) = False
    - Unresolved incoming values: UndoType, DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.AssemblyToAdjustExists

IF condition: IsOnlineAdjmt
- Source: AllObjects.txt:2906734
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.FinalizeAdjmt

IF condition: WindowIsOpen
- Source: AllObjects.txt:2905351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WindowIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InitializeAdjmt

IF condition: NOT IsOnlineAdjmt
- Source: AllObjects.txt:2905329
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InvtToAdjustExist

IF condition: GETFILTER("No.") = ''
- Source: AllObjects.txt:2905372
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsOnlineAdjmt
- Source: AllObjects.txt:2905375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("No.") = '') = True
    - Unresolved incoming values: IsOnlineAdjmt
  - Incoming path 2: IF (GETFILTER("No.") = '') = False
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.AppliedEntryToAdjustExists('')
- Source: AllObjects.txt:2905380
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("No.") = '') = True -> IF (IsOnlineAdjmt) = True
  - Incoming path 2: IF (GETFILTER("No.") = '') = False -> IF (IsOnlineAdjmt) = True
  - Incoming path 3: IF (GETFILTER("No.") = '') = True -> IF (IsOnlineAdjmt) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeAssemblyAdjmt

IF condition: NOT "Completely Invoiced"
- Source: AllObjects.txt:2906760
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeSingleLevelAdjmt

IF condition: TheItem.FINDLAST
- Source: AllObjects.txt:2905398
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TheItem.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeWIPAdjmt

IF condition: NOT "Completely Invoiced"
- Source: AllObjects.txt:2906655
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateJobItemCost

IF condition: NOT SkipUpdateJobItemCost
- Source: AllObjects.txt:2907356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipUpdateJobItemCost
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobsSetup.FIND
- Source: AllObjects.txt:2907357
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipUpdateJobItemCost) = True
    - Unresolved incoming values: JobsSetup.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobsSetup."Automatic Update Job Item Cost"
- Source: AllObjects.txt:2907358
- Table field references:
  - JobsSetup -> Table 315 (Jobs Setup).Automatic Update Job Item Cost [Field 1001, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipUpdateJobItemCost) = True -> IF (JobsSetup.FIND) = True
    - Unresolved incoming values: JobsSetup."Automatic Update Job Item Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.WIPToAdjustExist

IF condition: IsOnlineAdjmt
- Source: AllObjects.txt:2906629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.AdjustQuantityRounding

IF condition: FloatingFactor < 1
- Source: AllObjects.txt:2924878
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FloatingFactor := QtyToBeHandledBase / NonDistrQuantityBase (source line 2924876)
      - Upstream QtyToBeHandledBase has no tracked assignment on this path
      - Upstream NonDistrQuantityBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemEntryRelation

IF condition: ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2923937
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.InitLastEntryNo

IF condition: LastEntryNoIsInitialized
- Source: AllObjects.txt:2942041
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastEntryNoIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: AllObjects.txt:2942047
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: AllObjects.txt:2942053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = False
    - Unresolved incoming values: FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateOne

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2942096
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ShowProgressWindow := ShowWindow (source line 2942095)
      - Upstream ShowWindow has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Which IN [Which::"Ledger Entries",Which::Both]
- Source: AllObjects.txt:2942099
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: Which
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastValueEntryNo > ItemAnalysisView."Last Entry No."
- Source: AllObjects.txt:2942100
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Last Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastValueEntryNo, ItemAnalysisView."Last Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastValueEntryNo, ItemAnalysisView."Last Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2942101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 2942095)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 2942095)
      - Upstream ShowWindow has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets"
- Source: AllObjects.txt:2942109
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Include Budgets [Field 17, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, ItemAnalysisView."Include Budgets"
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, ItemAnalysisView."Include Budgets"
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False
    - Unresolved incoming values: Which, ItemAnalysisView."Include Budgets"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No."
- Source: AllObjects.txt:2942112
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Last Budget Entry No. [Field 5, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastItemBudgetEntryNo, ItemAnalysisView."Last Budget Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastItemBudgetEntryNo, ItemAnalysisView."Last Budget Entry No."
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastItemBudgetEntryNo, ItemAnalysisView."Last Budget Entry No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2942113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 2942095)
      - Upstream ShowWindow has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Updated
- Source: AllObjects.txt:2942123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 2942119)
  - Incoming path 2: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 2942119)
  - Incoming path 3: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 2942119)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: AllObjects.txt:2942127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True -> IF (Updated) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True -> IF (Updated) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True -> IF (Updated) = True
    - Unresolved incoming values: ShowProgressWindow
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CreateWhseJnlLine

IF condition: ToTransfer
- Source: AllObjects.txt:2946473
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND             (Quantity > 0)) OR            (("Entry Type" IN              ["Entry Type"::Sale,"Entry Type"::"Negati…
- Source: AllObjects.txt:2946485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2946493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946497
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: AllObjects.txt:2946498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: AllObjects.txt:2946503
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND               (Quantity < 0)) OR              (("Entry Type" IN                ["Entry Type"::Sale,"Entry Type":…
- Source: AllObjects.txt:2946510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2946518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946522
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: AllObjects.txt:2946523
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946529
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)
- Source: AllObjects.txt:2946535
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946537
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946544
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 43 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')
- Source: AllObjects.txt:2946556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2946563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 2: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 3: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." = ''
- Source: AllObjects.txt:2946574
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946579
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.DeleteWhsePickRequest

IF condition: PostedWhseShptLine2.FIND('-')
- Source: AllObjects.txt:2957214
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sum = 0
- Source: AllObjects.txt:2957219
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseShptLine2.FIND('-')) = True
    - Unresolved incoming values: Sum
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.InsertPostedWhseShptLine

IF condition: NewPostedWhseShptLine.FIND('>')
- Source: AllObjects.txt:2957170
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2957172
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewPostedWhseShptLine.FIND('>')) = True
    - LineSpacing := (NewPostedWhseShptLine."Line No." - "Line No.") DIV 2 (source line 2957171)
      - Depends on NewPostedWhseShptLine."Line No." assigned "Line No." at line 2957167
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.IsATO

IF condition: UndoType = DATABASE::"Sales Shipment Line"
- Source: AllObjects.txt:2957372
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UndoType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.UpdateWhseRequestShpt

IF condition: NOT (SalesLine."Quantity Shipped" < SalesLine.Quantity)
- Source: AllObjects.txt:2957338
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Quantity Shipped", SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchLine."Return Qty. Shipped" < PurchLine.Quantity)
- Source: AllObjects.txt:2957344
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Return Qty. Shipped [Field 5809, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (SalesLine."Quantity Shipped" < SalesLine.Quantity)) = True
    - Unresolved incoming values: PurchLine."Return Qty. Shipped", PurchLine.Quantity
  - Incoming path 2: IF (NOT (SalesLine."Quantity Shipped" < SalesLine.Quantity)) = False
    - Unresolved incoming values: PurchLine."Return Qty. Shipped", PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.UpdateWhseShptLine

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:2957264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Qty. Shipped" = 0
- Source: AllObjects.txt:2957268
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Shipped [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine."Qty. Shipped"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoFinalizePost

IF condition: AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")
- Source: AllObjects.txt:2829258
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
  - PostedAsmHeader -> Table 910 (Posted Assembly Header).Order No. [Field 9, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Document Type", PostedAsmHeader."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecreateAsmOrder
- Source: AllObjects.txt:2829261
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")) = False
    - Unresolved incoming values: RecreateAsmOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UpdateBlanketATOLines

IF condition: FINDSET
- Source: AllObjects.txt:2829699
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000832.VerifyQuantity

IF condition: Blocked
- Source: AllObjects.txt:3004534
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: AllObjects.txt:3004541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (Blocked) = False
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = OldSalesLine."Document Type"
- Source: AllObjects.txt:3004543
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True
    - Unresolved incoming values: OldSalesLine."Document Type"
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True
    - Unresolved incoming values: OldSalesLine."Document Type"
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False
    - Unresolved incoming values: OldSalesLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." = OldSalesLine."Line No."
- Source: AllObjects.txt:3004544
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity (Base)" = OldSalesLine."Quantity (Base)"
- Source: AllObjects.txt:3004545
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True
    - Unresolved incoming values: OldSalesLine."Quantity (Base)"
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True
    - Unresolved incoming values: OldSalesLine."Quantity (Base)"
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True
    - Unresolved incoming values: OldSalesLine."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." = 0
- Source: AllObjects.txt:3004547
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.GET("Document Type","Document No.","Line No.")
- Source: AllObjects.txt:3004548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" <> OldSalesLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:3004551
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) = True
    - Unresolved incoming values: OldSalesLine."Qty. per Unit of Measure"
  - Incoming path 2: IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) = True
    - Unresolved incoming values: OldSalesLine."Qty. per Unit of Measure"
  - Incoming path 3: IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) = True
    - Unresolved incoming values: OldSalesLine."Qty. per Unit of Measure"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Outstanding Qty. (Base)" * OldSalesLine."Outstanding Qty. (Base)" < 0
- Source: AllObjects.txt:3004553
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Outstanding Qty. (Base) [Field 5416, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) = True -> IF ("Qty. per Unit of Measure" <> OldSalesLine."Qty. per Unit of Measure") = True
    - Unresolved incoming values: OldSalesLine."Outstanding Qty. (Base)"
  - Incoming path 2: IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) = True -> IF ("Qty. per Unit of Measure" <> OldSalesLine."Qty. per Unit of Measure") = True
    - Unresolved incoming values: OldSalesLine."Outstanding Qty. (Base)"
  - Incoming path 3: IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) = True -> IF ("Qty. per Unit of Measure" <> OldSalesLine."Qty. per Unit of Measure") = True
    - Unresolved incoming values: OldSalesLine."Outstanding Qty. (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: AllObjects.txt:19610
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstandingAmount

IF condition: Quantity = 0
- Source: AllObjects.txt:17517
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.Status = SalesHeader.Status::Released
- Source: AllObjects.txt:17526
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:17529
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:17532
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:17551
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = True
  - Incoming path 2: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 3: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 4 | 0 |
| Table 111 — Sales Shipment Line | READ | 9 | 0 |
| Table 113 — Sales Invoice Line | READ | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 11 | 0 |
| Table 15 — G/L Account | READ | 3 | 0 |
| Table 156 — Resource | READ | 5 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 1 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 5 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 35 | 1 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 5 | 0 |
| Table 315 — Jobs Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 126 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 66 | 1 |
| Table 337 — Reservation Entry | READ | 167 | 1 |
| Table 339 — Item Application Entry | READ | 16 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 23 | 1 |
| Table 37 — Sales Line | READ | 65 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 11 | 0 |
| Table 4 — Currency | READ | 7 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 480 — Dimension Set Entry | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 4 | 0 |
| Table 5407 — Prod. Order Component | READ | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 5 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 21 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 65 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | READ | 11 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5820 — Cost Element Buffer | READ | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5901 — Service Item Line | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 6 | 0 |
| Table 5904 — Service Item Group | READ | 2 | 0 |
| Table 5906 — Service Comment Line | READ | 3 | 0 |
| Table 5907 — Service Ledger Entry | READ | 3 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 9 | 0 |
| Table 5940 — Service Item | READ | 20 | 0 |
| Table 5941 — Service Item Component | READ | 5 | 0 |
| Table 5964 — Service Contract Line | READ | 13 | 0 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 7 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 26 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7134 — Item Budget Entry | READ | 6 | 0 |
| Table 7152 — Item Analysis View | READ | 11 | 0 |
| Table 7153 — Item Analysis View Filter | READ | 5 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 2 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 4 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 42 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 9 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 12 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 11 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 19 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 12 | 0 |
| Table 7324 — Whse. Put-away Request | READ | 2 | 0 |
| Table 7325 — Whse. Pick Request | READ | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 11 | 0 |
| Table 77 — Report Selections | READ | 4 | 0 |
| Table 900 — Assembly Header | READ | 7 | 0 |
| Table 901 — Assembly Line | READ | 25 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 8 | 0 |
| Table 905 — Assembly Setup | READ | 1 | 0 |
| Table 906 — Assembly Comment Line | READ | 11 | 0 |
| Table 910 — Posted Assembly Header | READ | 5 | 0 |
| Table 911 — Posted Assembly Line | READ | 18 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 6 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 15 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 7 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 3 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 4 | 1 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 39 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 17 | 1 |
| Table 5406 — Prod. Order Line | REF | 9 | 0 |
| Table 5407 — Prod. Order Component | REF | 25 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 15 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 8 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 8 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 3 | 0 |
| Table 6651 — Return Shipment Line | REF | 8 | 0 |
| Table 6661 — Return Receipt Line | REF | 6 | 0 |
| Table 7154 — Item Analysis View Entry | REF | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 9 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 6 | 0 |
| Table 7323 — Posted Whse. Shipment Line | REF | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 83 — Item Journal Line | REF | 11 | 1 |
| Table 900 — Assembly Header | REF | 10 | 0 |
| Table 901 — Assembly Line | REF | 19 | 0 |
| Table 910 — Posted Assembly Header | REF | 6 | 0 |
| Table 911 — Posted Assembly Line | REF | 8 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 111 — Sales Shipment Line | RELATION | 4 | 0 |
| Table 14 — Location | RELATION | 11 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 156 — Resource | RELATION | 7 | 0 |
| Table 167 — Job | RELATION | 6 | 0 |
| Table 18 — Customer | RELATION | 7 | 0 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 3 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 43 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 8 | 0 |
| Table 349 — Dimension Value | RELATION | 8 | 0 |
| Table 36 — Sales Header | RELATION | 3 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5401 — Item Variant | RELATION | 5 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 6 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 2 | 0 |
| Table 5606 — FA Posting Group | RELATION | 2 | 0 |
| Table 5611 — Depreciation Book | RELATION | 4 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 2 | 0 |
| Table 5722 — Item Category | RELATION | 2 | 0 |
| Table 5723 — Product Group | RELATION | 3 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 2 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 5965 — Service Contract Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6080 — Service Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 2 | 0 |
| Table 910 — Posted Assembly Header | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 111 — Sales Shipment Line | SOURCE | 1 | 0 |
| Table 7152 — Item Analysis View | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 4 | 0 |
| Table 111 — Sales Shipment Line | VAR | 24 | 0 |
| Table 113 — Sales Invoice Line | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 19 | 1 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 156 — Resource | VAR | 4 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 5 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 34 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 4 | 0 |
| Table 315 — Jobs Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 76 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 33 | 0 |
| Table 337 — Reservation Entry | VAR | 53 | 0 |
| Table 339 — Item Application Entry | VAR | 22 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 20 | 1 |
| Table 37 — Sales Line | VAR | 72 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 12 | 0 |
| Table 4 — Currency | VAR | 9 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 4 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 2 | 0 |
| Table 5407 — Prod. Order Component | VAR | 4 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 5 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5745 — Transfer Shipment Line | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 11 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 4 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 67 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 14 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 3 | 0 |
| Table 5814 — Inventory Period | VAR | 1 | 0 |
| Table 5820 — Cost Element Buffer | VAR | 23 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 1 | 0 |
| Table 5895 — Inventory Adjustment Buffer | VAR | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 10 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 10 | 0 |
| Table 5904 — Service Item Group | VAR | 2 | 0 |
| Table 5906 — Service Comment Line | VAR | 1 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 5 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5956 — Resource Skill | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 5967 — Contract Change Log | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 3 | 0 |
| Table 5993 — Service Invoice Line | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 7 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 10 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 5 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6651 — Return Shipment Line | VAR | 2 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 3 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 6 | 0 |
| Table 7153 — Item Analysis View Filter | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 9 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 10 | 0 |
| Table 7312 — Warehouse Entry | VAR | 6 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 4 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 21 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 10 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 14 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 11 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7341 — Posted Invt. Put-away Line | VAR | 1 | 0 |
| Table 7343 — Posted Invt. Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 36 | 0 |
| Table 900 — Assembly Header | VAR | 44 | 0 |
| Table 901 — Assembly Line | VAR | 23 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 8 | 0 |
| Table 905 — Assembly Setup | VAR | 1 | 0 |
| Table 906 — Assembly Comment Line | VAR | 6 | 0 |
| Table 910 — Posted Assembly Header | VAR | 29 | 0 |
| Table 911 — Posted Assembly Line | VAR | 11 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 6 | 0 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 7 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 337 — Reservation Entry | WRITE | 16 | 1 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 8 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 0 |
| Table 5802 — Value Entry | WRITE | 5 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5820 — Cost Element Buffer | WRITE | 8 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | WRITE | 2 | 0 |
| Table 5906 — Service Comment Line | WRITE | 1 | 0 |
| Table 5940 — Service Item | WRITE | 2 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 4 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6509 — Whse. Item Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7152 — Item Analysis View | WRITE | 2 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 3 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 3 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | WRITE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | WRITE | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | WRITE | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | WRITE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 2 | 0 |
| Table 901 — Assembly Line | WRITE | 1 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 3 | 0 |
| Table 910 — Posted Assembly Header | WRITE | 3 | 0 |
| Table 911 — Posted Assembly Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Codeunit 5815.PostItemJnlLine` → `Codeunit 22`: CALL edge targets an object/non-procedure graph node
- `Codeunit 7320.PostTempWhseJnlLine` → `Codeunit 7301`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5815.CheckSalesShptLine | CHANGED | Codeunit 5815.UndoInitPostATO | MODIFIED_STANDARD |
| Codeunit 5815.CheckSalesShptLine | CHANGED | Codeunit 5817.CheckItemLedgEntries | STANDARD_UNCHANGED |
| Codeunit 5815.CheckSalesShptLine | CHANGED | Codeunit 5817.CollectItemLedgEntries | STANDARD_UNCHANGED |
| Codeunit 5815.CheckSalesShptLine | CHANGED | Codeunit 5817.TestSalesShptLine | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 5815.CheckSalesShptLine | CHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 5895.MakeMultiLevelAdjmt | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 5895.SetJobUpdateProperties | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 5895.SetProperties | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 7320.FindPostedWhseShptLine | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 7320.PostTempWhseJnlLine | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 7320.UndoPostedWhseShptLine | STANDARD_UNCHANGED |
| Codeunit 5815.Code | MODIFIED_STANDARD | Codeunit 7320.UpdateShptSourceDocLines | STANDARD_UNCHANGED |
| Codeunit 5815.DeleteSalesShptLineServItems | MODIFIED_STANDARD | Table 5940.CheckIfCanBeDeleted | STANDARD_UNCHANGED |
| Codeunit 5815.InsertItemEntryRelation | MODIFIED_STANDARD | Table 6507.TransferFieldsSalesShptLine | STANDARD_UNCHANGED |
| Codeunit 5815.PostItemJnlLine | MODIFIED_STANDARD | Codeunit 5817.CollectItemLedgEntries | STANDARD_UNCHANGED |
| Codeunit 5815.PostItemJnlLine | MODIFIED_STANDARD | Codeunit 5817.PostItemJnlLineAppliedToList | STANDARD_UNCHANGED |
| Codeunit 5815.PostItemJnlLine | MODIFIED_STANDARD | Codeunit 7320.InsertTempWhseJnlLine | STANDARD_UNCHANGED |
| Codeunit 5815.UndoFinalizePostATO | MODIFIED_STANDARD | Codeunit 900.UndoFinalizePostATO | STANDARD_UNCHANGED |
| Codeunit 5815.UndoInitPostATO | MODIFIED_STANDARD | Codeunit 900.UndoInitPostATO | STANDARD_UNCHANGED |
| Codeunit 5815.UndoPostATO | MODIFIED_STANDARD | Codeunit 900.UndoPostATO | STANDARD_UNCHANGED |
| Codeunit 5815.UpdateBlanketOrder | MODIFIED_STANDARD | Codeunit 900.UpdateBlanketATO | STANDARD_UNCHANGED |
| Codeunit 5815.UpdateOrderLine | MODIFIED_STANDARD | Codeunit 5817.UpdateSalesLine | STANDARD_UNCHANGED |
| Codeunit 5817.CollectItemLedgEntries | STANDARD_UNCHANGED | Codeunit 6500.CollectItemEntryRelation | MODIFIED_STANDARD |
| Codeunit 5817.PostItemJnlLineAppliedToList | STANDARD_UNCHANGED | Codeunit 6500.AdjustQuantityRounding | MODIFIED_STANDARD |
| Codeunit 5817.UpdateSalesLine | STANDARD_UNCHANGED | Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7320.InsertTempWhseJnlLine | STANDARD_UNCHANGED | Codeunit 7302.CreateWhseJnlLine | CHANGED |
| Codeunit 900.UndoFinalizePostATO | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 900.UndoInitPostATO | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 900.UndoPostATO | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 900.UpdateBlanketATO | STANDARD_UNCHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Table 111.AsmToShipmentExists | MODIFIED_STANDARD | Table 914.AsmExistsForPostedShipmentLine | STANDARD_UNCHANGED |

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

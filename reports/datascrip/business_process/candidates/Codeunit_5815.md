# NAV Business Process: Codeunit 5815

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5815`
- Maximum call depth: `5`
- Procedures discovered: `321`
- CALL edges: `470`
- Procedures with condition analysis: `321`
- Table metadata loaded: `258`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 321 |
| Call edges | 470 |
| Tables referenced | 255 |
| Unresolved call targets | 0 |
| Table usage DELETE | 34 |
| Table usage DELETEALL | 46 |
| Table usage INSERT | 84 |
| Table usage MODIFY | 114 |
| Table usage MODIFYALL | 8 |
| Table usage READ | 3028 |
| Table usage REF | 598 |
| Table usage RELATION | 414 |
| Table usage SOURCE | 10 |
| Table usage VALIDATE | 94 |
| Table usage VAR | 2217 |
| Table usage WRITE | 286 |
| Source effect commit | 3 |
| Source effect confirmation | 1 |
| Source effect error | 34 |
| Source effect exit | 251 |
| Source effect record_calculation | 12 |
| Source effect record_filter | 287 |
| Source effect record_lookup | 95 |
| Source effect record_validation | 66 |
| Source effect record_write | 99 |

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
  - Evidence: `Codeunit5815.txt:174` — `ERROR(Text005);`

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
  - Evidence: `Codeunit5815.txt:93` — `ServItem.SETCURRENTKEY("Sales/Serv. Shpt. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:94` — `ServItem.SETRANGE("Sales/Serv. Shpt. Document No.","Document No.");`
- **confirmation** — IF (ServItem.FINDFIRST) THEN → IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:97` — `DeleteServItems := CONFIRM(Text004,TRUE)`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:102-103` — `REPEAT
          TempGlobalItemLedgEntry.RESET;`
- **record_write** — IF (NOT TempGlobalItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:105` — `TempGlobalItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:106` — `TempGlobalItemEntryRelation.RESET;`
- **record_write** — IF (NOT TempGlobalItemEntryRelation.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:108` — `TempGlobalItemEntryRelation.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:131` — `TempWhseJnlLine.SETRANGE("Source Line No.","Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:155` — `InvtSetup.GET;`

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
| Table 5940 | DELETE | 1 |
| Table 5940 | READ | 6 |
| Table 5940 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:353` — `ServItem.SETCURRENTKEY("Sales/Serv. Shpt. Document No.","Sales/Serv. Shpt. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:354` — `ServItem.SETRANGE("Sales/Serv. Shpt. Document No.",SalesShptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:355` — `ServItem.SETRANGE("Sales/Serv. Shpt. Line No.",SalesShptLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:356` — `ServItem.SETRANGE("Shipment Type",ServItem."Shipment Type"::Sales);`
- **record_write** — IF (ServItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:358-360` — `REPEAT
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
  - Evidence: `Codeunit5815.txt:436` — `ItemLedgEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:437` — `ItemLedgEntry.SETRANGE("Document Type",ItemLedgEntry."Document Type"::"Sales Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:438` — `ItemLedgEntry.SETRANGE("Document No.",SalesShptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:439` — `ItemLedgEntry.SETRANGE("Document Line No.",SalesShptLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:440` — `ItemLedgEntry.SETRANGE("Serial No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:441` — `ItemLedgEntry.SETRANGE("Lot No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:442` — `ItemLedgEntry.SETRANGE("Completely Invoiced",FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:443` — `EXIT(ItemLedgEntry.FINDSET)`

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
| Table 6507 | INSERT | 1 |
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:345` — `ItemEntryRelation.INSERT;`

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
| Table 111 | INSERT | 1 |
| Table 111 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:292` — `NewSalesShptLine.INSERT;`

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
  - Evidence: `Codeunit5815.txt:212-213` — `WITH SalesShptLine DO BEGIN
        SalesShptLine2.SETRANGE("Document No.","Document No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:216` — `SalesShptLine2.FIND('=');`
- **error** — IF (SalesShptLine2.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:221` — `ERROR(Text002);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:226` — `SourceCodeSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:227` — `SalesShptHeader.GET("Document No.");`
- **exit** — IF (GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:263` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:271` — `EXIT(0);`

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
| Table 900 | MODIFY | 2 |
| Table 900 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (AsmToOrderExists(AsmHeader) AND (AsmHeader.Status = AsmHeader.Status::Released)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:414` — `AsmHeader.MODIFY;`
- **record_write** — IF (AsmToOrderExists(AsmHeader) AND (AsmHeader.Status = AsmHeader.Status::Released)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:417` — `AsmHeader.MODIFY;`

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
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:313-317` — `WITH SalesShptLine DO
        IF BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order","Blanket Order No.","Blanket Order Line No.")
        THEN BEGIN
          BlanketOrderSalesLine.TESTFIELD(Type,Type);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:313-317` — `WITH SalesShptLine DO
        IF BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order","Blanket Order No.","Blanket Order Line No.")
        THEN BEGIN
          BlanketOrderSalesLine.TESTFIELD(Type,Type);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:318` — `BlanketOrderSalesLine.TESTFIELD("No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:319` — `BlanketOrderSalesLine.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5815.txt:331` — `BlanketOrderSalesLine.MODIFY;`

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
  - Evidence: `Codeunit5815.txt:302-303` — `WITH SalesShptLine DO BEGIN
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
  - Evidence: `Codeunit5817.txt:479` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:480` — `ItemRec.GET("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:482-488` — `REPEAT
          IF Positive THEN BEGIN
            IF ("Job No." = '') AND
               NOT (("Order Type" = "Order Type"::Assembly) AND
                    PostedATOLink.GET(PostedATOLink."Assembly Document Type"::Assembly,"Document No."))
            THEN
              TESTFIELD("Remaining Quantity",Quantity);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:494` — `ValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **error** — IF (ValueEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:496-498` — `REPEAT
              IF ValueEntry."Item Charge No." <> '' THEN
                ERROR(Text012,LineRef);`
- **error** — IF (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:500` — `ERROR(Text014,LineRef);`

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
  - Evidence: `Codeunit5817.txt:555` — `TempItemLedgEntry.RESET;`
- **record_write** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:557` — `TempItemLedgEntry.DELETEALL;`
- **record_lookup** — IF (EntryRef <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:559` — `ItemLedgEntry.GET(EntryRef);`
- **record_write** — IF (EntryRef <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:561` — `TempItemLedgEntry.INSERT;`
- **error** — IF (EntryRef <> 0) ELSE → IF (NOT
           ItemTrackingMgt.CollectItemEntryRelation(
             TempItemLedgEntry,SourceType,0,DocumentNo,'',0,LineNo,BaseQty)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:573` — `ERROR(Text013,LineNo);`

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
  - Evidence: `Codeunit5817.txt:515` — `TempApplyToEntryList.FIND('-');`
- **record_validation** — IF (ItemJnlLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:517` — `ItemJnlLine.TESTFIELD(Correction,TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:544` — `TempItemEntryRelation.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:546` — `TempItemLedgEntry.INSERT;`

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
  - Evidence: `Codeunit5817.txt:623` — `SalesSetup.GET;`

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
  - Evidence: `Codeunit7150.txt:93` — `ItemAnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:95` — `ItemAnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (ItemAnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:98` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:103` — `ItemAnalysisView2.SETFILTER("Last Entry No.",'<%1',LastValueEntryNo);`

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
  - Evidence: `Codeunit7320.txt:158` — `EXIT;`
- **record_filter** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:168` — `PostedWhseShptLine2.SETFILTER("No.",'<>%1',"No.");`
- **record_filter** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:169` — `PostedWhseShptLine2.SETFILTER("Line No.",'<>%1',"Line No.");`
- **error** — IF (FINDFIRST) THEN → IF (NOT PostedWhseShptLine2.ISEMPTY AND NOT IsATO(UndoType,UndoID,SourceRefNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:171` — `ERROR(Text000,TABLECAPTION);`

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
  - Evidence: `Codeunit7320.txt:30-31` — `WITH ItemJnlLine DO BEGIN
        WhseEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:32` — `WhseEntry.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:33` — `WhseEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:34` — `WhseEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:35` — `WhseEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:36` — `WhseEntry.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:37` — `WhseEntry.SETRANGE("Reference No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:38` — `WhseEntry.SETRANGE("Item No.","Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:74` — `TempWhseJnlLine.INSERT;`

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
  - Evidence: `Codeunit7320.txt:100` — `PostedWhseShptLine.TESTFIELD("Source Type");`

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
  - Evidence: `Table111.txt:629` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table111.txt:630` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table111.txt:630` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`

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
  - Evidence: `Table5940.txt:851-854` — `EXIT(
          STRSUBSTNO(
            Text000,
            TABLECAPTION,"No."));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:856` — `ServItemComponent.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:857` — `ServItemComponent.SETCURRENTKEY(Type,"No.",Active);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:858` — `ServItemComponent.SETRANGE(Type,ServItemComponent.Type::"Service Item");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:859` — `ServItemComponent.SETRANGE("No.","No.");`
- **exit** — IF (ServItemComponent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5940.txt:861-864` — `EXIT(
          STRSUBSTNO(
            Text001,
            TABLECAPTION,"No.",ServItemComponent.TABLECAPTION,ServItemComponent."Parent Service Item No."));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:866` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:867` — `ServContractLine.SETCURRENTKEY("Service Item No.","Contract Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:868` — `ServContractLine.SETRANGE("Service Item No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:869` — `ServContractLine.SETFILTER("Contract Status",'<>%1',ServContractLine."Contract Status"::Cancelled);`
- **exit** — IF (ServContractLine.FIND('-')) THEN → IF (ServContract.GET(ServContractLine."Contract Type",ServContractLine."Contract No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5940.txt:872-873` — `EXIT(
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
  - Evidence: `Codeunit5775.txt:28` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:30` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:32` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:34` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:39` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:41` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:43` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:45` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:48` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:50` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:52` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:54` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:58` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:60` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:65` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:67` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:69` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:71` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:73` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:76` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:78` — `ERROR(Text000);`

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
  - Evidence: `Codeunit5817.txt:768` — `Job.GET(ItemJnlLine2."Job No.");`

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
| Table 336 | DELETE | 1 |
| Table 337 | INSERT | 1 |
| Table 336 | READ | 1 |
| Table 337 | VALIDATE | 1 |
| Table 336 | WRITE | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:732-735` — `WITH TempItemLedgEntry DO BEGIN
        IF FIND('-') THEN BEGIN
          REPEAT
            TrackingSpecification.GET("Entry No.");`
- **record_validation** — IF (NOT TrackingIsATO(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:739` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (NOT TrackingIsATO(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:747` — `ReservEntry.INSERT;`
- **record_write** — IF (NOT TrackingIsATO(TrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:750` — `TempReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:752` — `TrackingSpecification.DELETE;`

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
  - Evidence: `Codeunit5895.txt:1520` — `EXIT(ToInventoryAdjmtEntryOrder.FINDFIRST);`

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
  - Evidence: `Codeunit5895.txt:132` — `AvgCostRndgBuf.DELETEALL;`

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
  - Evidence: `Codeunit5895.txt:117` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:118` — `GLSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:122` — `SourceCodeSetup.GET;`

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
  - Evidence: `Codeunit5895.txt:165` — `EXIT(NOT ToItem.ISEMPTY);`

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
| Table 5896 | MODIFY | 1 |
| Table 5896 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1548` — `InvtAdjmtEntryOrder.MODIFY;`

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
  - Evidence: `Codeunit5895.txt:179` — `TheItem.SETCURRENTKEY("Low-Level Code");`
- **record_filter** — IF (TheItem.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:181` — `TheItem.SETRANGE("Low-Level Code",TheItem."Low-Level Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:190` — `TempAvgCostAdjmtEntryPoint.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:191` — `TempAvgCostAdjmtEntryPoint.DELETEALL;`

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
| Table 5896 | MODIFY | 1 |
| Table 5896 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1443` — `InvtAdjmtEntryOrder.MODIFY;`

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
  - Evidence: `Codeunit5895.txt:1784-1787` — `WITH AppliedEntryToAdjustBuf DO BEGIN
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
  - Evidence: `Codeunit5895.txt:1415` — `EXIT(ToInventoryAdjmtEntryOrder.FINDFIRST);`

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
  - Evidence: `Codeunit6500.txt:939` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:940` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:941` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:942` — `ItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:943` — `ItemEntryRelation.SETRANGE("Source Subtype",SourceSubtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:944` — `ItemEntryRelation.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:945` — `ItemEntryRelation.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:946` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:947` — `ItemEntryRelation.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:949-950` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:952` — `TempItemLedgEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:955` — `EXIT(Quantity = TotalQty);`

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
  - Evidence: `Codeunit7150.txt:69` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:70` — `ItemBudgetEntry.RESET;`
- **exit** — IF (LastEntryNoIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:72` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:74` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:80` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:86` — `COMMIT;`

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
| Table 7152 | MODIFY | 1 |
| Table 7134 | READ | 1 |
| Table 7154 | REF | 1 |
| Table 7156 | REF | 1 |
| Table 7152 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:124` — `ItemAnalysisView.TESTFIELD(Blocked,FALSE);`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         ItemAnalysisView."Include Budgets") THEN → IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:145` — `ItemBudgetEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         ItemAnalysisView."Include Budgets") THEN → IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:146` — `ItemBudgetEntry.SETRANGE("Entry No.",ItemAnalysisView."Last Budget Entry No." + 1,LastItemBudgetEntryNo);`
- **record_write** — IF (Updated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:155` — `ItemAnalysisView.MODIFY;`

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
  - Evidence: `Codeunit7302.txt:50-55` — `WITH ItemJnlLine DO BEGIN
        IF ((NOT "Phys. Inventory") AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) OR
           ("Value Entry Type" IN ["Value Entry Type"::Rounding,"Value Entry Type"::Revaluation]) OR
           Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:171` — `EXIT(TRUE);`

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
| Table 7325 | DELETEALL | 1 |
| Table 7323 | READ | 3 |
| Table 7325 | READ | 2 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:269` — `PostedWhseShptLine2.SETRANGE("No.",PostedWhseShptLine."No.");`
- **record_filter** — IF (PostedWhseShptLine2.FIND('-')) THEN → IF (Sum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:276` — `WhsePickRequest.SETRANGE("Document Type",WhsePickRequest."Document Type"::Shipment);`
- **record_filter** — IF (PostedWhseShptLine2.FIND('-')) THEN → IF (Sum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:277` — `WhsePickRequest.SETRANGE("Document No.",PostedWhseShptLine."No.");`
- **record_write** — IF (PostedWhseShptLine2.FIND('-')) THEN → IF (Sum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:278` — `WhsePickRequest.DELETEALL;`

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
| Table 7323 | INSERT | 1 |
| Table 7323 | READ | 3 |
| Table 7323 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:220-221` — `WITH OldPostedWhseShptLine DO BEGIN
        NewPostedWhseShptLine.SETRANGE("No.","No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:224` — `NewPostedWhseShptLine.FIND('=');`
- **error** — IF (NewPostedWhseShptLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:229` — `ERROR(Text001);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:233` — `NewPostedWhseShptLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:239` — `NewPostedWhseShptLine.INSERT;`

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
  - Evidence: `Codeunit7320.txt:429` — `PostedATOLink.SETRANGE("Document Type",PostedATOLink."Document Type"::"Sales Shipment");`
- **record_filter** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:430` — `PostedATOLink.SETRANGE("Document No.",UndoID);`
- **record_filter** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:431` — `PostedATOLink.SETRANGE("Document Line No.",SourceRefNo);`
- **exit** — IF (UndoType = DATABASE::"Sales Shipment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:432` — `EXIT(NOT PostedATOLink.ISEMPTY);`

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
  - Evidence: `Codeunit7320.txt:389-393` — `WITH PostedWhseShptLine DO BEGIN
        CASE "Source Type" OF
          DATABASE::"Sales Line":
            BEGIN
              SalesLine.GET("Source Subtype","Source No.","Source Line No.");`
- **exit** — IF (NOT (SalesLine."Quantity Shipped" < SalesLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:395` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:397-399` — `DATABASE::"Purchase Line":
            BEGIN
              PurchLine.GET("Source Subtype","Source No.","Source Line No.");`
- **exit** — IF (NOT (PurchLine."Return Qty. Shipped" < PurchLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:401` — `EXIT;`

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
| Table 7320 | MODIFY | 1 |
| Table 7321 | MODIFY | 1 |
| Table 7320 | READ | 1 |
| Table 7321 | READ | 6 |
| Table 7321 | VALIDATE | 2 |
| Table 7320 | WRITE | 1 |
| Table 7321 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:314-315` — `WITH PostedWhseShptLine DO BEGIN
        WhseShptLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:316` — `WhseShptLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:317` — `WhseShptLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:318` — `WhseShptLine.SETRANGE("Source No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:319` — `WhseShptLine.SETRANGE("Source Line No.","Source Line No.");`
- **record_validation** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:321` — `WhseShptLine.VALIDATE("Qty. Shipped",WhseShptLine."Qty. Shipped" - Quantity);`
- **record_validation** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:322` — `WhseShptLine.VALIDATE("Qty. Outstanding",WhseShptLine."Qty. Outstanding" + Quantity);`
- **record_lookup** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine."Qty. Shipped" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:326` — `WhseShptHeader.GET(WhseShptLine."No.");`
- **record_write** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine."Qty. Shipped" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:328` — `WhseShptHeader.MODIFY;`
- **record_write** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:330` — `WhseShptLine.MODIFY;`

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
  - Evidence: `Codeunit900.txt:888` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:889` — `TempItemLedgEntry.DELETEALL;`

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
  - Evidence: `Codeunit900.txt:908` — `AssembledItem.GET(PostedAsmHeader."Item No.");`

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
  - Evidence: `Codeunit99000832.txt:291` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000832.txt:293-295` — `WITH NewSalesLine DO BEGIN
        IF ("Document Type" = "Document Type"::Invoice) AND ("Shipment No." = '') THEN
          EXIT;`
- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000832.txt:298` — `EXIT;`
- **exit** — IF ("Document Type" = OldSalesLine."Document Type") THEN → IF ("Line No." = OldSalesLine."Line No.") THEN → IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000832.txt:302` — `EXIT;`
- **exit** — IF ("Line No." = 0) THEN → IF (NOT SalesLine.GET("Document Type","Document No.","Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000832.txt:305` — `EXIT;`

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
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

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
  - Evidence: `Table5940.txt:799` — `ServItemLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:800` — `ServItemLine.SETCURRENTKEY("Service Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:801` — `ServItemLine.SETRANGE("Service Item No.","No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5940.txt:802` — `EXIT(ServItemLine.FINDFIRST);`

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
  - Evidence: `Table910.txt:181` — `EXIT("Assemble to Order");`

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
  - Evidence: `Table914.txt:59` — `EXIT(FINDFIRST);`

---

### Codeunit 22.SetCalledFromAdjustment

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Codeunit 22.SetCalledFromAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 398.CalculateTax

- Depth: 3
- Call path: Codeunit 5815.UpdateBlanketOrder → Table 37.InitOutstanding → Table 37.InitOutstandingAmount → Codeunit 398.CalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:46` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:55` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:56` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:66` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:67` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:69` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:71` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:73` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:75` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:76` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:94` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:111-114` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 5402.CalcBaseQty

- Depth: 3
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO → Codeunit 900.UpdateBlanketATOLines → Codeunit 5402.CalcBaseQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (QtyPerUOM = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:51` — `ERROR(Text001);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:53` — `EXIT(RoundQty(Qty * QtyPerUOM));`

---

### Codeunit 5402.RoundQty

- Depth: 3
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO → Codeunit 900.UpdateBlanketATOLines → Codeunit 5402.RoundQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:66` — `EXIT(ROUND(Qty,QtyRndPrecision));`

---

### Codeunit 5804.SetProperties

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Codeunit 5804.SetProperties
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5817.TestItemChargeAssignmentPurch

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestItemChargeAssignmentPurch
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | REF | 1 |
| Table 6651 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (UndoType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:413` — `EXIT;`
- **error** — IF (NOT ISEMPTY) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:419` — `ERROR(Text011,UndoLineNo,"Document Type","Document No.","Line No.");`

---

### Codeunit 5817.TestItemChargeAssignmentSales

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestItemChargeAssignmentSales
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | REF | 1 |
| Table 6661 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (UndoType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:435` — `EXIT;`
- **error** — IF (NOT ISEMPTY) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:441` — `ERROR(Text011,UndoLineNo,"Document Type","Document No.","Line No.");`

---

### Codeunit 5817.TestPostedInvtPickLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedInvtPickLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:397` — `ERROR(Text010,UndoLineNo);`

---

### Codeunit 5817.TestPostedInvtPutAwayLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedInvtPutAwayLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:382` — `ERROR(Text009,UndoLineNo);`

---

### Codeunit 5817.TestPostedWhseReceiptLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | REF | 1 |
| Table 911 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (UndoType) = DATABASE::"Posted Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:158` — `EXIT(TRUE);`
- **exit** — CASE (UndoType) = DATABASE::"Posted Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:165` — `EXIT(TRUE);`
- **exit** — IF (NOT WhseUndoQty.FindPostedWhseRcptLine(
           PostedWhseReceiptLine,UndoType,UndoID,SourceType,SourceSubtype,SourceID,SourceRefNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:172` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:178` — `EXIT(TRUE);`

---

### Codeunit 5817.TestPostedWhseShipmentLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseShipmentLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN → IF (NOT CONFIRM(Text007,TRUE,UndoLineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:352` — `ERROR('');`

---

### Codeunit 5817.TestRgstrdWhseActivityLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestRgstrdWhseActivityLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:306` — `ERROR(Text002,UndoLineNo);`

---

### Codeunit 5817.TestWarehouseActivityLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestWarehouseActivityLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN → IF (UndoType = DATABASE::"Assembly Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:288` — `ERROR(Text002,UndoLineNo);`
- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:289` — `ERROR(Text003,UndoLineNo);`

---

### Codeunit 5817.TestWarehouseReceiptLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestWarehouseReceiptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:321` — `ERROR(Text005,UndoLineNo);`

---

### Codeunit 5817.TestWarehouseShipmentLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestWarehouseShipmentLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:336` — `ERROR(Text006,UndoLineNo);`

---

### Codeunit 5817.TestWhseWorksheetLine

- Depth: 3
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestWhseWorksheetLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:367` — `ERROR(Text008,UndoLineNo);`

---

### Codeunit 5817.TrackingIsATO

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 5817.TrackingIsATO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 904 | READ | 6 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:790-792` — `WITH TrackingSpecification DO BEGIN
        IF "Source Type" <> DATABASE::"Sales Line" THEN
          EXIT(FALSE);`
- **exit** — IF (NOT "Prohibit Cancellation") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:794` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:796` — `ATOLink.SETCURRENTKEY(Type,"Document Type","Document No.","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:797` — `ATOLink.SETRANGE(Type,ATOLink.Type::Sale);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:798` — `ATOLink.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:799` — `ATOLink.SETRANGE("Document No.","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:800` — `ATOLink.SETRANGE("Document Line No.","Source Ref. No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:801` — `EXIT(NOT ATOLink.ISEMPTY);`

---

### Codeunit 5895.AdjustItemAppliedCost

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:214` — `TempItemLedgEntry.FINDSET;`

---

### Codeunit 5895.AdjustItemAvgCost

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **exit** — IF (NOT IsAvgCostItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:939` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:943` — `TempFixApplBuffer.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:944` — `TempFixApplBuffer.DELETEALL;`
- **exit** — IF ((ConsumpAdjmtInPeriodWithOutput <> 0D) AND
               (ConsumpAdjmtInPeriodWithOutput <= "Valuation Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:956` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:960` — `TempAvgCostAdjmtEntryPoint.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:961` — `TempAvgCostAdjmtEntryPoint.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:967-970` — `WHILE NOT Restart AND AvgValueEntriesToAdjustExist(
                    TempOutbndValueEntry,TempExcludedValueEntry,AvgCostAdjmtEntryPoint)
            DO BEGIN
              RemainingOutbnd := TempOutbndValueEntry.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:971` — `TempOutbndValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:972` — `TempOutbndValueEntry.FIND('-');`

---

### Codeunit 5895.CopyItemToItem

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InvtToAdjustExist → Codeunit 5895.CopyItemToItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |

---

### Codeunit 5895.CopyOrderAdmtEntryToOrderAdjmt

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.AssemblyToAdjustExists → Codeunit 5895.CopyOrderAdmtEntryToOrderAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | READ | 2 |

---

### Codeunit 5895.GetAddReportingCurrency

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Codeunit 5895.GetAddReportingCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:141` — `Currency.GET(GLSetup."Additional Reporting Currency");`

---

### Codeunit 5895.GetItem

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Item."No." <> ItemNo) OR IsDeletedItem) THEN → IF (NOT IsDeletedItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1836` — `Item.GET(ItemNo)`

---

### Codeunit 5895.InsertDeletedItem

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InvtToAdjustExist → Codeunit 5895.InsertDeletedItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | INSERT | 1 |
| Table 27 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1849` — `Item.INSERT;`

---

### Codeunit 5895.ItemInFilteredSetExists

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.ItemInFilteredSetExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1453-1455` — `WITH TempItem DO BEGIN
        IF NOT Item.GET(ItemNo) THEN
          EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1453-1455` — `WITH TempItem DO BEGIN
        IF NOT Item.GET(ItemNo) THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1459` — `EXIT(NOT ISEMPTY);`

---

### Codeunit 5895.OpenWindow

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Codeunit 5895.OpenWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.PostAdjmtBuf

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1629-1630` — `REPEAT
            OrigValueEntry.GET("Entry No.");`

---

### Codeunit 5895.PostOutputAdjmtBuf

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.PostOutputAdjmtBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.UpdateItemUnitCost

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5804 | MODIFYALL | 1 |
| Table 5804 | READ | 4 |
| Table 5804 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1800-1802` — `WITH Item DO BEGIN
        IF IsDeletedItem THEN
          EXIT;`
- **record_filter** — IF (NOT LevelExceeded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1808` — `AvgCostAdjmtPoint.SETRANGE("Item No.","No.");`
- **record_filter** — IF (NOT LevelExceeded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1809` — `AvgCostAdjmtPoint.SETRANGE("Cost Is Adjusted",FALSE);`
- **record_write** — IF (NOT LevelExceeded) THEN → IF ("Costing Method" <> "Costing Method"::Average) THEN → IF (AvgCostAdjmtPoint.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1812` — `AvgCostAdjmtPoint.MODIFYALL("Cost Is Adjusted",TRUE);`
- **record_lookup** — IF (NOT LevelExceeded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1814` — `"Cost is Adjusted" := AvgCostAdjmtPoint.ISEMPTY;`

---

### Codeunit 5895.UpDateWindow

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.UpDateWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.Calculate

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Codeunit 7150.InitWindow

- Depth: 3
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.InitWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7150.UpdateBudgetEntries

- Depth: 3
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7156 | DELETEALL | 1 |
| Table 7134 | READ | 5 |
| Table 7156 | READ | 3 |
| Table 7156 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:206` — `ItemAnalysisViewBudgetEntry.SETRANGE("Analysis Area",ItemAnalysisView."Analysis Area");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:207` — `ItemAnalysisViewBudgetEntry.SETRANGE("Analysis View Code",ItemAnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:208` — `ItemAnalysisViewBudgetEntry.SETFILTER("Entry No.",'>%1',DeleteFromEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:209` — `ItemAnalysisViewBudgetEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:210` — `ItemAnalysisViewBudgetEntry.RESET;`
- **record_filter** — IF (ItemAnalysisView."Item Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:213` — `ItemBudgetEntry.SETFILTER("Item No.",ItemAnalysisView."Item Filter");`
- **record_filter** — IF (ItemAnalysisView."Location Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:215` — `ItemBudgetEntry.SETFILTER("Location Code",ItemAnalysisView."Location Filter");`
- **exit** — IF (ItemBudgetEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:217` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:218` — `ItemBudgetEntry.FINDSET(TRUE);`

---

### Codeunit 7150.UpdateEntries

- Depth: 3
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:166` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:168` — `ItemAnalysisViewSource.SETRANGE(AnalysisArea,ItemAnalysisView."Analysis Area");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:169` — `ItemAnalysisViewSource.SETRANGE(AnalysisViewCode,ItemAnalysisView.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:170` — `ItemAnalysisViewSource.SETRANGE(EntryNo,ItemAnalysisView."Last Entry No." + 1,LastValueEntryNo);`
- **record_filter** — IF (ItemAnalysisView."Item Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:172` — `ItemAnalysisViewSource.SETFILTER(ItemNo,ItemAnalysisView."Item Filter");`
- **record_filter** — IF (ItemAnalysisView."Location Filter" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:175` — `ItemAnalysisViewSource.SETFILTER(LocationCode,ItemAnalysisView."Location Filter");`
- **record_lookup** — IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) THEN → IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND
               (ItemLedgerEntryType = ItemLedgerEntryType::Purchase) AND
               (CostAmountNonInvtbl <> 0) AND
               (ItemChargeNo <> '' )) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:189` — `ItemLedgerEntry.GET(ItemLedgerEntryNo);`

---

### Codeunit 7150.UpdateWindowHeader

- Depth: 3
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateWindowHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:484` — `Object.GET(Object.Type::Table,'',TableID);`

---

### Codeunit 7302.CalcCubageAndWeight

- Depth: 3
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.GetBaseUOM

- Depth: 3
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetBaseUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1055` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 7302.GetBin

- Depth: 3
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Bin."Location Code" <> LocationCode) OR
         (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1036` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1040` — `Bin.TESTFIELD("Zone Code");`

---

### Codeunit 7302.GetLocation

- Depth: 3
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetLocation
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

### Codeunit 7302.GetWhseJnlLineBinCode

- Depth: 3
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetWhseJnlLineBinCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (BinCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1800` — `EXIT(AdjBinCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1801` — `SourceCodeSetup.GET;`
- **exit** — IF (SourceCode = SourceCodeSetup."Service Management") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1803` — `EXIT(BinCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1804` — `EXIT(AdjBinCode);`

---

### Codeunit 7302.TransferWhseItemTrkg

- Depth: 3
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.TransferWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1401` — `EXIT;`
- **record_validation** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1403` — `WhseJnlLine.TESTFIELD("Qty. per Unit of Measure",1);`

---

### Codeunit 7320.DeleteWhseItemEntryRelation

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 7320.UndoPostedWhseShptLine → Codeunit 7320.DeleteWhseItemEntryRelationShpt → Codeunit 7320.DeleteWhseItemEntryRelation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6509 | DELETEALL | 1 |
| Table 6509 | READ | 5 |
| Table 6509 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:351-352` — `WhseItemEntryRelation.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:353` — `WhseItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:354` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:355` — `WhseItemEntryRelation.SETRANGE("Source ID",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:356` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.",SourceLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:357` — `WhseItemEntryRelation.DELETEALL;`

---

### Codeunit 7320.UpdateWhseRequest

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 7320.UpdateShptSourceDocLines → Codeunit 7320.UpdateWhseRequestShpt → Codeunit 7320.UpdateWhseRequest
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.CheckPossibleToUndo

- Depth: 3
- Call path: Codeunit 5815.UndoInitPostATO → Codeunit 900.UndoInitPostATO → Codeunit 900.UndoInitPost → Codeunit 900.CheckPossibleToUndo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |
| Table 911 | READ | 3 |
| Table 910 | REF | 1 |
| Table 911 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1171` — `EXIT(TRUE);`
- **error** — IF (PostedAsmLine.COUNT <> COUNT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1184` — `ERROR(Text011,PostedAsmHeader."No.",AsmHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1187` — `PostedAsmLine.FINDSET;`

---

### Codeunit 900.GetSourceCode

- Depth: 3
- Call path: Codeunit 5815.UndoInitPostATO → Codeunit 900.UndoInitPostATO → Codeunit 900.UndoInitPost → Codeunit 900.GetSourceCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1136` — `SourceCodeSetup.GET;`

---

### Codeunit 900.MakeInvtAdjmt

- Depth: 3
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.MakeInvtAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1289` — `InvtSetup.GET;`

---

### Codeunit 900.RecreateAsmOrderWithUndo

- Depth: 3
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 911 | READ | 3 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1082` — `PostedAsmLine.SETRANGE("Document No.",PostedAsmHeader."No.");`

---

### Codeunit 900.UndoPostHeader

- Depth: 3
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.UndoPostLines

- Depth: 3
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.UpdateAsmOrderWithUndo

- Depth: 3
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.UpdateAsmOrderWithUndo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 911 | READ | 4 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1030` — `PostedAsmLine.SETRANGE("Document No.",PostedAsmHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1031` — `PostedAsmLine.SETFILTER("Quantity (Base)",'<>0');`

---

### Codeunit 99000831.UpdateOrderTracking

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 2 |
| Table 337 | MODIFY | 1 |
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 337 | VALIDATE | 1 |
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

### Codeunit 99000832.AssignForPlanning

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000832.AssignForPlanning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000832.txt:473-475` — `WITH SalesLine DO BEGIN
        IF "Document Type" <> "Document Type"::Order THEN
          EXIT;`
- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000832.txt:477` — `EXIT;`

---

### Codeunit 99000845.AutoTrack

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack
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

### Codeunit 99000845.ClearSurplus

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.ClearSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 2 |
| Table 99000849 | DELETEALL | 1 |
| Table 337 | READ | 10 |
| Table 99000849 | READ | 2 |
| Table 337 | WRITE | 2 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2515` — `CalcReservEntry.TESTFIELD("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2518` — `ReservEntry2.SETRANGE("Reservation Status",ReservEntry2."Reservation Status"::Surplus);`
- **record_filter** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2521` — `ReservEntry2.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2522` — `ReservEntry2.SETRANGE("Lot No.",'');`
- **exit** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN → IF (NOT ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2528` — `EXIT;`
- **record_filter** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2529` — `ActionMessageEntry.RESET;`
- **record_filter** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2530` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2531-2532` — `REPEAT
          ActionMessageEntry.SETRANGE("Reservation Entry",ReservEntry2."Entry No.");`
- **record_write** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2533` — `ActionMessageEntry.DELETEALL;`
- **record_write** — IF (ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2538-2539` — `REPEAT
          ReservEntry2.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2542` — `ReservEntry2.SETRANGE("Reservation Status",ReservEntry2."Reservation Status"::Prospect);`
- **record_write** — IF (ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2544-2545` — `REPEAT
          ReservEntry2.DELETE;`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries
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

### Codeunit 99000845.ModifyUnitOfMeasure

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.ModifyUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.SetSalesLine

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:125` — `TempTrackingSpecification.DELETEALL;`

---

### Report 1095.SetProperties

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.UpdateJobItemCost → Report 1095.SetProperties
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 32.AppliedEntryToAdjustExists

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InvtToAdjustExist → Table 32.AppliedEntryToAdjustExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table32.txt:343` — `EXIT(FIND('-'));`

---

### Table 32.SetAppliedEntryToAdjust

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.SetAppliedEntryToAdjustFromBuf → Table 32.SetAppliedEntryToAdjust
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.UpdateItemTracking

- Depth: 3
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.GetSalesHeader

- Depth: 3
- Call path: Codeunit 5815.UpdateBlanketOrder → Table 37.InitOutstanding → Table 37.InitOutstandingAmount → Table 37.GetSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2987` — `SalesHeader.GET("Document Type","Document No.");`
- **record_validation** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN → IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2991` — `SalesHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN → IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2992` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN → IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2993` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 5896.GetCostsFromItem

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.GetUnitCostsFromItem

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeWIPAdjmt → Table 5896.GetUnitCostsFromItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Table 98.FirstAllowedPostingDate

- Depth: 3
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Table 98.FirstAllowedPostingDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5402.QtyRndPrecision

- Depth: 4
- Call path: Codeunit 5815.UpdateBlanketOrder → Codeunit 900.UpdateBlanketATO → Codeunit 900.UpdateBlanketATOLines → Codeunit 5402.RoundQty → Codeunit 5402.QtyRndPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:71` — `EXIT(0.00001);`

---

### Codeunit 5804.UpdateUnitCost

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost → Codeunit 5804.UpdateUnitCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5817.FindPostedAsmHeader

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.FindPostedAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:781` — `PostedAsmHeader.SETCURRENTKEY("Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:782` — `PostedAsmHeader.SETRANGE("Order No.",SourceID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:783` — `PostedAsmHeader.FINDFIRST;`

---

### Codeunit 5817.TestAsmHeader

- Depth: 4
- Call path: Codeunit 5815.UndoInitPostATO → Codeunit 900.UndoInitPostATO → Codeunit 900.UndoInitPost → Codeunit 900.CheckPossibleToUndo → Codeunit 5817.TestAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | REF | 1 |
| Table 910 | REF | 1 |

---

### Codeunit 5817.TestAsmLine

- Depth: 4
- Call path: Codeunit 5815.UndoInitPostATO → Codeunit 900.UndoInitPostATO → Codeunit 900.UndoInitPost → Codeunit 900.CheckPossibleToUndo → Codeunit 5817.TestAsmLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | REF | 1 |
| Table 911 | REF | 1 |

---

### Codeunit 5817.TestRgstrdWhseActivityLine2

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestRgstrdWhseActivityLine2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:258` — `ERROR(Text003,UndoLineNo);`

---

### Codeunit 5817.TestWarehouseActivityLine2

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestWarehouseActivityLine2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:244` — `ERROR(Text002,UndoLineNo);`

---

### Codeunit 5817.TestWarehouseBinContent

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestWarehouseBinContent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:217` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:219` — `BinContent.GET("Location Code","Bin Code","Item No.","Variant Code","Unit of Measure Code");`
- **error** — IF (QtyAvailToTake < UndoQtyBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:222-229` — `ERROR(Text015,
            "Item No.",
            "Variant Code",
            "Unit of Measure Code",
            "Location Code",
            "Bin Code",
            UndoQtyBase,
            QtyAvailToTake);`

---

### Codeunit 5817.TestWarehouseEntry

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestWarehouseEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:186-188` — `WITH WarehouseEntry DO BEGIN
        IF PostedWhseReceiptLine."Location Code" = '' THEN
          EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:189` — `Location.GET(PostedWhseReceiptLine."Location Code");`
- **error** — IF (Location."Bin Mandatory") THEN → IF ("Qty. (Base)" < PostedWhseReceiptLine."Qty. (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:199` — `ERROR(Text001,UndoLineNo);`

---

### Codeunit 5817.TestWhseWorksheetLine2

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestWhseWorksheetLine2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:272` — `ERROR(Text004,TABLECAPTION,UndoLineNo);`

---

### Codeunit 5895.AdjustOutbndAvgEntry

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry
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
  - Evidence: `Codeunit5895.txt:1112` — `OutbndItemLedgEntry.GET(OutbndValueEntry."Item Ledger Entry No.");`
- **exit** — IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1114` — `EXIT;`
- **exit** — IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1116` — `EXIT;`

---

### Codeunit 5895.AvgCostAdjmtEntryPointExist

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgCostAdjmtEntryPointExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5804 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:992` — `AvgCostAdjmtEntryPoint.SETCURRENTKEY("Item No.","Cost Is Adjusted","Valuation Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:993` — `AvgCostAdjmtEntryPoint.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:994` — `AvgCostAdjmtEntryPoint.SETRANGE("Cost Is Adjusted",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:997` — `ToAvgCostAdjmtEntryPoint.SETCURRENTKEY("Item No.","Cost Is Adjusted","Valuation Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:998` — `EXIT(ToAvgCostAdjmtEntryPoint.FINDFIRST);`

---

### Codeunit 5895.AvgValueEntriesToAdjustExist

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | INSERT | 2 |
| Table 5802 | READ | 3 |
| Table 5802 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (FINDFIRST) THEN → IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND
                  AvgCostAdjmtEntryPoint.PrevValuationAdjusted(ValueEntry)) OR
             ((ConsumpAdjmtInPeriodWithOutput <> 0D) AND
              (ConsumpAdjmtInPeriodWithOutput <= AvgCostAdjmtEntryPoint."Valuation Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1044` — `EXIT(FALSE);`
- **record_filter** — IF (FINDFIRST) THEN → IF (NOT OutbndValueEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1056` — `OutbndValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **exit** — IF (FINDFIRST) THEN → IF (NOT OutbndValueEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1057` — `EXIT(TRUE);`
- **record_write** — IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1071` — `OutbndValueEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1084` — `ExcludedValueEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1094` — `EXIT(NOT OutbndValueEntry.ISEMPTY AND NOT ISEMPTY);`

---

### Codeunit 5895.CopyAdjmtEntryPointToBuf

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.CopyAdjmtEntryPointToBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.CopyILEToILE

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.CopyILEToILE
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

---

### Codeunit 5895.DeleteAvgBuffers

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.DeleteAvgBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | DELETEALL | 2 |
| Table 5802 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2197` — `OutbndValueEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2198` — `ExcludedValueEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2199` — `AvgCostExceptionBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2200` — `RevaluationPoint.DELETEALL;`

---

### Codeunit 5895.EliminateRndgResidual

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.EliminateRndgResidual
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:882` — `RndgResidualBuf.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:883` — `RndgResidualBuf.SETRANGE("Completely Invoiced",FALSE);`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:885` — `RndgResidualBuf.SETRANGE("Completely Invoiced");`
- **record_calculation** — IF (RndgResidualBuf.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:886` — `RndgResidualBuf.CALCSUMS("Adjusted Cost","Adjusted Cost (ACY)");`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:891` — `ValueEntry.RESET;`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:892` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:893` — `ValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:894` — `ValueEntry.SETRANGE("Entry Type",ValueEntry."Entry Type"::"Direct Cost");`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:895` — `ValueEntry.SETRANGE("Item Charge No.",'');`
- **record_filter** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:896` — `ValueEntry.SETRANGE(Adjustment,FALSE);`
- **record_lookup** — IF (RndgResidualBuf.ISEMPTY) THEN → IF (HasNewCost(RndgCost,RndgCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:897` — `ValueEntry.FINDLAST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:904` — `RndgResidualBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:905` — `RndgResidualBuf.DELETEALL;`

---

### Codeunit 5895.ForwardAppliedCost

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (LevelNo[3] = MaxLevels) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:243` — `EXIT;`

---

### Codeunit 5895.GetNextDate

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.GetNextDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrentDate = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1101` — `EXIT(01010002D);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1102` — `EXIT(CALCDATE('<+1D>',CurrentDate));`

---

### Codeunit 5895.HasNewCost

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf → Codeunit 5895.HasNewCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1859` — `EXIT((NewCost <> 0) OR (NewCostACY <> 0));`

---

### Codeunit 5895.InitAdjmtJnlLine

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf → Codeunit 5895.InitAdjmtJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.IsAvgCostItem

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.IsAvgCostItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1854` — `EXIT(Item."Costing Method" = Item."Costing Method"::Average);`

---

### Codeunit 5895.IsTimeForUpdate

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.UpDateWindow → Codeunit 5895.IsTimeForUpdate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (TIME - WindowUpdateTime >= 1000) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1900` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1902` — `EXIT(FALSE);`

---

### Codeunit 5895.PostItemJnlLine

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf → Codeunit 5895.PostItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.PostOutput

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.PostOutputAdjmtBuf → Codeunit 5895.PostOutput
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |
| Table 5802 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1481` — `OrigValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1482` — `OrigValueEntry.SETRANGE("Item Ledger Entry No.",TempInvtAdjmtBuf."Item Ledger Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1483` — `OrigValueEntry.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1496` — `OrigItemLedgEntry.GET("Item Ledger Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1501` — `OrigItemLedgEntry.GET("Item Ledger Entry No.");`

---

### Codeunit 5895.UpdateConsumpAvgEntry

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.UpdateConsumpAvgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 7 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1354-1356` — `WITH ValueEntry DO BEGIN
        IF "Item Ledger Entry Type" <> "Item Ledger Entry Type"::Consumption THEN
          EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1358` — `ConsumpItemLedgEntry.GET("Item Ledger Entry No.");`
- **record_filter** — IF (NOT ConsumpItemLedgEntry."Completely Invoiced") THEN → IF (NOT IsDeletedItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1361` — `ItemLedgEntry.SETCURRENTKEY("Item No.","Entry Type","Variant Code","Drop Shipment","Location Code","Posting Date");`
- **record_filter** — IF (NOT ConsumpItemLedgEntry."Completely Invoiced") THEN → IF (NOT IsDeletedItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1362` — `ItemLedgEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (NOT ConsumpItemLedgEntry."Completely Invoiced") THEN → IF (NOT IsDeletedItem) THEN → IF (NOT AvgCostAdjmtPoint.IsAvgCostCalcTypeItem("Valuation Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1364` — `ItemLedgEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (NOT ConsumpItemLedgEntry."Completely Invoiced") THEN → IF (NOT IsDeletedItem) THEN → IF (NOT AvgCostAdjmtPoint.IsAvgCostCalcTypeItem("Valuation Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1365` — `ItemLedgEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (NOT ConsumpItemLedgEntry."Completely Invoiced") THEN → IF (NOT IsDeletedItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1367` — `ItemLedgEntry.SETRANGE("Posting Date",0D,"Valuation Date");`
- **record_calculation** — IF (NOT ConsumpItemLedgEntry."Completely Invoiced") THEN → IF (NOT IsDeletedItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1368` — `ItemLedgEntry.CALCSUMS("Invoiced Quantity");`

---

### Codeunit 5896.CalcActualUsageCosts

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcActualVariances

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualVariances
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcOutputEntryCostAdjmts

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcOutputEntryCostAdjmts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcOutputQty

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcOutputQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 4
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.TransferWhseItemTrkg → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.ItemTrackingOption

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Table 337.UpdateItemTracking → Codeunit 6500.ItemTrackingOption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7150.DimSetIDInFilter

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.DimSetIDInFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |
| Table 7153 | READ | 5 |

**Source-level effects by branch**

- **record_write** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:532` — `TempDimEntryBuffer.DELETEALL;`
- **record_filter** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:534` — `ItemAnalysisViewFilter.SETRANGE("Analysis Area",ItemAnalysisView."Analysis Area");`
- **record_filter** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:535` — `ItemAnalysisViewFilter.SETRANGE("Analysis View Code",ItemAnalysisView.Code);`
- **record_lookup** — IF (NOT FilterIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:536` — `FiltersExist := NOT ItemAnalysisViewFilter.ISEMPTY;`
- **exit** — IF (NOT FiltersExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:540` — `EXIT(TRUE);`
- **exit** — IF (TempDimEntryBuffer.GET(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:543` — `EXIT(TempDimEntryBuffer."Dimension Entry No." <> 0);`
- **record_lookup** — IF (ItemAnalysisViewFilter.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:547-552` — `REPEAT
          IF DimSetEntry.GET(DimSetID,ItemAnalysisViewFilter."Dimension Code") THEN
            InFilters :=
              InFilters AND
              IsValueIncludedInFilter(
                DimSetEntry."Dimension Value Code",ItemAnalysisViewFilter."Dimension Value Filter")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:562` — `TempDimEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:563` — `EXIT(InFilters);`

---

### Codeunit 7150.FlushAnalysisViewBudgetEntry

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.FlushAnalysisViewBudgetEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7156 | INSERT | 1 |
| Table 7156 | MODIFY | 1 |
| Table 7156 | READ | 1 |
| Table 7156 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT ItemAnalysisViewBudgetEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:422` — `ItemAnalysisViewBudgetEntry.FIND;`
- **record_write** — IF (NOT ItemAnalysisViewBudgetEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:426` — `ItemAnalysisViewBudgetEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:429` — `TempItemAnalysisViewBudgEntry.DELETEALL;`

---

### Codeunit 7150.FlushAnalysisViewEntry

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateEntries → Codeunit 7150.FlushAnalysisViewEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7154 | DELETE | 1 |
| Table 7154 | INSERT | 1 |
| Table 7154 | MODIFY | 1 |
| Table 7154 | READ | 2 |
| Table 7154 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND
              ((ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Sale) OR
               (ItemAnalysisViewEntry."Entry Type" = ItemAnalysisViewEntry."Entry Type"::Revaluation))) OR
             ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Purchase) AND
              (ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Purchase)) OR
             ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Inventory) AND
              (ItemAnalysisViewEntry."Item Ledger Entry Type" = ItemAnalysisViewEntry."Item Ledger Entry Type"::" "))) THEN → IF (ItemAnalysisViewEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:389` — `ItemAnalysisViewEntry.DELETE;`
- **record_lookup** — IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND
              ((ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Sale) OR
               (ItemAnalysisViewEntry."Entry Type" = ItemAnalysisViewEntry."Entry Type"::Revaluation))) OR
             ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Purchase) AND
              (ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Purchase)) OR
             ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Inventory) AND
              (ItemAnalysisViewEntry."Item Ledger Entry Type" = ItemAnalysisViewEntry."Item Ledger Entry Type"::" "))) ELSE → IF (NOT ItemAnalysisViewEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:392` — `ItemAnalysisViewEntry.FIND;`
- **record_write** — IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND
              ((ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Sale) OR
               (ItemAnalysisViewEntry."Entry Type" = ItemAnalysisViewEntry."Entry Type"::Revaluation))) OR
             ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Purchase) AND
              (ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Purchase)) OR
             ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Inventory) AND
              (ItemAnalysisViewEntry."Item Ledger Entry Type" = ItemAnalysisViewEntry."Item Ledger Entry Type"::" "))) ELSE → IF (NOT ItemAnalysisViewEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:404` — `ItemAnalysisViewEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:407` — `TempItemAnalysisViewEntry.DELETEALL;`

---

### Codeunit 7150.GetDimVal

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.GetDimVal
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (TempDimSetEntry.GET(DimSetID,DimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:438` — `EXIT(TempDimSetEntry."Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:446` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:447` — `EXIT(TempDimSetEntry."Dimension Value Code");`

---

### Codeunit 7150.UpdateAnalysisViewBudgetEntry

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.UpdateAnalysisViewBudgetEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempItemAnalysisViewBudgEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:327` — `TempItemAnalysisViewBudgEntry.MODIFY;`
- **record_write** — IF (TempItemAnalysisViewBudgEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:332` — `TempItemAnalysisViewBudgEntry.INSERT;`

---

### Codeunit 7150.UpdateAnalysisViewEntry

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateEntries → Codeunit 7150.UpdateAnalysisViewEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempItemAnalysisViewEntry.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:279` — `TempItemAnalysisViewEntry.MODIFY;`
- **record_write** — IF (TempItemAnalysisViewEntry.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:293` — `TempItemAnalysisViewEntry.INSERT;`

---

### Codeunit 7150.UpdateWindowCounter

- Depth: 4
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.UpdateWindowCounter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.GetItem

- Depth: 4
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetBaseUOM → Codeunit 7302.GetItem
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

- **exit** — IF (ItemNo = Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1061` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1063` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1065` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 7302.GetItemUnitOfMeasure

- Depth: 4
- Call path: Codeunit 5815.PostItemJnlLine → Codeunit 7320.InsertTempWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.CalcCubageAndWeight → Codeunit 7302.GetItemUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 7320.FindPostedWhseRcptLine

- Depth: 4
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 7320.FindPostedWhseRcptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | REF | 1 |
| Table 6661 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (UndoType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:129` — `EXIT;`
- **error** — IF (FINDFIRST) THEN → IF (COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7320.txt:138` — `ERROR(Text000,TABLECAPTION);`

---

### Codeunit 900.CopyCommentLines

- Depth: 4
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.CopyCommentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 906 | INSERT | 1 |
| Table 906 | READ | 4 |
| Table 906 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:303` — `AssemblyCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:304` — `AssemblyCommentLine.SETRANGE("Document No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:310` — `AssemblyCommentLine2.INSERT;`

---

### Codeunit 900.InsertHeaderItemEntryRelation

- Depth: 4
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.InsertHeaderItemEntryRelation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | INSERT | 1 |
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:850` — `ItemEntryRelation.INSERT;`

---

### Codeunit 900.InsertLineItemEntryRelation

- Depth: 4
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.InsertLineItemEntryRelation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | INSERT | 1 |
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:834` — `ItemEntryRelation.INSERT;`

---

### Codeunit 900.PostItemConsumption

- Depth: 4
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.PostItemConsumption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 911 | REF | 1 |
| Table 83 | VALIDATE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:498` — `ItemJnlLine.VALIDATE("Location Code","Location Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:503` — `Item.GET("No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:516` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 900.PostItemOutput

- Depth: 4
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.PostItemOutput
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | REF | 1 |
| Table 83 | VALIDATE | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:556` — `ItemJnlLine.VALIDATE("Location Code","Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:561-563` — `ItemJnlLine.VALIDATE("Unit Amount",
          ROUND(("Unit Cost" - "Overhead Rate") / (1 + "Indirect Cost %" / 100),
            GLSetup."Unit-Amount Rounding Precision"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:575` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 900.PostResourceConsumption

- Depth: 4
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.PostResourceConsumption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 207 | VALIDATE | 1 |
| Table 83 | VALIDATE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:778` — `ItemJnlLine.VALIDATE("Location Code","Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:797` — `ResJnlLine.VALIDATE("Resource No.","No.");`

---

### Codeunit 900.RestoreItemTracking

- Depth: 4
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 900 | READ | 1 |
| Table 904 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1208-1209` — `WITH ItemLedgEntry DO BEGIN
        AsmHeader.GET(AsmHeader."Document Type"::Order,OrderNo);`
- **record_lookup** — IF (IsATOHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1228` — `ATOLink.GET(AsmHeader."Document Type",AsmHeader."No.");`
- **record_validation** — IF (IsATOHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1229` — `ATOLink.TESTFIELD(Type,ATOLink.Type::Sale);`
- **record_lookup** — IF (IsATOHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1230` — `SalesLine.GET(ATOLink."Document Type",ATOLink."Document No.",ATOLink."Document Line No.");`

---

### Codeunit 900.SortPostedLines

- Depth: 4
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.SortPostedLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 911 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (GLSetup.OptimGLEntLockForMultiuserEnv) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:331` — `PostedAsmLine.SETCURRENTKEY(Type,"No.")`
- **record_filter** — IF (GLSetup.OptimGLEntLockForMultiuserEnv) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:333` — `PostedAsmLine.SETCURRENTKEY("Document No.","Line No.");`

---

### Codeunit 900.SumCapQtyPosted

- Depth: 4
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.SumCapQtyPosted
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:994` — `EXIT(Quantity);`

---

### Codeunit 900.SumItemQtyPosted

- Depth: 4
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.SumItemQtyPosted
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:1008` — `EXIT(Quantity);`

---

### Codeunit 900.VerifyAsmHeaderReservAfterUndo

- Depth: 4
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.VerifyAsmHeaderReservAfterUndo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.VerifyAsmLineReservAfterUndo

- Depth: 4
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.VerifyAsmLineReservAfterUndo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000778.DerivePlanningFilter

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000778.DerivePlanningFilter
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

### Codeunit 99000830.GetLastEntry

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000830.GetLastEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SignFactor

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000830.SignFactor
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

### Codeunit 99000831.GetItem

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000831.GetItem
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

### Codeunit 99000831.ModifyUnitOfMeasure

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.ModifyUnitOfMeasure → Codeunit 99000831.ModifyUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | MODIFY | 1 |
| Table 337 | READ | 9 |
| Table 337 | VALIDATE | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:461` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:462` — `ReservEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:463-466` — `ReservEntry2.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:468` — `ReservEntry2.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:469` — `ReservEntry2.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:470` — `ReservEntry2.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:471` — `ReservEntry2.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:472` — `ReservEntry2.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:473` — `ReservEntry2.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`
- **record_validation** — IF (ReservEntry2.FINDSET) THEN → IF (NewQtyPerUnitOfMeasure <> ReservEntry2."Qty. per Unit of Measure") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:477-478` — `REPEAT
            ReservEntry2.VALIDATE("Qty. per Unit of Measure",NewQtyPerUnitOfMeasure);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:479` — `ReservEntry2.MODIFY;`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick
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

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2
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

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.GetItemSetup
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

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.MatchSurplus

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus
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

### Codeunit 99000845.QuantityTracked

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.QuantityTracked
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

### Codeunit 99000845.SetPointerFilter

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.ClearSurplus → Codeunit 99000845.SetPointerFilter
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

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Codeunit 99000845.UpdateDating

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.UpdateDating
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

### Table 337.Lock

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Table 337.Lock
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

### Table 4.CheckAmountRoundingPrecision

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Codeunit 5895.GetAddReportingCurrency → Table 4.CheckAmountRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 4
- Call path: Codeunit 5815.UpdateBlanketOrder → Table 37.InitOutstanding → Table 37.InitOutstandingAmount → Table 37.GetSalesHeader → Table 4.InitRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

---

### Table 5814.IsValidDate

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt → Table 98.FirstAllowedPostingDate → Table 5814.IsValidDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5814 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5814.txt:75` — `InvtPeriod.SETFILTER("Ending Date",'>=%1',EndingDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5814.txt:76` — `InvtPeriod.SETRANGE(Closed,TRUE);`
- **exit** — IF (InvtPeriod.FINDLAST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5814.txt:80` — `EXIT(TRUE);`

---

### Table 5896.CalcCostFromCostShares

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem → Table 5896.CalcCostFromCostShares
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.GetUnroundedCostsFromItem

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem → Table 5896.GetUnroundedCostsFromItem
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
  - Evidence: `Table5896.txt:162` — `Item.GET("Item No.");`

---

### Table 5896.RoundCosts

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem → Table 5896.RoundCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.RoundUnitCosts

- Depth: 4
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeWIPAdjmt → Table 5896.GetUnitCostsFromItem → Table 5896.RoundUnitCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 99000850.ChkAssignOne

- Depth: 4
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000832.AssignForPlanning → Table 99000850.ChkAssignOne
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Codeunit 212.RunWithCheck

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.PostResourceConsumption → Codeunit 212.RunWithCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.CollectItemEntryRelation

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.InsertHeaderItemEntryRelation → Codeunit 22.CollectItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3580` — `TempItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3581` — `TargetItemEntryRelation.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3586` — `TargetItemEntryRelation.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3589` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3591` — `TempItemEntryRelation.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3593` — `EXIT(TRUE);`

---

### Codeunit 22.RunWithCheck

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf → Codeunit 5895.PostItemJnlLine → Codeunit 22.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5804.CalcLastAdjEntryAvgCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost → Codeunit 5804.UpdateUnitCost → Codeunit 5804.CalcLastAdjEntryAvgCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (CalculateQuantity(Item) <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:181` — `EXIT;`
- **exit** — IF (NOT HasOpenEntries(Item)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:183` — `EXIT;`
- **record_lookup** — IF (ComputeThisEntry) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:191` — `ItemLedgEntry.GET("Item Ledger Entry No.");`
- **record_calculation** — IF (ComputeThisEntry) THEN → IF (NOT IsSubOptimal OR (IsSubOptimal AND (AverageCost = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:197-199` — `ItemLedgEntry.CALCFIELDS(
                  "Cost Amount (Expected)","Cost Amount (Actual)",
                  "Cost Amount (Expected) (ACY)","Cost Amount (Actual) (ACY)");`
- **exit** — IF (ComputeThisEntry) THEN → IF (NOT IsSubOptimal OR (IsSubOptimal AND (AverageCost = 0))) THEN → IF ((AverageCost <> 0) AND NOT IsSubOptimal) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:210` — `EXIT;`

---

### Codeunit 5804.CalculateAverageCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost → Codeunit 5804.UpdateUnitCost → Codeunit 5804.CalculateAverageCost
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

### Codeunit 5804.FindUpdateUnitCostSKU

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost → Codeunit 5804.UpdateUnitCost → Codeunit 5804.FindUpdateUnitCostSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5804.RecalcStdCostItem

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost → Codeunit 5804.UpdateUnitCost → Codeunit 5804.RecalcStdCostItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5817.GetBinTypeFilter

- Depth: 5
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestWarehouseEntry → Codeunit 5817.GetBinTypeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5817.txt:468` — `EXIT(Filter);`

---

### Codeunit 5836.GetRndgSetup

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.UpdateItemUnitCost → Codeunit 5804.UpdateUnitCost → Codeunit 5836.GetRndgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (RndgSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:542` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:543` — `GLSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:544` — `GLSetup.TESTFIELD("Amount Rounding Precision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:545` — `GLSetup.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_lookup** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:547` — `Currency.GET(GLSetup."Additional Reporting Currency");`
- **record_validation** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:548` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **record_validation** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:549` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`

---

### Codeunit 5895.CalcAvgCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry → Codeunit 5895.CalcAvgCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1184` — `EXIT(CostElementBuf."Remaining Quantity" > 0);`

---

### Codeunit 5895.CalcOutbndDocOldCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry → Codeunit 5895.CalcOutbndDocOldCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5820 | DELETEALL | 1 |
| Table 5820 | INSERT | 1 |
| Table 5820 | MODIFY | 1 |
| Table 5820 | READ | 1 |
| Table 5820 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:827` — `CostElementBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:834-836` — `REPEAT
          IF TempInvtAdjmtBuf.GET("Entry No.") THEN
            AddCost(TempInvtAdjmtBuf);`
- **record_write** — IF (NOT "Expected Cost") THEN → CASE (TRUE) = ("Entry Type" <= "Entry Type"::Revaluation) OR NOT ExactCostReversing → IF ("Invoiced Quantity" <> 0) THEN → IF (NOT CostElementBuf.MODIFY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:849` — `CostElementBuf.INSERT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:863` — `CostElementBuf.CALCSUMS("Actual Cost","Actual Cost (ACY)");`

---

### Codeunit 5895.CopyAvgCostAdjmtToAvgCostAdjmt

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgCostAdjmtEntryPointExist → Codeunit 5895.CopyAvgCostAdjmtToAvgCostAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5804 | READ | 2 |

---

### Codeunit 5895.ExpCostIsCompletelyInvoiced

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry → Codeunit 5895.ExpCostIsCompletelyInvoiced
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1150-1151` — `WITH ItemLedgEntry DO
        EXIT(ValueEntry."Expected Cost" AND (Quantity = "Invoiced Quantity"));`

---

### Codeunit 5895.FetchOpenItemEntriesToExclude

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Codeunit 5895.FetchOpenItemEntriesToExclude
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2153` — `OpenEntries.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2154` — `OpenEntries.DELETEALL;`

---

### Codeunit 5895.FillFixApplBuffer

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Codeunit 5895.FillFixApplBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 339 | READ | 1 |

---

### Codeunit 5895.ForwardAvgCostToInbndEntries

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry → Codeunit 5895.ForwardAvgCostToInbndEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.ForwardCostToInbndEntries

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost → Codeunit 5895.ForwardCostToInbndEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.ForwardCostToInbndTransEntries

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost → Codeunit 5895.ForwardCostToInbndTransEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.ForwardCostToOutbndEntries

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost → Codeunit 5895.ForwardCostToOutbndEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.InboundTransferEntryToAdjust

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost → Codeunit 5895.InboundTransferEntryToAdjust
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ItemLedgEntry."Entry Type" <> ItemLedgEntry."Entry Type"::Transfer) OR NOT ItemLedgEntry.Positive OR
         ItemLedgEntry."Completely Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2084` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2090` — `EXIT(NOT ISEMPTY);`

---

### Codeunit 5895.InitRndgResidualItemJnlLine

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.EliminateRndgResidual → Codeunit 5895.InitRndgResidualItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.InsertEntryPointToUpdate

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.CopyAdjmtEntryPointToBuf → Codeunit 5895.InsertEntryPointToUpdate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.IsRndgAllowed

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.EliminateRndgResidual → Codeunit 5895.IsRndgAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:910-915` — `EXIT(
        NOT ItemLedgEntry.Open AND
        ItemLedgEntry."Completely Invoiced" AND
        ItemLedgEntry.Positive AND
        (AppliedQty = -ItemLedgEntry.Quantity) AND
        NOT LevelExceeded);`

---

### Codeunit 5895.OutboundSalesEntryToAdjust

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost → Codeunit 5895.OutboundSalesEntryToAdjust
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ItemLedgEntry.IsOutbndSale) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2057` — `EXIT(FALSE);`
- **exit** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2067-2070` — `REPEAT
            IF InbndItemLedgEntry.GET("Inbound Item Entry No.") THEN
              IF NOT InbndItemLedgEntry."Completely Invoiced" THEN
                EXIT(TRUE);`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2067-2070` — `REPEAT
            IF InbndItemLedgEntry.GET("Inbound Item Entry No.") THEN
              IF NOT InbndItemLedgEntry."Completely Invoiced" THEN
                EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2074` — `EXIT(FALSE);`

---

### Codeunit 5895.ResetAvgBuffers

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Codeunit 5895.ResetAvgBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2187` — `OutbndValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2188` — `ExcludedValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2189` — `AvgCostExceptionBuf.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:2190` — `RevaluationPoint.RESET;`

---

### Codeunit 5895.RoundAmt

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf → Codeunit 5895.PostItemJnlLine → Codeunit 5895.RoundAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Amt = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1736` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1737` — `EXIT(ROUND(Amt,AmtRndgPrec))`

---

### Codeunit 5895.UpdateAdjmtBuf

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry → Codeunit 5895.UpdateAdjmtBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1559` — `EXIT(FALSE);`
- **exit** — IF (OrigValueEntry."Valued By Average Cost") THEN → IF (AvgCostRndgBuf."No. of Hits" > 42) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1569` — `EXIT(FALSE);`
- **record_lookup** — IF (OrigValueEntry."Item Ledger Entry Quantity" >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1585` — `ItemLedgEntry.GET(OrigValueEntry."Item Ledger Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1588` — `EXIT(TRUE);`

---

### Codeunit 5895.UpdateAppliedEntryToAdjustBuf

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.ForwardAppliedCost → Codeunit 5895.UpdateAppliedEntryToAdjustBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (AppliedEntryToAdjust) THEN → IF (NOT AppliedEntryToAdjustBuf.GET(ItemLedgEntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1776` — `AppliedEntryToAdjustBuf.INSERT;`

---

### Codeunit 5896.CalcActualCapacityCosts

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualCapacityCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcActualMaterialCosts

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualMaterialCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:245-246` — `REPEAT
            ValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:247` — `ValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:248` — `ValueEntry.SETFILTER("Entry Type",'<>%1',ValueEntry."Entry Type"::Rounding);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:249` — `ValueEntry.CALCSUMS("Cost Amount (Actual)","Cost Amount (Actual) (ACY)");`

---

### Codeunit 5896.CalcActualOutputCosts

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcOutputEntryCostAdjmts → Codeunit 5896.CalcActualOutputCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcExactCostReversingQty

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcOutputEntryCostAdjmts → Codeunit 5896.CalcExactCostReversingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:392-393` — `REPEAT
            OutbndItemLedgEntry.GET("Entry No.");`

---

### Codeunit 5896.CalcStandardCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualVariances → Codeunit 5896.CalcStandardCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | READ | 1 |

---

### Codeunit 5896.OutputItemLedgEntryExist

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcOutputEntryCostAdjmts → Codeunit 5896.OutputItemLedgEntryExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:374` — `EXIT(ToItemLedgEntry.FINDFIRST);`

---

### Codeunit 5896.UpdateOutputAdjmtBuf

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcOutputEntryCostAdjmts → Codeunit 5896.UpdateOutputAdjmtBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Item."Costing Method" <> Item."Costing Method"::Standard) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:158` — `EXIT;`

---

### Codeunit 7150.AddValue

- Depth: 5
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.FlushAnalysisViewBudgetEntry → Codeunit 7150.AddValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7150.CalculatePeriodStart

- Depth: 5
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.UpdateAnalysisViewBudgetEntry → Codeunit 7150.CalculatePeriodStart
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (PostingDate = CLOSINGDATE(PostingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:344` — `EXIT(PostingDate);`
- **record_filter** — CASE (DateCompression) = ItemAnalysisView."Date Compression"::Period → IF (PostingDate <> PrevPostingDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:359` — `AccountingPeriod.SETRANGE("Starting Date",0D,PostingDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:368` — `EXIT(PostingDate);`

---

### Codeunit 7150.IsValueIncludedInFilter

- Depth: 5
- Call path: Codeunit 5815 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne → Codeunit 7150.UpdateBudgetEntries → Codeunit 7150.DimSetIDInFilter → Codeunit 7150.IsValueIncludedInFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:523` — `EXIT(FINDFIRST);`

---

### Codeunit 900.GetGLSetup

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.SortPostedLines → Codeunit 900.GetGLSetup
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
  - Evidence: `Codeunit900.txt:281` — `GLSetup.GET;`

---

### Codeunit 900.PostCorrectionItemJnLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.PostItemOutput → Codeunit 900.PostCorrectionItemJnLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 904 | READ | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:606` — `TempItemLedgEntry.INSERT;`
- **record_filter** — IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::"Assembly Consumption") ELSE → IF ((ItemJnlLine."Order Type" = ItemJnlLine."Order Type"::Assembly) AND
               ATOLink.GET(ATOLink."Assembly Document Type"::Order,ItemJnlLine."Order No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:620` — `TempItemLedgEntryInChain.RESET;`
- **record_write** — IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::"Assembly Consumption") ELSE → IF ((ItemJnlLine."Order Type" = ItemJnlLine."Order Type"::Assembly) AND
               ATOLink.GET(ATOLink."Assembly Document Type"::Order,ItemJnlLine."Order No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:621` — `TempItemLedgEntryInChain.DELETEALL;`

---

### Codeunit 900.PostItemJnlLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.PostItemOutput → Codeunit 900.PostItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 900.PostWhseJnlLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.PostItemOutput → Codeunit 900.PostWhseJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:675` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit900.txt:693` — `TempTrackingSpecification.MODIFY;`

---

### Codeunit 925.TransferAsmHeaderToItemJnlLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.PostItemOutput → Codeunit 925.TransferAsmHeaderToItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (TransferQty = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:345` — `EXIT;`
- **exit** — IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:347` — `EXIT(TransferQty);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:349` — `ItemJnlLine.TESTFIELD("Item No.",AssemblyHeader."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:350` — `ItemJnlLine.TESTFIELD("Variant Code",AssemblyHeader."Variant Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:351` — `ItemJnlLine.TESTFIELD("Location Code",AssemblyHeader."Location Code");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:356-357` — `REPEAT
          OldReservEntry.TESTFIELD("Item No.",AssemblyHeader."Item No.");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:358` — `OldReservEntry.TESTFIELD("Variant Code",AssemblyHeader."Variant Code");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:359` — `OldReservEntry.TESTFIELD("Location Code",AssemblyHeader."Location Code");`
- **record_lookup** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN → IF (CheckApplToItemEntry AND
             (OldReservEntry."Reservation Status" = OldReservEntry."Reservation Status"::Reservation)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:363` — `OldReservEntry2.GET(OldReservEntry."Entry No.",NOT OldReservEntry.Positive);`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN → IF (CheckApplToItemEntry AND
             (OldReservEntry."Reservation Status" = OldReservEntry."Reservation Status"::Reservation)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:364` — `OldReservEntry2.TESTFIELD("Source Type",DATABASE::"Item Ledger Entry");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:375` — `EXIT(TransferQty);`

---

### Codeunit 925.UpdateItemTrackingAfterPosting

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.PostItemOutput → Codeunit 925.UpdateItemTrackingAfterPosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 900 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:331` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Assembly Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:332` — `ReservEntry.SETRANGE("Source Subtype",AssemblyHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:333` — `ReservEntry.SETRANGE("Source ID",AssemblyHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:334` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:335` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`

---

### Codeunit 925.VerifyQuantity

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.VerifyAsmHeaderReservAfterUndo → Codeunit 925.VerifyQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:251` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit925.txt:253-255` — `WITH NewAssemblyHeader DO BEGIN
        IF "Quantity (Base)" = OldAssemblyHeader."Quantity (Base)" THEN
          EXIT;`

---

### Codeunit 926.TransferAsmLineToItemJnlLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.PostItemConsumption → Codeunit 926.TransferAsmLineToItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (TransferQty = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:376` — `EXIT;`
- **exit** — IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:378` — `EXIT(TransferQty);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:380` — `ItemJnlLine.TESTFIELD("Item No.",AssemblyLine."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:381` — `ItemJnlLine.TESTFIELD("Variant Code",AssemblyLine."Variant Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:382` — `ItemJnlLine.TESTFIELD("Location Code",AssemblyLine."Location Code");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:387-388` — `REPEAT
          OldReservEntry.TESTFIELD("Item No.",AssemblyLine."No.");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:389` — `OldReservEntry.TESTFIELD("Variant Code",AssemblyLine."Variant Code");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:390` — `OldReservEntry.TESTFIELD("Location Code",AssemblyLine."Location Code");`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN → IF (CheckApplFromItemEntry) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:393` — `OldReservEntry.TESTFIELD("Appl.-from Item Entry");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:405` — `EXIT(TransferQty);`

---

### Codeunit 926.UpdateItemTrackingAfterPosting

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.PostItemConsumption → Codeunit 926.UpdateItemTrackingAfterPosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:363` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Assembly Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:364` — `ReservEntry.SETRANGE("Source Subtype",AssemblyLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:365` — `ReservEntry.SETRANGE("Source ID",AssemblyLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:366` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:367` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`

---

### Codeunit 926.VerifyQuantity

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.VerifyAsmLineReservAfterUndo → Codeunit 926.VerifyQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:277` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:279-281` — `WITH NewAssemblyLine DO BEGIN
        IF Type <> Type::Item THEN
          EXIT;`
- **exit** — IF ("Line No." = OldAssemblyLine."Line No.") THEN → IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:284` — `EXIT;`
- **exit** — IF ("Line No." = 0) THEN → IF (NOT AssemblyLine.GET("Document Type","Document No.","Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit926.txt:287` — `EXIT;`

---

### Codeunit 950.CreateTSLineFromAssemblyLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.PostResourceConsumption → Codeunit 950.CreateTSLineFromAssemblyLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit950.txt:596` — `AssemblyLine.TESTFIELD(Type,AssemblyLine.Type::Resource);`

---

### Codeunit 99000830.CreateEntry

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.CreateEntry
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

### Codeunit 99000830.CreateReservEntryFor

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.CreateReservEntryFor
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
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.CreateReservEntryFrom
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetApplyFromEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetApplyToEntryNo

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetApplyToEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetBinding

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.SetBinding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetDates

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.SetDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetDisallowCancellation

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.SetDisallowCancellation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetItemLedgEntryNo

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.SetItemLedgEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetPlanningFlexibility

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetPlanningFlexibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetQtyToHandleAndInvoice

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Codeunit 99000830.SetQtyToHandleAndInvoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.CloseReservEntry

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry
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

### Codeunit 99000831.ModifyActionMessageDating

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.UpdateDating → Codeunit 99000831.ModifyActionMessageDating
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

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CalcDownToQtySyncingToAssembly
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

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick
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

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased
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

### Codeunit 99000845.FieldFilterNeeded

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.FieldFilterNeeded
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus → Codeunit 99000845.FieldFilterNeeded2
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.FindDate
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.GetAvailabilityFilter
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus → Codeunit 99000845.GetAvailabilityFilter2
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
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus → Codeunit 99000845.GetFieldFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2203` — `EXIT(FieldFilter);`

---

### Codeunit 99000845.GetSourceRecordValue

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue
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

### Codeunit 99000845.ModifyActionMessage

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 5817.RevertPostedItemTracking → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus → Codeunit 99000845.ModifyActionMessage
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

### Codeunit 99000845.QuantityTracked2

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.QuantityTracked2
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

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus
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

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveTrackingSpecification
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

### Codeunit 99000855.AtSKU

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 32.SetAvgTransCompletelyInvoiced

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AdjustOutbndAvgEntry → Table 32.SetAvgTransCompletelyInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 339 | READ | 4 |

**Source-level effects by branch**

- **exit** — IF ("Entry Type" <> "Entry Type"::Transfer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table32.txt:308` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table32.txt:310` — `ItemApplnEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table32.txt:311` — `ItemApplnEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table32.txt:312` — `ItemApplnEntry.FIND('-');`
- **record_lookup** — IF (NOT "Completely Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table32.txt:315-316` — `REPEAT
          InbndItemLedgEntry.GET(ItemApplnEntry."Inbound Item Entry No.");`
- **exit** — IF (NOT "Completely Invoiced") THEN → IF (CompletelyInvoiced) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table32.txt:323` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table32.txt:326` — `EXIT(FALSE);`

---

### Table 32.SetCompletelyInvoiced

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5895.PostOutputAdjmtBuf → Codeunit 5895.PostOutput → Table 32.SetCompletelyInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5802.AddCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.EliminateRndgResidual → Table 5802.AddCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5802.CalcItemLedgEntryCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAppliedCost → Codeunit 5895.EliminateRndgResidual → Table 5802.CalcItemLedgEntryCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5804.AvgCostCalcTypeIsChanged

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.AvgCostCalcTypeIsChanged
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:146` — `EXIT(NextFiscalYearAccPeriod."Starting Date" > FromDate);`

---

### Table 5804.GetAvgCostCalcTypeIsChgPeriod

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.GetAvgCostCalcTypeIsChgPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:151` — `NextFiscalYearAccPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:152` — `NextFiscalYearAccPeriod.SETFILTER("Starting Date",'>%1',FromDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:153` — `NextFiscalYearAccPeriod.SETFILTER("Average Cost Calc. Type",'<>%1',FiscalYearAccPeriod."Average Cost Calc. Type");`

---

### Table 5804.GetValuationPeriod

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.GetValuationPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5804.txt:163` — `FiscalYearAccPeriod.FIELDERROR("Average Cost Period");`
- **exit** — IF (CalendarPeriod."Period Start" = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5804.txt:167` — `EXIT;`
- **record_lookup** — IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5804.txt:171` — `FiscalYearAccPeriod.GET(CalendarPeriod."Period Start");`
- **exit** — IF (FiscalYearAccPeriod."Average Cost Period" IN
         [FiscalYearAccPeriod."Average Cost Period"::Day,
          FiscalYearAccPeriod."Average Cost Period"::"Accounting Period"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5804.txt:177` — `EXIT;`

---

### Table 5804.IsAvgCostCalcTypeItem

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.IsAvgCostCalcTypeItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:190` — `EXIT(FiscalYearAccPeriod."Average Cost Calc. Type" = FiscalYearAccPeriod."Average Cost Calc. Type"::Item);`

---

### Table 5804.PrevValuationAdjusted

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.PrevValuationAdjusted
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ValueEntry."Valuation Date" = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5804.txt:93` — `EXIT(ValuationAdjusted);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:103` — `EXIT(ValuationAdjusted);`

---

### Table 5804.UpdateValuationDate

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.UpdateValuationDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ValuationExists(ValueEntry)) THEN → IF (NOT "Cost Is Adjusted") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5804.txt:110` — `EXIT;`

---

### Table 5804.ValuationExists

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.AdjustItemAvgCost → Codeunit 5895.AvgValueEntriesToAdjustExist → Table 5804.ValuationExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5804.txt:84` — `EXIT(FIND);`

---

### Table 5896.CalcCurrencyFactor

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem → Table 5896.GetUnroundedCostsFromItem → Table 5896.CalcCurrencyFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:197` — `OutputItemLedgEntry.SETCURRENTKEY("Order Type","Order No.","Order Line No.","Entry Type");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:198` — `OutputItemLedgEntry.SETRANGE("Order Type","Order Type");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:199` — `OutputItemLedgEntry.SETRANGE("Order No.","Order No.");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN → IF ("Order Type" = "Order Type"::Production) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:201` — `OutputItemLedgEntry.SETRANGE("Order Line No.","Order Line No.");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:202` — `OutputItemLedgEntry.SETRANGE("Entry Type",OutputItemLedgEntry."Entry Type"::Output);`
- **exit** — IF (GLSetup."Additional Reporting Currency" <> '') THEN → IF (OutputItemLedgEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:204` — `EXIT(CurrExchRate.ExchangeRate(OutputItemLedgEntry."Posting Date",GLSetup."Additional Reporting Currency"));`

---

### Table 5896.CalcDiff

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualVariances → Table 5896.CalcDiff
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcDirectCostFromCostShares

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcDirectCostFromCostShares
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcIndirectCostFromCostShares

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcIndirectCostFromCostShares
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcOvhdCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcUnitCost

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Codeunit 5896.Calculate → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcUnitCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.GetRoundingPrecision

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem → Table 5896.RoundCosts → Table 5896.GetRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:340` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:344` — `Currency.GET(GLSetup."Additional Reporting Currency");`

---

### Table 5896.GetUnitAmtRoundingPrecision

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeWIPAdjmt → Table 5896.GetUnitCostsFromItem → Table 5896.RoundUnitCosts → Table 5896.GetUnitAmtRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:356` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:360` — `Currency.GET(GLSetup."Additional Reporting Currency");`

---

### Table 5896.RoundAmounts

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt → Table 5896.GetCostsFromItem → Table 5896.RoundCosts → Table 5896.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 6507.TransferFieldsPostedAsmHeader

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostHeader → Codeunit 900.InsertHeaderItemEntryRelation → Table 6507.TransferFieldsPostedAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | REF | 1 |

---

### Table 6507.TransferFieldsPostedAsmLine

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.InsertLineItemEntryRelation → Table 6507.TransferFieldsPostedAsmLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 911 | REF | 1 |

---

### Table 7302.CalcQtyAvailToTake

- Depth: 5
- Call path: Codeunit 5815.CheckSalesShptLine → Codeunit 5817.TestSalesShptLine → Codeunit 5817.TestAllTransactions → Codeunit 5817.TestPostedWhseReceiptLine → Codeunit 5817.TestWarehouseBinContent → Table 7302.CalcQtyAvailToTake
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:441-443` — `EXIT(
        "Quantity (Base)" -
        (("Pick Quantity (Base)" + "ATO Components Pick Qty (Base)") - ExcludeQtyBase + "Negative Adjmt. Qty. (Base)"));`

---

### Table 900.IsAsmToOrder

- Depth: 5
- Call path: Codeunit 5815.UndoFinalizePostATO → Codeunit 900.UndoFinalizePostATO → Codeunit 900.UndoFinalizePost → Codeunit 900.RecreateAsmOrderWithUndo → Codeunit 900.RestoreItemTracking → Table 900.IsAsmToOrder
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:1238` — `EXIT("Assemble to Order");`

---

### Table 98.IsPostingAllowed

- Depth: 5
- Call path: Codeunit 5815.Code → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt → Codeunit 5895.PostAdjmtBuf → Codeunit 5895.PostItemJnlLine → Table 98.IsPostingAllowed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table98.txt:541` — `EXIT(PostingDate >= "Allow Posting From");`

---

### Table 98.OptimGLEntLockForMultiuserEnv

- Depth: 5
- Call path: Codeunit 5815.UndoPostATO → Codeunit 900.UndoPostATO → Codeunit 900.UndoPost → Codeunit 900.UndoPostLines → Codeunit 900.SortPostedLines → Table 98.OptimGLEntLockForMultiuserEnv
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Use Legacy G/L Entry Locking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table98.txt:549` — `EXIT(FALSE);`
- **exit** — IF (InventorySetup.GET) THEN → IF (InventorySetup."Automatic Cost Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table98.txt:553` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table98.txt:555` — `EXIT(TRUE);`

---

### Table 99000849.TransferFromReservEntry

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000845.AutoTrack → Codeunit 99000845.IssueActionMessage → Table 99000849.TransferFromReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 99000850.AssignOne

- Depth: 5
- Call path: Codeunit 5815.UpdateOrderLine → Codeunit 5817.UpdateSalesLine → Codeunit 99000832.VerifyQuantity → Codeunit 99000832.AssignForPlanning → Table 99000850.ChkAssignOne → Table 99000850.AssignOne
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 5815.CheckSalesShptLine

IF condition: "Qty. Shipped Not Invoiced" <> Quantity
- Source: Codeunit5815.txt:173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.Code

IF condition: ServItem.FINDFIRST
- Source: Codeunit5815.txt:95
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit5815.txt:96
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempGlobalItemLedgEntry.ISEMPTY
- Source: Codeunit5815.txt:104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: TempGlobalItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (ServItem.FINDFIRST) = True -> IF (NOT HideDialog) = False
    - Unresolved incoming values: TempGlobalItemLedgEntry.ISEMPTY
  - Incoming path 3: IF (ServItem.FINDFIRST) = False
    - Unresolved incoming values: TempGlobalItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempGlobalItemEntryRelation.ISEMPTY
- Source: Codeunit5815.txt:107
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
- Source: Codeunit5815.txt:110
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
- Source: Codeunit5815.txt:128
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
- Source: Codeunit5815.txt:137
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
- Source: Codeunit5815.txt:140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True -> IF (PostedWhseShptLineFound) = True
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True -> IF (PostedWhseShptLineFound) = True
  - Incoming path 3: IF (ServItem.FINDFIRST) = False -> IF (NOT TempGlobalItemLedgEntry.ISEMPTY) = True -> IF (NOT TempGlobalItemEntryRelation.ISEMPTY) = True -> IF (NOT HideDialog) = True -> IF (PostedWhseShptLineFound) = True -> IF (PostedWhseShptLineFound) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteServItems
- Source: Codeunit5815.txt:143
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
- Source: Codeunit5815.txt:156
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
- Source: Codeunit5815.txt:357
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.InsertItemEntryRelation

IF condition: TempItemEntryRelation.FIND('-')
- Source: Codeunit5815.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.PostItemJnlLine

IF condition: SalesShptLine2.FIND('>')
- Source: Codeunit5815.txt:218
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit5815.txt:220
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine2.FIND('>')) = True
    - LineSpacing := (SalesShptLine2."Line No." - "Line No.") DIV 2 (source line 219)
      - Depends on SalesShptLine2."Line No." assigned "Line No." at line 215
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetUnvoicedShptEntries(SalesShptLine,ItemLedgEntryNotInvoiced)
- Source: Codeunit5815.txt:254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine2.FIND('>')) = True -> IF (LineSpacing = 0) = True
    - Unresolved incoming values: SalesShptLine, ItemLedgEntryNotInvoiced
  - Incoming path 2: IF (SalesShptLine2.FIND('>')) = True -> IF (LineSpacing = 0) = False
    - Unresolved incoming values: SalesShptLine, ItemLedgEntryNotInvoiced
  - Incoming path 3: IF (SalesShptLine2.FIND('>')) = False
    - Unresolved incoming values: SalesShptLine, ItemLedgEntryNotInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryNotInvoiced.NEXT = 0
- Source: Codeunit5815.txt:261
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
- Source: Codeunit5815.txt:412
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader, AsmHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UndoFinalizePostATO

IF condition: SalesShptLine.AsmToShipmentExists(PostedAsmHeader)
- Source: Codeunit5815.txt:394
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UndoInitPostATO

IF condition: SalesShptLine.AsmToShipmentExists(PostedAsmHeader)
- Source: Codeunit5815.txt:368
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UndoPostATO

IF condition: SalesShptLine.AsmToShipmentExists(PostedAsmHeader)
- Source: Codeunit5815.txt:381
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5815.UpdateBlanketOrder

IF condition: BlanketOrderSalesLine."Qty. per Unit of Measure" = "Qty. per Unit of Measure"
- Source: Codeunit5815.txt:322
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.CheckItemLedgEntries

IF condition: ValueEntry.FIND('-')
- Source: Codeunit5817.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation
- Source: Codeunit5817.txt:499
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
- Source: Codeunit5817.txt:503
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
- Source: Codeunit5817.txt:556
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryRef <> 0
- Source: Codeunit5817.txt:558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempItemLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: EntryRef
  - Incoming path 2: IF (NOT TempItemLedgEntry.ISEMPTY) = False
    - Unresolved incoming values: EntryRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipment Line",                           DATABASE::"Service Shipment Line",                           DATABASE::"Posted Assembly Line"]
- Source: Codeunit5817.txt:563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempItemLedgEntry.ISEMPTY) = True -> IF (EntryRef <> 0) = False
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (NOT TempItemLedgEntry.ISEMPTY) = False -> IF (EntryRef <> 0) = False
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT            ItemTrackingMgt.CollectItemEntryRelation(              TempItemLedgEntry,SourceType,0,DocumentNo,'',0,LineNo,BaseQty)
- Source: Codeunit5817.txt:569
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempItemLedgEntry.ISEMPTY) = True -> IF (EntryRef <> 0) = False -> IF (SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipmen…) = True
    - BaseQty := BaseQty * -1 (source line 568)
      - Depends on BaseQty assigned BaseQty * -1 at line 568
    - Unresolved incoming values: TempItemLedgEntry, SourceType, DocumentNo, LineNo
  - Incoming path 2: IF (NOT TempItemLedgEntry.ISEMPTY) = False -> IF (EntryRef <> 0) = False -> IF (SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipmen…) = True
    - BaseQty := BaseQty * -1 (source line 568)
      - Depends on BaseQty assigned BaseQty * -1 at line 568
    - Unresolved incoming values: TempItemLedgEntry, SourceType, DocumentNo, LineNo
  - Incoming path 3: IF (NOT TempItemLedgEntry.ISEMPTY) = True -> IF (EntryRef <> 0) = False -> IF (SourceType IN [DATABASE::"Sales Shipment Line",                           DATABASE::"Return Shipmen…) = False
    - Unresolved incoming values: TempItemLedgEntry, SourceType, DocumentNo, LineNo, BaseQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.PostItemJnlLineAppliedToList

IF condition: ItemJnlLine."Job No." = ''
- Source: Codeunit5817.txt:516
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.UpdateSalesLine

CASE condition: "Document Type"
- Source: Codeunit5817.txt:626
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: Codeunit5817.txt:632
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::"Return Order")
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: Codeunit5817.txt:642
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order)
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeMultiLevelAdjmt

IF condition: AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)
- Source: Codeunit5895.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WIPToAdjustExist(TempInventoryAdjmtEntryOrder)
- Source: Codeunit5895.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)) = True
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
  - Incoming path 2: IF (AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)) = False
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateAll

IF condition: DirectlyFromPosting
- Source: Codeunit7150.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.ISEMPTY
- Source: Codeunit7150.txt:97
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: Codeunit7150.txt:102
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
- Source: Codeunit7150.txt:106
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
- Source: Codeunit7320.txt:151
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit7320.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Sales Shipment Line",           DATABASE::"Service Shipment Line")
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Shipment Line")
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: CASE UndoType unmatched
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostedWhseShptLine2.ISEMPTY AND NOT IsATO(UndoType,UndoID,SourceRefNo)
- Source: Codeunit7320.txt:170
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
- Source: Codeunit7320.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt."
- Source: Codeunit7320.txt:42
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
- Source: Codeunit7320.txt:67
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntry.FIND('+')) = True -> IF (WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt.") = True
  - Incoming path 2: IF (WhseEntry.FIND('+')) = False -> IF (WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt.") = True
  - Incoming path 3: IF (WhseEntry.FIND('+')) = True -> IF (WhseEntry."Entry Type" = WhseEntry."Entry Type"::"Positive Adjmt.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.PostTempWhseJnlLine

IF condition: TempWhseJnlLine.FIND('-')
- Source: Codeunit7320.txt:84
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoFinalizePostATO

IF condition: PostedAsmHeader.IsAsmToOrder
- Source: Codeunit900.txt:1280
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoInitPostATO

IF condition: PostedAsmHeader.IsAsmToOrder
- Source: Codeunit900.txt:1268
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoPostATO

IF condition: PostedAsmHeader.IsAsmToOrder
- Source: Codeunit900.txt:1274
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UpdateBlanketATO

IF condition: BlanketOrderSalesLine.AsmToOrderExists(AsmHeader)
- Source: Codeunit900.txt:1317
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 111.AsmToShipmentExists

IF condition: NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)
- Source: Table111.txt:628
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:2787
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5940.CheckIfCanBeDeleted

IF condition: ServItemLinesExist
- Source: Table5940.txt:850
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServItemLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItemComponent.FINDFIRST
- Source: Table5940.txt:860
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItemLinesExist) = True
    - Unresolved incoming values: ServItemComponent.FINDFIRST
  - Incoming path 2: IF (ServItemLinesExist) = False
    - Unresolved incoming values: ServItemComponent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: Table5940.txt:870
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServItemLinesExist) = True -> IF (ServItemComponent.FINDFIRST) = True
  - Incoming path 2: IF (ServItemLinesExist) = False -> IF (ServItemComponent.FINDFIRST) = True
  - Incoming path 3: IF (ServItemLinesExist) = True -> IF (ServItemComponent.FINDFIRST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContract.GET(ServContractLine."Contract Type",ServContractLine."Contract No.")
- Source: Table5940.txt:871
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
- Source: Codeunit5775.txt:24
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:26
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:37
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:56
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:63
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.PostItemJnlLine

IF condition: ItemJnlLine2."Job No." <> ''
- Source: Codeunit5817.txt:766
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.RevertPostedItemTracking

IF condition: NOT TrackingIsATO(TrackingSpecification)
- Source: Codeunit5817.txt:736
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Positive
- Source: Codeunit5817.txt:741
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingIsATO(TrackingSpecification)) = True
    - Unresolved incoming values: ReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestAllTransactions

IF condition: NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,SourceID,SourceRefNo)
- Source: Codeunit5817.txt:128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UndoType, UndoID, UndoLineNo, SourceType, SourceSubtype, SourceID, SourceRefNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (UndoType IN [DATABASE::"Purch. Rcpt. Line",DATABASE::"Return Receipt Line"])
- Source: Codeunit5817.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = True
    - Unresolved incoming values: UndoType, DATABASE
  - Incoming path 2: IF (NOT TestPostedWhseReceiptLine(            UndoType,UndoID,UndoLineNo,SourceType,SourceSubtype,Sourc…) = False
    - Unresolved incoming values: UndoType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (UndoType IN [DATABASE::"Sales Shipment Line",DATABASE::"Return Shipment Line",DATABASE::"Service Shipment Line"])
- Source: Codeunit5817.txt:138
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
- Source: Codeunit5895.txt:1516
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.FinalizeAdjmt

IF condition: WindowIsOpen
- Source: Codeunit5895.txt:133
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WindowIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InitializeAdjmt

IF condition: NOT IsOnlineAdjmt
- Source: Codeunit5895.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InvtToAdjustExist

IF condition: GETFILTER("No.") = ''
- Source: Codeunit5895.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsOnlineAdjmt
- Source: Codeunit5895.txt:157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("No.") = '') = True
    - Unresolved incoming values: IsOnlineAdjmt
  - Incoming path 2: IF (GETFILTER("No.") = '') = False
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.AppliedEntryToAdjustExists('')
- Source: Codeunit5895.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("No.") = '') = True -> IF (IsOnlineAdjmt) = True
  - Incoming path 2: IF (GETFILTER("No.") = '') = False -> IF (IsOnlineAdjmt) = True
  - Incoming path 3: IF (GETFILTER("No.") = '') = True -> IF (IsOnlineAdjmt) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeAssemblyAdjmt

IF condition: NOT "Completely Invoiced"
- Source: Codeunit5895.txt:1542
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeSingleLevelAdjmt

IF condition: TheItem.FINDLAST
- Source: Codeunit5895.txt:180
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TheItem.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeWIPAdjmt

IF condition: NOT "Completely Invoiced"
- Source: Codeunit5895.txt:1437
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateJobItemCost

IF condition: NOT SkipUpdateJobItemCost
- Source: Codeunit5895.txt:2138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipUpdateJobItemCost
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobsSetup.FIND
- Source: Codeunit5895.txt:2139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipUpdateJobItemCost) = True
    - Unresolved incoming values: JobsSetup.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobsSetup."Automatic Update Job Item Cost"
- Source: Codeunit5895.txt:2140
- Table field references:
  - JobsSetup -> Table 315 (Jobs Setup).Automatic Update Job Item Cost [Field 1001, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipUpdateJobItemCost) = True -> IF (JobsSetup.FIND) = True
    - Unresolved incoming values: JobsSetup."Automatic Update Job Item Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.WIPToAdjustExist

IF condition: IsOnlineAdjmt
- Source: Codeunit5895.txt:1411
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.AdjustQuantityRounding

IF condition: FloatingFactor < 1
- Source: Codeunit6500.txt:1889
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FloatingFactor := QtyToBeHandledBase / NonDistrQuantityBase (source line 1887)
      - Upstream QtyToBeHandledBase has no tracked assignment on this path
      - Upstream NonDistrQuantityBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemEntryRelation

IF condition: ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:948
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.InitLastEntryNo

IF condition: LastEntryNoIsInitialized
- Source: Codeunit7150.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastEntryNoIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit7150.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit7150.txt:83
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
- Source: Codeunit7150.txt:126
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Which IN [Which::"Ledger Entries",Which::Both]
- Source: Codeunit7150.txt:129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: Which
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastValueEntryNo > ItemAnalysisView."Last Entry No."
- Source: Codeunit7150.txt:130
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Last Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastValueEntryNo, ItemAnalysisView."Last Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastValueEntryNo, ItemAnalysisView."Last Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets"
- Source: Codeunit7150.txt:139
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
- Source: Codeunit7150.txt:142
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
- Source: Codeunit7150.txt:143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Updated
- Source: Codeunit7150.txt:153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 149)
  - Incoming path 2: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 149)
  - Incoming path 3: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 149)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:157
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
- Source: Codeunit7302.txt:57
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND             (Quantity > 0)) OR            (("Entry Type" IN              ["Entry Type"::Sale,"Entry Type"::"Negati…
- Source: Codeunit7302.txt:69
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit7302.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:81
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
- Source: Codeunit7302.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: Codeunit7302.txt:87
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
- Source: Codeunit7302.txt:94
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit7302.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:106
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
- Source: Codeunit7302.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:113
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
- Source: Codeunit7302.txt:119
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:121
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:128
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
- Source: Codeunit7302.txt:140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: Codeunit7302.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 2: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 3: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." = ''
- Source: Codeunit7302.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:163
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
- Source: Codeunit7320.txt:270
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sum = 0
- Source: Codeunit7320.txt:275
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseShptLine2.FIND('-')) = True
    - Unresolved incoming values: Sum
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.InsertPostedWhseShptLine

IF condition: NewPostedWhseShptLine.FIND('>')
- Source: Codeunit7320.txt:226
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit7320.txt:228
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewPostedWhseShptLine.FIND('>')) = True
    - LineSpacing := (NewPostedWhseShptLine."Line No." - "Line No.") DIV 2 (source line 227)
      - Depends on NewPostedWhseShptLine."Line No." assigned "Line No." at line 223
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.IsATO

IF condition: UndoType = DATABASE::"Sales Shipment Line"
- Source: Codeunit7320.txt:428
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UndoType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.UpdateWhseRequestShpt

IF condition: NOT (SalesLine."Quantity Shipped" < SalesLine.Quantity)
- Source: Codeunit7320.txt:394
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Quantity Shipped", SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchLine."Return Qty. Shipped" < PurchLine.Quantity)
- Source: Codeunit7320.txt:400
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
- Source: Codeunit7320.txt:320
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Qty. Shipped" = 0
- Source: Codeunit7320.txt:324
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Shipped [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine."Qty. Shipped"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoFinalizePost

IF condition: AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")
- Source: Codeunit900.txt:899
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
  - PostedAsmHeader -> Table 910 (Posted Assembly Header).Order No. [Field 9, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Document Type", PostedAsmHeader."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecreateAsmOrder
- Source: Codeunit900.txt:902
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")) = False
    - Unresolved incoming values: RecreateAsmOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UpdateBlanketATOLines

IF condition: FINDSET
- Source: Codeunit900.txt:1340
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000832.VerifyQuantity

IF condition: Blocked
- Source: Codeunit99000832.txt:290
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: Codeunit99000832.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (Blocked) = False
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = OldSalesLine."Document Type"
- Source: Codeunit99000832.txt:299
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
- Source: Codeunit99000832.txt:300
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity (Base)" = OldSalesLine."Quantity (Base)"
- Source: Codeunit99000832.txt:301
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
- Source: Codeunit99000832.txt:303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.GET("Document Type","Document No.","Line No.")
- Source: Codeunit99000832.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - Incoming path 2: IF (Blocked) = False -> IF (Type <> Type::Item) = True -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - Incoming path 3: IF (Blocked) = True -> IF (Type <> Type::Item) = False -> IF ("Document Type" = OldSalesLine."Document Type") = True -> IF ("Line No." = OldSalesLine."Line No.") = True -> IF ("Quantity (Base)" = OldSalesLine."Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" <> OldSalesLine."Qty. per Unit of Measure"
- Source: Codeunit99000832.txt:307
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
- Source: Codeunit99000832.txt:309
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
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstandingAmount

IF condition: Quantity = 0
- Source: Table37.txt:2808
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.Status = SalesHeader.Status::Released
- Source: Table37.txt:2817
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:2820
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Table37.txt:2823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:2842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = True
  - Incoming path 2: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 3: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:79
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:83
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:96
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.CalcBaseQty

IF condition: QtyPerUOM = 0
- Source: Codeunit5402.txt:50
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestItemChargeAssignmentPurch

CASE condition: UndoType
- Source: Codeunit5817.txt:407
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Purch. Rcpt. Line")
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Shipment Line")
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: CASE UndoType unmatched
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit5817.txt:418
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Purch. Rcpt. Line") -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Shipment Line") -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: CASE UndoType unmatched -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestItemChargeAssignmentSales

CASE condition: UndoType
- Source: Codeunit5817.txt:429
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:439
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Sales Shipment Line")
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Receipt Line")
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: CASE UndoType unmatched
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit5817.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Sales Shipment Line") -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Receipt Line") -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: CASE UndoType unmatched -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestPostedInvtPickLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:396
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestPostedInvtPutAwayLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:381
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestPostedWhseReceiptLine

CASE condition: UndoType
- Source: Codeunit5817.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostedAsmHeader.IsAsmToOrder
- Source: Codeunit5817.txt:163
- Table field references:
  - PostedAsmHeader.IsAsmToOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Posted Assembly Header")
    - Unresolved incoming values: PostedAsmHeader.IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseUndoQty.FindPostedWhseRcptLine(            PostedWhseReceiptLine,UndoType,UndoID,SourceType,SourceSubtype,SourceID,SourceRefNo)
- Source: Codeunit5817.txt:169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Posted Assembly Line")
    - Unresolved incoming values: PostedWhseReceiptLine, UndoType, UndoID, SourceType, SourceSubtype, SourceID, SourceRefNo
  - Incoming path 2: CASE UndoType IN (DATABASE::"Posted Assembly Header") -> IF (NOT PostedAsmHeader.IsAsmToOrder) = True
    - Unresolved incoming values: PostedWhseReceiptLine, UndoType, UndoID, SourceType, SourceSubtype, SourceID, SourceRefNo
  - Incoming path 3: CASE UndoType IN (DATABASE::"Posted Assembly Header") -> IF (NOT PostedAsmHeader.IsAsmToOrder) = False
    - Unresolved incoming values: PostedWhseReceiptLine, UndoType, UndoID, SourceType, SourceSubtype, SourceID, SourceRefNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestPostedWhseShipmentLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:350
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text007,TRUE,UndoLineNo)
- Source: Codeunit5817.txt:351
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True
    - Unresolved incoming values: Text007, UndoLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestRgstrdWhseActivityLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:305
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWarehouseActivityLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:286
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UndoType = DATABASE::"Assembly Line"
- Source: Codeunit5817.txt:287
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True
    - Unresolved incoming values: UndoType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWarehouseReceiptLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:320
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWarehouseShipmentLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:335
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWhseWorksheetLine

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:366
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TrackingIsATO

IF condition: NOT "Prohibit Cancellation"
- Source: Codeunit5817.txt:793
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.AdjustItemAvgCost

IF condition: NOT IsAvgCostItem
- Source: Codeunit5895.txt:938
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsAvgCostItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ConsumpAdjmtInPeriodWithOutput <> 0D) AND                (ConsumpAdjmtInPeriodWithOutput <= "Valuation Date")
- Source: Codeunit5895.txt:953
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsAvgCostItem) = True
    - Unresolved incoming values: ConsumpAdjmtInPeriodWithOutput
  - Incoming path 2: IF (NOT IsAvgCostItem) = False
    - Unresolved incoming values: ConsumpAdjmtInPeriodWithOutput
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.CopyItemToItem

IF condition: FromItem.FINDSET
- Source: Codeunit5895.txt:1910
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromItem.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.CopyOrderAdmtEntryToOrderAdjmt

IF condition: FromInventoryAdjmtEntryOrder.FINDSET
- Source: Codeunit5895.txt:1949
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromInventoryAdjmtEntryOrder.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.GetAddReportingCurrency

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Codeunit5895.txt:140
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.GetItem

IF condition: (Item."No." <> ItemNo) OR IsDeletedItem
- Source: Codeunit5895.txt:1834
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - IsDeletedItem := ItemNo = '' (source line 1833)
      - Upstream ItemNo has no tracked assignment on this path
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsDeletedItem
- Source: Codeunit5895.txt:1835
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."No." <> ItemNo) OR IsDeletedItem) = True
    - IsDeletedItem := ItemNo = '' (source line 1833)
      - Upstream ItemNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.PostAdjmtBuf

IF condition: FINDSET
- Source: Codeunit5895.txt:1628
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OrigValueEntry."Expected Cost"
- Source: Codeunit5895.txt:1631
- Table field references:
  - OrigValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: OrigValueEntry."Expected Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Cost Amount (Expected)","Cost Amount (Expected) (ACY)")
- Source: Codeunit5895.txt:1632
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (OrigValueEntry."Expected Cost") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Cost Amount (Actual)","Cost Amount (Actual) (ACY)")
- Source: Codeunit5895.txt:1637
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (OrigValueEntry."Expected Cost") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.PostOutputAdjmtBuf

IF condition: FINDSET
- Source: Codeunit5895.txt:1467
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateItemUnitCost

IF condition: NOT LevelExceeded
- Source: Codeunit5895.txt:1806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LevelExceeded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Costing Method" <> "Costing Method"::Average
- Source: Codeunit5895.txt:1810
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LevelExceeded) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvgCostAdjmtPoint.FINDFIRST
- Source: Codeunit5895.txt:1811
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = True
    - Unresolved incoming values: AvgCostAdjmtPoint.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Costing Method" <> "Costing Method"::Standard
- Source: Codeunit5895.txt:1817
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = True -> IF (AvgCostAdjmtPoint.FINDFIRST) = True
  - Incoming path 2: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = True -> IF (AvgCostAdjmtPoint.FINDFIRST) = False
  - Incoming path 3: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAvgCostAdjmtEntryPoint.FINDSET
- Source: Codeunit5895.txt:1818
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = True -> IF (AvgCostAdjmtPoint.FINDFIRST) = True -> IF ("Costing Method" <> "Costing Method"::Standard) = True
    - Unresolved incoming values: TempAvgCostAdjmtEntryPoint.FINDSET
  - Incoming path 2: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = True -> IF (AvgCostAdjmtPoint.FINDFIRST) = False -> IF ("Costing Method" <> "Costing Method"::Standard) = True
    - Unresolved incoming values: TempAvgCostAdjmtEntryPoint.FINDSET
  - Incoming path 3: IF (NOT LevelExceeded) = True -> IF ("Costing Method" <> "Costing Method"::Average) = False -> IF ("Costing Method" <> "Costing Method"::Standard) = True
    - Unresolved incoming values: TempAvgCostAdjmtEntryPoint.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpDateWindow

IF condition: IsTimeForUpdate
- Source: Codeunit5895.txt:1884
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WindowIsOpen
- Source: Codeunit5895.txt:1885
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: WindowIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.Calculate

IF condition: NOT Item.GET(SourceInvtAdjmtEntryOrder."Item No.")
- Source: Codeunit5896.txt:26
- Table field references:
  - SourceInvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Item No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceInvtAdjmtEntryOrder."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateBudgetEntries

IF condition: ItemAnalysisView."Item Filter" <> ''
- Source: Codeunit7150.txt:212
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Item Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemAnalysisView."Item Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView."Location Filter" <> ''
- Source: Codeunit7150.txt:214
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Location Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True
    - Unresolved incoming values: ItemAnalysisView."Location Filter"
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False
    - Unresolved incoming values: ItemAnalysisView."Location Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemBudgetEntry.ISEMPTY
- Source: Codeunit7150.txt:216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True
    - Unresolved incoming values: ItemBudgetEntry.ISEMPTY
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True
    - Unresolved incoming values: ItemBudgetEntry.ISEMPTY
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False
    - Unresolved incoming values: ItemBudgetEntry.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (ItemBudgetEntry.ISEMPTY) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (ItemBudgetEntry.ISEMPTY) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False -> IF (ItemBudgetEntry.ISEMPTY) = True
    - Unresolved incoming values: ShowProgressWindow
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (ItemBudgetEntry.ISEMPTY) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (ItemBudgetEntry.ISEMPTY) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False -> IF (ItemBudgetEntry.ISEMPTY) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateEntries

IF condition: ItemAnalysisView."Item Filter" <> ''
- Source: Codeunit7150.txt:171
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Item Filter [Field 9, Code250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemAnalysisView."Item Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView."Location Filter" <> ''
- Source: Codeunit7150.txt:174
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Location Filter [Field 10, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True
    - Unresolved incoming values: ItemAnalysisView."Location Filter"
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False
    - Unresolved incoming values: ItemAnalysisView."Location Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetIDInFilter(DimensionSetID,ItemAnalysisView)
- Source: Codeunit7150.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True
    - Unresolved incoming values: DimensionSetID, ItemAnalysisView
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True
    - Unresolved incoming values: DimensionSetID, ItemAnalysisView
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False
    - Unresolved incoming values: DimensionSetID, ItemAnalysisView
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (ItemLedgerEntryType = ItemLedgerEntryType::Purchase) AND                (CostAmountNonInvtbl <> 0) AND                (ItemChargeNo <> '' )
- Source: Codeunit7150.txt:184
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Analysis Area [Field 1, Option]
- Option member: Analysis Area::Sales - resolved; allowed values: Sales, Purchase, Inventory
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True
    - Unresolved incoming values: ItemAnalysisView."Analysis Area", ItemLedgerEntryType, CostAmountNonInvtbl, ItemChargeNo
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True
    - Unresolved incoming values: ItemAnalysisView."Analysis Area", ItemLedgerEntryType, CostAmountNonInvtbl, ItemChargeNo
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True
    - Unresolved incoming values: ItemAnalysisView."Analysis Area", ItemLedgerEntryType, CostAmountNonInvtbl, ItemChargeNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale
- Source: Codeunit7150.txt:190
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True
    - Unresolved incoming values: ItemLedgerEntry."Entry Type"
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True
    - Unresolved incoming values: ItemLedgerEntry."Entry Type"
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True
    - Unresolved incoming values: ItemLedgerEntry."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True -> IF (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True -> IF (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True -> IF (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale) = True
    - Unresolved incoming values: ShowProgressWindow
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:199
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True -> IF (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ItemAnalysisView."Item Filter" <> '') = False -> IF (ItemAnalysisView."Location Filter" <> '') = True -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True -> IF (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ItemAnalysisView."Item Filter" <> '') = True -> IF (ItemAnalysisView."Location Filter" <> '') = False -> IF (DimSetIDInFilter(DimensionSetID,ItemAnalysisView)) = True -> IF ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND                (It…) = True -> IF (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Sale) = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: ShowProgressWindow
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: Codeunit7302.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7302.txt:1033
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:1039
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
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

### Codeunit 7302.GetWhseJnlLineBinCode

IF condition: BinCode = ''
- Source: Codeunit7302.txt:1799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceCode = SourceCodeSetup."Service Management"
- Source: Codeunit7302.txt:1802
- Table field references:
  - SourceCodeSetup -> Table 242 (Source Code Setup).Service Management [Field 5900, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinCode = '') = True
    - Unresolved incoming values: SourceCode, SourceCodeSetup."Service Management"
  - Incoming path 2: IF (BinCode = '') = False
    - Unresolved incoming values: SourceCode, SourceCodeSetup."Service Management"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.TransferWhseItemTrkg

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit7302.txt:1400
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1398)
    - WhseLNRequired := FALSE (source line 1398)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7302.txt:1402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - WhseSNRequired := FALSE (source line 1398)
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - WhseSNRequired := FALSE (source line 1398)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7302.txt:1406
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseSNRequired) = True
    - WhseLNRequired := FALSE (source line 1398)
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseSNRequired) = True
    - WhseLNRequired := FALSE (source line 1398)
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseSNRequired) = False
    - WhseLNRequired := FALSE (source line 1398)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.UpdateWhseRequest

IF condition: FINDFIRST AND "Completely Handled"
- Source: Codeunit7320.txt:417
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.CheckPossibleToUndo

IF condition: NOT AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")
- Source: Codeunit900.txt:1170
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
  - PostedAsmHeader -> Table 910 (Posted Assembly Header).Order No. [Field 9, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Document Type", PostedAsmHeader."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedAsmLine.COUNT <> COUNT
- Source: Codeunit900.txt:1183
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")) = True
    - Unresolved incoming values: PostedAsmLine.COUNT, COUNT
  - Incoming path 2: IF (NOT AsmHeader.GET(AsmHeader."Document Type"::Order,PostedAsmHeader."Order No.")) = False
    - Unresolved incoming values: PostedAsmLine.COUNT, COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.GetSourceCode

IF condition: IsATO
- Source: Codeunit900.txt:1137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsATO
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.MakeInvtAdjmt

IF condition: InvtSetup."Automatic Cost Adjustment" <>          InvtSetup."Automatic Cost Adjustment"::Never
- Source: Codeunit900.txt:1290
- Table field references:
  - InvtSetup -> Table 313 (Inventory Setup).Automatic Cost Adjustment [Field 30, Option]
- Option member: Automatic Cost Adjustment::Never - resolved; allowed values: Never, Day, Week, Month, Quarter, Year, Always
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtSetup."Automatic Cost Adjustment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.RecreateAsmOrderWithUndo

IF condition: PostedAsmLine.FINDSET
- Source: Codeunit900.txt:1083
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedAsmLine."Quantity (Base)" <> 0
- Source: Codeunit900.txt:1092
- Table field references:
  - PostedAsmLine -> Table 911 (Posted Assembly Line).Quantity (Base) [Field 41, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedAsmLine.FINDSET) = True
    - Unresolved incoming values: PostedAsmLine."Quantity (Base)"
  - Incoming path 2: IF (PostedAsmLine.FINDSET) = False
    - Unresolved incoming values: PostedAsmLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Item
- Source: Codeunit900.txt:1093
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedAsmLine.FINDSET) = True -> IF (PostedAsmLine."Quantity (Base)" <> 0) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (PostedAsmLine.FINDSET) = False -> IF (PostedAsmLine."Quantity (Base)" <> 0) = True
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UndoPostLines

IF condition: FINDSET
- Source: Codeunit900.txt:930
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgress
- Source: Codeunit900.txt:937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: ShowProgress
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: ShowProgress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity (Base)" <> 0
- Source: Codeunit900.txt:940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (ShowProgress) = True
  - Incoming path 2: IF (FINDSET) = False -> IF (ShowProgress) = True
  - Incoming path 3: IF (FINDSET) = True -> IF (ShowProgress) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Type
- Source: Codeunit900.txt:941
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.UpdateAsmOrderWithUndo

IF condition: PostedAsmLine.FINDSET
- Source: Codeunit900.txt:1032
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedAsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Picked (Base)" <> 0
- Source: Codeunit900.txt:1038
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedAsmLine.FINDSET) = True
  - Incoming path 2: IF (PostedAsmLine.FINDSET) = False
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

### Codeunit 99000832.AssignForPlanning

IF condition: Type <> Type::Item
- Source: Codeunit99000832.txt:476
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." <> ''
- Source: Codeunit99000832.txt:478
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type <> Type::Item) = True
  - Incoming path 2: IF (Type <> Type::Item) = False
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

### Codeunit 99000845.ClearSurplus

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2520
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2525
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
- Source: Codeunit99000845.txt:2527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ReservEntry2.FINDSET
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ReservEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDSET
- Source: Codeunit99000845.txt:2537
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
- Source: Codeunit99000845.txt:2543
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

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: Codeunit99000845.txt:134
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 32.SetAppliedEntryToAdjust

IF condition: "Applied Entry to Adjust" <> AppliedEntryToAdjust
- Source: Table32.txt:295
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppliedEntryToAdjust
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetSalesHeader

IF condition: ("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")
- Source: Table37.txt:2986
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:2988
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 98.FirstAllowedPostingDate

IF condition: NOT InvtPeriod.IsValidDate(AllowedPostingDate)
- Source: Table98.txt:563
- Assignment provenance: path_specific; symbolic only, not evaluated
    - AllowedPostingDate := "Allow Posting From" (source line 562)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.UpdateUnitCost

IF condition: "Costing Method" = "Costing Method"::Standard
- Source: Codeunit5804.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromAdjustment
- Source: Codeunit5804.txt:42
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = False
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalculateAverageCost(Item,AverageCost,AverageCostACY)
- Source: Codeunit5804.txt:44
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True
    - Unresolved incoming values: Item, AverageCost, AverageCostACY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost <> 0
- Source: Codeunit5804.txt:45
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True
    - Unresolved incoming values: AverageCost
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost <> 0
- Source: Codeunit5804.txt:49
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = False
    - AverageCost := 0 (source line 48)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Unit Cost" = 0) OR ((InvoicedQty > 0) AND (LastDirectCost <> 0))
- Source: Codeunit5804.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = False
    - Unresolved incoming values: InvoicedQty, LastDirectCost
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Net Invoiced Qty." > 0) AND ("Net Invoiced Qty." <= InvoicedQty)
- Source: Codeunit5804.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = False -> IF (("Unit Cost" = 0) OR ((InvoicedQty > 0) AND (LastDirectCost <> 0))) = True
    - Unresolved incoming values: InvoicedQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalcStdCost
- Source: Codeunit5804.txt:59
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = True
    - Unresolved incoming values: RecalcStdCost
  - Incoming path 2: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = True
    - Unresolved incoming values: RecalcStdCost
  - Incoming path 3: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = False
    - Unresolved incoming values: RecalcStdCost
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastDirectCost <> 0
- Source: Codeunit5804.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = True -> IF (RecalcStdCost) = True
    - Unresolved incoming values: LastDirectCost
  - Incoming path 2: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = True -> IF (RecalcStdCost) = True
    - Unresolved incoming values: LastDirectCost
  - Incoming path 3: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = False -> IF (RecalcStdCost) = True
    - Unresolved incoming values: LastDirectCost
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledByFieldNo <> 0
- Source: Codeunit5804.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = True -> IF (RecalcStdCost) = True -> IF (LastDirectCost <> 0) = True
    - Unresolved incoming values: CalledByFieldNo
  - Incoming path 2: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = True -> IF (RecalcStdCost) = True -> IF (LastDirectCost <> 0) = True
    - Unresolved incoming values: CalledByFieldNo
  - Incoming path 3: IF ("Costing Method" = "Costing Method"::Standard) = False -> IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = False -> IF (RecalcStdCost) = True -> IF (LastDirectCost <> 0) = True
    - Unresolved incoming values: CalledByFieldNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateSKU
- Source: Codeunit5804.txt:71
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Costing Method" = "Costing Method"::Standard) = True -> IF (RecalcStdCost) = True -> IF (LastDirectCost <> 0) = True -> IF (CalledByFieldNo <> 0) = True
    - Unresolved incoming values: UpdateSKU
  - Incoming path 2: IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = True -> IF (RecalcStdCost) = True -> IF (LastDirectCost <> 0) = True -> IF (CalledByFieldNo <> 0) = True
    - Unresolved incoming values: UpdateSKU
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (CalculateAverageCost(Item,AverageCost,AverageCostACY)) = True -> IF (AverageCost <> 0) = False -> IF (RecalcStdCost) = True -> IF (LastDirectCost <> 0) = True -> IF (CalledByFieldNo <> 0) = True
    - Unresolved incoming values: UpdateSKU
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestRgstrdWhseActivityLine2

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:257
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWarehouseActivityLine2

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:243
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWarehouseBinContent

IF condition: NOT FINDFIRST
- Source: Codeunit5817.txt:216
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToTake < UndoQtyBase
- Source: Codeunit5817.txt:221
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - QtyAvailToTake := BinContent.CalcQtyAvailToTake(0) (source line 220)
    - Unresolved incoming values: UndoQtyBase
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - QtyAvailToTake := BinContent.CalcQtyAvailToTake(0) (source line 220)
    - Unresolved incoming values: UndoQtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWarehouseEntry

IF condition: Location."Bin Mandatory"
- Source: Codeunit5817.txt:190
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit5817.txt:195
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" < PostedWhseReceiptLine."Qty. (Base)"
- Source: Codeunit5817.txt:198
- Table field references:
  - PostedWhseReceiptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. (Base) [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PostedWhseReceiptLine."Qty. (Base)"
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: PostedWhseReceiptLine."Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.TestWhseWorksheetLine2

IF condition: NOT ISEMPTY
- Source: Codeunit5817.txt:271
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.AdjustOutbndAvgEntry

IF condition: OutbndItemLedgEntry."Applies-to Entry" <> 0
- Source: Codeunit5895.txt:1113
- Table field references:
  - OutbndItemLedgEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OutbndItemLedgEntry."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)
- Source: Codeunit5895.txt:1115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True
    - Unresolved incoming values: OutbndItemLedgEntry, OutbndValueEntry
  - Incoming path 2: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = False
    - Unresolved incoming values: OutbndItemLedgEntry, OutbndValueEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)
- Source: Codeunit5895.txt:1124
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True
    - Unresolved incoming values: OutbndValueEntry, NewCostElementBuf, ExcludedValueEntry
  - Incoming path 2: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True
    - Unresolved incoming values: OutbndValueEntry, NewCostElementBuf, ExcludedValueEntry
  - Incoming path 3: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = False
    - Unresolved incoming values: OutbndValueEntry, NewCostElementBuf, ExcludedValueEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutbndValueEntry."Expected Cost"
- Source: Codeunit5895.txt:1126
- Table field references:
  - OutbndValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True
    - Unresolved incoming values: OutbndValueEntry."Expected Cost"
  - Incoming path 2: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True
    - Unresolved incoming values: OutbndValueEntry."Expected Cost"
  - Incoming path 3: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = False -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True
    - Unresolved incoming values: OutbndValueEntry."Expected Cost"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEntry."Posting Date",TempAvgCostAdjmtEntryPoint)
- Source: Codeunit5895.txt:1133
- Table field references:
  - OutbndItemLedgEntry -> Table 32 (Item Ledger Entry).Posting Date [Field 3, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True
    - Unresolved incoming values: OutbndValueEntry, OutbndItemLedgEntry."Posting Date", TempAvgCostAdjmtEntryPoint
  - Incoming path 2: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True
    - Unresolved incoming values: OutbndValueEntry, OutbndItemLedgEntry."Posting Date", TempAvgCostAdjmtEntryPoint
  - Incoming path 3: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = False -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True
    - Unresolved incoming values: OutbndValueEntry, OutbndItemLedgEntry."Posting Date", TempAvgCostAdjmtEntryPoint
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryAdjusted
- Source: Codeunit5895.txt:1139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True -> IF (UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEnt…) = True
    - EntryAdjusted := TRUE (source line 1136)
  - Incoming path 2: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True -> IF (UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEnt…) = True
    - EntryAdjusted := TRUE (source line 1136)
  - Incoming path 3: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = False -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True -> IF (UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEnt…) = True
    - EntryAdjusted := TRUE (source line 1136)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutbndItemLedgEntry."Entry Type" = OutbndItemLedgEntry."Entry Type"::Consumption
- Source: Codeunit5895.txt:1140
- Table field references:
  - OutbndItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True -> IF (UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEnt…) = True -> IF (EntryAdjusted) = True
    - Unresolved incoming values: OutbndItemLedgEntry."Entry Type"
  - Incoming path 2: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = False -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = True -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True -> IF (UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEnt…) = True -> IF (EntryAdjusted) = True
    - Unresolved incoming values: OutbndItemLedgEntry."Entry Type"
  - Incoming path 3: IF (OutbndItemLedgEntry."Applies-to Entry" <> 0) = True -> IF (ExpCostIsCompletelyInvoiced(OutbndItemLedgEntry,OutbndValueEntry)) = False -> IF (CalcAvgCost(OutbndValueEntry,NewCostElementBuf,ExcludedValueEntry)) = True -> IF (OutbndValueEntry."Expected Cost") = True -> IF (UpdateAdjmtBuf(                OutbndValueEntry,"Actual Cost","Actual Cost (ACY)",OutbndItemLedgEnt…) = True -> IF (EntryAdjusted) = True
    - Unresolved incoming values: OutbndItemLedgEntry."Entry Type"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.AvgValueEntriesToAdjustExist

IF condition: AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")
- Source: Codeunit5895.txt:1017
- Table field references:
  - CalendarPeriod.Period Start: unresolved (table_metadata_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalendarPeriod."Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsAvgCostCalcTypeItem
- Source: Codeunit5895.txt:1024
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True
    - IsAvgCostCalcTypeItem := AvgCostAdjmtEntryPoint.IsAvgCostCalcTypeItem(CalendarPeriod."Period End") (source line 1023)
      - Upstream CalendarPeriod."Period End" has no tracked assignment on this path
  - Incoming path 2: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = False
    - IsAvgCostCalcTypeItem := AvgCostAdjmtEntryPoint.IsAvgCostCalcTypeItem(CalendarPeriod."Period End") (source line 1023)
      - Upstream CalendarPeriod."Period End" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit5895.txt:1029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = False -> IF (NOT IsAvgCostCalcTypeItem) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = False
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Valuation Date" > CalendarPeriod."Period End"
- Source: Codeunit5895.txt:1032
- Table field references:
  - CalendarPeriod.Period End: unresolved (table_metadata_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: CalendarPeriod."Period End"
  - Incoming path 2: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = False -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: CalendarPeriod."Period End"
  - Incoming path 3: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: CalendarPeriod."Period End"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoint.PrevValuationAdjusted(ValueEntry)) OR              ((ConsumpAdjmtInPeriodWithOutput <> 0D) AND               (ConsumpAdjmtInPeriodWithOutp…
- Source: Codeunit5895.txt:1038
- Table field references:
  - AvgCostAdjmtEntryPoint -> Table 5804 (Avg. Cost Adjmt. Entry Point).Valuation Date [Field 4, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True
    - Unresolved incoming values: ValueEntry, ConsumpAdjmtInPeriodWithOutput, AvgCostAdjmtEntryPoint."Valuation Date"
  - Incoming path 2: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = False -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True
    - Unresolved incoming values: ValueEntry, ConsumpAdjmtInPeriodWithOutput, AvgCostAdjmtEntryPoint."Valuation Date"
  - Incoming path 3: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = False -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True
    - Unresolved incoming values: ValueEntry, ConsumpAdjmtInPeriodWithOutput, AvgCostAdjmtEntryPoint."Valuation Date"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsAvgCostCalcTypeItem
- Source: Codeunit5895.txt:1049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True
    - IsAvgCostCalcTypeItem := AvgCostAdjmtEntryPoint.IsAvgCostCalcTypeItem(CalendarPeriod."Period End") (source line 1048)
      - Upstream CalendarPeriod."Period End" has no tracked assignment on this path
  - Incoming path 2: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = False -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True
    - IsAvgCostCalcTypeItem := AvgCostAdjmtEntryPoint.IsAvgCostCalcTypeItem(CalendarPeriod."Period End") (source line 1048)
      - Upstream CalendarPeriod."Period End" has no tracked assignment on this path
  - Incoming path 3: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = False -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True
    - IsAvgCostCalcTypeItem := AvgCostAdjmtEntryPoint.IsAvgCostCalcTypeItem(CalendarPeriod."Period End") (source line 1048)
      - Upstream CalendarPeriod."Period End" has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OutbndValueEntry.ISEMPTY
- Source: Codeunit5895.txt:1055
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True -> IF (NOT IsAvgCostCalcTypeItem) = True
    - Unresolved incoming values: OutbndValueEntry.ISEMPTY
  - Incoming path 2: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = False -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True -> IF (NOT IsAvgCostCalcTypeItem) = True
    - Unresolved incoming values: OutbndValueEntry.ISEMPTY
  - Incoming path 3: IF (AvgCostAdjmtEntryPoint.AvgCostCalcTypeIsChanged(CalendarPeriod."Period Start")) = True -> IF (NOT IsAvgCostCalcTypeItem) = False -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True -> IF (NOT IsAvgCostCalcTypeItem) = True
    - Unresolved incoming values: OutbndValueEntry.ISEMPTY
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevaluationPoint.INSERT
- Source: Codeunit5895.txt:1065
- Table field references:
  - RevaluationPoint.INSERT: unresolved (table_metadata_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (NOT OutbndValueEntry.ISEMPTY) = True
    - Unresolved incoming values: RevaluationPoint.INSERT
  - Incoming path 2: IF (NOT IsAvgCostCalcTypeItem) = True -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (NOT OutbndValueEntry.ISEMPTY) = True
    - Unresolved incoming values: RevaluationPoint.INSERT
  - Incoming path 3: IF (NOT IsAvgCostCalcTypeItem) = False -> IF (FINDFIRST) = True -> IF ("Valuation Date" > CalendarPeriod."Period End") = True -> IF (NOT (AvgCostAdjmtEntryPoint.ValuationExists(ValueEntry) AND                   AvgCostAdjmtEntryPoin…) = True -> IF (NOT IsAvgCostCalcTypeItem) = True -> IF (NOT OutbndValueEntry.ISEMPTY) = True
    - Unresolved incoming values: RevaluationPoint.INSERT
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)
- Source: Codeunit5895.txt:1069
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 3: CASE 
    - Unresolved incoming values: Adjustment
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Adjustment
- Source: Codeunit5895.txt:1075
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 2: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE 
    - Unresolved incoming values: Adjustment
  - Incoming path 3: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE 
    - Unresolved incoming values: Adjustment
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAvgCostException(IsAvgCostCalcTypeItem)
- Source: Codeunit5895.txt:1076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True
    - Unresolved incoming values: IsAvgCostCalcTypeItem
  - Incoming path 2: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True
    - Unresolved incoming values: IsAvgCostCalcTypeItem
  - Incoming path 3: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True
    - Unresolved incoming values: IsAvgCostCalcTypeItem
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvgCostExceptionBuf.INSERT
- Source: Codeunit5895.txt:1078
- Table field references:
  - AvgCostExceptionBuf.INSERT: unresolved (table_metadata_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True -> IF (IsAvgCostException(IsAvgCostCalcTypeItem)) = True
    - Unresolved incoming values: AvgCostExceptionBuf.INSERT
  - Incoming path 2: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True -> IF (IsAvgCostException(IsAvgCostCalcTypeItem)) = True
    - Unresolved incoming values: AvgCostExceptionBuf.INSERT
  - Incoming path 3: CASE  -> IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True -> IF (IsAvgCostException(IsAvgCostCalcTypeItem)) = True
    - Unresolved incoming values: AvgCostExceptionBuf.INSERT
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvgCostExceptionBuf.INSERT
- Source: Codeunit5895.txt:1080
- Table field references:
  - AvgCostExceptionBuf.INSERT: unresolved (table_metadata_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True -> IF (IsAvgCostException(IsAvgCostCalcTypeItem)) = True -> IF (AvgCostExceptionBuf.INSERT) = True -> CASE 
    - Unresolved incoming values: AvgCostExceptionBuf.INSERT
  - Incoming path 2: IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True -> IF (IsAvgCostException(IsAvgCostCalcTypeItem)) = True -> IF (AvgCostExceptionBuf.INSERT) = True -> CASE 
    - Unresolved incoming values: AvgCostExceptionBuf.INSERT
  - Incoming path 3: IF ("Valued By Average Cost" AND NOT Adjustment AND ("Valued Quantity" < 0)) = True -> CASE  -> IF (NOT Adjustment) = True -> IF (IsAvgCostException(IsAvgCostCalcTypeItem)) = True -> IF (AvgCostExceptionBuf.INSERT) = True -> CASE 
    - Unresolved incoming values: AvgCostExceptionBuf.INSERT
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindNextRange
- Source: Codeunit5895.txt:1089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvgCostExceptionBuf.INSERT) = True -> CASE  -> IF (AvgCostExceptionBuf.INSERT) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FindNextRange
  - Incoming path 2: IF (AvgCostExceptionBuf.INSERT) = True -> CASE  -> IF (AvgCostExceptionBuf.INSERT) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FindNextRange
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FindNextRange
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.CopyILEToILE

IF condition: FromItemLedgEntry.FINDSET
- Source: Codeunit5895.txt:1923
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.EliminateRndgResidual

IF condition: IsRndgAllowed(InbndItemLedgEntry,AppliedQty)
- Source: Codeunit5895.txt:876
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InbndItemLedgEntry, AppliedQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RndgResidualBuf.ISEMPTY
- Source: Codeunit5895.txt:884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsRndgAllowed(InbndItemLedgEntry,AppliedQty)) = True
    - Unresolved incoming values: RndgResidualBuf.ISEMPTY
  - Incoming path 2: IF (IsRndgAllowed(InbndItemLedgEntry,AppliedQty)) = False
    - Unresolved incoming values: RndgResidualBuf.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost(RndgCost,RndgCostACY)
- Source: Codeunit5895.txt:890
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsRndgAllowed(InbndItemLedgEntry,AppliedQty)) = True -> IF (RndgResidualBuf.ISEMPTY) = True
    - RndgCostACY := -(ValueEntry."Cost Amount (Actual) (ACY)" + RndgResidualBuf."Adjusted Cost (ACY)") (source line 888)
      - Upstream ValueEntry."Cost Amount (Actual) (ACY)" has no tracked assignment on this path
      - Upstream RndgResidualBuf."Adjusted Cost (ACY)" has no tracked assignment on this path
    - Unresolved incoming values: RndgCost
  - Incoming path 2: IF (IsRndgAllowed(InbndItemLedgEntry,AppliedQty)) = False -> IF (RndgResidualBuf.ISEMPTY) = True
    - RndgCostACY := -(ValueEntry."Cost Amount (Actual) (ACY)" + RndgResidualBuf."Adjusted Cost (ACY)") (source line 888)
      - Upstream ValueEntry."Cost Amount (Actual) (ACY)" has no tracked assignment on this path
      - Upstream RndgResidualBuf."Adjusted Cost (ACY)" has no tracked assignment on this path
    - Unresolved incoming values: RndgCost
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.ForwardAppliedCost

IF condition: LevelNo[3] = MaxLevels
- Source: Codeunit5895.txt:239
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LevelNo, MaxLevels
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutboundSalesEntryToAdjust(ItemLedgEntry) OR            InboundTransferEntryToAdjust(ItemLedgEntry)
- Source: Codeunit5895.txt:254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LevelNo[3] = MaxLevels) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 2: IF (LevelNo[3] = MaxLevels) = False
    - Unresolved incoming values: ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOutbndConsump AND AppliedEntryToAdjust
- Source: Codeunit5895.txt:259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LevelNo[3] = MaxLevels) = True -> IF (OutboundSalesEntryToAdjust(ItemLedgEntry) OR            InboundTransferEntryToAdjust(ItemLedgEntry)) = True
    - AppliedEntryToAdjust := TRUE (source line 257)
    - Unresolved incoming values: IsOutbndConsump
  - Incoming path 2: IF (LevelNo[3] = MaxLevels) = False -> IF (OutboundSalesEntryToAdjust(ItemLedgEntry) OR            InboundTransferEntryToAdjust(ItemLedgEntry)) = True
    - AppliedEntryToAdjust := TRUE (source line 257)
    - Unresolved incoming values: IsOutbndConsump
  - Incoming path 3: IF (LevelNo[3] = MaxLevels) = True -> IF (OutboundSalesEntryToAdjust(ItemLedgEntry) OR            InboundTransferEntryToAdjust(ItemLedgEntry)) = False
    - Unresolved incoming values: IsOutbndConsump, AppliedEntryToAdjust
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.GetNextDate

IF condition: CurrentDate = 0D
- Source: Codeunit5895.txt:1100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InitAdjmtJnlLine

IF condition: "Item Ledger Entry Type" = "Item Ledger Entry Type"::Output
- Source: Codeunit5895.txt:1663
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.IsTimeForUpdate

IF condition: TIME - WindowUpdateTime >= 1000
- Source: Codeunit5895.txt:1898
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TIME, WindowUpdateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.PostItemJnlLine

IF condition: GLSetup.IsPostingAllowed("Posting Date") AND InvtPeriod.IsValidDate("Posting Date")
- Source: Codeunit5895.txt:1682
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Value Entry Type" = ItemJnlLine."Value Entry Type"::"Direct Cost"
- Source: Codeunit5895.txt:1702
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Value Entry Type [Field 5800, Option]
- Option member: Value Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup.IsPostingAllowed("Posting Date") AND InvtPeriod.IsValidDate("Posting Date")) = True
    - Unresolved incoming values: ItemJnlLine."Value Entry Type"
  - Incoming path 2: IF (GLSetup.IsPostingAllowed("Posting Date") AND InvtPeriod.IsValidDate("Posting Date")) = False
    - Unresolved incoming values: ItemJnlLine."Value Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Quantity (Base)" <> 0
- Source: Codeunit5895.txt:1709
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity (Base) [Field 5413, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup.IsPostingAllowed("Posting Date") AND InvtPeriod.IsValidDate("Posting Date")) = True -> IF (ItemJnlLine."Value Entry Type" = ItemJnlLine."Value Entry Type"::"Direct Cost") = True
    - Unresolved incoming values: ItemJnlLine."Quantity (Base)"
  - Incoming path 2: IF (GLSetup.IsPostingAllowed("Posting Date") AND InvtPeriod.IsValidDate("Posting Date")) = False -> IF (ItemJnlLine."Value Entry Type" = ItemJnlLine."Value Entry Type"::"Direct Cost") = True
    - Unresolved incoming values: ItemJnlLine."Quantity (Base)"
  - Incoming path 3: IF (GLSetup.IsPostingAllowed("Posting Date") AND InvtPeriod.IsValidDate("Posting Date")) = True -> IF (ItemJnlLine."Value Entry Type" = ItemJnlLine."Value Entry Type"::"Direct Cost") = False
    - Unresolved incoming values: ItemJnlLine."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.PostOutput

IF condition: NOT OrigItemLedgEntry."Completely Invoiced"
- Source: Codeunit5895.txt:1502
- Table field references:
  - OrigItemLedgEntry -> Table 32 (Item Ledger Entry).Completely Invoiced [Field 5800, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrigItemLedgEntry."Completely Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateConsumpAvgEntry

IF condition: NOT ConsumpItemLedgEntry."Completely Invoiced"
- Source: Codeunit5895.txt:1359
- Table field references:
  - ConsumpItemLedgEntry -> Table 32 (Item Ledger Entry).Completely Invoiced [Field 5800, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConsumpItemLedgEntry."Completely Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsDeletedItem
- Source: Codeunit5895.txt:1360
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ConsumpItemLedgEntry."Completely Invoiced") = True
    - Unresolved incoming values: IsDeletedItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AvgCostAdjmtPoint.IsAvgCostCalcTypeItem("Valuation Date")
- Source: Codeunit5895.txt:1363
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ConsumpItemLedgEntry."Completely Invoiced") = True -> IF (NOT IsDeletedItem) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry."Invoiced Quantity" >= 0
- Source: Codeunit5895.txt:1369
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Invoiced Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ConsumpItemLedgEntry."Completely Invoiced") = True -> IF (NOT IsDeletedItem) = True -> IF (NOT AvgCostAdjmtPoint.IsAvgCostCalcTypeItem("Valuation Date")) = True
    - Unresolved incoming values: ItemLedgEntry."Invoiced Quantity"
  - Incoming path 2: IF (NOT ConsumpItemLedgEntry."Completely Invoiced") = True -> IF (NOT IsDeletedItem) = True -> IF (NOT AvgCostAdjmtPoint.IsAvgCostCalcTypeItem("Valuation Date")) = False
    - Unresolved incoming values: ItemLedgEntry."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcActualVariances

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: Codeunit5896.txt:58
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcOutputEntryCostAdjmts

IF condition: GrossOutputQty <> OutputQty
- Source: Codeunit5896.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - GrossOutputQty := CalcOutputQty(SourceInvtAdjmtEntryOrder,TRUE) (source line 81)
      - Upstream SourceInvtAdjmtEntryOrder has no tracked assignment on this path
    - Unresolved incoming values: OutputQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutputQty = 0
- Source: Codeunit5896.txt:84
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GrossOutputQty <> OutputQty) = True
    - Unresolved incoming values: OutputQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemOutputQty * (Quantity + ReversedQty) <> 0
- Source: Codeunit5896.txt:112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GrossOutputQty <> OutputQty) = True -> IF (OutputQty = 0) = True
    - Unresolved incoming values: RemOutputQty, Quantity, ReversedQty
  - Incoming path 2: IF (GrossOutputQty <> OutputQty) = True -> IF (OutputQty = 0) = False
    - Unresolved incoming values: RemOutputQty, Quantity, ReversedQty
  - Incoming path 3: IF (GrossOutputQty <> OutputQty) = False
    - Unresolved incoming values: RemOutputQty, Quantity, ReversedQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemNegOutputQty * ReversedQty <> 0
- Source: Codeunit5896.txt:122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GrossOutputQty <> OutputQty) = True -> IF (OutputQty = 0) = True -> IF (RemOutputQty * (Quantity + ReversedQty) <> 0) = True
    - Unresolved incoming values: RemNegOutputQty, ReversedQty
  - Incoming path 2: IF (GrossOutputQty <> OutputQty) = True -> IF (OutputQty = 0) = False -> IF (RemOutputQty * (Quantity + ReversedQty) <> 0) = True
    - Unresolved incoming values: RemNegOutputQty, ReversedQty
  - Incoming path 3: IF (GrossOutputQty <> OutputQty) = False -> IF (RemOutputQty * (Quantity + ReversedQty) <> 0) = True
    - Unresolved incoming values: RemNegOutputQty, ReversedQty
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcOutputQty

IF condition: InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production
- Source: Codeunit5896.txt:311
- Table field references:
  - InvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5896.txt:313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OnlyInbounds AND NOT Positive
- Source: Codeunit5896.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: OnlyInbounds, Positive
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False -> IF (FIND('-')) = True
    - Unresolved incoming values: OnlyInbounds, Positive
  - Incoming path 3: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: OnlyInbounds, Positive
  - 1 additional incoming paths omitted.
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

### Codeunit 6500.ItemTrackingOption

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.DimSetIDInFilter

IF condition: NOT FilterIsInitialized
- Source: Codeunit7150.txt:531
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilterIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FiltersExist
- Source: Codeunit7150.txt:539
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True
    - FiltersExist := NOT ItemAnalysisViewFilter.ISEMPTY (source line 536)
      - Upstream ItemAnalysisViewFilter.ISEMPTY has no tracked assignment on this path
  - Incoming path 2: IF (NOT FilterIsInitialized) = False
    - Unresolved incoming values: FiltersExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimEntryBuffer.GET(DimSetID)
- Source: Codeunit7150.txt:542
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True
    - Unresolved incoming values: DimSetID
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True
    - Unresolved incoming values: DimSetID
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False
    - Unresolved incoming values: DimSetID
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisViewFilter.FINDSET
- Source: Codeunit7150.txt:546
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True
    - Unresolved incoming values: ItemAnalysisViewFilter.FINDSET
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True
    - Unresolved incoming values: ItemAnalysisViewFilter.FINDSET
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False -> IF (TempDimEntryBuffer.GET(DimSetID)) = True
    - Unresolved incoming values: ItemAnalysisViewFilter.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InFilters
- Source: Codeunit7150.txt:558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (ItemAnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 2: IF (NOT FilterIsInitialized) = False -> IF (NOT FiltersExist) = True -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (ItemAnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - Incoming path 3: IF (NOT FilterIsInitialized) = True -> IF (NOT FiltersExist) = False -> IF (TempDimEntryBuffer.GET(DimSetID)) = True -> IF (ItemAnalysisViewFilter.FINDSET) = True
    - Unresolved incoming values: InFilters
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.FlushAnalysisViewBudgetEntry

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:415
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowProgressWindow
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemAnalysisViewBudgEntry.FINDSET
- Source: Codeunit7150.txt:417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: TempItemAnalysisViewBudgEntry.FINDSET
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: TempItemAnalysisViewBudgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemAnalysisViewBudgetEntry.INSERT
- Source: Codeunit7150.txt:421
- Table field references:
  - ItemAnalysisViewBudgetEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewBudgEntry.FINDSET) = True
    - Unresolved incoming values: ItemAnalysisViewBudgetEntry.INSERT
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempItemAnalysisViewBudgEntry.FINDSET) = True
    - Unresolved incoming values: ItemAnalysisViewBudgetEntry.INSERT
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewBudgEntry.FINDSET) = False
    - Unresolved incoming values: ItemAnalysisViewBudgetEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewBudgEntry.FINDSET) = True -> IF (NOT ItemAnalysisViewBudgetEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempItemAnalysisViewBudgEntry.FINDSET) = True -> IF (NOT ItemAnalysisViewBudgetEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewBudgEntry.FINDSET) = False -> IF (NOT ItemAnalysisViewBudgetEntry.INSERT) = True
    - Unresolved incoming values: ShowProgressWindow
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.FlushAnalysisViewEntry

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:373
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowProgressWindow
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemAnalysisViewEntry.FINDSET
- Source: Codeunit7150.txt:375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: TempItemAnalysisViewEntry.FINDSET
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: TempItemAnalysisViewEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((ItemAnalysisViewEntry."Item Ledger Entry Type" <> ItemAnalysisViewEntry."Item Ledger Entry Type"::Sale) OR                (ItemAnalysisViewEn…
- Source: Codeunit7150.txt:380
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Analysis Area [Field 1, Option]
  - ItemAnalysisViewEntry -> Table 7154 (Item Analysis View Entry).Item Ledger Entry Type [Field 14, Option]
  - ItemAnalysisViewEntry -> Table 7154 (Item Analysis View Entry).Entry Type [Field 15, Option]
- Option member: Analysis Area::Sales - resolved; allowed values: Sales, Purchase, Inventory
- Option member: Item Ledger Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Option member: Analysis Area::Purchase - resolved; allowed values: Sales, Purchase, Inventory
- Option member: Item Ledger Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Analysis Area::Inventory - resolved; allowed values: Sales, Purchase, Inventory
- Option member: Item Ledger Entry Type:: - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = True
    - Unresolved incoming values: ItemAnalysisView."Analysis Area", ItemAnalysisViewEntry."Item Ledger Entry Type", ItemAnalysisViewEntry."Entry Type"
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempItemAnalysisViewEntry.FINDSET) = True
    - Unresolved incoming values: ItemAnalysisView."Analysis Area", ItemAnalysisViewEntry."Item Ledger Entry Type", ItemAnalysisViewEntry."Entry Type"
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = False
    - Unresolved incoming values: ItemAnalysisView."Analysis Area", ItemAnalysisViewEntry."Item Ledger Entry Type", ItemAnalysisViewEntry."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisViewEntry.FIND
- Source: Codeunit7150.txt:388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = True -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = True
    - Unresolved incoming values: ItemAnalysisViewEntry.FIND
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempItemAnalysisViewEntry.FINDSET) = True -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = True
    - Unresolved incoming values: ItemAnalysisViewEntry.FIND
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = False -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = True
    - Unresolved incoming values: ItemAnalysisViewEntry.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemAnalysisViewEntry.INSERT
- Source: Codeunit7150.txt:391
- Table field references:
  - ItemAnalysisViewEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = True -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = False
    - Unresolved incoming values: ItemAnalysisViewEntry.INSERT
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempItemAnalysisViewEntry.FINDSET) = True -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = False
    - Unresolved incoming values: ItemAnalysisViewEntry.INSERT
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = False -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = False
    - Unresolved incoming values: ItemAnalysisViewEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = True -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = True -> IF (ItemAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (TempItemAnalysisViewEntry.FINDSET) = True -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = True -> IF (ItemAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (TempItemAnalysisViewEntry.FINDSET) = False -> IF (((ItemAnalysisView."Analysis Area" = ItemAnalysisView."Analysis Area"::Sales) AND               ((I…) = True -> IF (ItemAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: ShowProgressWindow
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.GetDimVal

IF condition: TempDimSetEntry.GET(DimSetID,DimCode)
- Source: Codeunit7150.txt:437
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,DimCode)
- Source: Codeunit7150.txt:439
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDimSetEntry.GET(DimSetID,DimCode)) = True
    - Unresolved incoming values: DimSetID, DimCode
  - Incoming path 2: IF (TempDimSetEntry.GET(DimSetID,DimCode)) = False
    - Unresolved incoming values: DimSetID, DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateAnalysisViewBudgetEntry

IF condition: ItemBudgetEntry.Date < ItemAnalysisView."Starting Date"
- Source: Codeunit7150.txt:310
- Table field references:
  - ItemBudgetEntry -> Table 7134 (Item Budget Entry).Date [Field 4, Date]
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemBudgetEntry.Date, ItemAnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemAnalysisViewBudgEntry."Posting Date" < ItemAnalysisView."Starting Date"
- Source: Codeunit7150.txt:315
- Table field references:
  - TempItemAnalysisViewBudgEntry -> Table 7156 (Item Analysis View Budg. Entry).Posting Date [Field 12, Date]
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = False
    - TempItemAnalysisViewBudgEntry."Posting Date" := CalculatePeriodStart(ItemBudgetEntry.Date,ItemAnalysisView."Date Compression") (source line 313)
      - Upstream ItemBudgetEntry.Date has no tracked assignment on this path
      - Upstream ItemAnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: ItemAnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemAnalysisViewBudgEntry.FIND
- Source: Codeunit7150.txt:323
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = True
    - Unresolved incoming values: TempItemAnalysisViewBudgEntry.FIND
  - Incoming path 2: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = False -> IF (TempItemAnalysisViewBudgEntry."Posting Date" < ItemAnalysisView."Starting Date") = True
    - Unresolved incoming values: TempItemAnalysisViewBudgEntry.FIND
  - Incoming path 3: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = False -> IF (TempItemAnalysisViewBudgEntry."Posting Date" < ItemAnalysisView."Starting Date") = False
    - Unresolved incoming values: TempItemAnalysisViewBudgEntry.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfEntries >= 10000
- Source: Codeunit7150.txt:335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = True -> IF (TempItemAnalysisViewBudgEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = False -> IF (TempItemAnalysisViewBudgEntry."Posting Date" < ItemAnalysisView."Starting Date") = True -> IF (TempItemAnalysisViewBudgEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (ItemBudgetEntry.Date < ItemAnalysisView."Starting Date") = False -> IF (TempItemAnalysisViewBudgEntry."Posting Date" < ItemAnalysisView."Starting Date") = False -> IF (TempItemAnalysisViewBudgEntry.FIND) = True
    - Unresolved incoming values: NoOfEntries
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateAnalysisViewEntry

IF condition: PostingDate < ItemAnalysisView."Starting Date"
- Source: Codeunit7150.txt:240
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - PostingDate := ItemAnalysisViewSource.PostingDate (source line 239)
      - Upstream ItemAnalysisViewSource.PostingDate has no tracked assignment on this path
    - Unresolved incoming values: ItemAnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate < ItemAnalysisView."Starting Date"
- Source: Codeunit7150.txt:245
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Starting Date [Field 11, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < ItemAnalysisView."Starting Date") = False
    - PostingDate := CalculatePeriodStart(PostingDate,ItemAnalysisView."Date Compression") (source line 244)
      - Depends on PostingDate assigned CalculatePeriodStart(PostingDate,ItemAnalysisView."Date Compression") at line 244
      - Upstream ItemAnalysisView."Date Compression" has no tracked assignment on this path
    - Unresolved incoming values: ItemAnalysisView."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None
- Source: Codeunit7150.txt:247
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Date Compression [Field 12, Option]
- Option member: Date Compression::None - resolved; allowed values: None, Day, Week, Month, Quarter, Year, Period
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = True
    - Unresolved incoming values: ItemAnalysisView."Date Compression"
  - Incoming path 2: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = False
    - Unresolved incoming values: ItemAnalysisView."Date Compression"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemAnalysisViewEntry.FIND
- Source: Codeunit7150.txt:266
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < ItemAnalysisView."Starting Date") = True
    - Unresolved incoming values: TempItemAnalysisViewEntry.FIND
  - Incoming path 2: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: TempItemAnalysisViewEntry.FIND
  - Incoming path 3: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True
    - Unresolved incoming values: TempItemAnalysisViewEntry.FIND
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemAnalysisViewSource.EntryType = ItemAnalysisViewSource.EntryType::"Direct Cost") AND            (ItemAnalysisViewSource.ItemChargeNo = '')
- Source: Codeunit7150.txt:267
- Table field references:
  - ItemAnalysisViewSource.EntryType: unresolved (record_variable_not_found)
  - ItemAnalysisViewSource.ItemChargeNo: unresolved (record_variable_not_found)
- Option member: EntryType::Direct Cost - unresolved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (TempItemAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: ItemAnalysisViewSource.EntryType, ItemAnalysisViewSource.ItemChargeNo
  - Incoming path 2: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True -> IF (TempItemAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: ItemAnalysisViewSource.EntryType, ItemAnalysisViewSource.ItemChargeNo
  - Incoming path 3: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True -> IF (TempItemAnalysisViewEntry.FIND) = True
    - Unresolved incoming values: ItemAnalysisViewSource.EntryType, ItemAnalysisViewSource.ItemChargeNo
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemAnalysisViewSource.EntryType = ItemAnalysisViewSource.EntryType::"Direct Cost") AND            (ItemAnalysisViewSource.ItemChargeNo = '')
- Source: Codeunit7150.txt:281
- Table field references:
  - ItemAnalysisViewSource.EntryType: unresolved (record_variable_not_found)
  - ItemAnalysisViewSource.ItemChargeNo: unresolved (record_variable_not_found)
- Option member: EntryType::Direct Cost - unresolved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (TempItemAnalysisViewEntry.FIND) = False
    - Unresolved incoming values: ItemAnalysisViewSource.EntryType, ItemAnalysisViewSource.ItemChargeNo
  - Incoming path 2: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True -> IF (TempItemAnalysisViewEntry.FIND) = False
    - Unresolved incoming values: ItemAnalysisViewSource.EntryType, ItemAnalysisViewSource.ItemChargeNo
  - Incoming path 3: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True -> IF (TempItemAnalysisViewEntry.FIND) = False
    - Unresolved incoming values: ItemAnalysisViewSource.EntryType, ItemAnalysisViewSource.ItemChargeNo
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfEntries >= 10000
- Source: Codeunit7150.txt:296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (TempItemAnalysisViewEntry.FIND) = True -> IF ((ItemAnalysisViewSource.EntryType = ItemAnalysisViewSource.EntryType::"Direct Cost") AND           …) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 2: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = True -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True -> IF (TempItemAnalysisViewEntry.FIND) = True -> IF ((ItemAnalysisViewSource.EntryType = ItemAnalysisViewSource.EntryType::"Direct Cost") AND           …) = True
    - Unresolved incoming values: NoOfEntries
  - Incoming path 3: IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (PostingDate < ItemAnalysisView."Starting Date") = False -> IF (ItemAnalysisView."Date Compression" <> ItemAnalysisView."Date Compression"::None) = True -> IF (TempItemAnalysisViewEntry.FIND) = True -> IF ((ItemAnalysisViewSource.EntryType = ItemAnalysisViewSource.EntryType::"Direct Cost") AND           …) = True
    - Unresolved incoming values: NoOfEntries
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateWindowCounter

IF condition: (WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)
- Source: Codeunit7150.txt:465
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WinTime2 := TIME (source line 464)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: WinTime1, EntryNo, WinLastEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinLastEntryNo <> 0
- Source: Codeunit7150.txt:466
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True
    - Unresolved incoming values: WinLastEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinTime2 <> WinTime1
- Source: Codeunit7150.txt:469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True
    - Unresolved incoming values: WinTime2, WinTime1
  - Incoming path 2: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = False
    - WinTime2 := TIME (source line 464)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: WinTime1
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WinTime2 <> WinTime0
- Source: Codeunit7150.txt:471
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True -> IF (WinTime2 <> WinTime1) = True
    - Unresolved incoming values: WinTime2, WinTime0
  - Incoming path 2: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = False -> IF (WinTime2 <> WinTime1) = True
    - Unresolved incoming values: WinTime2, WinTime0
  - Incoming path 3: IF ((WinTime2 > WinTime1 + 1000) OR (EntryNo = WinLastEntryNo)) = True -> IF (WinLastEntryNo <> 0) = True -> IF (WinTime2 <> WinTime1) = False
    - Unresolved incoming values: WinTime2, WinTime0
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItem

IF condition: ItemNo = Item."No."
- Source: Codeunit7302.txt:1060
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit7302.txt:1064
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItemUnitOfMeasure

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: Codeunit7302.txt:1045
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: Codeunit7302.txt:1048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7320.FindPostedWhseRcptLine

CASE condition: UndoType
- Source: Codeunit7320.txt:123
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit7320.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Purch. Rcpt. Line")
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Receipt Line")
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: CASE UndoType unmatched
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: COUNT > 1
- Source: Codeunit7320.txt:137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE UndoType IN (DATABASE::"Purch. Rcpt. Line") -> IF (FINDFIRST) = True
    - Unresolved incoming values: COUNT
  - Incoming path 2: CASE UndoType IN (DATABASE::"Return Receipt Line") -> IF (FINDFIRST) = True
    - Unresolved incoming values: COUNT
  - Incoming path 3: CASE UndoType unmatched -> IF (FINDFIRST) = True
    - Unresolved incoming values: COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.CopyCommentLines

IF condition: AssemblyCommentLine.FIND('-')
- Source: Codeunit900.txt:305
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.InsertHeaderItemEntryRelation

IF condition: ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)
- Source: Codeunit900.txt:845
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemEntryRelation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemEntryRelation.FIND('-')
- Source: Codeunit900.txt:846
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.InsertLineItemEntryRelation

IF condition: ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)
- Source: Codeunit900.txt:829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemEntryRelation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemEntryRelation.FIND('-')
- Source: Codeunit900.txt:830
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.PostItemConsumption

IF condition: IsCorrection
- Source: Codeunit900.txt:508
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsCorrection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.PostItemOutput

IF condition: IsCorrection
- Source: Codeunit900.txt:567
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsCorrection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.RestoreItemTracking

IF condition: FINDSET
- Source: Codeunit900.txt:1216
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsATOHeader
- Source: Codeunit900.txt:1227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: IsATOHeader
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: IsATOHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.SortPostedLines

IF condition: GLSetup.OptimGLEntLockForMultiuserEnv
- Source: Codeunit900.txt:330
- Table field references:
  - GLSetup.OptimGLEntLockForMultiuserEnv: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup.OptimGLEntLockForMultiuserEnv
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

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000831.txt:883
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyUnitOfMeasure

IF condition: ReservEntry2.FINDSET
- Source: Codeunit99000831.txt:475
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewQtyPerUnitOfMeasure <> ReservEntry2."Qty. per Unit of Measure"
- Source: Codeunit99000831.txt:476
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Qty. per Unit of Measure [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.FINDSET) = True
    - Unresolved incoming values: NewQtyPerUnitOfMeasure, ReservEntry2."Qty. per Unit of Measure"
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

### Codeunit 99000845.QuantityTracked

IF condition: ReservEntry2.FINDFIRST
- Source: Codeunit99000845.txt:2558
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDFIRST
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

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: Table4.txt:325
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: Table4.txt:329
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5814.IsValidDate

IF condition: InvtPeriod.FINDLAST
- Source: Table5814.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 99000850.ChkAssignOne

IF condition: Item.GET(ItemNo)
- Source: Table99000850.txt:238
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Reordering Policy" <> Item."Reordering Policy"::" "
- Source: Table99000850.txt:239
- Table field references:
  - Item -> Table 27 (Item).Reordering Policy [Field 5440, Option]
- Option member: Reordering Policy:: - unverified; allowed values: [, Fixed Reorder Qty., Maximum Qty., Order, Lot-for-Lot]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemNo)) = True
    - Unresolved incoming values: Item."Reordering Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CollectItemEntryRelation

IF condition: TempItemEntryRelation.FINDSET
- Source: Codeunit22.txt:3583
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RunWithCheck

IF condition: NOT PostItemJnlLine
- Source: Codeunit22.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalcLastAdjEntryAvgCost

IF condition: CalculateQuantity(Item) <> 0
- Source: Codeunit5804.txt:180
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasOpenEntries(Item)
- Source: Codeunit5804.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalculateQuantity(Item) <> 0) = True
    - Unresolved incoming values: Item
  - Incoming path 2: IF (CalculateQuantity(Item) <> 0) = False
    - Unresolved incoming values: Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('+')
- Source: Codeunit5804.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = True
  - Incoming path 2: IF (CalculateQuantity(Item) <> 0) = False -> IF (NOT HasOpenEntries(Item)) = True
  - Incoming path 3: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ComputeThisEntry
- Source: Codeunit5804.txt:190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = True -> IF (FIND('+')) = True
    - Unresolved incoming values: ComputeThisEntry
  - Incoming path 2: IF (CalculateQuantity(Item) <> 0) = False -> IF (NOT HasOpenEntries(Item)) = True -> IF (FIND('+')) = True
    - Unresolved incoming values: ComputeThisEntry
  - Incoming path 3: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = False -> IF (FIND('+')) = True
    - Unresolved incoming values: ComputeThisEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsSubOptimal OR (IsSubOptimal AND (AverageCost = 0))
- Source: Codeunit5804.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = True -> IF (FIND('+')) = True -> IF (ComputeThisEntry) = True
    - IsSubOptimal := ItemLedgEntry.Correction OR                 ((Item."Costing Method" = Item."Costing Method"::Average) AND NOT "Valued By Average Cost") (source line 192)
      - Upstream Item."Costing Method" has no tracked assignment on this path
    - Unresolved incoming values: AverageCost
  - Incoming path 2: IF (CalculateQuantity(Item) <> 0) = False -> IF (NOT HasOpenEntries(Item)) = True -> IF (FIND('+')) = True -> IF (ComputeThisEntry) = True
    - IsSubOptimal := ItemLedgEntry.Correction OR                 ((Item."Costing Method" = Item."Costing Method"::Average) AND NOT "Valued By Average Cost") (source line 192)
      - Upstream Item."Costing Method" has no tracked assignment on this path
    - Unresolved incoming values: AverageCost
  - Incoming path 3: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = False -> IF (FIND('+')) = True -> IF (ComputeThisEntry) = True
    - IsSubOptimal := ItemLedgEntry.Correction OR                 ((Item."Costing Method" = Item."Costing Method"::Average) AND NOT "Valued By Average Cost") (source line 192)
      - Upstream Item."Costing Method" has no tracked assignment on this path
    - Unresolved incoming values: AverageCost
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AverageCost <> 0) AND NOT IsSubOptimal
- Source: Codeunit5804.txt:209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = True -> IF (FIND('+')) = True -> IF (ComputeThisEntry) = True -> IF (NOT IsSubOptimal OR (IsSubOptimal AND (AverageCost = 0))) = True
    - Unresolved incoming values: AverageCost, IsSubOptimal
  - Incoming path 2: IF (CalculateQuantity(Item) <> 0) = False -> IF (NOT HasOpenEntries(Item)) = True -> IF (FIND('+')) = True -> IF (ComputeThisEntry) = True -> IF (NOT IsSubOptimal OR (IsSubOptimal AND (AverageCost = 0))) = True
    - Unresolved incoming values: AverageCost, IsSubOptimal
  - Incoming path 3: IF (CalculateQuantity(Item) <> 0) = True -> IF (NOT HasOpenEntries(Item)) = False -> IF (FIND('+')) = True -> IF (ComputeThisEntry) = True -> IF (NOT IsSubOptimal OR (IsSubOptimal AND (AverageCost = 0))) = True
    - Unresolved incoming values: AverageCost, IsSubOptimal
  - 5 additional incoming paths omitted.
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

### Codeunit 5804.FindUpdateUnitCostSKU

IF condition: InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item
- Source: Codeunit5804.txt:368
- Table field references:
  - InvtSetup -> Table 313 (Inventory Setup).Average Cost Calc. Type [Field 5804, Option]
- Option member: Average Cost Calc. Type::Item - resolved; allowed values: [, Item, Item & Location & Variant]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtSetup."Average Cost Calc. Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterSKU
- Source: Codeunit5804.txt:369
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item) = True
    - Unresolved incoming values: FilterSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5804.txt:376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item) = True -> IF (FilterSKU) = True
  - Incoming path 2: IF (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item) = True -> IF (FilterSKU) = False
  - Incoming path 3: IF (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5817.GetBinTypeFilter

IF condition: FIND('-')
- Source: Codeunit5817.txt:461
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Filter <> ''
- Source: Codeunit5817.txt:465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: Filter
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.GetRndgSetup

IF condition: RndgSetupRead
- Source: Codeunit5836.txt:541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RndgSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Codeunit5836.txt:546
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RndgSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (RndgSetupRead) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.CalcAvgCost

IF condition: CostElementBuf."Remaining Quantity" > 0
- Source: Codeunit5895.txt:1176
- Table field references:
  - CostElementBuf -> Table 5820 (Cost Element Buffer).Remaining Quantity [Field 10, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostElementBuf."Remaining Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.CalcOutbndDocOldCost

IF condition: NOT "Expected Cost"
- Source: Codeunit5895.txt:839
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5895.txt:840
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Invoiced Quantity" <> 0
- Source: Codeunit5895.txt:846
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Expected Cost") = True -> CASE TRUE IN (("Entry Type" <= "Entry Type"::Revaluation) OR NOT ExactCostReversing)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostElementBuf.MODIFY
- Source: Codeunit5895.txt:848
- Table field references:
  - CostElementBuf.MODIFY: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Expected Cost") = True -> CASE TRUE IN (("Entry Type" <= "Entry Type"::Revaluation) OR NOT ExactCostReversing) -> IF ("Invoiced Quantity" <> 0) = True
    - Unresolved incoming values: CostElementBuf.MODIFY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.CopyAvgCostAdjmtToAvgCostAdjmt

IF condition: FromAvgCostAdjmtEntryPoint.FINDSET
- Source: Codeunit5895.txt:1936
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromAvgCostAdjmtEntryPoint.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.FetchOpenItemEntriesToExclude

IF condition: TempItemLedgEntryInChain.FINDSET
- Source: Codeunit5895.txt:2161
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntryInChain.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.ForwardAvgCostToInbndEntries

IF condition: LevelExceeded
- Source: Codeunit5895.txt:1390
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LevelExceeded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InboundTransferEntryToAdjust

IF condition: (ItemLedgEntry."Entry Type" <> ItemLedgEntry."Entry Type"::Transfer) OR NOT ItemLedgEntry.Positive OR          ItemLedgEntry."Completely Invoiced"
- Source: Codeunit5895.txt:2081
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
  - ItemLedgEntry.Positive OR: unresolved (field_not_found)
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Completely Invoiced [Field 5800, Boolean]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry."Entry Type", ItemLedgEntry.Positive OR, ItemLedgEntry."Completely Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InsertEntryPointToUpdate

IF condition: INSERT
- Source: Codeunit5895.txt:2219
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.OutboundSalesEntryToAdjust

IF condition: NOT ItemLedgEntry.IsOutbndSale
- Source: Codeunit5895.txt:2056
- Table field references:
  - ItemLedgEntry.IsOutbndSale: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.IsOutbndSale
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5895.txt:2066
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemLedgEntry.IsOutbndSale) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (NOT ItemLedgEntry.IsOutbndSale) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.RoundAmt

IF condition: Amt = 0
- Source: Codeunit5895.txt:1735
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateAdjmtBuf

IF condition: NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)
- Source: Codeunit5895.txt:1558
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewAdjustedCost, NewAdjustedCostACY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OrigValueEntry."Valued By Average Cost"
- Source: Codeunit5895.txt:1564
- Table field references:
  - OrigValueEntry -> Table 5802 (Value Entry).Valued By Average Cost [Field 100, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True
    - Unresolved incoming values: OrigValueEntry."Valued By Average Cost"
  - Incoming path 2: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = False
    - Unresolved incoming values: OrigValueEntry."Valued By Average Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvgCostRndgBuf."No. of Hits" > 42
- Source: Codeunit5895.txt:1568
- Table field references:
  - AvgCostRndgBuf -> Table 5810 (Rounding Residual Buffer).No. of Hits [Field 5, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True
    - Unresolved incoming values: AvgCostRndgBuf."No. of Hits"
  - Incoming path 2: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = False -> IF (OrigValueEntry."Valued By Average Cost") = True
    - Unresolved incoming values: AvgCostRndgBuf."No. of Hits"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entry Type"::"Direct Cost")
- Source: Codeunit5895.txt:1576
- Table field references:
  - OrigValueEntry -> Table 5802 (Value Entry).Expected Cost [Field 98, Boolean]
  - OrigValueEntry -> Table 5802 (Value Entry).Entry Type [Field 105, Option]
- Option member: Entry Type::Direct Cost - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = True
    - Unresolved incoming values: OrigValueEntry."Expected Cost", OrigValueEntry."Entry Type"
  - Incoming path 2: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = False -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = True
    - Unresolved incoming values: OrigValueEntry."Expected Cost", OrigValueEntry."Entry Type"
  - Incoming path 3: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = False
    - Unresolved incoming values: OrigValueEntry."Expected Cost", OrigValueEntry."Entry Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost(NewAdjustedCost,NewAdjustedCostACY)
- Source: Codeunit5895.txt:1580
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = True -> IF (NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entr…) = True
    - Unresolved incoming values: NewAdjustedCost, NewAdjustedCostACY
  - Incoming path 2: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = False -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = True -> IF (NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entr…) = True
    - Unresolved incoming values: NewAdjustedCost, NewAdjustedCostACY
  - Incoming path 3: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = False -> IF (NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entr…) = True
    - Unresolved incoming values: NewAdjustedCost, NewAdjustedCostACY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OrigValueEntry."Item Ledger Entry Quantity" >= 0
- Source: Codeunit5895.txt:1584
- Table field references:
  - OrigValueEntry -> Table 5802 (Value Entry).Item Ledger Entry Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = True -> IF (NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entr…) = True -> IF (HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True
    - Unresolved incoming values: OrigValueEntry."Item Ledger Entry Quantity"
  - Incoming path 2: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = False -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = True -> IF (NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entr…) = True -> IF (HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True
    - Unresolved incoming values: OrigValueEntry."Item Ledger Entry Quantity"
  - Incoming path 3: IF (NOT HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True -> IF (OrigValueEntry."Valued By Average Cost") = True -> IF (AvgCostRndgBuf."No. of Hits" > 42) = False -> IF (NOT OrigValueEntry."Expected Cost" AND          (OrigValueEntry."Entry Type" = OrigValueEntry."Entr…) = True -> IF (HasNewCost(NewAdjustedCost,NewAdjustedCostACY)) = True
    - Unresolved incoming values: OrigValueEntry."Item Ledger Entry Quantity"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateAppliedEntryToAdjustBuf

IF condition: AppliedEntryToAdjust
- Source: Codeunit5895.txt:1773
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppliedEntryToAdjust
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AppliedEntryToAdjustBuf.GET(ItemLedgEntryNo)
- Source: Codeunit5895.txt:1774
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AppliedEntryToAdjust) = True
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcActualCapacityCosts

IF condition: FIND('-')
- Source: Codeunit5896.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: Codeunit5896.txt:288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: Subcontracting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcActualMaterialCosts

IF condition: InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production
- Source: Codeunit5896.txt:242
- Table field references:
  - InvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5896.txt:244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit5896.txt:251
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False -> IF (FIND('-')) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcActualOutputCosts

IF condition: FIND('-')
- Source: Codeunit5896.txt:205
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcExactCostReversingQty

IF condition: FINDSET
- Source: Codeunit5896.txt:391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutbndItemLedgEntry."Applies-to Entry" <> 0
- Source: Codeunit5896.txt:394
- Table field references:
  - OutbndItemLedgEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: OutbndItemLedgEntry."Applies-to Entry"
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: OutbndItemLedgEntry."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcStandardCost

IF condition: NOT InvtAdjmtEntryOrder.FIND OR NOT InvtAdjmtEntryOrder."Completely Invoiced"
- Source: Codeunit5896.txt:189
- Table field references:
  - InvtAdjmtEntryOrder.FIND OR NOT InvtAdjmtEntryOrder: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtAdjmtEntryOrder.FIND OR NOT NAVFIELDREF0
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.OutputItemLedgEntryExist

IF condition: SourceInvtAdjmtEntryOrder."Order Type" = SourceInvtAdjmtEntryOrder."Order Type"::Production
- Source: Codeunit5896.txt:371
- Table field references:
  - SourceInvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceInvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.UpdateOutputAdjmtBuf

IF condition: HasNewCost("Indirect Cost","Indirect Cost (ACY)")
- Source: Codeunit5896.txt:153
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" <> Item."Costing Method"::Standard
- Source: Codeunit5896.txt:157
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = False
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")
- Source: Codeunit5896.txt:160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True
  - Incoming path 2: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = False -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True
  - Incoming path 3: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")
- Source: Codeunit5896.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True
  - Incoming path 2: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = False -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True
  - Incoming path 3: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = False -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")
- Source: Codeunit5896.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True
  - Incoming path 2: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = False -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True
  - Incoming path 3: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = False -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Single-Level Mfg. Ovhd Cost","Single-Lvl Mfg. Ovhd Cost(ACY)")
- Source: Codeunit5896.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")) = True
  - Incoming path 2: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = False -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")) = True
  - Incoming path 3: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = False -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasNewCost("Single-Level Subcontrd. Cost","Single-Lvl Subcontrd Cost(ACY)")
- Source: Codeunit5896.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")) = True -> IF (HasNewCost("Single-Level Mfg. Ovhd Cost","Single-Lvl Mfg. Ovhd Cost(ACY)")) = True
  - Incoming path 2: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = False -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = True -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")) = True -> IF (HasNewCost("Single-Level Mfg. Ovhd Cost","Single-Lvl Mfg. Ovhd Cost(ACY)")) = True
  - Incoming path 3: IF (HasNewCost("Indirect Cost","Indirect Cost (ACY)")) = True -> IF (Item."Costing Method" <> Item."Costing Method"::Standard) = False -> IF (HasNewCost("Single-Level Material Cost","Single-Lvl Material Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Capacity Cost","Single-Lvl Capacity Cost (ACY)")) = True -> IF (HasNewCost("Single-Level Cap. Ovhd Cost","Single-Lvl Cap. Ovhd Cost(ACY)")) = True -> IF (HasNewCost("Single-Level Mfg. Ovhd Cost","Single-Lvl Mfg. Ovhd Cost(ACY)")) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.CalculatePeriodStart

IF condition: PostingDate = CLOSINGDATE(PostingDate)
- Source: Codeunit7150.txt:343
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DateCompression
- Source: Codeunit7150.txt:346
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate <> PrevPostingDate
- Source: Codeunit7150.txt:357
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = CLOSINGDATE(PostingDate)) = False -> CASE DateCompression IN (ItemAnalysisView."Date Compression"::Period)
    - Unresolved incoming values: PostingDate, PrevPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.FINDLAST
- Source: Codeunit7150.txt:360
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = CLOSINGDATE(PostingDate)) = False -> CASE DateCompression IN (ItemAnalysisView."Date Compression"::Period) -> IF (PostingDate <> PrevPostingDate) = True
    - Unresolved incoming values: AccountingPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit900.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.PostCorrectionItemJnLine

IF condition: TempItemLedgEntry2.FINDSET
- Source: Codeunit900.txt:602
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::"Assembly Consumption"
- Source: Codeunit900.txt:608
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemLedgEntry2.FINDSET) = True
    - Unresolved incoming values: ItemJnlLine."Entry Type"
  - Incoming path 2: IF (TempItemLedgEntry2.FINDSET) = False
    - Unresolved incoming values: ItemJnlLine."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Order Type" = ItemJnlLine."Order Type"::Assembly) AND                ATOLink.GET(ATOLink."Assembly Document Type"::Order,ItemJnlLine."Order No.")
- Source: Codeunit900.txt:617
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Order Type [Field 90, Option]
  - ATOLink -> Table 904 (Assemble-to-Order Link).Assembly Document Type [Field 1, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
- Option member: Order Type::Assembly - unverified; allowed values: [, Production, Transfer, Service, Assembly]
- Option member: Assembly Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemLedgEntry2.FINDSET) = True -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::"Assembly Consumption") = False
    - Unresolved incoming values: ItemJnlLine."Order Type", ATOLink."Assembly Document Type", ItemJnlLine."Order No."
  - Incoming path 2: IF (TempItemLedgEntry2.FINDSET) = False -> IF (ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::"Assembly Consumption") = False
    - Unresolved incoming values: ItemJnlLine."Order Type", ATOLink."Assembly Document Type", ItemJnlLine."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 900.PostWhseJnlLine

IF condition: NOT Location."Bin Mandatory"
- Source: Codeunit900.txt:674
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: Codeunit900.txt:678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True
    - WhseSNRequired := FALSE (source line 677)
    - WhseLNRequired := FALSE (source line 677)
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False
    - WhseSNRequired := FALSE (source line 677)
    - WhseLNRequired := FALSE (source line 677)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlPostLine.CollectTrackingSpecification(TempTrackingSpecification)
- Source: Codeunit900.txt:679
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - Unresolved incoming values: TempTrackingSpecification
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (WhseSNRequired OR WhseLNRequired) = True
    - Unresolved incoming values: TempTrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit900.txt:680
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempTrackingSpecification)) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempTrackingSpecification)) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FINDSET
- Source: Codeunit900.txt:698
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempTrackingSpecification)) = True -> IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TempWhseJnlLine2.FINDSET
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempTrackingSpecification)) = True -> IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TempWhseJnlLine2.FINDSET
  - Incoming path 3: IF (NOT Location."Bin Mandatory") = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempTrackingSpecification)) = True -> IF (TempTrackingSpecification.FINDSET) = False
    - Unresolved incoming values: TempWhseJnlLine2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 925.TransferAsmHeaderToItemJnlLine

IF condition: TransferQty = 0
- Source: Codeunit925.txt:344
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindReservEntry(AssemblyHeader,OldReservEntry)
- Source: Codeunit925.txt:346
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True
    - Unresolved incoming values: AssemblyHeader, OldReservEntry
  - Incoming path 2: IF (TransferQty = 0) = False
    - Unresolved incoming values: AssemblyHeader, OldReservEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.InitRecordSet(OldReservEntry)
- Source: Codeunit925.txt:355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) = True
    - Unresolved incoming values: OldReservEntry
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) = True
    - Unresolved incoming values: OldReservEntry
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) = False
    - Unresolved incoming values: OldReservEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckApplToItemEntry AND              (OldReservEntry."Reservation Status" = OldReservEntry."Reservation Status"::Reservation)
- Source: Codeunit925.txt:360
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) = True -> IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) = True
    - Unresolved incoming values: CheckApplToItemEntry, OldReservEntry."Reservation Status"
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) = True -> IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) = True
    - Unresolved incoming values: CheckApplToItemEntry, OldReservEntry."Reservation Status"
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyHeader,OldReservEntry)) = False -> IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) = True
    - Unresolved incoming values: CheckApplToItemEntry, OldReservEntry."Reservation Status"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 925.VerifyQuantity

IF condition: Blocked
- Source: Codeunit925.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" <> OldAssemblyHeader."Qty. per Unit of Measure"
- Source: Codeunit925.txt:258
- Table field references:
  - OldAssemblyHeader -> Table 900 (Assembly Header).Qty. per Unit of Measure [Field 81, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True
    - Unresolved incoming values: OldAssemblyHeader."Qty. per Unit of Measure"
  - Incoming path 2: IF (Blocked) = False
    - Unresolved incoming values: OldAssemblyHeader."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 926.TransferAsmLineToItemJnlLine

IF condition: TransferQty = 0
- Source: Codeunit926.txt:375
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindReservEntry(AssemblyLine,OldReservEntry)
- Source: Codeunit926.txt:377
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True
    - Unresolved incoming values: AssemblyLine, OldReservEntry
  - Incoming path 2: IF (TransferQty = 0) = False
    - Unresolved incoming values: AssemblyLine, OldReservEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.InitRecordSet(OldReservEntry)
- Source: Codeunit926.txt:386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) = True
    - Unresolved incoming values: OldReservEntry
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) = True
    - Unresolved incoming values: OldReservEntry
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) = False
    - Unresolved incoming values: OldReservEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckApplFromItemEntry
- Source: Codeunit926.txt:392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) = True -> IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) = True
    - Unresolved incoming values: CheckApplFromItemEntry
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) = True -> IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) = True
    - Unresolved incoming values: CheckApplFromItemEntry
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (NOT FindReservEntry(AssemblyLine,OldReservEntry)) = False -> IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) = True
    - Unresolved incoming values: CheckApplFromItemEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 926.VerifyQuantity

IF condition: Blocked
- Source: Codeunit926.txt:276
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." = OldAssemblyLine."Line No."
- Source: Codeunit926.txt:282
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Line No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True
  - Incoming path 2: IF (Blocked) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)"
- Source: Codeunit926.txt:283
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Remaining Quantity (Base) [Field 43, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True
    - Unresolved incoming values: OldAssemblyLine."Remaining Quantity (Base)"
  - Incoming path 2: IF (Blocked) = False -> IF ("Line No." = OldAssemblyLine."Line No.") = True
    - Unresolved incoming values: OldAssemblyLine."Remaining Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." = 0
- Source: Codeunit926.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = True
  - Incoming path 2: IF (Blocked) = False -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = True
  - Incoming path 3: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AssemblyLine.GET("Document Type","Document No.","Line No.")
- Source: Codeunit926.txt:286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - Incoming path 2: IF (Blocked) = False -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = True -> IF ("Line No." = 0) = True
  - Incoming path 3: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = False -> IF ("Line No." = 0) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" <> OldAssemblyLine."Qty. per Unit of Measure"
- Source: Codeunit926.txt:290
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Qty. per Unit of Measure [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT AssemblyLine.GET("Document Type","Document No.","Line No.")) = True
    - Unresolved incoming values: OldAssemblyLine."Qty. per Unit of Measure"
  - Incoming path 2: IF (Blocked) = False -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = True -> IF ("Line No." = 0) = True -> IF (NOT AssemblyLine.GET("Document Type","Document No.","Line No.")) = True
    - Unresolved incoming values: OldAssemblyLine."Qty. per Unit of Measure"
  - Incoming path 3: IF (Blocked) = True -> IF ("Line No." = OldAssemblyLine."Line No.") = True -> IF ("Remaining Quantity (Base)" = OldAssemblyLine."Remaining Quantity (Base)") = False -> IF ("Line No." = 0) = True -> IF (NOT AssemblyLine.GET("Document Type","Document No.","Line No.")) = True
    - Unresolved incoming values: OldAssemblyLine."Qty. per Unit of Measure"
  - 15 additional incoming paths omitted.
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

### Table 32.SetAvgTransCompletelyInvoiced

IF condition: "Entry Type" <> "Entry Type"::Transfer
- Source: Table32.txt:307
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Completely Invoiced"
- Source: Table32.txt:313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Transfer) = True
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Transfer) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InbndItemLedgEntry."Completely Invoiced"
- Source: Table32.txt:317
- Table field references:
  - InbndItemLedgEntry -> Table 32 (Item Ledger Entry).Completely Invoiced [Field 5800, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Transfer) = True -> IF (NOT "Completely Invoiced") = True
    - Unresolved incoming values: InbndItemLedgEntry."Completely Invoiced"
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Transfer) = False -> IF (NOT "Completely Invoiced") = True
    - Unresolved incoming values: InbndItemLedgEntry."Completely Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompletelyInvoiced
- Source: Table32.txt:321
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Transfer) = True -> IF (NOT "Completely Invoiced") = True -> IF (NOT InbndItemLedgEntry."Completely Invoiced") = True
    - CompletelyInvoiced := FALSE (source line 318)
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Transfer) = False -> IF (NOT "Completely Invoiced") = True -> IF (NOT InbndItemLedgEntry."Completely Invoiced") = True
    - CompletelyInvoiced := FALSE (source line 318)
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Transfer) = True -> IF (NOT "Completely Invoiced") = True -> IF (NOT InbndItemLedgEntry."Completely Invoiced") = False
    - CompletelyInvoiced := TRUE (source line 314)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 32.SetCompletelyInvoiced

IF condition: NOT "Completely Invoiced"
- Source: Table32.txt:331
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5802.CalcItemLedgEntryCost

IF condition: FIND('-')
- Source: Table5802.txt:321
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5804.GetValuationPeriod

IF condition: FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" "
- Source: Table5804.txt:162
- Table field references:
  - FiscalYearAccPeriod -> Table 50 (Accounting Period).Average Cost Period [Field 5805, Option]
- Option member: Average Cost Period:: - unverified; allowed values: [, Day, Week, Month, Quarter, Year, Accounting Period]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FiscalYearAccPeriod."Average Cost Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalendarPeriod."Period Start" = 0D
- Source: Table5804.txt:165
- Table field references:
  - CalendarPeriod.Period Start: unresolved (table_metadata_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True
    - Unresolved incoming values: CalendarPeriod."Period Start"
  - Incoming path 2: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = False
    - Unresolved incoming values: CalendarPeriod."Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)
- Source: Table5804.txt:170
- Table field references:
  - FiscalYearAccPeriod -> Table 50 (Accounting Period).Average Cost Period [Field 5805, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = True
    - Unresolved incoming values: CalendarPeriod, FiscalYearAccPeriod."Average Cost Period"
  - Incoming path 2: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = False -> IF (CalendarPeriod."Period Start" = 0D) = True
    - Unresolved incoming values: CalendarPeriod, FiscalYearAccPeriod."Average Cost Period"
  - Incoming path 3: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = False
    - Unresolved incoming values: CalendarPeriod, FiscalYearAccPeriod."Average Cost Period"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::Day,           FiscalYearAccPeriod."Average Cost Period"::"Accounting Period"]
- Source: Table5804.txt:173
- Table field references:
  - FiscalYearAccPeriod -> Table 50 (Accounting Period).Average Cost Period [Field 5805, Option]
- Option member: Average Cost Period::Day - resolved; allowed values: [, Day, Week, Month, Quarter, Year, Accounting Period]
- Option member: Average Cost Period::Accounting Period - unverified; allowed values: [, Day, Week, Month, Quarter, Year, Accounting Period]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = True -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Average Cost Period"
  - Incoming path 2: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = False -> IF (CalendarPeriod."Period Start" = 0D) = True -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Average Cost Period"
  - Incoming path 3: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = False -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Average Cost Period"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FiscalYearAccPeriod."Starting Date" IN [CalendarPeriod."Period Start"..CalendarPeriod."Period End"]
- Source: Table5804.txt:180
- Table field references:
  - FiscalYearAccPeriod -> Table 50 (Accounting Period).Starting Date [Field 1, Date]
  - CalendarPeriod.Period Start: unresolved (table_metadata_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = True -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True -> IF (FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::D…) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Starting Date", CalendarPeriod."Period Start"
  - Incoming path 2: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = False -> IF (CalendarPeriod."Period Start" = 0D) = True -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True -> IF (FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::D…) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Starting Date", CalendarPeriod."Period Start"
  - Incoming path 3: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = False -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True -> IF (FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::D…) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Starting Date", CalendarPeriod."Period Start"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Valuation Date" < FiscalYearAccPeriod."Starting Date"
- Source: Table5804.txt:181
- Table field references:
  - FiscalYearAccPeriod -> Table 50 (Accounting Period).Starting Date [Field 1, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = True -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True -> IF (FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::D…) = True -> IF (FiscalYearAccPeriod."Starting Date" IN [CalendarPeriod."Period Start"..CalendarPeriod."Period End"]) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Starting Date"
  - Incoming path 2: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = False -> IF (CalendarPeriod."Period Start" = 0D) = True -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True -> IF (FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::D…) = True -> IF (FiscalYearAccPeriod."Starting Date" IN [CalendarPeriod."Period Start"..CalendarPeriod."Period End"]) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Starting Date"
  - Incoming path 3: IF (FiscalYearAccPeriod."Average Cost Period" = FiscalYearAccPeriod."Average Cost Period"::" ") = True -> IF (CalendarPeriod."Period Start" = 0D) = False -> IF (NOT PeriodMgt.FindDate('',CalendarPeriod,FiscalYearAccPeriod."Average Cost Period" - 1)) = True -> IF (FiscalYearAccPeriod."Average Cost Period" IN          [FiscalYearAccPeriod."Average Cost Period"::D…) = True -> IF (FiscalYearAccPeriod."Starting Date" IN [CalendarPeriod."Period Start"..CalendarPeriod."Period End"]) = True
    - Unresolved incoming values: FiscalYearAccPeriod."Starting Date"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5804.PrevValuationAdjusted

IF condition: ValueEntry."Valuation Date" = 0D
- Source: Table5804.txt:92
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Valuation Date [Field 104, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry."Valuation Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5804.UpdateValuationDate

IF condition: ValuationExists(ValueEntry)
- Source: Table5804.txt:108
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Cost Is Adjusted"
- Source: Table5804.txt:109
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ValuationExists(ValueEntry)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5804.ValuationExists

IF condition: Item."Costing Method" = Item."Costing Method"::Average
- Source: Table5804.txt:69
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Average - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Average) AND          IsAvgCostCalcTypeItem("Valuation Date")
- Source: Table5804.txt:74
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Average - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Average) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Average) = False
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.CalcCurrencyFactor

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Table5896.txt:196
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Order Type" = "Order Type"::Production
- Source: Table5896.txt:200
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Additional Reporting Currency" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutputItemLedgEntry.FINDLAST
- Source: Table5896.txt:203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Additional Reporting Currency" <> '') = True -> IF ("Order Type" = "Order Type"::Production) = True
    - Unresolved incoming values: OutputItemLedgEntry.FINDLAST
  - Incoming path 2: IF (GLSetup."Additional Reporting Currency" <> '') = True -> IF ("Order Type" = "Order Type"::Production) = False
    - Unresolved incoming values: OutputItemLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.CalcDiff

IF condition: NOT OnlyCostShares
- Source: Table5896.txt:272
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyCostShares
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OnlyCostShares
- Source: Table5896.txt:282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyCostShares) = True
    - Unresolved incoming values: OnlyCostShares
  - Incoming path 2: IF (NOT OnlyCostShares) = False
    - Unresolved incoming values: OnlyCostShares
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.GetRoundingPrecision

IF condition: NOT GLSetupRead
- Source: Table5896.txt:339
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Table5896.txt:343
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (NOT GLSetupRead) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.GetUnitAmtRoundingPrecision

IF condition: NOT GLSetupRead
- Source: Table5896.txt:355
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Table5896.txt:359
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (NOT GLSetupRead) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 98.OptimGLEntLockForMultiuserEnv

IF condition: "Use Legacy G/L Entry Locking"
- Source: Table98.txt:548
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InventorySetup.GET
- Source: Table98.txt:551
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Use Legacy G/L Entry Locking") = True
    - Unresolved incoming values: InventorySetup.GET
  - Incoming path 2: IF ("Use Legacy G/L Entry Locking") = False
    - Unresolved incoming values: InventorySetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InventorySetup."Automatic Cost Posting"
- Source: Table98.txt:552
- Table field references:
  - InventorySetup -> Table 313 (Inventory Setup).Automatic Cost Posting [Field 2, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Use Legacy G/L Entry Locking") = True -> IF (InventorySetup.GET) = True
    - Unresolved incoming values: InventorySetup."Automatic Cost Posting"
  - Incoming path 2: IF ("Use Legacy G/L Entry Locking") = False -> IF (InventorySetup.GET) = True
    - Unresolved incoming values: InventorySetup."Automatic Cost Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 99000850.AssignOne

IF condition: FIND
- Source: Table99000850.txt:221
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateDate > "Latest Date"
- Source: Table99000850.txt:223
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND) = True
    - Unresolved incoming values: UpdateDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 336 — Tracking Specification | DELETE | 4 | 0 |
| Table 337 — Reservation Entry | DELETE | 19 | 0 |
| Table 339 — Item Application Entry | DELETE | 1 | 0 |
| Table 5940 — Service Item | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 7154 — Item Analysis View Entry | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 910 — Posted Assembly Header | DELETE | 1 | 0 |
| Table 952 — Time Sheet Detail | DELETE | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETE | 3 | 0 |
| Table 263 — Intrastat Jnl. Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 3 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 338 — Entry Summary | DELETEALL | 1 | 0 |
| Table 365 — Analysis View Entry | DELETEALL | 1 | 0 |
| Table 366 — Analysis View Budget Entry | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 2 | 0 |
| Table 5802 — Value Entry | DELETEALL | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 5815 — Inventory Period Entry | DELETEALL | 1 | 0 |
| Table 5820 — Cost Element Buffer | DELETEALL | 4 | 0 |
| Table 5906 — Service Comment Line | DELETEALL | 1 | 0 |
| Table 5941 — Service Item Component | DELETEALL | 1 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6509 — Whse. Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | DELETEALL | 1 | 0 |
| Table 7324 — Whse. Put-away Request | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 1 | 0 |
| Table 901 — Assembly Line | DELETEALL | 1 | 0 |
| Table 906 — Assembly Comment Line | DELETEALL | 2 | 0 |
| Table 951 — Time Sheet Line | DELETEALL | 1 | 0 |
| Table 952 — Time Sheet Detail | DELETEALL | 1 | 0 |
| Table 953 — Time Sheet Comment Line | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 7 | 0 |
| Table 1003 — Job Planning Line | INSERT | 1 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 1 | 0 |
| Table 203 — Res. Ledger Entry | INSERT | 1 | 0 |
| Table 240 — Resource Register | INSERT | 1 | 0 |
| Table 27 — Item | INSERT | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 2 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 18 | 0 |
| Table 338 — Entry Summary | INSERT | 2 | 0 |
| Table 339 — Item Application Entry | INSERT | 1 | 0 |
| Table 37 — Sales Line | INSERT | 2 | 0 |
| Table 46 — Item Register | INSERT | 1 | 0 |
| Table 50035 — Ownership Ledger Entry | INSERT | 1 | 1 |
| Table 5748 — Inventory Comment Line | INSERT | 1 | 1 |
| Table 5802 — Value Entry | INSERT | 6 | 0 |
| Table 5811 — Post Value Entry to G/L | INSERT | 1 | 0 |
| Table 5820 — Cost Element Buffer | INSERT | 2 | 0 |
| Table 5832 — Capacity Ledger Entry | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 7154 — Item Analysis View Entry | INSERT | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | INSERT | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | INSERT | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 4 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 2 | 0 |
| Table 910 — Posted Assembly Header | INSERT | 1 | 0 |
| Table 911 — Posted Assembly Line | INSERT | 1 | 0 |
| Table 951 — Time Sheet Line | INSERT | 2 | 0 |
| Table 952 — Time Sheet Detail | INSERT | 2 | 0 |
| Table 954 — Time Sheet Header Archive | INSERT | 1 | 0 |
| Table 955 — Time Sheet Line Archive | INSERT | 1 | 0 |
| Table 956 — Time Sheet Detail Archive | INSERT | 1 | 0 |
| Table 957 — Time Sheet Cmt. Line Archive | INSERT | 1 | 0 |
| Table 99000849 — Action Message Entry | INSERT | 3 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 169 — Job Ledger Entry | MODIFY | 1 | 0 |
| Table 240 — Resource Register | MODIFY | 1 | 0 |
| Table 27 — Item | MODIFY | 3 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 32 — Item Ledger Entry | MODIFY | 11 | 0 |
| Table 337 — Reservation Entry | MODIFY | 37 | 0 |
| Table 338 — Entry Summary | MODIFY | 1 | 0 |
| Table 339 — Item Application Entry | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 363 — Analysis View | MODIFY | 2 | 0 |
| Table 37 — Sales Line | MODIFY | 7 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 46 — Item Register | MODIFY | 1 | 0 |
| Table 5407 — Prod. Order Component | MODIFY | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | MODIFY | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | MODIFY | 2 | 0 |
| Table 5802 — Value Entry | MODIFY | 5 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 5820 — Cost Element Buffer | MODIFY | 2 | 0 |
| Table 5832 — Capacity Ledger Entry | MODIFY | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | MODIFY | 2 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 7152 — Item Analysis View | MODIFY | 2 | 0 |
| Table 7154 — Item Analysis View Entry | MODIFY | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | MODIFY | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | MODIFY | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | MODIFY | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 7 | 0 |
| Table 910 — Posted Assembly Header | MODIFY | 1 | 0 |
| Table 951 — Time Sheet Line | MODIFY | 1 | 0 |
| Table 952 — Time Sheet Detail | MODIFY | 2 | 0 |
| Table 99000849 — Action Message Entry | MODIFY | 2 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 2 | 1 |
| Table 50049 — Handheld Login | MODIFYALL | 1 | 1 |
| Table 5410 — Prod. Order Capacity Need | MODIFYALL | 1 | 0 |
| Table 5802 — Value Entry | MODIFYALL | 3 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | MODIFYALL | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 41 | 0 |
| Table 1020 — Job Usage Link | READ | 8 | 0 |
| Table 110 — Sales Shipment Header | READ | 5 | 0 |
| Table 111 — Sales Shipment Line | READ | 14 | 0 |
| Table 113 — Sales Invoice Line | READ | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 0 |
| Table 14 — Location | READ | 27 | 0 |
| Table 15 — G/L Account | READ | 4 | 0 |
| Table 156 — Resource | READ | 17 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 169 — Job Ledger Entry | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 3 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 203 — Res. Ledger Entry | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 240 — Resource Register | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 7 | 0 |
| Table 246 — Requisition Line | READ | 37 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 3 | 0 |
| Table 252 — General Posting Setup | READ | 3 | 0 |
| Table 262 — Intrastat Jnl. Batch | READ | 4 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 2 | 0 |
| Table 27 — Item | READ | 89 | 1 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 7 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 11 | 0 |
| Table 314 — Resources Setup | READ | 1 | 0 |
| Table 315 — Jobs Setup | READ | 1 | 0 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 290 | 1 |
| Table 320 — Tax Jurisdiction | READ | 6 | 0 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 325 — VAT Posting Setup | READ | 8 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 77 | 1 |
| Table 337 — Reservation Entry | READ | 497 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 60 | 0 |
| Table 343 — Item Application Entry History | READ | 2 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 28 | 1 |
| Table 363 — Analysis View | READ | 2 | 0 |
| Table 365 — Analysis View Entry | READ | 1 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 98 | 0 |
| Table 38 — Purchase Header | READ | 6 | 0 |
| Table 39 — Purchase Line | READ | 36 | 0 |
| Table 4 — Currency | READ | 12 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 46 — Item Register | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 22 | 0 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 0 |
| Table 5405 — Production Order | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 40 | 0 |
| Table 5407 — Prod. Order Component | READ | 36 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 18 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 22 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5601 — FA Ledger Entry | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 8 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 3 | 1 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 33 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 60 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 179 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | READ | 16 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5814 — Inventory Period | READ | 3 | 0 |
| Table 5815 — Inventory Period Entry | READ | 3 | 0 |
| Table 5820 — Cost Element Buffer | READ | 1 | 0 |
| Table 5823 — G/L - Item Ledger Relation | READ | 4 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 9 | 0 |
| Table 5900 — Service Header | READ | 3 | 0 |
| Table 5901 — Service Item Line | READ | 6 | 0 |
| Table 5902 — Service Line | READ | 35 | 0 |
| Table 5904 — Service Item Group | READ | 2 | 0 |
| Table 5906 — Service Comment Line | READ | 3 | 0 |
| Table 5907 — Service Ledger Entry | READ | 3 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 9 | 0 |
| Table 5940 — Service Item | READ | 20 | 0 |
| Table 5941 — Service Item Component | READ | 5 | 0 |
| Table 5964 — Service Contract Line | READ | 13 | 0 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 9 | 1 |
| Table 6504 — Serial No. Information | READ | 14 | 0 |
| Table 6505 — Lot No. Information | READ | 14 | 0 |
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
| Table 7301 — Warehouse Employee | READ | 12 | 0 |
| Table 7302 — Bin Content | READ | 53 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 7 | 0 |
| Table 7312 — Warehouse Entry | READ | 31 | 1 |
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
| Table 7354 — Bin | READ | 13 | 0 |
| Table 77 — Report Selections | READ | 4 | 0 |
| Table 83 — Item Journal Line | READ | 13 | 0 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 37 | 0 |
| Table 901 — Assembly Line | READ | 81 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 9 | 0 |
| Table 905 — Assembly Setup | READ | 8 | 0 |
| Table 906 — Assembly Comment Line | READ | 15 | 0 |
| Table 91 — User Setup | READ | 2 | 0 |
| Table 910 — Posted Assembly Header | READ | 5 | 0 |
| Table 911 — Posted Assembly Line | READ | 22 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 6 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 0 |
| Table 950 — Time Sheet Header | READ | 33 | 0 |
| Table 951 — Time Sheet Line | READ | 13 | 0 |
| Table 952 — Time Sheet Detail | READ | 19 | 0 |
| Table 953 — Time Sheet Comment Line | READ | 3 | 0 |
| Table 954 — Time Sheet Header Archive | READ | 15 | 0 |
| Table 955 — Time Sheet Line Archive | READ | 1 | 0 |
| Table 958 — Time Sheet Posting Entry | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 16 | 0 |
| Table 99000754 — Work Center | READ | 8 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 5 | 0 |
| Table 99000771 — Production BOM Header | READ | 1 | 0 |
| Table 99000772 — Production BOM Line | READ | 4 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000779 — Production BOM Version | READ | 5 | 0 |
| Table 99000829 — Planning Component | READ | 17 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 1003 — Job Planning Line | REF | 14 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 15 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 7 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 11 | 0 |
| Table 246 — Requisition Line | REF | 22 | 0 |
| Table 27 — Item | REF | 3 | 0 |
| Table 32 — Item Ledger Entry | REF | 38 | 1 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 67 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 42 | 1 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 37 | 0 |
| Table 5407 — Prod. Order Component | REF | 49 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 35 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 28 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 10 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 3 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 8 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 6 | 0 |
| Table 7154 — Item Analysis View Entry | REF | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 9 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 7 | 0 |
| Table 7323 — Posted Whse. Shipment Line | REF | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 28 | 1 |
| Table 900 — Assembly Header | REF | 33 | 0 |
| Table 901 — Assembly Line | REF | 45 | 0 |
| Table 910 — Posted Assembly Header | REF | 7 | 0 |
| Table 911 — Posted Assembly Line | REF | 8 | 0 |
| Table 99000829 — Planning Component | REF | 19 | 0 |
| Table 1001 — Job Task | RELATION | 4 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 111 — Sales Shipment Line | RELATION | 4 | 0 |
| Table 1222 — Posting Exch. Def | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 31 | 0 |
| Table 15 — G/L Account | RELATION | 13 | 0 |
| Table 156 — Resource | RELATION | 9 | 0 |
| Table 167 — Job | RELATION | 12 | 0 |
| Table 169 — Job Ledger Entry | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 13 | 0 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 2000000120 — User | RELATION | 4 | 0 |
| Table 204 — Unit of Measure | RELATION | 3 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 7 | 0 |
| Table 230 — Source Code | RELATION | 2 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 5 | 0 |
| Table 258 — Transaction Type | RELATION | 3 | 0 |
| Table 259 — Transport Method | RELATION | 3 | 0 |
| Table 27 — Item | RELATION | 89 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 3 | 0 |
| Table 284 — Area | RELATION | 3 | 0 |
| Table 285 — Transaction Specification | RELATION | 3 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 7 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 337 — Reservation Entry | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 31 | 1 |
| Table 349 — Dimension Value | RELATION | 19 | 1 |
| Table 36 — Sales Header | RELATION | 3 | 0 |
| Table 37 — Sales Line | RELATION | 4 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 6 | 0 |
| Table 5401 — Item Variant | RELATION | 14 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 10 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 2 | 0 |
| Table 5606 — FA Posting Group | RELATION | 2 | 0 |
| Table 5611 — Depreciation Book | RELATION | 4 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 3 | 0 |
| Table 5722 — Item Category | RELATION | 4 | 1 |
| Table 5723 — Product Group | RELATION | 5 | 1 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | RELATION | 1 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 5965 — Service Contract Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6080 — Service Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 4 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 5 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7303 — Bin Type | RELATION | 1 | 0 |
| Table 7304 — Warehouse Class | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 6 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 1 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 910 — Posted Assembly Header | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 6 | 0 |
| Table 99000754 — Work Center | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 1003 — Job Planning Line | SOURCE | 1 | 0 |
| Table 111 — Sales Shipment Line | SOURCE | 1 | 0 |
| Table 167 — Job | SOURCE | 1 | 0 |
| Table 169 — Job Ledger Entry | SOURCE | 1 | 0 |
| Table 207 — Res. Journal Line | SOURCE | 1 | 0 |
| Table 32 — Item Ledger Entry | SOURCE | 1 | 0 |
| Table 7152 — Item Analysis View | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 2 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 207 — Res. Journal Line | VALIDATE | 1 | 0 |
| Table 27 — Item | VALIDATE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 38 | 0 |
| Table 37 — Sales Line | VALIDATE | 13 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 5902 — Service Line | VALIDATE | 5 | 0 |
| Table 5940 — Service Item | VALIDATE | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 7317 — Warehouse Receipt Line | VALIDATE | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 2 | 0 |
| Table 83 — Item Journal Line | VALIDATE | 4 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 1 | 0 |
| Table 951 — Time Sheet Line | VALIDATE | 6 | 0 |
| Table 1003 — Job Planning Line | VAR | 13 | 0 |
| Table 1020 — Job Usage Link | VAR | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 27 | 0 |
| Table 113 — Sales Invoice Line | VAR | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 3 | 0 |
| Table 14 — Location | VAR | 31 | 1 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 156 — Resource | VAR | 12 | 0 |
| Table 167 — Job | VAR | 3 | 0 |
| Table 169 — Job Ledger Entry | VAR | 4 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 3 | 0 |
| Table 207 — Res. Journal Line | VAR | 5 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 210 — Job Journal Line | VAR | 7 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 240 — Resource Register | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 7 | 0 |
| Table 246 — Requisition Line | VAR | 18 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 3 | 0 |
| Table 262 — Intrastat Jnl. Batch | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 88 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 7 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 10 | 0 |
| Table 314 — Resources Setup | VAR | 1 | 0 |
| Table 315 — Jobs Setup | VAR | 1 | 0 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 187 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 1 | 0 |
| Table 322 — Tax Detail | VAR | 2 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 336 — Tracking Specification | VAR | 57 | 0 |
| Table 337 — Reservation Entry | VAR | 254 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 39 | 0 |
| Table 343 — Item Application Entry History | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 27 | 1 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 118 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 5 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 24 | 0 |
| Table 4 — Currency | VAR | 15 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 4 | 0 |
| Table 46 — Item Register | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 11 | 0 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 50049 — Handheld Login | VAR | 1 | 1 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 9 | 0 |
| Table 5406 — Prod. Order Line | VAR | 29 | 0 |
| Table 5407 — Prod. Order Component | VAR | 21 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 18 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 2 | 1 |
| Table 5740 — Transfer Header | VAR | 5 | 0 |
| Table 5741 — Transfer Line | VAR | 12 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5745 — Transfer Shipment Line | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 2 | 1 |
| Table 5765 — Warehouse Request | VAR | 3 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 26 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 4 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 157 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 20 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 3 | 0 |
| Table 5811 — Post Value Entry to G/L | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 6 | 0 |
| Table 5815 — Inventory Period Entry | VAR | 2 | 0 |
| Table 5820 — Cost Element Buffer | VAR | 23 | 0 |
| Table 5823 — G/L - Item Ledger Relation | VAR | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 12 | 0 |
| Table 5895 — Inventory Adjustment Buffer | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 38 | 0 |
| Table 5900 — Service Header | VAR | 7 | 0 |
| Table 5901 — Service Item Line | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 26 | 0 |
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
| Table 5991 — Service Shipment Line | VAR | 7 | 0 |
| Table 5993 — Service Invoice Line | VAR | 3 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 11 | 0 |
| Table 6504 — Serial No. Information | VAR | 5 | 0 |
| Table 6505 — Lot No. Information | VAR | 5 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 10 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 5 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6651 — Return Shipment Line | VAR | 2 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 5 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 6 | 0 |
| Table 7153 — Item Analysis View Filter | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 5 | 0 |
| Table 7302 — Bin Content | VAR | 14 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 12 | 0 |
| Table 7312 — Warehouse Entry | VAR | 9 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 4 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 21 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 17 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 14 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 12 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7341 — Posted Invt. Put-away Line | VAR | 1 | 0 |
| Table 7343 — Posted Invt. Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 5 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 62 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 101 | 0 |
| Table 901 — Assembly Line | VAR | 72 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 13 | 0 |
| Table 905 — Assembly Setup | VAR | 3 | 0 |
| Table 906 — Assembly Comment Line | VAR | 8 | 0 |
| Table 91 — User Setup | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 32 | 0 |
| Table 911 — Posted Assembly Line | VAR | 12 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 6 | 0 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 950 — Time Sheet Header | VAR | 18 | 0 |
| Table 951 — Time Sheet Line | VAR | 16 | 0 |
| Table 952 — Time Sheet Detail | VAR | 8 | 0 |
| Table 953 — Time Sheet Comment Line | VAR | 1 | 0 |
| Table 954 — Time Sheet Header Archive | VAR | 7 | 0 |
| Table 955 — Time Sheet Line Archive | VAR | 4 | 0 |
| Table 956 — Time Sheet Detail Archive | VAR | 1 | 0 |
| Table 957 — Time Sheet Cmt. Line Archive | VAR | 1 | 0 |
| Table 958 — Time Sheet Posting Entry | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 16 | 0 |
| Table 99000754 — Work Center | VAR | 8 | 0 |
| Table 99000758 — Machine Center | VAR | 4 | 0 |
| Table 99000764 — Routing Line | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 5 | 0 |
| Table 99000771 — Production BOM Header | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 2 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000779 — Production BOM Version | VAR | 1 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 10 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 9 | 0 |
| Table 99000850 — Planning Assignment | VAR | 3 | 0 |
| Table 1003 — Job Planning Line | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 1 | 0 |
| Table 169 — Job Ledger Entry | WRITE | 1 | 0 |
| Table 203 — Res. Ledger Entry | WRITE | 1 | 0 |
| Table 240 — Resource Register | WRITE | 2 | 0 |
| Table 263 — Intrastat Jnl. Line | WRITE | 1 | 0 |
| Table 27 — Item | WRITE | 4 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 13 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 9 | 0 |
| Table 337 — Reservation Entry | WRITE | 78 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 339 — Item Application Entry | WRITE | 3 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 1 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 10 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 0 |
| Table 46 — Item Register | WRITE | 2 | 0 |
| Table 50035 — Ownership Ledger Entry | WRITE | 1 | 1 |
| Table 50049 — Handheld Login | WRITE | 1 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 3 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 5802 — Value Entry | WRITE | 16 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5811 — Post Value Entry to G/L | WRITE | 1 | 0 |
| Table 5815 — Inventory Period Entry | WRITE | 1 | 0 |
| Table 5820 — Cost Element Buffer | WRITE | 8 | 0 |
| Table 5832 — Capacity Ledger Entry | WRITE | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | WRITE | 2 | 0 |
| Table 5902 — Service Line | WRITE | 1 | 0 |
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
| Table 900 — Assembly Header | WRITE | 10 | 0 |
| Table 901 — Assembly Line | WRITE | 5 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 4 | 0 |
| Table 910 — Posted Assembly Header | WRITE | 3 | 0 |
| Table 911 — Posted Assembly Line | WRITE | 1 | 0 |
| Table 951 — Time Sheet Line | WRITE | 4 | 0 |
| Table 952 — Time Sheet Detail | WRITE | 6 | 0 |
| Table 953 — Time Sheet Comment Line | WRITE | 1 | 0 |
| Table 954 — Time Sheet Header Archive | WRITE | 1 | 0 |
| Table 955 — Time Sheet Line Archive | WRITE | 1 | 0 |
| Table 956 — Time Sheet Detail Archive | WRITE | 1 | 0 |
| Table 957 — Time Sheet Cmt. Line Archive | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5804.UpdateUnitCost | STANDARD_UNCHANGED | Codeunit 5836.GetRndgSetup | MODIFIED_STANDARD |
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
| Codeunit 5817.RevertPostedItemTracking | STANDARD_UNCHANGED | Table 337.UpdateItemTracking | MODIFIED_STANDARD |
| Codeunit 5817.TestPostedWhseReceiptLine | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 5817.TestWarehouseBinContent | STANDARD_UNCHANGED | Table 7302.CalcQtyAvailToTake | MODIFIED_STANDARD |
| Codeunit 5817.UpdateSalesLine | STANDARD_UNCHANGED | Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD |
| Codeunit 5895.AdjustOutbndAvgEntry | STANDARD_UNCHANGED | Table 32.SetAppliedEntryToAdjust | MODIFIED_STANDARD |
| Codeunit 5895.AdjustOutbndAvgEntry | STANDARD_UNCHANGED | Table 32.SetAvgTransCompletelyInvoiced | MODIFIED_STANDARD |
| Codeunit 5895.EliminateRndgResidual | STANDARD_UNCHANGED | Table 5802.AddCost | MODIFIED_STANDARD |
| Codeunit 5895.EliminateRndgResidual | STANDARD_UNCHANGED | Table 5802.CalcItemLedgEntryCost | MODIFIED_STANDARD |
| Codeunit 5895.InitializeAdjmt | STANDARD_UNCHANGED | Codeunit 22.SetCalledFromAdjustment | MODIFIED_STANDARD |
| Codeunit 5895.InitializeAdjmt | STANDARD_UNCHANGED | Table 98.FirstAllowedPostingDate | MODIFIED_STANDARD |
| Codeunit 5895.InvtToAdjustExist | STANDARD_UNCHANGED | Table 32.AppliedEntryToAdjustExists | MODIFIED_STANDARD |
| Codeunit 5895.PostItemJnlLine | STANDARD_UNCHANGED | Codeunit 22.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 5895.PostItemJnlLine | STANDARD_UNCHANGED | Table 98.IsPostingAllowed | MODIFIED_STANDARD |
| Codeunit 5895.PostOutput | STANDARD_UNCHANGED | Table 32.SetCompletelyInvoiced | MODIFIED_STANDARD |
| Codeunit 5895.SetAppliedEntryToAdjustFromBuf | STANDARD_UNCHANGED | Table 32.SetAppliedEntryToAdjust | MODIFIED_STANDARD |
| Codeunit 5895.UpdateConsumpAvgEntry | STANDARD_UNCHANGED | Table 32.SetAppliedEntryToAdjust | MODIFIED_STANDARD |
| Codeunit 5895.UpdateConsumpAvgEntry | STANDARD_UNCHANGED | Table 32.SetCompletelyInvoiced | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.CalcCubageAndWeight | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetBaseUOM | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetBin | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetLocation | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetWhseJnlLineBinCode | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.TransferWhseItemTrkg | MODIFIED_STANDARD |
| Codeunit 7320.InsertTempWhseJnlLine | STANDARD_UNCHANGED | Codeunit 7302.CreateWhseJnlLine | CHANGED |
| Codeunit 900.InsertHeaderItemEntryRelation | STANDARD_UNCHANGED | Codeunit 22.CollectItemEntryRelation | MODIFIED_STANDARD |
| Codeunit 900.InsertLineItemEntryRelation | STANDARD_UNCHANGED | Codeunit 22.CollectItemEntryRelation | MODIFIED_STANDARD |
| Codeunit 900.PostCorrectionItemJnLine | STANDARD_UNCHANGED | Codeunit 22.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 900.PostItemJnlLine | STANDARD_UNCHANGED | Codeunit 22.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 900.PostResourceConsumption | STANDARD_UNCHANGED | Codeunit 22.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 900.PostWhseJnlLine | STANDARD_UNCHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 900.SortPostedLines | STANDARD_UNCHANGED | Table 98.OptimGLEntLockForMultiuserEnv | MODIFIED_STANDARD |
| Codeunit 900.UndoFinalizePostATO | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 900.UndoInitPostATO | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 900.UndoPostATO | STANDARD_UNCHANGED | Table 910.IsAsmToOrder | MODIFIED_STANDARD |
| Codeunit 900.UpdateBlanketATO | STANDARD_UNCHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Codeunit 925.TransferAsmHeaderToItemJnlLine | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 926.TransferAsmLineToItemJnlLine | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.UpdateItemTracking | MODIFIED_STANDARD |
| Codeunit 99000832.AssignForPlanning | MODIFIED_STANDARD | Table 99000850.ChkAssignOne | STANDARD_UNCHANGED |
| Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD | Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED |
| Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD | Codeunit 99000845.ClearSurplus | STANDARD_UNCHANGED |
| Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD | Codeunit 99000845.ModifyUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 99000832.VerifyQuantity | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.ClearSurplus | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.DeleteReservEntries2 | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.MatchSurplus | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Table 111.AsmToShipmentExists | MODIFIED_STANDARD | Table 914.AsmExistsForPostedShipmentLine | STANDARD_UNCHANGED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 37.GetSalesHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.InitOutstandingAmount | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 98.FirstAllowedPostingDate | MODIFIED_STANDARD | Table 5814.IsValidDate | STANDARD_UNCHANGED |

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
